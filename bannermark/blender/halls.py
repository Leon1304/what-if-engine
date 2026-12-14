# Haupthallen (4×4 Zellen = 6×6) je Stil-Zeitalter und Volk: 0 Aldermark, 1 Sonnharen, 2 Frostgard, 3 Glutmoor
from common import *
def oakcrest(k, p, s=.3, ry=0):
    with k.at(p, ry): k.cyl(GOLD, (0, 0, -.02), s * 1.15, .04, 14, 1, (PI / 2, 0, 0)); k.cyl(T, (0, 0, .015), s, .03, 14, 1, (PI / 2, 0, 0), m='t'); oakleaf(k, (0, 0, .05), s * .62)
# ---------- Aldermark ----------
def h00(k):                                                             # Dorfhalle unter der alten Eiche
    yard(k, 5.8, 5.8, 0x8a7f4e); path(k, (0, 0, 2.2), .9, 1.0, 12); logs(k, (0, 0, -.75), 3.5, 1.0, 2.0, .1, OAKW); gab(k, (0, 1.0, -.75), 3.4, 2.0, 1.35, 0x8d6a42); broof(k, 'moss', (0, 1.0, -.75), 3.5, 2.0, 1.35, 1.9, .32)
    logs(k, (.0, 0, .75), 1.5, 1.0, 1.2, .1, OAKW); broof(k, 'moss', (0, 1.02, .55), 1.7, 1.6, 1.05, 1.8, .25, PI / 2)
    with k.at((0, 1.02, 1.36)): k.gablewall(0x8d6a42, (0, 0, 0), 1.5, .95, .08); oakcrest(k, (0, .42, .08), .25)
    door(k, (0, .02, 1.42), 0, .55, .8, 'plank', GREEN); [window(k, (s * 1.25, .35, .34), 0, .26, .3, True, GREEN) for s in (1, -1)]
    [mast(k, (s * 1.05, 0, 1.75), 2.0, .75, .5) for s in (1, -1)]; bigoak(k, (-2.15, 0, 1.3), 1.15); [k.rock(STONE, (-2.15 + math.sin(a) * .6, 0, 1.3 + math.cos(a) * .6), k.R(.09, .14), 9) for a in (0, 1, 2, 3, 4, 5)]
    for i in range(9): x = .6 + i * .26; k.rod(mix(WOOD, BARK, k.R()), (x, 0, 2.75), (x, k.R(.62, .72), 2.75), .075, 6, .8); k.cone(CUT, (x, .64, 2.75), .06, .14, 5)
    well(k, (2.2, 0, 1.45)); barrel(k, (2.35, 0, .2)); barrel(k, (2.05, 0, .35), .9); pile(k, (-2.35, 0, -.6), 3, 4, .9, .09, PI / 2); haystack(k, (2.35, 0, -1.6), 1.1); sack(k, (1.2, 0, 1.2)); fence(k, (-2.7, 2.6), (-.9, 2.75), 'stick', .4); chimney(k, (1.1, 1.7, -1.1), .75, STONE); k.mark('spots', (0, 0, 2.3), PI)
def h10(k):                                                             # Amtshof: Steinsockel, Fachwerk, Glockenturm
    yard(k, 5.8, 5.8, 0x9a8a62); path(k, (0, 0, 2.3), 1.0, .9, 12); masonry(k, (0, 0, -.6), 4.2, .85, 2.4, 0xa8a093, 34)
    with k.at((0, .82, -.6)): frame(k, (0, 0, 0), 4.35, .85, 2.55, 0xf0e6cc, n=7, skirt=.03)
    gab(k, (0, 1.67, -.6), 4.3, 2.5, 1.3, 0xf0e6cc); [hipgreen(k, (0, 1.67, -.6), 4.35, 2.55, 1.3)]; masonry(k, (1.25, 0, .9), 1.35, 2.6, 1.35, 0xb4ab9c, 26); k.box(0xcfc5b2, (1.25, 2.55, .9), (1.55, .12, 1.55)); [k.box(OAKW, (1.25 + sx * .58, 2.65, .9 + sz * .58), (.13, .62, .13), b=0) for sx in (1, -1) for sz in (1, -1)]
    k.cyl(BRONZE, (1.25, 2.8, .9), .26, .3, 9, .55); hip(k, (1.25, 3.25, .9), 1.65, 1.65, 1.15, GREEN, 0x86a860, 4); mast(k, (1.25, 4.35, .9), .85, .6, .38); oakcrest(k, (1.25, 1.75, 1.63), .34); door(k, (1.25, .02, 1.6), 0, .6, .95, 'arch', 0x5f7a3f)
    [window(k, (x, .3, .63), 0, .24, .34, True, None, False, 0x5a4a3a) for x in (-1.6, -.95)]; [window(k, (x, 1.15, .7), 0, .26, .32, True, GREEN, True) for x in (-1.75, -1.15, -.55, .1)]; hang(k, (-1.28, 1.02, .7), .46, .8); hang(k, (-.35, .82, .72), .42, .75, emblem=0x7fae4a)
    [mast(k, (x, 0, 2.3), 1.7, .65, .42) for x in (-.1, -2.2)]; wall(k, (-2.75, 2.6), (-.5, 2.7), .4, .22); wall(k, (-2.75, -.2), (-2.75, 2.6), .4, .22); bigoak(k, (-1.9, 0, 1.75), .78); bed(k, (-.9, 0, 1.1), 1.1, .3); haystack(k, (2.45, 0, -1.4)); cart(k, (2.4, 0, 2.0), 1.3, 'hay'); barrel(k, (2.45, 0, .3)); chimney(k, (-1.4, 2.1, -1.1), 1.1, STONE2); k.mark('spots', (1.2, 0, 2.5), PI)
def hipgreen(k, p, w, d, h): 
    broof(k, 'moss', p, w, d, h, 1.7, .26)
def h20(k):                                                             # Eichenpfalz: Hof mit Bergfried und zwei Flügeln
    yard(k, 5.85, 5.85, 0x9a9078); pave(k, (0, 0, 1.4), 2.6, 2.0); masonry(k, (0, 0, -1.35), 5.0, 1.5, 1.9, 0xb0a898, 46)
    with k.at((0, 1.47, -1.35)): frame(k, (0, 0, 0), 5.15, .8, 2.05, 0xf2e9d2, n=9, skirt=.03)
    gab(k, (0, 2.27, -1.35), 5.1, 2.0, 1.25, 0xf2e9d2); broof(k, 'slate', (0, 2.27, -1.35), 5.15, 2.05, 1.25, 1.6, .22); greenridge(k)
    masonry(k, (0, 0, -.35), 1.7, 3.3, 1.5, 0xbdb4a4, 34); k.box(0xcfc5b2, (0, 3.26, -.35), (1.95, .15, 1.75)); crenel(k, 1.95, 1.75, 3.4, 0xb0a898, (0, -.35)); masonry(k, (0, 3.35, -.35), 1.05, .7, .95, 0xbdb4a4, 8); hip(k, (0, 4.05, -.35), 1.45, 1.35, 1.35, GREEN, 0x86a860, 5); mast(k, (0, 5.35, -.35), 1.0, .85, .55)
    door(k, (0, .04, .42), 0, .75, 1.1, 'arch', 0x5f7a3f); steps(k, (0, 0, .72), 1.1, 2); oakcrest(k, (0, 2.1, .44), .42); [hang(k, (s * .62, 2.75, .44), .3, 1.5) for s in (1, -1)]
    for s in (1, -1):
        masonry(k, (s * 2.15, 0, .75), 1.15, 1.35, 2.3, 0xb0a898, 20); gab(k, (s * 2.15, 1.35, .75), 2.25, 1.15, .85, 0xb0a898, PI / 2); broof(k, 'moss', (s * 2.15, 1.35, .75), 2.3, 1.1, .85, 1.5, .08, PI / 2); window(k, (s * 2.15, .55, 1.92), 0, .34, .5, True, GREEN, True); hang(k, (s * 1.56, 1.2, .9), .5, .75, -s * PI / 2); [window(k, (s * 1.35 + s * e, 1.0, -.39), 0, .24, .34, True) for e in (0,)]; window(k, (s * 1.35, 1.75, -.3), 0, .28, .34, True, GREEN, True); mast(k, (s * 1.25, 0, 2.55), 1.6, .65, .42)
    bigoak(k, (0, 0, 1.75), .62); ring(k, (0, 0, 1.75), .5, 10, STONE2, .28, .14); chimney(k, (1.9, 2.7, -1.8), 1.1, STONE2); chimney(k, (-1.9, 2.7, -1.8), 1.1, STONE2); k.mark('spots', (0, 0, 2.5), PI)
def greenridge(k): pass
def pave(k, p, w, d, c=0xb0a690, c2=0x958c7a, s=.34):
    nx, nz = int(w / s), int(d / s)
    for j in range(nz):
        for i in range(nx): k.box(mix(c, c2, k.R()), (p[0] + (i - (nx - 1) / 2 + (j % 2) * .25) * s, 0, p[2] + (j - (nz - 1) / 2) * s), (s * .93, .055 + k.R(0, .012), s * .93), b=0)
# ---------- Sonnharen ----------
def pavilion(k, p, r, h, rh, n=10, c=0xf0e2c0, ry=0):
    """Rundes Zelt mit Streifen in Spielerfarbe"""
    with k.at(p, ry):
        rev(k, [(r, 0), (r * .97, h)], c, n, 0xe0c48a); 
        for i in range(n):
            a, b = i / n * TAU, (i + 1) / n * TAU; t = i % 2 == 0; V = [(math.sin(a) * r * 1.14, h - .06, math.cos(a) * r * 1.14), (math.sin(b) * r * 1.14, h - .06, math.cos(b) * r * 1.14), (math.sin(b) * r * .42, h + rh * .58, math.cos(b) * r * .42), (math.sin(a) * r * .42, h + rh * .58, math.cos(a) * r * .42), (0, h + rh, 0), (math.sin((a + b) / 2) * r * 1.16, h - .24, math.cos((a + b) / 2) * r * 1.16)]; k.add(V, [(0, 1, 2, 3), (3, 2, 4), (0, 5, 1), (1, 5, 0)], T if t else 0xe9b85e, 't' if t else 'v', jit=.02)
        k.box(0x3a2a1c, (0, 0, r * .96), (r * .5, h * .9, .06), b=0); [k.box(0xe9b85e, (s * r * .33, 0, r * 1.0), (r * .2, h * .92, .05), (0, s * .35, 0), b=0) for s in (1, -1)]
def h01(k):                                                             # Zeltlager am Fluss: Prunkzelt mit Sonnenstange
    yard(k, 5.8, 5.8, 0xd2b67e); pavilion(k, (0, 0, -.55), 1.6, 1.1, 1.45, 12); sundisc(k, (0, 2.95, -.55), .5); k.rod(GOLD, (0, 2.4, -.55), (0, 2.85, -.55), .035, 6); pavilion(k, (-2.0, 0, 1.2), .78, .7, .75, 8, ry=.5); pavilion(k, (2.05, 0, .95), .72, .65, .7, 8, ry=-.5); mast(k, (-2.0, 1.4, 1.2), .6, .45, .3); mast(k, (2.05, 1.3, .95), .6, .45, .3)
    [(k.rod(OCH, (s * .75, 0, 1.45), (s * .75, 1.5, 1.45), .05, 6), k.ball(GOLD, (s * .75, 1.55, 1.45), .08, 1), hang(k, (s * .75, 1.4, 1.52), .4, .8)) for s in (1, -1)]; k.box(0xb5432f, (0, .03, 1.6), (.7, .02, 1.5), b=0); [k.box(GOLD, (s * .31, .05, 1.6), (.05, .01, 1.5), b=0) for s in (1, -1)]
    palm(k, (-2.15, 0, -1.6), 1.12); palm(k, (2.15, 0, -1.75), 1.08); palm(k, (2.3, 0, 2.2), .85); [jar(k, (-1.0 - i * .24, 0, 2.2 + (i % 2) * .18), 1.15, [TERRA, 0xd9a55a, TEAL][i % 3]) for i in range(4)]; crate(k, (1.3, 0, 2.3), .34, .3, 0xe6a52e); basket(k, (1.75, 0, 2.2), 1.4, 0xc0303a); rail(k, (-2.7, 2.7), (-.9, 2.75), OCH, .3); k.mark('spots', (0, 0, 2.4), PI)
def sunwall(k, p, w, h, d, c=SUNW, n=8):
    """Glatte helle Mauer mit Ockerband und Zackenkranz"""
    with k.at(p):
        k.box(c, (0, 0, 0), (w, h, d), b=.03); k.box(OCH, (0, .02, 0), (w + .05, .18, d + .05), b=0); k.box(TEAL, (0, h - .3, 0), (w + .03, .08, d + .03), b=0); k.box(tint(c, 1.02), (0, h - .02, 0), (w + .12, .1, d + .12), b=0)
        for (L, ax, q) in ((w, 0, d), (d, 1, w)):
            m = max(2, round(L / .34))
            for i in range(m):
                for e in (1, -1): a = -L / 2 + L * (i + .5) / m; k.cone(c, ((a, h + .07, e * q / 2) if not ax else (e * q / 2, h + .07, a)), .13, .2, 4, ph=PI / 4)
def sunarch(k, p, w=.5, h=.8, ry=0, c=0x2f5f74):
    with k.at(p, ry): k.box(GOLD, (0, 0, -.01), (w + .14, h, .05), b=0); k.cyl(GOLD, (0, h, -.035), w / 2 + .07, .05, 10, 1, (PI / 2, 0, 0)); k.box(c, (0, 0, .02), (w, h, .05), b=0); k.cyl(c, (0, h, -.0), w / 2, .05, 10, 1, (PI / 2, 0, 0))
def h11(k):                                                             # Sonnenhof: Terrassenbau mit Kuppel
    yard(k, 5.85, 5.85, 0xdcc48e); sunwall(k, (0, 0, -.5), 4.6, 1.3, 3.2); sunwall(k, (0, 1.36, -.85), 2.9, 1.0, 2.1); k.cyl(SUNW, (0, 2.4, -.85), .92, .3, 14); k.cyl(OCH, (0, 2.44, -.85), .95, .1, 14); dome(k, (0, 2.68, -.85), .88, .85, GOLD, 0xe9c66a); mast(k, (0, 3.75, -.85), .95, .75, .46)
    n = 6; [column(k, (-1.5 + 3.0 * i / (n - 1), .1, 1.65), 1.05, .09, SUNW) for i in range(n)]; k.box(SUNW, (0, 1.15, 1.45), (3.4, .14, .8)); k.box(TEAL, (0, 1.17, 1.86), (3.3, .07, .02), b=0); awn(k, (0, 1.42, 1.1), 3.2, .95, .16, 8, T, 0xe9b85e); steps(k, (0, 0, 2.2), 1.4, 2, 0xe8d9b4); sunarch(k, (0, .1, 1.12), .6, .75); [sunarch(k, (s * 1.15, .3, 1.12), .3, .45, 0, GLOW) for s in (1, -1)]
    [sunarch(k, (x, 1.65, .21), .26, .35) for x in (-.85, 0, .85)]; [hang(k, (s * 1.98, 1.15, 1.14), .5, .85) for s in (1, -1)]; [hang(k, (s * 2.33, 1.05, -.6), .6, .8, s * PI / 2) for s in (1, -1)]; [(k.cyl(OCH, (s * 2.05, 1.36, .75), .26, .5, 10), dome(k, (s * 2.05, 1.86, .75), .3, .34, TEAL, None, 10, 3)) for s in (1, -1)]
    palm(k, (-2.2, 0, 2.1), 1.0); palm(k, (2.25, 0, 2.15), .95); basin(k, (-1.2, 0, 2.5), .34); [mast(k, (s * .95, 0, 2.6), 1.6, .6, .4) for s in (1, -1)]; [jar(k, (1.6 + i * .25, 0, 2.35), 1.1, [TERRA, TEAL][i % 2]) for i in range(3)]; k.mark('spots', (0, 0, 2.6), PI)
def h21(k):                                                             # Sonnenpalast: große Goldkuppel, vier Türme, Wasserbecken
    yard(k, 5.9, 5.9, 0xe0cb98); pave(k, (0, 0, 2.0), 3.4, 1.7, 0xeadcb8, 0xd6c090); sunwall(k, (0, 0, -.75), 4.7, 1.75, 3.6); sunwall(k, (0, 1.8, -.75), 3.1, .75, 2.5); k.cyl(SUNW, (0, 2.55, -.75), 1.25, .55, 18); k.cyl(TEAL, (0, 2.72, -.75), 1.28, .14, 18); [sunarch(k, (math.sin(a) * 1.23, 2.6, -.75 + math.cos(a) * 1.23), .16, .2, a, GLOW) for a in [i / 9 * TAU for i in range(9)]]; dome(k, (0, 3.1, -.75), 1.22, 1.3, GOLD, 0xe9c66a, 18, 6, onion=True); mast(k, (0, 4.85, -.75), .95, .85, .52)
    for sx in (1, -1):
        for sz in (1, -1): x, z = sx * 2.35, -.75 + sz * 1.8; k.cyl(SUNW, (x, 0, z), .44, 2.5, 10, .92); k.cyl(OCH, (x, 0, z), .48, .22, 10); k.cyl(TEAL, (x, 2.1, z), .44, .1, 10); k.cyl(SUNW, (x, 2.46, z), .52, .12, 10); dome(k, (x, 2.58, z), .44, .55, TEAL, 0x57b0aa, 10, 4, onion=True); sz > 0 and hang(k, (x, 1.9, z + .46), .4, 1.1); slit(k, (x, 1.2, z + .42)) if sz < 0 else None
    sunarch(k, (0, .1, 1.08), .85, 1.0); sundisc(k, (0, 1.75, 1.12), .42); [sunarch(k, (s * 1.05, .4, 1.07), .34, .55, 0, GLOW) for s in (1, -1)]; [sunarch(k, (s * 1.55, .4, 1.07), .26, .4, 0, 0x2f5f74) for s in (1, -1)]; awn(k, (0, 1.42, 1.08), 1.9, .7, .2, 6, T, 0xe9b85e); [k.rod(GOLD, (s * .92, 0, 1.75), (s * .92, 1.2, 1.75), .035, 6) for s in (1, -1)]
    k.box(SUNW, (0, 0, 2.3), (1.0, .16, 1.0)); k.box(0x4fb0c9, (0, .13, 2.3), (.82, .05, .82), b=0); k.cyl(GOLD, (0, .15, 2.3), .07, .2, 8, 1.8); [palm(k, (s * 2.2, 0, 2.3), .95) for s in (1, -1)]; [mast(k, (s * 1.35, 0, 2.6), 1.5, .62, .42) for s in (1, -1)]; k.mark('spots', (.9, 0, 2.5), PI)
# ---------- Frostgard ----------
def h02(k):                                                             # Jagdhalle: steiles Fell- und Bretterdach bis zum Boden
    yard(k, 5.8, 5.8, 0x8c8168); L = 4.0; H = 2.5; W = 3.0
    with k.at((0, 0, -.3), PI / 2):
        k.box(0x2b1f16, (0, 0, 0), (L - .3, .9, W - 1.0), b=0)
        for s in (1, -1):
            a = math.atan2(H, W / 2); Ls = math.hypot(H, W / 2); n = 8
            for i in range(n): x = -L / 2 + L * (i + .5) / n; t = i in (1, 2, 5, 6); k.add([(x - L / n * .48, .02, s * W / 2), (x + L / n * .48, .02, s * W / 2), (x + L / n * .48, H, 0), (x - L / n * .48, H, 0)], [(0, 1, 2, 3), (3, 2, 1, 0)], mix(NORD2, WOOD, k.R(0, .7)), jit=.1)
            for x, w_, y0, y1 in ((-1.1, 1.05, .12, .62), (.35, 1.2, .2, .7), (1.45, .8, .1, .55)): q = lambda y, o=.045: (y * H, s * (W / 2 * (1 - y) + o)); (a0, b0), (a1, b1) = q(y0), q(y1); k.add([(x - w_ / 2, a0, b0), (x + w_ / 2, a0, b0), (x + w_ * .42, a1, b1), (x - w_ * .45, a1, b1)], [(0, 1, 2, 3), (3, 2, 1, 0)], k.pick([FUR, HIDE, 0xb09a80]), jit=.08)
            (a0, b0), (a1, b1) = (.82 * H, s * (W / 2 * .18 + .06)), (.4 * H, s * (W / 2 * .6 + .06)); k.add([(-.42, a0, b0), (.42, a0, b0), (.42, a1, b1), (0, a1 - .22, b1 + s * .13), (-.42, a1, b1)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], T, 't', jit=0)
        k.rod(NORD, (-L / 2 - .35, H + .04, 0), (L / 2 + .35, H + .04, 0), .09, 6)
        for e in (1, -1): [k.beam(NORD, (e * (L / 2 + .05), 0, s * (W / 2 + .1)), (e * (L / 2 + .05), H + .45, -s * .28), .13, .13, 0) for s in (1, -1)]
    with k.at((0, 0, 1.72)): k.add([(-1.36, 0, 0), (1.36, 0, 0), (0, 2.3, 0)], [(0, 1, 2)], NORD2); [k.box(mix(NORD, WOOD, k.R()), (x, 0, .03), (.2, max(.2, 2.25 - abs(x) * 1.72), .05), b=0) for x in [-1.1 + i * .22 for i in range(11)]]; k.box(0x1c1410, (0, 0, .07), (.62, .95, .05), b=0); [A0.tusks(k, (0, 0, .16), 1.0, 1.35)]; wolfhead(k, (0, 1.5, .14), 1.3)
    k.mark('smoke', (0, 2.7, -.8)); snow(k, [(x, 2.5 * (1 - abs(x) / 1.5) + .07, z, w, d) for x, z, w, d in ((-.3, -1.5, .3, .55), (.32, -.2, .32, .6), (-.28, .9, .3, .4), (.95, -1.4, .34, .5), (-1.1, -.6, .3, .6), (1.2, .7, .28, .45))], 1.03); [(k.rod(NORD, (s * 1.75, 0, 2.2), (s * 1.75, 2.0, 2.2), .07, 6), A0.skull(k, (s * 1.75, 2.0, 2.2), 1.5), hang(k, (s * 1.75, 1.75, 2.28), .5, .95, rod=BONE)) for s in (1, -1)]
    fire(k, (-.0, 0, 2.5), 1.3); A0.rack(k, (-2.35, 0, .6), PI / 2, 'hide', 1.0); A0.rack(k, (2.35, 0, .3), PI / 2, 'fish', 1.0); pile(k, (2.3, 0, -1.5), 3, 4, .9, .09, PI / 2); [k.rock(STONE, (x, 0, z), k.R(.16, .24), 11) for x, z in ((-2.4, -1.7), (-2.0, 2.4), (2.5, 1.7))]; snow(k, [(-2.4, .05, -1.2, .4, .3), (2.2, .05, 2.3, .4, .25)]); k.mark('spots', (.8, 0, 2.4), PI)
import age0 as A0
def h12(k):                                                             # Langhalle mit Drachengiebeln
    yard(k, 5.8, 5.8, 0x8f8a76); [k.rock(STONE3, (x, 0, z), (.24, .2, .24), 9) for x in (-1.45, 1.45) for z in (-2.2, -1.3, -.4, .5, 1.4)]; logs(k, (0, .08, -.4), 2.9, 1.05, 4.0, .11, NORD2); broof(k, 'shingle', (0, 1.1, -.4), 4.1, 2.9, 1.95, 1.9, .34, PI / 2); gab(k, (0, 1.1, -.4), 4.0, 2.8, 1.85, 0x5d4129, PI / 2)
    for e, z in ((1, 2.0), (-1, -2.74)):
        with k.at((0, 0, z), 0 if e > 0 else PI): [k.beam(NORD, (s * 1.95, .62, -.02), (-s * .2, 3.25, -.02), .14, .12, 0) for s in (1, -1)]; [dragon(k, (s * .22, 3.05, .0), 1.15 if e > 0 else .7, s * .5, NORD) for s in (1, -1)]
    logs(k, (0, .08, 1.85), 1.5, .95, .9, .1, NORD2); broof(k, 'shingle', (0, 1.05, 1.85), 1.0, 1.5, .85, 1.6, .25, PI / 2); door(k, (0, .04, 2.36), 0, .6, .8, 'plank', 0x7a3a2a)
    with k.at((0, 1.02, 2.3)): k.gablewall(0x5d4129, (0, 0, 0), 1.45, .8, .08); buckler(k, (0, .34, .07), .2, T, GOLD)
    for s in (1, -1): [(k.cyl(T if i % 2 else 0x7a3a2a, (s * 1.6, .62, -1.9 + i * .62), .21, .04, 12, 1, (0, 0, -s * PI / 2), m='t' if i % 2 else 'v'), k.ball(STEEL, (s * 1.66, .62, -1.9 + i * .62), .05, 0)) for i in range(6)]; hang(k, (s * 1.2, 1.0, 1.72), .42, .75); mast(k, (s * 1.5, 0, 2.55), 1.75, .65, .42, knob=BONE); torch(k, (s * .55, 0, 2.7), .7)
    ridgecloth(k, (0, 0, -.55), 1.1, 1.1, 1.45, 1.95, .72, PI / 2, up=.22); snow(k, [(x, 1.1 + 1.95 * (1 - abs(x) / 1.45) + .16, z, w, d) for x, z, w, d in ((-.35, -1.75, .34, .6), (.4, -1.9, .36, .5), (-.35, .6, .3, .5), (1.25, -1.7, .42, .7), (-1.45, -.5, .28, .6), (1.3, .7, .36, .5), (-1.3, -2.0, .36, .5))], .93); A0.rack(k, (-2.4, 0, .6), PI / 2, 'fish', 1.1); barrel(k, (2.3, 0, 1.0)); barrel(k, (2.45, 0, .65)); pile(k, (2.3, 0, -1.2), 4, 5, .9, .085, PI / 2); snow(k, [(-2.3, .05, -1.6, .4, .5), (2.3, .65, -1.2, .35, .3)]); k.mark('smoke', (0, 3.2, -.8)); k.mark('spots', (0, 0, 2.7), PI)
def h22(k):                                                             # Frosthalle: dreifach gestaffeltes Schindeldach auf Steinsockel
    yard(k, 5.9, 5.9, 0x98968c); masonry(k, (0, 0, -.5), 4.9, .7, 4.5, 0x8f949c, 44); steps(k, (0, 0, 2.15), 1.5, 4, 0xa8adb4, 0, .2, .17); y = .68
    for i, (w, d, h, rh) in enumerate(((4.3, 3.9, .95, .85), (2.9, 2.6, .8, .75), (1.7, 1.5, .75, 1.35))):
        logs(k, (0, y, -.5), w, h, d, .11, NORD2 if i % 2 == 0 else NORD); y += h
        if i < 2:
            for q in range(4):                                          # umlaufende Pultdächer
                W, D = (w, d) if q % 2 == 0 else (d, w); w2, d2 = ((2.9, 2.6), (1.7, 1.5))[i]; W2, D2 = (w2, d2) if q % 2 == 0 else (d2, w2); o = .34
                with k.at((0, y, -.5), q * PI / 2):
                    A, B = (W / 2 + o, -.12, D / 2 + o), (W2 / 2, rh, D2 / 2); a = math.atan2(rh + .12, A[2] - B[2]); Ls = math.hypot(rh + .12, A[2] - B[2]); k.add([(-A[0], A[1], A[2]), (A[0], A[1], A[2]), (B[0], B[1], B[2]), (-B[0], B[1], B[2])], [(0, 1, 2, 3), (3, 2, 1, 0)], 0x3a281c); R = 4
                    for r in range(R):
                        f = (r + .5) / R; ww = 2 * (A[0] + (B[0] - A[0]) * f); n = max(2, round(ww / .34)); [tile(k, mix(0x6a5a50, 0x8a5a3c, k.R()), (-ww / 2 + ww * (j + .5) / n, A[1] + (rh + .12) * f + .02, A[2] + (B[2] - A[2]) * f), ww / n * .95, Ls / R * 1.25, .07, (a - .05, 0, 0)) for j in range(n)]
                    dragon(k, (A[0] - .1, .0, A[2] - .1), .95 - i * .15, PI / 4, NORD)
            y += rh * .72
    broof(k, 'shingle', (0, y, -.5), 1.7, 1.5, 1.35, 1.5, .26, PI / 2); gab(k, (0, y, -.5), 1.65, 1.45, 1.3, NORD2, PI / 2); [dragon(k, (0, y + 1.2, -.5 + s * 1.05), 1.1, 0 if s > 0 else PI, NORD) for s in (1, -1)]; mast(k, (0, y + 1.3, -.5), 1.2, .9, .55, knob=BONE)
    logs(k, (0, .6, 1.7), 1.6, 1.0, .9, .1, NORD2); broof(k, 'shingle', (0, 1.6, 1.75), 1.1, 1.6, .95, 1.5, .24, PI / 2); door(k, (0, .62, 2.18), 0, .7, .9, 'plank', 0x7a3a2a); [dragon(k, (0, 2.5, 2.35), .95, 0, NORD)]
    with k.at((0, 1.6, 2.2)): k.gablewall(NORD, (0, 0, 0), 1.5, .85, .08); buckler(k, (0, .33, .07), .22, T, GOLD)
    [standard(k, (s * 2.15, 0, 2.45), 2.2, .7, 1.25, NORD, BONE) for s in (1, -1)]; [roofcloth(k, s) for s in (1, -1)]; ridgecloth(k, (0, 0, -.5), .62, y, .85, 1.35, .8, PI / 2, up=.04); [(k.box(0x8f949c, (s * 1.35, 0, 2.5), (.36, .8, .36)), k.cyl(IRON, (s * 1.35, .8, 2.5), .12, .16, 8, 1.7), k.ball(EMBER, (s * 1.35, 1.02, 2.5), .14, 1, .1, m='g'), k.mark('fire', (s * 1.35, 1.0, 2.5))) for s in (1, -1)]
    snow(k, [(x, y + 1.35 * (1 - abs(x) / .85) + .14, z, w, d) for x, z, w, d in ((-.24, -.9, .3, .45), (.26, -.1, .28, .4), (.7, -.9, .3, .4), (-.72, .0, .28, .4))], 1.0); snow(k, [(sx * 2.15, 1.78, z, .36, d) for sx, z, d in ((1, -1.5, .6), (-1, -.9, .8), (1, .4, .5), (-1, .9, .45))], .75); snow(k, [(sx * 1.42, 3.12, z, .3, d) for sx, z, d in ((1, -.9, .45), (-1, -.2, .5))], .85); snow(k, [(2.4, .04, 2.2, .4, .3), (-2.45, .04, 1.9, .35, .4), (-2.0, .05, 2.6, .3, .2)]); k.mark('smoke', (0, y + 1.6, -1)); k.mark('spots', (.9, 0, 2.7), PI)
def roofcloth(k, s):
    """Breites Tuch auf dem unteren Seitendach der Frosthalle"""
    A, B, W = (1.5, 2.5), (2.38, 1.66), .62; f = lambda t, o=.13: (s * (A[0] + (B[0] - A[0]) * t), A[1] + (B[1] - A[1]) * t + o); P = [(*f(0), -.5 - W), (*f(0), -.5 + W), (*f(.92), -.5 + W), (*f(1.12), -.5), (*f(.92), -.5 - W)]; q = (0, 1, 2, 3, 4); k.add(P, [q, tuple(reversed(q))], T, 't', jit=0); [k.rod(GOLD, P[i], P[(i + 1) % 5], .025, 4) for i in range(5)]
# ---------- Glutmoor ----------
def slabs(k, p, w, h, d, c=BLACK, n=20, taper=.9):
    """Schwarzer Bau mit schrägen Wänden, Kupferbändern und Nieten"""
    with k.at(p):
        a, b = w / 2, d / 2; V = [(-a, 0, -b), (a, 0, -b), (a, 0, b), (-a, 0, b)] + [(x * taper, h, z * taper) for x, z in ((-a, -b), (a, -b), (a, b), (-a, b))]; k.add(V, [(4, 7, 6, 5), (3, 2, 6, 7), (1, 0, 4, 5), (2, 1, 5, 6), (0, 3, 7, 4)], c)
        for _ in range(n): f = k.R(.08, .85); q = k.R(-.42, .42); g = 1 - (1 - taper) * f; s = k.pick([1, 1, -1]); t = k.r.random() < w / (w + d); k.box(mix(c, BLACK2, k.R()), (q * w, f * h, s * b * g) if t else (s * a * g, f * h, q * d), (k.R(.2, .4), .15, .08) if t else (.08, .15, k.R(.2, .4)), b=0)
        for f in (.3, .97): g = 1 - (1 - taper) * f; k.box(COPPER, (0, h * f - .04, 0), (w * g + .07, .09, d * g + .07), b=0)
def glowdoor(k, p, w=.6, h=.8, ry=0):
    with k.at(p, ry): k.box(COPPER, (0, 0, -.02), (w + .2, h + .12, .08), b=.01); k.box(0xff8a3a, (0, 0, .025), (w, h, .03), b=0, m='g'); [k.box(BLACK, (x * w, 0, .05), (.05, h, .04), b=0) for x in (-.3, -.1, .1, .3)]; k.box(BLACK, (0, h * .6, .05), (w, .05, .04), b=0)
def copperhip(k, p, w, d, h, rows=3): hip(k, p, w, d, h, COPPER, COPPER2, rows)
def h03(k):                                                             # Glutkuppe: Steinkegel mit Rennöfen
    yard(k, 5.8, 5.8, 0x5f5650); [k.rock(k.pick([BLACK, BLACK2, 0x46403f]), (math.sin(a) * r, 0, -.45 + math.cos(a) * r * .9), (k.R(.5, .7), h, k.R(.5, .7)), 15) for a, r, h in [(i / 11 * TAU + .2, 1.5, k.R(1.0, 1.35)) for i in range(11)]]; [k.rock(BLACK, (math.sin(a) * .8, .8, -.45 + math.cos(a) * .75), (.55, k.R(1.0, 1.3), .55), 14) for a in [i / 6 * TAU for i in range(6)]]; k.cyl(EMBER, (0, 1.95, -.45), .5, .12, 10, .8, m='g'); ring(k, (0, 1.85, -.45), .6, 9, BLACK2, .36, .32, COPPER); k.mark('smoke', (0, 2.3, -.45)); k.mark('fire', (0, 2.1, -.45))
    glowdoor(k, (0, 0, 1.32), .7, .85); [k.beam(0x4a3a30, (s * .62, 0, 1.38), (s * .42, 1.25, 1.2), .16, .16) for s in (1, -1)]; k.beam(0x4a3a30, (-.75, 1.2, 1.25), (.75, 1.2, 1.25), .18, .18); k.cyl(T, (0, 1.4, 1.42), .24, .04, 10, 1, (PI / 2, 0, 0), m='t')
    for s, z in ((1, .9), (-1, 1.1)): stack(k, (s * 2.15, 0, z), .34, 1.25, 0x6a4a3c, 2); k.box(EMBER, (s * 2.15, .06, z + .33), (.22, .2, .08), b=0, m='g')
    stack(k, (1.95, 0, -1.7), .36, 1.5, 0x6a4a3c, 2); lava(k, (-1.35, 0, 1.95), .22, 1.3, .5); [mast(k, (s * 1.15, 0, 2.1), 1.9, .72, .48, knob=COPPER) for s in (1, -1)]; anvil(k, (.7, 0, 2.3), .4); [k.rock(k.pick([0xb0703c, BLACK2]), (2.2 + k.R(-.3, .3), 0, 2.2 + k.R(-.3, .3)), k.R(.1, .17), 9) for _ in range(6)]; crate(k, (-2.35, 0, 2.2), .32, .2, 0x2a2422); k.mark('spots', (0, 0, 2.3), PI)
def h13(k):                                                             # Hüttenwerk: schwarzer Blockbau, Kupferdach, zwei Schlote
    yard(k, 5.85, 5.85, 0x625a55); slabs(k, (0, 0, -.45), 4.4, 1.6, 3.2, BLACK, 34); copperhip(k, (0, 1.6, -.45), 3.9, 2.9, .95, 4); slabs(k, (0, 0, 1.2), 1.9, 1.25, 1.1, BLACK2, 12); copperhip(k, (0, 1.25, 1.2), 2.0, 1.25, .5, 2); glowdoor(k, (0, .02, 1.74), .7, .85)
    [stack(k, (s * 1.95, 0, -1.65), .4, 3.5, BLACK, 4) for s in (1, -1)]; stack(k, (0, 2.1, -.45), .3, .95, BLACK2, 1); [glowdoor(k, (s * 1.5, .55, 1.06), .32, .42) for s in (1, -1)]; [hang(k, (s * .78, 1.12, 1.78), .34, .8, rod=COPPER) for s in (1, -1)]; [hang(k, (s * 2.14, 1.4, -.1), .7, .95, s * PI / 2, COPPER) for s in (1, -1)]
    [lava(k, (s * 1.3, 0, 2.15), .2, 1.1) for s in (1, -1)]; [mast(k, (s * 2.25, 0, 2.4), 1.9, .72, .46, knob=COPPER) for s in (1, -1)]; mast(k, (0, 1.72, 1.3), .9, .6, .38, knob=COPPER); anvil(k, (.55, 0, 2.5), .5); barrel(k, (2.4, 0, .8)); crate(k, (-2.4, 0, 1.0), .34, .2, 0x2a2422); [k.box(COPPER2, (-2.35, .0 + i * .07, 1.6), (.4, .065, .2), (0, i * .15, 0), b=0) for i in range(4)]; k.mark('spots', (0, 0, 2.6), PI)
def h23(k):                                                             # Hochofenfeste: achteckiger Glutturm, drei Schlote, Wall
    yard(k, 5.9, 5.9, 0x5a5350); slabs(k, (0, 0, -.5), 4.9, 1.35, 3.9, BLACK, 40, .93); crenel(k, 4.5, 3.6, 1.35, BLACK2, (0, -.5), s=.28, h=.24)
    n = 8; rev(k, [(1.55, 1.3), (1.35, 2.2), (1.0, 3.2), (1.15, 3.65), (1.15, 3.8)], BLACK, n, BLACK2, p=(0, 0, -.6), ph=PI / 8); [k.cyl(COPPER, (0, y, -.6), r, .1, n, ph=PI / 8) for y, r in ((1.42, 1.62), (2.3, 1.42), (3.15, 1.12), (3.72, 1.24))]; k.cyl(EMBER, (0, 3.78, -.6), .95, .08, n, m='g', ph=PI / 8); k.cyl(0xffc05a, (0, 3.84, -.6), .5, .05, n, m='g', ph=PI / 8); ring(k, (0, 3.78, -.6), 1.08, 8, BLACK, .34, .28, COPPER); k.mark('fire', (0, 3.95, -.6)); k.mark('smoke', (0, 4.2, -.6))
    for a in (0, PI / 2, -PI / 2): glowdoor(k, (math.sin(a) * 1.42, 1.5, -.6 + math.cos(a) * 1.42), .36, .55, a)
    [hang(k, (math.sin(a) * 1.32, 3.1, -.6 + math.cos(a) * 1.32), .5, 1.15, a, COPPER) for a in (PI / 4, -PI / 4)]; [stack(k, (x, 1.2, z), r, h, BLACK, 4) for x, z, r, h in ((1.85, -1.95, .36, 3.0), (-1.85, -1.95, .36, 3.0), (0, -2.15, .3, 2.1))]
    slabs(k, (0, 0, 1.75), 2.1, 1.75, .9, BLACK2, 14); copperhip(k, (0, 1.75, 1.75), 2.2, 1.1, .6, 2); glowdoor(k, (0, .02, 2.2), .85, 1.05); mast(k, (0, 2.3, 1.75), 1.0, .72, .45, knob=COPPER); [hang(k, (s * .78, 1.5, 2.2), .32, .95, rod=COPPER) for s in (1, -1)]
    [(slabs(k, (s * 2.2, 0, 1.55), .95, 1.75, .95, BLACK, 6, .86), copperhip(k, (s * 2.2, 1.75, 1.55), 1.0, 1.0, .75, 2), mast(k, (s * 2.2, 2.45, 1.55), .8, .55, .36, knob=COPPER), glowdoor(k, (s * 2.2, .7, 2.0), .24, .36)) for s in (1, -1)]; [lava(k, (s * .85, 0, 2.55), .18, .5) for s in (1, -1)]; k.mark('spots', (0, 0, 2.7), PI)
ALL = {f'hall_{a}_{f}': globals()[f'h{a}{f}'] for a in range(3) for f in range(4)}
