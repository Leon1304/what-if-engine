# Alle übrigen Bauten der Völker 4–7 in deren eigener Bauweise: n{volk}_{art}_{stufe}. Baukasten je Volk (Haus, Schutzdach, Zaun, Banner, Licht, Vorräte), daraus die Gebäudearten.
from tribes import *
import tribes as TR
from war import catapult_
from halls import pave
from settle import trestle
GND = {4: STEP, 5: JUNG, 6: 0xa59b6e, 7: 0xa39a82}
MINT = 0x2fc48c
by = lambda f, *a: a[f - 4]
def base(k, f, w=4.42, d=4.42, n=13): yard(k, w, d, GND[f], n)
def hipz(k, p, w, h, c, c2, rows=3, s=.3, cloth_=True, kind=6, rid=None):
    """Zeltdach aus Schindelreihen, auf jeder Seite eine Bahn in Spielerfarbe"""
    with k.at(p):
        a = w / 2; L = math.hypot(h, a); k.add([(-a, 0, -a), (a, 0, -a), (a, 0, a), (-a, 0, a), (0, h, 0)], [(3, 2, 4), (2, 1, 4), (1, 0, 4), (0, 3, 4), (0, 1, 2, 3)], mix(c, 0x2a1c12, .5)); C, E = {4: (CRM, RUST), 5: (0xf6e7a8, 0xd8483c), 6: (JOC, JADE), 7: (0xf4efe0, 0xd9b04a)}[kind]
        for q in range(4):
            with k.at((0, 0, 0), q * PI / 2):
                f = lambda x, v, o: (x, h * v + o * a / L, a * (1 - v) + o * h / L)
                for j in range(rows):
                    v0, v1 = j / rows - .03, (j + 1.1) / rows; W0, W1 = a * (1 - v0), a * max(0, 1 - v1); m = max(1, round(W0 * 2 / s))
                    for i in range(m): x0, x1 = -1 + 2 * i / m, -1 + 2 * (i + 1) / m; d = k.R(-.04, .04); k.add([f(x0 * W0 + .006, v0 + d, .05), f(x1 * W0 - .006, v0 + d, .05), f(x1 * W1, min(1, v1), .012), f(x0 * W1, min(1, v1), .012), f(x0 * W0 + .006, v0 + d, 0), f(x1 * W0 - .006, v0 + d, 0)], [(0, 1, 2, 3), (4, 5, 1, 0)], mix(c, c2, k.R()), jit=.07)
                if cloth_: g = lambda t, v, o: f(t * a * .5 * (1 - v * .55), v, o); [k.add([g(-1, v0, o), g(1, v0, o), g(1, v1, o), g(-1, v1, o)], [(0, 1, 2, 3)], c_, m, jit=0) for v0, v1, o, c_, m in ((.06, .82, .075, T, 't'), (.06, .12, .085, C, 'v'), (.16, .2, .085, E, 'v'))]
                k.rod(rid or mix(c, c2, .3), (a * 1.02, .02, a * 1.02), (0, h + .04, 0), .045, 4)
def fanp(k, p, h=1.9, r=.42, ry=0):
    """Fächerstandarte (sparsam)"""
    with k.at(p, ry):
        k.rod(WOOD, (0, 0, 0), (0, h, 0), .045, 5); k.box(JS3, (0, 0, 0), (.22, .1, .22), b=0); n = 5
        for i in range(n): a = (i + .5) / n * PI * 1.15 - PI * .575; b = PI * 1.15 / n * .5; q = lambda t, e, z=0.: (math.sin(a + e) * t * r, h + math.cos(a + e) * t * r, z); sheet2(k, [q(.2, -b), q(.86, -b), q(1.04, 0), q(.86, b), q(.2, b)], T if i % 2 == 0 else tint(T, .84)); k.add([q(.6, -b * .9, .014), q(.74, -b * .9, .014), q(.74, b * .9, .014), q(.6, b * .9, .014)], [(0, 1, 2, 3)], JADE if i % 2 else JOC, jit=0)
        k.cyl(GOLD, (0, h, -.03), r * .24, .07, 8, 1, (PI / 2, 0, 0)); k.ball(JADE, (0, h, .045), r * .12, 0); hangp(k, (0, h - .1, .05), r * .95, h * .42, 0, 6)
def logs_(k, p, rows=3, n=4, l=1.3, r=.11, ry=0):
    """Stammstapel (sparsam)"""
    with k.at(p, ry):
        for j in range(rows):
            for i in range(n - j): L = l * k.R(.93, 1.05); x = k.R(-.04, .04); y, z = r + j * r * 1.72, (i - (n - j - 1) / 2) * r * 2.04; k.cyl(mix(BARK, WOOD, k.R(0, .6)), (x - L / 2, y, z), r, L, 6, .95, (0, 0, -PI / 2)); [k.add([(x + g * (L / 2 + .004), y + math.cos(t) * r * .78, z + g * math.sin(t) * -r * .78) for t in [i_ / 6 * TAU for i_ in range(6)]], [tuple(range(6))], CUT, jit=.06) for g in (1, -1)]
def planks_(k, p, rows=3, w=.46, l=.9, ry=0):
    with k.at(p, ry): [k.box(DARK, (x, 0, 0), (.05, .04, w), b=0) for x in (-l * .35, l * .35)]; [k.box(mix(CUT, WOOD2, k.R(0, .6)), (k.R(-.03, .03), j * .06 + .04, (i - .5) * w / 2), (l * k.R(.95, 1.04), .05, w / 2 * .92), b=0) for j in range(rows) for i in range(2)]
def basket2(k, p, s=1., fill=0xc0392b):
    with k.at(p, k.R(0, 6), s): k.cyl(STRAW2, (0, 0, 0), .095, .13, 7, 1.35); k.cyl(DARK, (0, .12, 0), .128, .02, 7); [bud(k, fill, (math.sin(a) * .06, .155, math.cos(a) * .06), .055) for a in (0, 1.6, 3.1, 4.7)]
def saw2(k, p, ry=0, h=.8, w=.34):
    """Rahmensäge mit gezahntem Blatt"""
    with k.at(p, ry): [k.box(WOOD2, (g * w / 2, 0, 0), (.035, h, .035), b=0) for g in (1, -1)]; [k.box(WOOD2, (0, y, 0), (w + .1, .04, .045), b=0) for y in (.0, h - .04)]; k.box(STEEL, (0, .03, 0), (.06, h - .06, .012), b=0); n = 7; [k.add([(.028, .07 + i * (h - .14) / n, 0), (.028, .07 + (i + 1) * (h - .14) / n, 0), (.065, .07 + (i + .5) * (h - .14) / n, 0)], [(0, 2, 1), (0, 1, 2)], 0xe2e5e8, jit=0) for i in range(n)]
def chip(k, x0, x1, z0, z1, n=9):
    for _ in range(n): x, z, a = k.R(x0, x1), k.R(z0, z1), k.R(0, 6); q = lambda u, v: (x + math.cos(a) * u - math.sin(a) * v, .056 + abs(u) * .25, z - math.sin(a) * u - math.cos(a) * v); k.add([q(-.06, -.022), q(-.06, .022), q(.06, .022), q(.06, -.022)], [(0, 3, 2, 1)], mix(CUT, STRAW, k.R()))
def cellar(k, p, r, h):
    """Erdkeller: Grashügel mit Stammportal"""
    with k.at(p):
        n = 10; S = rsurf([(r, 0), (r * .9, h * .5), (r * .55, h * .9), (.02, h)], n); [skin(k, S, [(i * TAU / n, j / 3), ((i + 1) * TAU / n, j / 3), ((i + 1) * TAU / n, (j + 1) / 3), (i * TAU / n, (j + 1) / 3)], mix(SOD, SOD2, k.R()), 'v', 0, .08) for i in range(n) for j in range(3)]; [tuft(k, S(k.R(0, 6), k.R(.4, .9), 0), 1.4) for _ in range(5)]; z = r * .62; k.box(SOIL, (0, 0, z - .05), (.62, h * .8, .5), b=0); k.box(0x241811, (0, 0, z + .2), (.42, h * .66, .02), b=0); [k.rod(BARK, (g * .28, 0, z + .22), (g * .25, h * .86, z + .22), .055, 5) for g in (1, -1)]; k.rod(BARK, (-.4, h * .8, z + .23), (.4, h * .8, z + .23), .06, 5); sheet2(k, [(-.2, h * .74, z + .23), (.04, h * .74, z + .23), (-.08, .04, z + .26), (-.2, .03, z + .24)], T); k.box(T, (0, h * .81, z + .02), (.5, .02, .4), b=0, m='t')
# ---------- Baukasten Weitgras ----------
def vault(k, p, w, d, h, ry=0, flap=True, n=8, fw=.8, ends=True):
    """Langzelt: Fellbahnen über gebogenen Stangen, ganze Bögen in Spielerfarbe, vorn eine hochgestellte Plane"""
    with k.at(p, ry):
        def S(u, v, o=0.): a = PI * v; return (u, (h + o) * max(0, math.sin(a)) ** .8, (d / 2 + o) * math.cos(a))
        m = max(3, round(w / .56)) | 1; q = w / m
        for i in range(m):
            x0 = -w / 2 + i * q
            for j in range(n): skin(k, S, [(x0, j / n), (x0 + q, j / n), (x0 + q, (j + 1) / n), (x0, (j + 1) / n)], mix(mix(CRM, TAN, k.R(0, .7)), SMK, .35 if j in (3, 4) else 0), 'v', 0, .05)
            if i % 2 == 0: cover(k, S, x0 + q * .12, x0 + q * .88, .02, .98, T, 't', 1, n, .02, .01); [cover(k, S, x0 + q * .12, x0 + q * .88, a, a + .035, c, 'v', 1, 1, .03) for a, c in ((.1, CRM), (.155, RUST), (.81, RUST), (.865, CRM))]
            else: [skin(k, S, [(x0, v0), (x0 + q, v0), (x0 + q / 2, v1)], c, 'v', o) for v0, v1, c, o in ((.03, .17, RUST, .02), (.03, .1, OCK, .03), (.97, .83, RUST, .02))]
        for g in (1, -1):
            if ends: P = [(g * (w / 2 - .03), S(0, j / 10)[1], S(0, j / 10)[2]) for j in range(11)]; sheet2(k, P, mix(CRM, TAN, .6), 'v'); sheet2(k, [(g * (w / 2 - .015 + .0), y * .8, z * .8) for _, y, z in P], RUST, 'v', 0); sheet2(k, [(g * w / 2, y * .68, z * .68) for _, y, z in P], T)
            [k.rod(WOOD, (g * (w / 2 + .02), 0, e * d * .52), (g * (w / 2 + .02), h + .34, -e * d * .12), .035, 5, .7) for e in (1, -1)]
        k.rod(BARK, (-w / 2 - .14, h + .04, 0), (w / 2 + .14, h + .04, 0), .04, 5); z0 = d / 2
        if flap:
            skin(k, S, [(-fw / 2, 0), (fw / 2, 0), (fw / 2, .24), (-fw / 2, .24)], 0x2a1b12, 'v', .035); A, B = S(-fw * .62, .25, .05), S(fw * .62, .25, .05); y = A[1] - .06; z = z0 + .5; [sheet2(k, [(A[0] + (B[0] - A[0]) * i / 3, A[1], A[2]), (A[0] + (B[0] - A[0]) * (i + 1) / 3, A[1], A[2]), (A[0] + (B[0] - A[0]) * (i + 1) / 3, y, z), (A[0] + (B[0] - A[0]) * i / 3, y, z)], T if i % 2 == 0 else CRM, 't' if i % 2 == 0 else 'v') for i in range(3)]; [k.rod(WOOD, (g * fw * .6, 0, z + .05), (g * fw * .6, y + .12, z - .02), .028, 5) for g in (1, -1)]
def earthhall(k, p, w, d, h=.85, rh=1.0, ry=0, runs=2, porch=True, over=.2):
    """Erdhalle: Stammwände, Giebeldach aus Grassoden, gekreuzte Giebelstangen"""
    with k.at(p, ry):
        k.box(0x4a3524, (0, 0, 0), (w - .04, h, d - .04), b=0)
        for q in (0, 1, 3):
            W, D = (w / 2, d / 2) if q % 2 == 0 else (d / 2, w / 2)
            with k.at((0, 0, 0), q * PI / 2): courses(k, ((-W, 0, D - .02), (W, 0, D - .02), (W, h, D - .02), (-W, h, D - .02)), 4, 1.3, BARK, WOOD, .02, .025); [k.rod(mix(BARK, WOOD, k.R()), (-W + 2 * W * i / m, 0, D + .03), (-W + 2 * W * i / m, h, D + .03), .06, 5) for m in (max(1, round(W * 2 / 1.1)),) for i in range(m + 1)]
        [gabf(k, (g * (w / 2 - .06), h, 0), d, rh * .95, 0x6a4c32, g * PI / 2, .08, False, False) for g in (1, -1)]; shingles(k, (0, h, 0), w, d, rh, over, 4, .36, SOD, SOD2, .1, .5, 0, 0x5a4a2a, None, BARK); D = d / 2 + over; [tuft(k, (k.R(-.45, .45) * w, h + rh * (1 - v) + .08, g * d / 2 * v), 1.5) for g in (1, 1, -1) for v in (k.R(.2, .9), k.R(.2, .9), k.R(.3, 1.0))]; ridgeruns(k, (0, h, 0), w, d, rh, runs, .3, over, .74, 0, .13, 4)
        for g in (1, -1): [k.rod(WOOD, (g * (w / 2 + over - .02), h - .25, e * (D + .04)), (g * (w / 2 + over - .02), h + rh + .4, -e * .22), .05, 5, .8) for e in (1, -1)]
        if porch: z = d / 2; k.box(0x241811, (0, 0, z + .02), (.56, h * .92, .06), b=0); [k.rod(BARK, (g * .42, 0, z + .32), (-g * .16, h + .62, z + .26), .06, 6, .8) for g in (1, -1)]; k.rod(BARK, (-.46, h * .98, z + .3), (.46, h * .98, z + .3), .05, 5); sheet2(k, [(-.4, h + .02, z + .33), (.4, h + .02, z + .33), (.34, h + .12, z - .1), (-.34, h + .12, z - .1)], T); hangp(k, (0, h * .98, z + .37), .5, .32, 0, 4, OCK, 2)
def hideawn(k, p, w, d, h0=.8, h1=1.15, ry=0, n=None):
    """Schutzdach aus gespannten Fellbahnen: hinten niedrig, vorn hoch"""
    with k.at(p, ry):
        m = n or max(3, round(w / .5)) | 1; q = w / m; f = lambda x, t: (x, h0 + (h1 - h0) * t - .07 * math.sin(t * PI) , -d / 2 + d * t)
        for i in range(m): a, b = -w / 2 + i * q, -w / 2 + (i + 1) * q; t = i % 2 == 0; [sheet2(k, [f(a, u), f(b, u), f(b, v), f(a, v)], T if t else mix(CRM, TAN, k.R(0, .5)), 't' if t else 'v', .02) for u, v in ((0, .5), (.5, 1))]; sheet2(k, [f(a, 1), f(b, 1), ((a + b) / 2, h1 - .16, d / 2 + .02)], RUST if t else OCK, 'v', 0)
        s = max(2, round(w / 1.3) + 1); [(k.rod(mix(WOOD, BARK, k.R()), (x, 0, d / 2 - .02), (x, h1 + .16, d / 2 - .02), .04, 5, .8), k.rod(mix(WOOD, BARK, k.R()), (x, 0, -d / 2 + .02), (x, h0 + .14, -d / 2 + .02), .04, 5, .8)) for x in [-w / 2 + .04 + (w - .08) * i / (s - 1) for i in range(s)]]
# ---------- Baukasten Grünstrom ----------
def palmhall(k, p, w, d, st=.3, wh=.65, rh=1.35, ry=0, over=.26, gable=True, s=.44, rows=5):
    """Langhaus auf Bohlenplattform: Bambuswände, Palmblattdach, Giebelvorbau"""
    with k.at(p, ry):
        deck(k, (0, 0, .1), w + .2, d + .45, st, TEAKW, True, max(3, round(w / 1.2)), 2); cane(k, (0, st, 0), w, wh, d, BAM, .16, (0, 1, 3)); k.box(T, (0, st + wh * .55, 0), (w + .03, .11, d + .03), b=0, m='t'); R = d / 2 + over; a = max(.1, (w - d) / 2 + .05); S = palmroof(k, [(R, st + wh - .14), (R * .58, st + wh + rh * .48), (.06, st + wh + rh)], a, rows if w > 2.4 else min(rows, 4), s, 4, 7); z = d / 2
        if gable:
            broof(k, 'thatch', (0, st + wh + .02, z - .15), 1.0, 1.0, .85, 1.7, .16, PI / 2); k.add([(-.5, st + wh, z + .34), (.5, st + wh, z + .34), (0, st + wh + .8, z + .34)], [(0, 1, 2)], T, 't', jit=0); k.add([(-.28, st + wh + .05, z + .35), (.28, st + wh + .05, z + .35), (0, st + wh + .5, z + .35)], [(0, 1, 2)], 0xf6e7a8, jit=0); k.add([(-.16, st + wh + .07, z + .36), (.16, st + wh + .07, z + .36), (0, st + wh + .33, z + .36)], [(0, 1, 2)], 0xd8483c, jit=0); [k.rod(TEAKW, (g * .5, 0, z + .32), (g * .5, st + wh + .05, z + .32), .05, 5) for g in (1, -1)]; k.rod(TEAKW, (-.62, st + wh, z + .36), (.62, st + wh, z + .36), .045, 5)
            [flowercloth(k, S, u, .45, .14, .95, .11, 2) for u in (.55, 3.45, 11.5, 14.5)]
        else: [flowercloth(k, S, u, q, .14, .95, .11, 2) for u, q in (((2, 1.8), (13, 1.8)) if a < .5 else ((1, .6), (3, .6), (12, .6), (14, .6)))]
        k.box(0x241a10, (0, st, z + .01), (.46, wh * .95, .05), b=0); sheet2(k, [(-.22, st + wh * .9, z + .05), (.02, st + wh * .9, z + .05), (-.1, st + .05, z + .1), (-.22, st + .04, z + .07)], T); k.box(TEAKW, (0, 0, z + .5), (.8, st * .5, .2), b=0)
def palmshed(k, p, w, d, h=.95, rh=.8, ry=0, rows=4, s=.42, cl=True):
    """Offenes Palmblattdach auf Bambuspfosten"""
    with k.at(p, ry):
        m = max(2, round(w / 1.3) + 1); [k.rod(mix(TEAKW, BARK, k.R()), (-w / 2 + .1 + (w - .2) * i / (m - 1), 0, g * (d / 2 - .1)), (-w / 2 + .1 + (w - .2) * i / (m - 1), h + .08, g * (d / 2 - .1)), .05, 5) for i in range(m) for g in (1, -1)]; R = d / 2 + .14; a = max(.1, (w - d) / 2 + .02); S = palmroof(k, [(R, h - .04), (R * .55, h + rh * .5), (.06, h + rh)], a, rows, s, 4, 6)
        if cl: [flowercloth(k, S, u, q, .12, .95, .11, 2) for u, q in (((2, 1.8), (12, 1.8)) if a < .5 else ((1, .6), (3, .6), (11, .6), (13, .6)))]
# ---------- Baukasten Jadehöh ----------
def stonehall(k, p, w, d, h=1.05, ry=0, doors=1, comb=.5, awn_=True, corn=.24, cloth_=2):
    """Quaderhaus mit Stufenfries, flachem Dach, Dachtüchern und kleinem Dachkamm"""
    with k.at(p, ry):
        tier(k, (0, 0, 0), w, d, h, .06, JS, JS2, 3, .44, False, sides=(0, 1, 3)); a, b = w / 2 - .06, d / 2 - .06; k.add([(-a, h, -b), (a, h, -b), (a, h, b), (-a, h, b), (-a - .1, h + corn, -b - .1), (a + .1, h + corn, -b - .1), (a + .1, h + corn, b + .1), (-a - .1, h + corn, b + .1)], [(4, 7, 6, 5), (3, 2, 6, 7), (1, 0, 4, 5), (2, 1, 5, 6), (0, 3, 7, 4)], JRED)
        for q in (0, 1, 3):
            W, D = (a, b) if q % 2 == 0 else (b, a)
            with k.at((0, h, 0), q * PI / 2): frieze(k, ((-W, 0, D), (W, 0, D), (W + .1, corn, D + .1), (-W - .1, corn, D + .1)), max(3, round(W * 2 / .42)) | 1, JRED, JOC, JADE, .01)
        y = h + corn; k.box(mix(JS, JS3, .5), (0, y, 0), (w + .16, .07, d + .16), b=0); Y = y + .07; [k.box(JS2, (0, y + .02, g * (d / 2 + .04)), (w + .18, .08, .09), b=0) for g in (1, -1)]; [k.box(JS2, (g * (w / 2 + .04), y + .02, 0), (.09, .08, d + .1), b=0) for g in (1, -1)]
        for i in range(cloth_):
            x = (i - (cloth_ - 1) / 2) * w / cloth_; q = min(.42, w / cloth_ * .34); e = b + .15; k.box(T, (x, Y + .035, 0), (2 * q, .02, 2 * e), b=0, m='t'); [k.box(JOC, (x + g * q * .8, Y + .04, 0), (.045, .022, 2 * e + .01), b=0) for g in (1, -1)]; k.add([(x - q, Y + .05, e + .012), (x + q, Y + .05, e + .012), (x + q, y - .2, e + .03), (x, y - .3, e + .03), (x - q, y - .2, e + .03)], [(0, 4, 3, 2, 1)], T, 't', jit=0)
        for i in range(doors):
            x = (i - (doors - 1) / 2) * w / doors; k.add([(x - .33, 0, d / 2 + .02), (x + .33, 0, d / 2 + .02), (x + .25, h * .84, d / 2 - .01), (x - .25, h * .84, d / 2 - .01)], [(0, 1, 2, 3)], JADE); k.add([(x - .24, 0, d / 2 + .035), (x + .24, 0, d / 2 + .035), (x + .18, h * .74, d / 2 + .005), (x - .18, h * .74, d / 2 + .005)], [(0, 1, 2, 3)], 0x1f1a18); k.box(JOC, (x, h * .8, d / 2 + .0), (.66, .07, .1), b=0); k.box(T, (x + .1, .02, d / 2 + .03), (.13, h * .66, .02), b=0, m='t')
        if comb: z = -b * .5; [(k.box(c, (0, Y + y_ * comb, z), (w * f, h_ * comb, .18), b=0), k.box(JOC, (0, Y + (y_ + h_) * comb - .04, z), (w * f + .05, .045, .23), b=0)) for f, h_, y_, c in ((.6, .42, 0, JS), (.4, .33, .42, JADE), (.2, .25, .75, JS2))]; jdisc(k, (0, Y + comb * .52, z + .12), comb * .34)
        return Y
def stoneshed(k, p, w, d, h=.95, rh=.75, ry=0, runs=2, back=True):
    """Grasdach auf Steinpfeilern"""
    with k.at(p, ry):
        m = max(2, round(w / 1.25) + 1); [(k.box(mix(JS, JS3, k.R()), (-w / 2 + .12 + (w - .24) * i / (m - 1), 0, g * (d / 2 - .12)), (.2, h, .2), b=0), k.box(JADE, (-w / 2 + .12 + (w - .24) * i / (m - 1), h * .7, g * (d / 2 - .12)), (.215, .07, .215), b=0)) for i in range(m) for g in (1, -1)]; [k.box(WOOD, (0, h - .05, g * (d / 2 - .12)), (w, .09, .12), b=0) for g in (1, -1)]
        if back: tier(k, (0, 0, -d / 2 + .1), w - .1, .14, h * .9, 0, JS, JS2, 3, .5, False, sides=(0,))
        shingles(k, (0, h, 0), w, d, rh, .14, 4 if w > 2.4 else 3, .28, ICHU, ICHU2, .08, 1.0, 0, None, None, ICHU3); ridgeruns(k, (0, h, 0), w, d, rh, runs, .26, .14, .72, 0, .1, 6)
# ---------- Baukasten Sturmküste ----------
def brickhall(k, p, w, d, ry=0, l=0, gable=True, h=.9, h2=.72, rh=1.05):
    """Hafenhaus: Stufe 0 Backstein mit Ziegeldach, Stufe 1 Backstein und Fachwerk mit Schieferdach und Giebelerker"""
    with k.at(p, ry):
        bricks(k, (0, 0, 0), w, h, d, BRK, round(w * 9), True, (0, 1, 3)); y = h
        if l: fach(k, (0, h, 0), w + .1, h2, d + .1, max(4, round(w / .7)), PLS, TMB, (0, 1, 3)); y = h + h2
        W = w + (.1 if l else 0); D = d + (.1 if l else 0); shingles(k, (0, y, 0), W, D, rh, .14, 4, .36, *((SLT, SLT2) if l else (TILE7, TILE8)), .045, .12, 0, None, TMB, tint(SLT, .8) if l else TILE7); [gabf(k, (g * (W / 2 - .05), y, 0), D, rh * .96, PLS if l else BRK, g * PI / 2, .08, bool(l), bool(l)) for g in (1, -1)]
        if gable:
            z = d / 2; e = .26 if l else .18
            with k.at((0, y, z + e / 2 - .2)): k.box(PLS if l else BRK, (0, -.35, 0), (.95, .36, .4), b=0); shingles(k, (0, 0, -.3), .95, .95, .78, .1, 3, .34, *((SLT, SLT2) if l else (TILE7, TILE8)), .045, .12, PI / 2, None, TMB, tint(SLT, .8) if l else TILE7); gabf(k, (0, 0, .16), .93, .74, PLS, 0, .08, True, True)
            ridgeruns(k, (0, y, 0), W, D, rh, 2, W * .11, .14, .8, 0, .09, 7, False); [win7(k, (g * w * .36, h * .42, z + .02), .24, .32, 0, True) for g in (1, -1)]; l and [win7(k, (g * w * .36, h + .2, z + .07), .24, .3, 0, False, g > 0, 0x3f6f78) for g in (1, -1)]
        else: ridgeruns(k, (0, y, 0), W, D, rh, 1, W * .24, .14, .8, 0, .09, 7, False); win7(k, (w * .3, h * .42, d / 2 + .02), .24, .32, 0, True)
        tdoor(k, (0, .02, d / 2 + .02), .46, .66, 0, True, 0x3f6f78)
def sailshed(k, p, w, d, h=1.2, ry=0, sag=.12):
    """Segeltuchdach zwischen Masten, gestreift, mit Abspannseilen"""
    with k.at(p, ry):
        m = max(4, round(w / .42)); m += m % 2 == 0; n = 3; f = lambda i, t: (-w / 2 + w * i / m, h + .3 * (1 - t) - .0 - sag * math.sin(t * PI) - sag * .6 * math.sin(i / m * PI), -d / 2 + d * t)
        for i in range(m): t = i % 2 == 0; [sheet2(k, [f(i, j / n), f(i + 1, j / n), f(i + 1, (j + 1) / n), f(i, (j + 1) / n)], T if t else CNV, 't' if t else 'v', .02) for j in range(n)]; A, B = f(i, 1), f(i + 1, 1); sheet2(k, [A, B, ((A[0] + B[0]) / 2, A[1] - .14, A[2] + .03)], T if t else CNV, 't' if t else 'v', 0)
        for g in (1, -1): k.rod(WOOD, (g * w / 2, 0, -d / 2), (g * w / 2, h + .62, -d / 2), .055, 6, .8); k.rod(WOOD, (g * w / 2, 0, d / 2), (g * w / 2, h + .18, d / 2), .05, 6, .8); k.ball(GOLD, (g * w / 2, h + .66, -d / 2), .06, 0); k.rod(ROPE, (g * w / 2, h + .12, d / 2), (g * (w / 2 - .12), .02, d / 2 + .3), .01, 3); k.cyl(ROPE, (g * w / 2, h - .02, d / 2), .065, .06, 6)
        k.rod(WOOD2, (-w / 2, h + .32, -d / 2), (w / 2, h + .32, -d / 2), .035, 5)
# ---------- Gemeinsame Bausteine je Volk ----------
def house(k, f, l, p, w, d, ry=0, **kw):
    if f == 4: (earthhall if l else vault)(k, p, w, d, *((.85, 1.05) if l else (1.25,)), ry=ry, **({'runs': max(1, round(w / 1.6))} if l else {}))
    elif f == 5: palmhall(k, (p[0] + (.1 if p[0] < -.5 else 0), p[1], p[2] + .08), w, d, *((.36, .72, 1.5) if l else (.2, .6, 1.2)), ry=ry, gable=bool(l) and w > 2)
    elif f == 6:
        if l: stonehall(k, p, w, d, 1.12, ry, max(1, round(w / 1.5)) if w > 2.4 else 1, .55, cloth_=max(1, round(w / 1.7)))
        else:
            with k.at(p, ry): tier(k, (0, 0, .05), w + .25, d + .3, .16, .03, JS, JS2, 1, .5); grasshouse(k, (0, .16, 0), w, d, .72, 1.05, 0, .16, 4, True, max(1, round(w / 1.6)), .24, s=.26)
    else: brickhall(k, p, w, d, ry, l, w > 2)
def shed_(k, f, l, p, w, d, h=1.0, ry=0):
    if f == 4: hideawn(k, p, w, d, h * .85, h * 1.15, ry)
    elif f == 5: palmshed(k, p, w, d, h, .8, ry, 4 if w > 2.4 else 3, .46)
    elif f == 6: stoneshed(k, p, w, d, h, .72, ry, max(1, round(w / 1.4)))
    else: sailshed(k, p, w, d, h * 1.05, ry)
def pole_(k, f, p, h=1.9, w=.48, l=.95, ry=0):
    """Banner des Volks"""
    if f == 4: k.rod(WOOD, p, (p[0], p[1] + h, p[2]), .05, 6, .8); k.ball(OCK, (p[0], p[1] + h + .03, p[2]), .065, 0); hangp(k, (p[0], p[1] + h - .12, p[2] + .07), w, l, ry, 4, OCK)
    elif f == 5: k.rod(TEAKW, p, (p[0], p[1] + h, p[2]), .05, 6, .85); hangp(k, (p[0], p[1] + h - .12, p[2] + .07), w, l, ry, 5, BAM); bud(k, BLOOM[int(abs(p[0]) * 9) % 5], (p[0], p[1] + h + .04, p[2]), .09)
    elif f == 6: fanp(k, (p[0] - math.copysign(.14, p[0]), p[1], p[2] - .04), h, .38, ry)
    else: mast(k, p, h + .1, .7, .46)
def fen(k, f, P, h=.42):
    """Zaun entlang der Punkte P"""
    if f == 4: pen(k, P, BARK, h)
    elif f == 5:
        for a, b in zip(P, P[1:]): n = max(1, round(math.dist(a, b) / .68)); [k.rod(mix(BAM, BAM2, k.R()), (a[0] + (b[0] - a[0]) * i / n, 0, a[1] + (b[1] - a[1]) * i / n), (a[0] + (b[0] - a[0]) * i / n, h * 1.12, a[1] + (b[1] - a[1]) * i / n), .036, 5) for i in range(n + 1)]; [k.rod(BAM, (a[0], h * y, a[1]), (b[0], h * y, b[1]), .026, 4) for y in (.5, .92)]
    elif f == 6:
        for a, b in zip(P, P[1:]):
            L = math.dist(a, b)
            with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])): tier(k, (0, 0, 0), L + .14, .16, h * .78, .01, JS, JS2, 2, .4, False, sides=(0, 2)); k.box(mix(JS, JS2, .5), (0, h * .78 - .01, 0), (L + .18, .06, .2), b=0)
    else:
        for a, b in zip(P, P[1:]): n = max(1, round(math.dist(a, b) / .7)); [k.box(0xe8e0cc, (a[0] + (b[0] - a[0]) * i / n, 0, a[1] + (b[1] - a[1]) * i / n), (.075, h * 1.1, .075), b=0) for i in range(n + 1)]; [k.rod(0xdcd2ba, (a[0], h * y, a[1]), (b[0], h * y, b[1]), .026, 4) for y in (.45, .88)]
def lamp(k, f, p, s=1.):
    if f == 4: hearth(k, p, s)
    elif f == 5: torch(k, p, .75 * s)
    elif f == 6: brazier(k, p, .85 * s)
    else: k.rod(TAR, p, (p[0], p[1] + .9 * s, p[2]), .028, 5); lantern(k, (p[0], p[1] + .9 * s, p[2]), 1.4)
def stash(k, f, p, n=2, s=1.):
    """Vorräte des Volks"""
    x, y, z = p
    if f == 4: basket2(k, p, 1.05 * s, 0xd9a23a); n > 1 and k.cyl(RUST, (x - .18, y + .075, z - .24), .075, .34, 6, 1, (0, 0, -PI / 2)); n > 1 and k.cyl(HIDE, (x - .16, y + .2, z - .24), .065, .3, 6, 1, (0, 0, -PI / 2)); n > 2 and sack(k, (x + .3, y, z - .1), 0xd8bf90, s)
    elif f == 5: pots(k, p, n, 1.05 * s); n > 2 and [k.ball(c, (x - .28 + i * .09, y + .06, z + .2), .06, 0) for i, c in enumerate((0xf2cf3c, 0xe84a5f, 0xf2cf3c))]
    elif f == 6: pots(k, p, n, 1.1 * s); n > 2 and k.box(mix(JS, JS3, .5), (x + .34, y, z + .05), (.28, .2, .22), b=.02)
    else: seabarrel(k, p, 1.05 * s); n > 1 and chest7(k, (x + .3, y, z + .06), .28 * s, .3); n > 2 and seabarrel(k, (x - .02, y, z + .33), .95 * s)
def strawman(k, p, ry=0, f=4):
    """Übungspuppe mit Weste in Spielerfarbe und Schild"""
    with k.at(p, ry): k.rod(WOOD, (0, 0, 0), (0, .6, 0), .03, 5); k.cyl(STRAW, (0, .24, 0), .1, .3, 7, 1.15); k.cyl(T, (0, .3, 0), .125, .17, 7, 1.08, m='t'); k.ball(STRAW2, (0, .66, 0), .085, 0); k.rod(WOOD2, (-.27, .48, 0), (.27, .48, 0), .026, 5); shield_(k, f, (-.22, .42, .06), .13); k.rod(BONE, (.22, .5, .3), (.07, .42, .1), .012, 3)
def shield_(k, f, p, r=.17, ry=0, rx=0):
    """Schild in Volksform und Spielerfarbe"""
    with k.at(p, ry, r, rx):
        if f == 5: P = [(0, 1.45), (.62, .85), (.72, 0), (.62, -.85), (0, -1.45), (-.62, -.85), (-.72, 0), (-.62, .85)]
        elif f == 6: P = [(-.5, 1.1), (.5, 1.1), (.5, .75), (.85, .75), (.85, -.75), (.5, -.75), (.5, -1.1), (-.5, -1.1), (-.5, -.75), (-.85, -.75), (-.85, .75), (-.5, .75)]
        else: P = [(math.sin(i / 10 * TAU), math.cos(i / 10 * TAU)) for i in range(10)]
        n = len(P); k.add([(x, y, 0) for x, y in P] + [(x, y, .1) for x, y in P], [tuple(range(2 * n - 1, n - 1, -1)), tuple(range(n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], by(f, HIDE, BAM, GOLD, 0x8a5a36), jit=.02); k.add([(x * .84, y * .84, .12) for x, y in P], [tuple(range(n - 1, -1, -1))], T, 't', jit=0)
        if r < .15: return
        if f == 4: [k.add([(-.5, y, .14), (0, y - .3, .14), (.5, y, .14), (.5, y + .2, .14), (0, y - .1, .14), (-.5, y + .2, .14)], [(0, 1, 4, 5), (1, 2, 3, 4)], c, jit=0) for y, c in ((.25, CRM), (-.2, RUST))]
        elif f == 5: k.add([(0, .8, .14), (-.35, 0, .14), (0, -.8, .14), (.35, 0, .14)], [(0, 1, 2, 3)], 0xf6e7a8, jit=0); k.add([(0, .4, .15), (-.18, 0, .15), (0, -.4, .15), (.18, 0, .15)], [(0, 1, 2, 3)], 0x3f9a5a, jit=0)
        elif f == 6: [k.box(c, (0, y, .13), (w, .28, .03), b=0) for w, y, c in ((1.1, -.5, JOC), (.75, -.2, JADE), (.4, .1, JOC))]
        else: k.ball(STEEL, (0, 0, .12), .28, 0); [k.box(GOLD, (math.sin(a) * .62, math.cos(a) * .62 - .06, .13), (.13, .13, .03), b=0) for a in (0, TAU / 4, TAU / 2, -TAU / 4)]
def drill(k, f, p, w, d):
    """Übungsplatz mit Einfassung des Volks"""
    x, y, z = p
    if f == 6: k.box(mix(JS, JS3, .5), (x, 0, z), (w + .2, .07, d + .2), b=0); pave(k, (x, .03, z), w, d, JS, JS3, .4)
    elif f == 7: k.box(0xb8a67e, (x, 0, z), (w, .05, d), b=0); fen(k, 7, [(x - w / 2, z + d / 2), (x - w / 2, z - d / 2)], .26); fen(k, 7, [(x + w / 2, z + d / 2), (x + w / 2, z - d / 2)], .26)
    else: c = by(f, BARK, BAM2); k.box(by(f, 0xc2a666, 0xb3a268), (x, 0, z), (w, .05, d), b=0); [k.rod(c, (x - w / 2 - .08, .06, z + g * d / 2), (x + w / 2 + .08, .06, z + g * d / 2), .055, 5) for g in (1, -1)]; [k.rod(c, (x + g * w / 2, .07, z - d / 2 - .08), (x + g * w / 2, .07, z + d / 2 + .08), .055, 5) for g in (1, -1)]
def rack_(k, f, p, ry=0, n=4, l=0):
    if f == 4: bowrack(k, p, ry, n)
    elif f == 7: gunrack(k, p, ry, n)
    else: rackw(k, p, ry, 'spear' if f == 5 or not l else 'bronze', n, n * .17)
def gunrack(k, p, ry=0, n=4):
    """Ständer mit Musketen und Entersäbeln"""
    with k.at(p, ry):
        w = n * .17; [k.box(TMB, (g * w / 2, 0, 0), (.06, .56, .16), b=0) for g in (1, -1)]; k.box(T, (0, .46, .0), (w, .06, .1), b=0, m='t'); k.box(TMB, (0, .06, .04), (w, .05, .16), b=0)
        for i in range(n): x = -w / 2 + w * (i + .5) / n; k.beam(0x7a4a2c, (x, .08, .1), (x, .42, .045), .05, .05, 0); k.rod(IRON, (x, .36, .06), (x, 1.0, -.03), .02, 5)
# ---------- Kaserne ----------
def barracks(k, f, l):
    base(k, f); w = 3.7 if l else 3.2; house(k, f, l, (0, 0, -1.25), w, 1.4 + .1 * l); drill(k, f, (0, 0, 1.0), 2.2 + .2 * l, 1.45); strawman(k, (-.65, .05, .85), .25, f); strawman(k, (.6, .05, 1.2), -.3, f); l and strawman(k, (.05, .05, .65), 0, f)
    rack_(k, f, (-1.82, 0, .95 if f != 7 or not l else .55), PI / 2 - .15, 4, l); rackw(k, (1.8, 0, .9), -PI / 2 + .1, by(f, 'spear', 'spear', 'bronze', 'steel') if l else 'spear', 4, .75); [shield_(k, f, (-.5 + i * .36, .2, 1.98), .17, 0, -.3) for i in range(3)]; [pole_(k, f, (g * 1.45, 0, 2.02), 1.75 + .2 * l, .46, .9) for g in (1, -1)]; lamp(k, f, (1.95, 0, 1.9), .9)
    if f == 4: l and [k.rod(BARK, (g * 2.08, 0, -.25), (g * 2.08, 1.9, -.25), .06, 5) for g in (1, -1)]; l and [hangp(k, (g * 2.02, 1.8, -.17), .36, .8, 0, 4, OCK) for g in (1, -1)]
    elif f == 5: drum(k, (-2.0, 0, 1.9)); l and garland(k, (-1.6, 1.35, -.2), (1.6, 1.35, -.2), .15, 8); banana(k, (1.85, 0, -.2), .58, False)
    elif f == 6: l and [brazier(k, (g * 1.95, 0, -.15), .9) for g in (1, -1)]; terrbed(k, (-2.0, 0, -.1), .4, .5, 'herb', 0, 1) if not l else None
    else: l and (gun2(k, (-1.85, 0, 1.75), .25, .75), shot(k, (-1.4, 0, -.2), 2, .07)); flue(k, (w * .33, 1.5 + .7 * l, -1.5), .8)
    k.mark('spots', (0, .05, 1.0), PI)
def drum(k, p, s=1.): x, y, z = p; k.cyl(TEAKW, p, .15 * s, .34 * s, 8, 1.1); k.cyl(T, (x, y + .1 * s, z), .165 * s, .1 * s, 8, m='t'); k.cyl(CRM, (x, y + .335 * s, z), .16 * s, .02, 8)
# ---------- Schießplatz ----------
def aim(k, f, p, ry=0, s=1.):
    """Zielscheibe mit Ringen, Gestell nach Volksart"""
    with k.at(p, ry, s):
        y = .5; R = .32
        if f == 6: k.box(JS, (0, 0, -.08), (.5, .2, .24), b=0); k.box(JADE, (0, .2, -.08), (.4, .05, .18), b=0)
        elif f == 7: [k.box(0xcdb98e, (x, .09 * j, -.04), (.3, .1, .2), (0, k.R(-.1, .1), 0), b=.02) for j, X in enumerate(((-.16, .16), (0,))) for x in X]; k.box(TMB, (0, .1, -.1), (.07, .2, .07), b=0)
        else: c = by(f, WOOD, BAM2); [k.rod(c, (g * .28, 0, .02), (g * .07, .95, -.08), .028, 5) for g in (1, -1)]; k.rod(c, (0, 0, -.42), (0, .9, -.1), .028, 5)
        with k.at((0, y, 0), 0, 1, -.14):
            k.cyl(by(f, 0xc9a24f, BAM, JS2, 0x9a6f42), (0, 0, -.08), R, .08, 10, 1, (PI / 2, 0, 0), ph=PI / 2 - PI / 10 * 0)
            for j, (r, c, m) in enumerate(((.88, T, 't'), (.62, 0xf6efdc, 'v'), (.4, T, 't'), (.2, 0xd03a2c if f != 6 else GOLD, 'v'))): k.add([(math.cos(i / 10 * TAU) * r * R, math.sin(i / 10 * TAU) * r * R, .004 + j * .006) for i in range(10)], [tuple(range(10))], c, m, jit=0)
            if f != 7: [(k.rod(WOOD2, (x, q, .02), (x * 1.4, q + .05, .3), .011, 3), k.box(0xf2ede0, (x * 1.38, q + .035, .26), (.05, .05, .07), b=0)) for x, q in ((.06, .02), (-.09, .1))]
            else: [k.ball(0x1c1818, (x, q, .03), .03, 0) for x, q in ((.06, .03), (-.12, .1), (.03, -.15))]
def range_(k, f, l):
    base(k, f); house(k, f, l, (-1.05, 0, -1.45), 1.95, 1.05); shed_(k, f, l, (1.2, 0, -1.45), 1.75, 1.1, .95)
    rack_(k, f, (1.2, 0, -1.55), 0, 5, l); n = 4 if l else 3; [aim(k, f, (-1.5 + 3.0 * i / (n - 1), 0, .05 - (i % 2) * .12), .12 * (n / 2 - .5 - i) * .6, 1.2) for i in range(n)]
    for i in range(n): x = -1.5 + 3.0 * i / (n - 1); k.box(by(f, 0xe8dcc0, 0xe8dcc0, JS2, 0xe8e0cc), (x, .035, 1.45), (.55, .02, .08), b=0)
    [pole_(k, f, (g * 2.02, 0, 1.75 if g < 0 else -.5), 1.8 + .15 * l, .46, .9) for g in (1, -1)]; fen(k, f, [(-1.2, 2.1), (1.3, 2.1)], .3); stash(k, f, (1.75, 0, 1.6), 3); [hayb(k, (-1.98, y, z), r) for y, z, r in ((0, .9, PI / 2), (0, .5, PI / 2 + .2), (.24, .7, PI / 2 + .1))][: 2 + l]
    for i in range(n): quiver(k, f, (-1.5 + 3.0 * i / (n - 1) + .32, 0, 1.55))
    if l: f == 5 and perch(k, (-.05, 0, -1.9), 1.2); f == 7 and shot(k, (.3, 0, 1.7), 2, .06)
    k.mark('spots', (0, 0, 1.5), PI)
def quiver(k, f, p):
    x, y, z = p
    if f == 7: k.cyl(TAR, p, .07, .12, 7, .9); k.ball(0x3a393d, (x, y + .13, z), .05, 0); return
    k.cyl(by(f, HIDE2, BAM2, JRED), p, .055, .28, 6, 1.15); k.cyl(T, (x, y + .2, z), .068, .06, 6, m='t'); [k.rod(CUT, (x + u, y + .26, z + u * .4), (x + u * 1.7, y + .42, z), .011, 3) for u in (-.03, 0, .03)]
# ---------- Reiterhof ----------
HORSES = [(0xa86a3c, 0), (0xe6dccb, 0x8a5a38), (0x6e4630, 0), (0xd9a866, 0), (0x3a2c24, 0)]
def stall3(k, f, l, p, w, d, n):
    """Offener Stall mit Boxen, aus denen Pferde schauen"""
    x0, _, z0 = p; h = 1.0; shed_(k, f, l, p, w, d, h)
    for i in range(n + 1): x = x0 - w / 2 + .1 + (w - .2) * i / n; k.box(by(f, BARK, TEAKW, JS, TMB), (x, 0, z0 - .05), (.07 if f != 6 else .14, .55, d * .72), b=0)
    for i in range(n): x = x0 - w / 2 + .1 + (w - .2) * (i + .5) / n; c, q = HORSES[(i + f) % 5]; k.box(STRAW, (x, 0, z0 + .05), (w / n - .2, .06, d * .7), b=0); pony(k, (x, .05, z0 - .02), 0, c, 1.0, False); k.box(by(f, WOOD2, BAM, WOOD, 0xe8e0cc), (x, .3, z0 + d * .34), (w / n - .12, .07, .05), b=0)
def stable(k, f, l):
    base(k, f)
    if l: house(k, f, 1, (-1.28, 0, -1.4), 1.6, 1.2); stall3(k, f, l, (.98, 0, -1.35), 2.2, 1.15, 3)
    else: stall3(k, f, l, (0, 0, -1.4), 3.5, 1.2, 4 if f != 6 else 3)
    R = 2.08; fen(k, f, [(-R, -.2), (-R, 2.05), (-.4, 2.05)]); fen(k, f, [(.55, 2.05), (R, 2.05), (R, -.2)]); pony(k, (-1.05, 0, .75), 1.1, 0xa86a3c, 1.12); pony(k, (.35, 0, 1.15), -2.1, 0xe6dccb, 1.1, True, 0x8a5a38); l and f in (4, 7) and pony(k, (-.55, 0, 1.6), 2.5, 0x6e4630, 1.05)
    k.box(by(f, BARK, TEAKW, JS, WOOD), (1.6, 0, .65), (.34, .24, .95), b=0); k.box(0x4fa8bf, (1.6, .2, .65), (.24, .05, .84), b=0)
    if f in (4, 7): haystack(k, (-1.55, 0, 1.5), .8) if f == 4 else [hayb(k, (-1.62, y, z), PI / 2 + r) for y, z, r in ((0, 1.2, 0), (0, 1.55, .1), (.24, 1.38, -.1))]
    elif f == 5: [k.cone(mix(LEAF, LEAF2, k.R()), (-1.6 + i * .16, .0, 1.45 + (i % 2) * .15), .12, .34, 5) for i in range(3)]; banana(k, (1.75, 0, 1.6), .7)
    else: llama(k, (-1.5, 0, 1.45), 2.2, 0xf0e6d2, .95)
    [pole_(k, f, (g * 2.05, 0, 2.08), 1.75 + .15 * l, .42, .85) for g in (1, -1)]; k.box(by(f, BARK, BAM2, WOOD, TMB), (1.2, .42, -.1), (.9, .06, .06), b=0); [k.box(WOOD, (1.2 + g * .4, 0, -.1), (.06, .42, .06), b=0) for g in (1, -1)]; [(k.box(T, (1.0 + i * .34, .44, -.1), (.24, .06, .26), b=0, m='t'), k.box(HIDE2, (1.0 + i * .34, .5, -.1), (.16, .07, .2), b=0)) for i in range(2)]; stash(k, f, (-1.75, 0, -.35), 2); k.mark('spots', (0, 0, .5), PI)
# ---------- Markt ----------
def stand(k, f, p, ry=0, goods=0, w=1.15):
    """Verkaufsstand des Volks"""
    FR = [0xd0342c, 0xe6a52e, 0x7fae4a, 0xf2cf3c, 0x8e5aa8]
    with k.at(p, ry):
        if f == 4:                                                      # Decke am Boden unter Fellplane
            hideawn(k, (0, 0, -.1), w, .8, .95, .78, 0, 3); k.box(RUST, (0, .01, .12), (w, .02, .62), b=0); k.box(OCK, (0, .02, .12), (w * .86, .018, .48), b=0)
            [(basket2(k, (-.36 + i * .36, .03, .1 + (i % 2) * .12), .95, FR[(goods + i) % 5]) if goods % 2 == 0 else (k.box([T, RUST, OCK][j % 3], (-.34 + i * .34, .03 + j * .07, .12), (.26, .065, .3), b=0, m='t' if j % 3 == 0 else 'v'))) for i in range(3) for j in range(1 if goods % 2 == 0 else 3)]
        elif f == 5:                                                    # Boot als Ladentisch unter Blätterdach
            [k.rod(BAM2, (g * w / 2, 0, z), (g * w / 2, .95 if z < 0 else .82, z), .035, 5) for g in (1, -1) for z in (-.3, .35)]; m = 6
            for i in range(m): a, b = -w / 2 - .1 + (w + .2) * i / m, -w / 2 - .1 + (w + .2) * (i + 1) / m; t = i % 2 == 0; sheet2(k, [(a, 1.06, -.42), (b, 1.06, -.42), (b, .8, .48), ((a + b) / 2, .74, .55), (a, .8, .48)], T if t else mix(PALM2, 0x8ab04a, .4), 't' if t else 'v')
            boat(k, (0, .12, .18), w * .52, .22, .22, 0, 0x8a5a34, 7, .4); [k.box(TEAKW, (g * .3, 0, .18), (.08, .16, .34), b=0) for g in (1, -1)]; [bud(k, FR[(goods + i // 3) % 5], (-.36 + (i % 6) * .145, .33 + (i // 6) * .03, .12 + (i // 6) * .12), .085) for i in range(12)]
        elif f == 6:                                                    # Steintheke mit Tuch
            tier(k, (0, 0, .15), w, .42, .36, .02, JS, JS2, 1, .4, False, sides=(0, 1, 3)); k.box(JADE, (0, .36, .15), (w + .08, .05, .5), b=0); [k.box(JS3, (g * w / 2, 0, -.32), (.14, 1.0, .14), b=0) for g in (1, -1)]; awn(k, (0, 1.02, -.36), w + .2, .95, .22, 5, T, 0xf0dfae); [k.rod(WOOD, (g * (w / 2 + .04), 0, .54), (g * (w / 2 + .04), .8, .54), .025, 4) for g in (1, -1)]; [(urn(k, (-.38 + i * .25, .41, .15), .85, [0xb5603a, JADE, 0xd08a4a][i % 3]) if goods % 2 == 0 else bud(k, FR[(goods + i) % 5], (-.38 + i * .25, .48, .12), .1)) for i in range(4)]; goods % 2 and [bud(k, FR[(goods + i + 1) % 5], (-.26 + i * .25, .47, .26), .09) for i in range(3)]
        else:                                                           # Fässer und Bohle unter Segeltuch
            sailshed(k, (0, 0, 0), w + .1, .9, .86, 0, .07); [(k.cyl(WOOD, (g * w * .34, 0, .18), .12, .34, 8, 1.0), k.cyl(IRON, (g * w * .34, .2, .18), .128, .04, 8)) for g in (1, -1)]; k.box(CUT, (0, .34, .18), (w, .05, .4), b=0)
            if goods % 3 == 0: [fish8(k, (-.42 + i * .12, .42, .18), .14, .045) for i in range(8)]
            elif goods % 3 == 1: [k.cyl([0xb5432f, 0x3f78a8, GOLD, 0x7a4a8a][i % 4], (-.38 + i * .24, .45, .02), .06, .34, 6, 1, (PI / 2, 0, 0)) for i in range(4)]
            else: [bud(k, FR[(goods + i) % 5], (-.4 + (i % 5) * .2, .46, .1 + (i // 5) * .15), .085) for i in range(10)]
def market(k, f, l):
    base(k, f)
    if l: house(k, f, 1, (0, 0, -1.45), 3.6, 1.15)
    else: shed_(k, f, l, (0, 0, -1.5), 3.0, 1.0, 1.0); [stash(k, f, (x, 0, -1.4), 3) for x in (-.95, .0, .95)]
    S = [(-1.4, .1, .3, 0), (1.4, .1, -.3, 1), (-.75, 1.4, .1, 2), (.9, 1.45, -.12, 3)]; [stand(k, f, (x, 0, z), r, g, 1.05) for x, z, r, g in (S if l else S[:2] + [(0, 1.45, 0, 2)])]
    if f == 4: blankets(k, (-2.1, 1.9), (-1.95, 1.05), .7, 2)
    elif f == 5: perch(k, (-1.9, 0, 1.1), 1.05); garland(k, (-1.4, 1.02, .5), (1.4, 1.02, .5), .12, 9)
    elif f == 6: pool(k, (0, 0, .45), .5, .42); l and llama(k, (2.0, 0, 1.05), -.9, 0xb98a5a, .85)
    else: towercrane(k, (0, 0, .25), 1.35, .8, -.5, 1) if l else coil(k, (.1, 0, .4), .17)
    [pole_(k, f, (g * 2.02, 0, 2.02 if l or g < 0 else 1.2), 1.8 + .15 * l, .46, .92) for g in (1, -1)]; stash(k, f, (1.85, 0, -.6), 2); stash(k, f, (-1.85, 0, -.6), 2); k.mark('spots', (.1, 0, .9), PI)
# ---------- Belagerungswerk ----------
def wheel(k, p, r=.25, ry=0, rx=0):
    with k.at(p, ry, 1, rx): k.cyl(DARK, (0, 0, -.035), r, .07, 10, 1, (PI / 2, 0, 0)); k.cyl(WOOD2, (0, 0, -.04), r * .8, .08, 10, 1, (PI / 2, 0, 0)); k.cyl(IRON, (0, 0, -.06), r * .22, .12, 6, 1, (PI / 2, 0, 0))
def siege(k, f, l):
    base(k, f); shed_(k, f, 0, (0, 0, -1.3), 3.8, 1.5, 1.45); fforge(k, f, (1.35, 0, -1.5)); table(k, (-.1, 0, -1.4), 1.0, .42, .38); k.box(0xf2ead2, (-.15, .39, -1.4), (.4, .012, .28), (0, .2, 0), b=0); [k.beam(STEEL, (-.35 + i * .18, .4, -1.25), (-.3 + i * .18, .42, -1.5), .03, .02, 0) for i in (0, 3)]
    if f != 7: catapult_(k, (-.75, 0, .85), .35, 1.12); [wheel(k, (.55 + i * .12, .25, 1.75), .25, .15, -.15) for i in range(2)]; [k.rock(STONE2, (-1.8 + (i % 3) * .25, (i // 3) * .18, 1.9 - (i // 3) * .06), .14, 9) for i in range(5)]
    else:                                                               # Mörser im Bau, Rohre auf Böcken
        with k.at((-.8, 0, .85), .3): [k.box(T, (g * .42, .12, 0), (.14, .42, 1.15), b=0, m='t') for g in (1, -1)]; [k.box(WOOD, (0, .14, z), (.8, .14, .16), b=0) for z in (-.4, 0, .4)]; [wheel(k, (g * .55, .2, .38), .2, PI / 2) for g in (1, -1)]
        with k.at((-.8, .5, .85), .3, 1.5, -.75): barrelz(k, .2, -.2, .42, 0)
        [k.box(WOOD, (1.25, 0, 1.15 + g * .38), (.4, .26, .1), b=0) for g in (1, -1)]
        with k.at((1.25, 0, 1.0), 0, 1.0): barrelz(k, .12, -.4, .75, .38, BRONZE, IRON)
        shot(k, (-1.85, 0, 1.9), 3, .09); wheel(k, (.5, .25, 1.85), .25, .15, -.15)
    logs_(k, (1.75, 0, .15), 2, 3, 1.0, .11, PI / 2); planks_(k, (1.6, 0, 1.85) if f != 7 else (1.75, 0, 1.95), 3, .42, .8, .1); chip(k, -.4, 1.0, .2, 1.4, 10); saw2(k, (.35, 0, .25), .4, .75) if f != 7 else None
    with k.at((.55, 0, -.1)): k.rod(WOOD, (0, 0, 0), (0, 2.0, 0), .06, 6); k.beam(WOOD, (0, 1.85, 0), (-.95, 2.05, .5), .08, .08, 0); k.beam(WOOD, (0, 1.3, 0), (-.5, 1.94, .26), .05, .05, 0); k.rod(ROPE, (-.9, 2.02, .48), (-.9, 1.3, .48), .014, 4)
    [pole_(k, f, (g * 2.02, 0, 2.02 if g < 0 else -.2), 2.0, .5, 1.0) for g in (1, -1)]; k.mark('spots', (.3, 0, 1.6), PI)
def fforge(k, f, p, s=1., ry=0):
    """Schmelzofen nach Volksart, vorn offene Glut"""
    with k.at(p, ry, s):
        c = by(f, 0x9a6a48, 0xb07a50, JS, BRK)
        if f in (4, 5): rev(k, [(.4, 0), (.42, .3), (.32, .62), (.17, .85), (.13, 1.2)], c, 9, tint(c, .9)); k.cyl(0x2a211c, (0, 1.2, 0), .1, .012, 8); f == 5 and [k.cyl(0x8a5a38, (0, y, 0), r, .05, 9) for y, r in ((.3, .43), (.62, .335))]; f == 4 and [k.box(OCK, (math.sin(a) * .39, .38, math.cos(a) * .39), (.1, .1, .03), (0, a, PI / 4), b=0) for a in (.9, 1.6, -.9, -1.6)]; y = 1.25; z = .39
        elif f == 6: tier(k, (0, 0, 0), .86, .74, .46, .05, JS, JS2, 2, .3, True); tier(k, (0, .46, -.02), .6, .54, .4, .05, JS, JS2, 2, .3); tier(k, (0, .86, -.02), .36, .34, .42, .03, JS3, JS, 2, .2); k.box(JRED, (0, .84, -.02), (.6, .06, .54), b=0); y = 1.34; z = .36
        else: bricks(k, (0, 0, 0), .86, .62, .68, BRK, 12, True, (0, 1, 3)); k.add([(-.43, .62, .34), (.43, .62, .34), (.43, .62, -.34), (-.43, .62, -.34), (-.15, 1.0, .05), (.15, 1.0, .05), (.15, 1.0, -.25), (-.15, 1.0, -.25)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], BRK3); k.box(BRK, (0, 1.0, -.1), (.3, .75, .3), b=0); k.box(QST2, (0, 1.75, -.1), (.38, .07, .38), b=0); y = 1.85; z = .34
        k.box(0x2a1a14, (0, .1, z - .02), (.42, .36, .06), b=0); k.box(EMBER, (0, .12, z + .005), (.32, .26, .05), b=0, m='g'); k.box(0xffc860, (0, .14, z + .02), (.18, .13, .05), b=0, m='g'); k.box(tint(c, .7), (0, 0, z + .14), (.56, .1, .26), b=0); [k.ball(EMBER if i % 2 else 0x3a2a24, (-.18 + i * .12, .12, z + .14), .05, 0, .2, m='g' if i % 2 else 'v') for i in range(4)]; k.mark('smoke', (0, y, -.05)); k.mark('fire', (0, .25, z + .05))
# ---------- Haus der Heilung ----------
HERBS = [0xe8e4f4, 0xb06ad0, 0xf6d23c, 0xf2a8c4]
def healbowl(k, f, p, s=1.):
    """Schale mit leuchtendem Heilwasser, Fuß nach Volksart"""
    c = by(f, 0xb5603a, TEAKW, JS, QST); c2 = by(f, RUST, BAM, JADE, BRONZE)
    with k.at(p, 0, s): k.cyl(c, (0, 0, 0), .24, .1, 8, .8); k.cyl(c, (0, .1, 0), .12, .16, 7); k.cyl(c2, (0, .25, 0), .16, .16, 8, 2.1); k.cyl(MINT, (0, .39, 0), .29, .03, 8, m='g'); k.ball(MINT, (.06, .46, .02), .045, 0, m='g'); k.ball(MINT, (-.08, .52, -.04), .03, 0, m='g')
def drying(k, f, p, ry=0, w=1.1, h=.95, n=4):
    """Gestell mit kopfüber trocknenden Kräuterbündeln"""
    c = by(f, WOOD, BAM2, WOOD, TMB)
    with k.at(p, ry):
        [k.rod(c, (g * w / 2, 0, 0), (g * w / 2, h + .08, 0), .03, 5) for g in (1, -1)]; k.rod(c, (-w / 2 - .06, h, 0), (w / 2 + .06, h, 0), .025, 4)
        for i in range(n): x = -w / 2 + w * (i + .5) / n; g = mix([0x6f9a48, 0x8a9a4a, 0x4f8a50][i % 3], LEAF, .2); k.cone(g, (x, h - .02, 0), .05, -.02, 5); k.cyl(g, (x, h - .36, 0), .1, .34, 5, .3); k.ball(HERBS[i % 4], (x, h - .38, 0), .085, 0); k.cyl(T, (x, h - .13, 0), .05, .05, 5, m='t')
def cot(k, f, p, ry=0):
    """Krankenlager mit Decke in Spielerfarbe"""
    c = by(f, WOOD, BAM2, JS3, TMB)
    with k.at(p, ry): k.box(c, (0, 0, 0), (.4, .14, .86), b=0); k.box(0xf4efe2, (0, .14, 0), (.36, .07, .82), b=0); k.box(T, (0, .15, .14), (.39, .075, .56), b=0, m='t'); k.box(by(f, OCK, 0xf6e7a8, JOC, 0xf4efe0), (0, .16, -.08), (.4, .072, .06), b=0); k.box(0xffffff, (0, .2, -.32), (.28, .06, .15), b=0)
def roundhut(k, p, r, h, rh, n=8, st=.2, rows=4, s=.42, two=False, cl=.5):
    """Offenes Rundhaus mit Palmblattdach (evtl. zweistufig)"""
    with k.at(p):
        k.cyl(TEAKW, (0, 0, 0), r * 1.0, st, 12); k.cyl(mix(TEAKW, CUT, .3), (0, st, 0), r * .96, .03, 12); [k.rod(mix(TEAKW, BARK, k.R()), (math.sin(a) * r * .86, st, math.cos(a) * r * .86), (math.sin(a) * r * .86, st + h + .1, math.cos(a) * r * .86), .055, 5) for a in [(i + .5) / n * TAU for i in range(n)]]; y = st + h
        if two: S = palmroof(k, [(r + .22, y - .05), (r * .72, y + rh * .34), (r * .42, y + rh * .52)], 0, rows - 1, s, 4, 8, False); k.cyl(BAM, (0, y + rh * .42, 0), r * .46, rh * .24, 8); k.cyl(T, (0, y + rh * .53, 0), r * .475, rh * .07, 8, m='t'); U = palmroof(k, [(r * .78, y + rh * .6), (r * .4, y + rh * .86), (.05, y + rh * 1.2)], 0, 3, s * .8, 4, 8); [flowercloth(k, U, u, cl * .9, .12, .95, .1, 2) for u in (0, 4, 8, 12)]
        else: S = palmroof(k, [(r + .22, y - .05), (r * .62, y + rh * .5), (.05, y + rh)], 0, rows, s, 4, 8)
        [flowercloth(k, S, u, cl, .12, .95, .1, 2) for u in (0, 4, 8, 12)]
def temple(k, f, l):
    base(k, f); c = by(f, 0xf2ead6, BAM, JS, PLS)
    if f == 4:
        tipi(k, (0, 0, -.82), 1.22 + .08 * l, 2.75 + .6 * l, 0, 12, 2, 8, 4, True, c=0xf8f2e4, c2=0xe6d6b4, pen=2 + 2 * l, pins=False); l and [hideawn(k, (g * 1.6, 0, -.85), 1.0, 1.2, .8, 1.1, 0, 3) for g in (1, -1)]
    elif f == 5: roundhut(k, (0, 0, -.78), 1.25, .72, 1.5, 8, .24, 4, .42, bool(l)); k.cyl(BAM, (0, .24, -.8), .62, .78, 8); l and [roundhut(k, (g * 1.6, 0, .35), .4, .6, .6, 5, .08, 2, .36, False, .7) for g in (1, -1)]
    elif f == 6:
        tier(k, (0, 0, -.95), 3.2, 2.1, .4, .05, JS, JS2, 2, .5); z = .12; y = .4
        if l: tier(k, (0, .4, -1.0), 2.5, 1.7, .4, .05, JS, JS2, 2, .5); y = .8; z = -.13
        shrine(k, (0, y + .02, -1.05), 1.55, .95, .72, 1, .62 + .2 * l, corn=.24); stair(k, .72, .0, .74 + .02 * l, y, .62, 4 + 3 * l, .55, JS2, .12); [spring(k, (g * 1.15, 0, 0), [(z + .0, y + .03)] + ([(.12, .42)] if l else []), .22, .3) for g in ((1,) if not l else (1, -1))]; [brazier(k, (g * .95, y + .03, -.35 if not l else -.45), .7) for g in (1, -1)]
    else:
        fach(k, (0, .12, -1.05), 2.5, .95 + .55 * l, 1.45, 4, PLS, TMB, (0, 1, 3)); k.box(QST, (0, 0, -1.05), (2.6, .16, 1.55), b=0); h = 1.07 + .55 * l; slateroof(k, (0, h, -1.05), 2.5, 1.45, 1.0, .16, 0, 4, .36, *((SLT, SLT2) if l else (TILE7, TILE8))); [gabf(k, (g * 1.2, h, -1.05), 1.42, .95, PLS, g * PI / 2, .08, True, True) for g in (1, -1)]; ridgeruns(k, (0, h, -1.05), 2.5, 1.45, 1.0, 2, .26, .16, .8, 0, .08, 7, False); tdoor(k, (0, .02, -.3), .5, .72, 0, True, 0x3f8f78); [win7(k, (x, .5 + y, -.3), .24, .32, 0, not y) for x in (-.78, .78) for y in ((0, .58) if l else (0,))]
        X = 1.62 if l else 0; z = -1.05; H = 2.5 if l else h + 1.12; k.box(BRK if l else PLS, (X, 0 if l else h + .6, z), (.72 if l else .42, H - (0 if l else h + .6), .72 if l else .42), b=0); l and [k.box(QST2, (X, y, z), (.78, .07, .78), b=0) for y in (.9, 1.8)]; W = .72 if l else .42; [k.box(TMB, (X + a * W * .42, H, z + b * W * .42), (.07, .42, .07), b=0) for a in (1, -1) for b in (1, -1)]; k.cyl(GOLD, (X, H + .06, z), W * .28, .24, 8, .5); hipz(k, (X, H + .4, z), W + .12, .62, VERDI, 0x74ad98, 3, .26, bool(l), 7); k.ball(GOLD, (X, H + 1.08, z), .06, 0); hangp(k, (X, H - .25, z + W / 2 + .05), W * .6, .9, 0, 7) if l else None
    healbowl(k, f, (0, 0, 1.35), 1.25); [cot(k, f, (g * 1.75, 0, .25 if f != 5 or not l else 1.15), g * .12) for g in ((1, -1) if not (f == 5 and l) else (1,))]; drying(k, f, (-1.35, 0, 1.2 if f != 5 else 1.1), .35, 1.05); z = 1.72
    for x, w in ((1.1, 1.0), (-.95, .85)): k.box(by(f, BARK, BAM2, JS, TMB), (x, 0, z), (w + .1, .1, .52), b=0); terrbed(k, (x, .06, z), w, .42, 'herb', 0, 3)
    [pole_(k, f, (g * 2.05, 0, 2.02), 1.75 + .2 * l, .44, .88) for g in (1, -1)]; pots(k, (1.2, 0, .95), 2, 1.); k.mark('spots', (0, 0, .75), PI)
# ---------- Wachturm ----------
def lookout(k, f, p, h, s=1., l=0, foot=True, lad=True, rich=True):
    """Turm mit Plattform in Höhe h, Brüstung und Dach"""
    with k.at(p):
        if f == 4:
            q0, q1 = .62 * s, .42 * s; P = lambda sx, sz, t: (sx * (q0 + (q1 - q0) * t), h * t, sz * (q0 + (q1 - q0) * t)); [k.rod(mix(WOOD, BARK, k.R()), P(a, b, 0), (a * q1 * .92, h + 1.0, b * q1 * .92), .065, 5, .8) for a in (1, -1) for b in (1, -1)]; B = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
            for i in range(4): a, b = B[i], B[(i + 1) % 4]; k.rod(WOOD2, P(*a, .12), P(*b, .5), .032, 4); k.rod(WOOD2, P(*b, .5), P(*a, .9), .032, 4) if rich else None; sheet2(k, [(b[0] * q1 * 1.3, h + .04, b[1] * q1 * 1.3), (a[0] * q1 * 1.3, h + .04, a[1] * q1 * 1.3), (a[0] * q1 * 1.34, h + .44, a[1] * q1 * 1.34), (b[0] * q1 * 1.34, h + .44, b[1] * q1 * 1.34)], T); sheet2(k, [(b[0] * q1 * 1.35, h + .1, b[1] * q1 * 1.35), (a[0] * q1 * 1.35, h + .1, a[1] * q1 * 1.35), (a[0] * q1 * 1.36, h + .18, a[1] * q1 * 1.36), (b[0] * q1 * 1.36, h + .18, b[1] * q1 * 1.36)], CRM, 'v')
            W = q1 * 2.7; [k.box(mix(WOOD, WOOD2, k.R()), (-W / 2 + W * (i + .5) / 5, h - .03, 0), (W / 5 * .93, .06, W), b=0) for i in range(5)]; n = 8; R = q1 * 1.95; S = rsurf([(R, h + .86), (R * .12, h + 1.42)], n)
            for i in range(n): t = i % 2 == 0; skin(k, S, [((i - .5) * TAU / n, 0), ((i + .5) * TAU / n, 0), ((i + .5) * TAU / n, 1), ((i - .5) * TAU / n, 1)], T if t else CRM, 't' if t else 'v', 0, .02, True); t or skin(k, S, [((i - .5) * TAU / n, .04), ((i + .5) * TAU / n, .04), (i * TAU / n, .5)], RUST, 'v', .02)
            [k.rod(WOOD, (math.sin(a) * R * .16, h + 1.34, math.cos(a) * R * .16), (-math.sin(a) * R * .3, h + 1.68, -math.cos(a) * R * .3), .022, 4, .7) for a in (.4, 2.0, 3.6, 5.2)]
        elif f == 5:
            q = .46 * s; [k.rod(mix(BAM2, TEAKW, k.R()), (a * q * 1.25, 0, b * q * 1.25), (a * q * .95, h + .95, b * q * .95), .065, 5) for a in (1, -1) for b in (1, -1)]; W = q * 2.7; [k.box(mix(TEAKW, BAM, k.R()), (-W / 2 + W * (i + .5) / 5, h - .03, 0), (W / 5 * .93, .06, W), b=0) for i in range(5)]
            for i in range(4):
                with k.at((0, 0, 0), i * PI / 2): k.box(BAM, (0, h + .03, W / 2 - .03), (W, .34, .05), b=0); k.box(T, (0, h + .1, W / 2 - .02), (W + .04, .18, .06), b=0, m='t'); rich and (k.rod(BAM2, (-q * 1.2, h * .1, q * 1.2), (q * 1.0, h * .52, q * 1.1), .028, 4), k.rod(BAM2, (q * 1.0, h * .52, q * 1.1), (-q * 1.0, h * .9, q * 1.0), .028, 4))
            S = palmroof(k, [(q * 2.15, h + .84), (q * 1.1, h + 1.3), (.05, h + 1.72)], 0, 3, .4, 4, 8); [flowercloth(k, S, u, .62, .1, .95, .1, 2) for u in (0, 4, 8, 12)]
            if l: cane(k, (0, .04, 0), q * 2.1, h * .42, q * 2.1, BAM, .16, (0, 1, 3)); k.box(0x241a10, (0, .04, q * 1.06), (.34, h * .34, .04), b=0); k.cyl(TEAKW, (0, h * .64, 0), q * 1.35, .06, 8); S = palmroof(k, [(q * 2.4, h * .38), (q * 1.75, h * .56), (q * 1.2, h * .67)], 0, 2, .44, 4, 8, False); [flowercloth(k, S, u, .7, .08, .95, .1, 1) for u in (0, 4, 8, 12)]
        elif f == 6:
            w = 1.2 * s; tier(k, (0, 0, 0), w + .3, w + .3, .3, .04, JS, JS2, 1, .4) if foot else None; tier(k, (0, .28 if foot else 0, 0), w, w, h - (.3 if foot else .02), .1, JS, JS2, max(3, round(h / .42)), .4, False); W = w - .18
            for i in range(4):
                with k.at((0, 0, 0), i * PI / 2): frieze(k, ((-W / 2, h - .34, W / 2 + .02), (W / 2, h - .34, W / 2 + .02), (W / 2, h - .1, W / 2 + .0), (-W / 2, h - .1, W / 2 + .0)), 3, JRED, JOC, JADE); slit(k, (0, h * .5, W / 2 + .075)) if rich else None; i in (0, 1, 3) and hang(k, (0, h - .42, W / 2 + .1), .42 * s, min(.9, h * .42), 0, GOLD, 2)
            k.box(JS2, (0, h - .06, 0), (w + .24, .08, w + .24), b=0); q = w / 2 + .02; [k.box(mix(JS, JS3, k.R()), (a * q, h + .02, b * q), (.22, .3, .22), b=0) for a in (1, -1) for b in (1, -1)]; [k.box(WOOD, (a * q * .82, h, b * q * .82), (.07, .85, .07), b=0) for a in (1, -1) for b in (1, -1)]; hipz(k, (0, h + .82, 0), w + .16, .75, ICHU, ICHU2, 3, .3, True, 6); k.box(JADE, (0, h + 1.5, 0), (.16, .14, .16), b=0); k.ball(GOLD, (0, h + 1.72, 0), .1, 0)
        else:
            w = 1.12 * s; bricks(k, (0, 0, 0), w, h - .5, w, BRK, 12 if rich else 6, True, (0, 1, 3)); foot and k.box(QST, (0, 0, 0), (w + .18, .3, w + .18), b=0); fach(k, (0, h - .52, 0), w + .26, .5, w + .26, 2, PLS, TMB, (0, 1, 2, 3), False); W = w + .34; k.box(TMB, (0, h - .05, 0), (W, .08, W), b=0)
            for i in range(4):
                with k.at((0, 0, 0), i * PI / 2): k.box(T, (0, h + .03, W / 2 - .03), (W, .3, .05), b=0, m='t'); k.box(TMB, (0, h + .32, W / 2 - .03), (W, .05, .08), b=0); k.box(0xf4efe0, (0, h + .07, W / 2), (W * .96, .05, .02), b=0); rich and i != 2 and win7(k, (0, h * .36, w / 2 + .02), .2, .3, 0, True)
            [k.box(TMB, (a * (W / 2 - .05), h, b * (W / 2 - .05)), (.08, .86, .08), b=0) for a in (1, -1) for b in (1, -1)]; hipz(k, (0, h + .84, 0), W + .14, .82, *((SLT, SLT2) if l else (TILE7, TILE8)), 3, .28, True, 7); k.ball(GOLD, (0, h + 1.66, 0), .06, 0); lantern(k, (0, h + .42, 0), 1.5)
        if lad: z = {4: .62 * s + .12, 5: .46 * s * 1.3 + .1, 6: .75 * s + .12, 7: .65 * s + .1}[f]; ladder(k, (.0, h * .66 if f == 5 and l else 0, z + (.28 if f == 4 or not l else 0)), (.0, h + .02, z - .04 if f != 4 else .42 * s * 1.4), .22) if f in (4, 5) else tdoor(k, (0, .02, {6: w / 2 + .16, 7: w / 2 + .06}[f]), .36, .56, 0, f == 7, by(f, 0, 0, 0x2a2420, 0x3f6f78))
def tower(k, f, l):
    base(k, f, 2.85, 2.85, 10); h = 2.45 if l else 1.65
    if l and f == 4: earthb(k, (0, 0, -.1), 1.75, 1.75, .62, 5); lookout(k, 4, (0, .6, -.1), 1.75, 1.1, 1, lad=False); ladder(k, (0, 0, 1.2), (0, .66, .85), .26); ladder(k, (0, .62, .82), (0, 2.36, .6), .22)
    else: lookout(k, f, (0, 0, -.1), h, 1.05 + (.05 * l if f != 5 else .12 * l), l)
    [pole_(k, f, (g * 1.25, 0, 1.2), 1.35 + .2 * l, .36, .7) for g in ((1, -1) if l else (-1,))]; lamp(k, f, (1.15, 0, 1.0 if not l else .45), .8); stash(k, f, (-1.12, 0, .2), 2); f == 5 and drum(k, (1.05, 0, .35), .9); f == 7 and l and shot(k, (-1.1, 0, -.7), 2, .07); k.mark('spots', (0, h, 0), 0)
def earthb(k, p, w, d, h, n=5):
    """Grasbewachsener Erdwall hinter eingerammten Stämmen"""
    with k.at(p):
        k.box(SOIL, (0, 0, 0), (w - .06, h, d - .06), b=0); k.box(mix(SOD, SOD2, .75), (0, h - .02, 0), (w - .04, .1, d - .04), b=0)
        for i in range(4):
            W, D = (w, d) if i % 2 == 0 else (d, w)
            with k.at((0, 0, 0), i * PI / 2): m = max(2, round(W / .22)); [k.rod(mix(BARK, WOOD, k.R()), (-W / 2 + W * (j + .5) / m, 0, D / 2), (-W / 2 + W * (j + .5) / m, h + k.R(.0, .07), D / 2), W / m * .52, 5) for j in range(m)]
        [tuft(k, (k.R(-.4, .4) * w, h + .05, k.R(-.4, .4) * d), 1.3) for _ in range(n)]
# ---------- Waffenschmiede ----------
def arms(k, f, l=0):
    base(k, f, 2.88, 2.88, 10); shed_(k, f, 0, (-.45, 0, -.8), 1.75, 1.05, .95); fforge(k, f, (.88, 0, -.72), 1.0); anvil(k, (.35, 0, .3), .3); x = .95
    k.cyl(WOOD, (x, 0, .42), .16, .28, 8); k.cyl(0x4fa8bf, (x, .27, .42), .135, .015, 8); table(k, (-.5, 0, -.7), .9, .36, .36); [k.rod(STEEL, (-.8 + i * .16, .39, -.82), (-.75 + i * .16, .39, -.55), .018, 4) for i in range(4)]
    rack_(k, f, (-.75, 0, .55), .25, 3, 1); [shield_(k, f, (-.8 + i * .44, .2, 1.22), .19, 0, -.3) for i in range(2)]; pole_(k, f, (-1.3, 0, 1.22), 1.7, .42, .85); chest7(k, (.62, 0, 1.08), .3, .2, WOOD2) if f == 7 else stash(k, f, (1.05, 0, 1.1), 2, .95); [k.ball(0x2a2624, (.45 + k.R(-.12, .12), .05, -.35 + k.R(-.08, .08)), .06, 0) for _ in range(5)]; k.mark('spots', (.1, 0, .5), .4)
# ---------- Haus der Gelehrten ----------
def book(k, p, ry=0, c=T, s=1.):
    with k.at(p, ry, s): k.box(c, (0, 0, 0), (.3, .015, .22), b=0, m='t' if c == T else 'v'); [k.box(0xf6f0dc, (g * .07, .012, 0), (.13, .022, .19), (0, 0, g * .12), b=0) for g in (1, -1)]; [k.box(0x6a5a48, (g * .07, .042, -.05 + i * .05), (.09, .004, .012), (0, 0, g * .12), b=0) for g in (1, -1) for i in range(3)]
def scrollbin(k, f, p):
    x, y, z = p; k.cyl(by(f, HIDE2, BAM2, JADE, TMB), p, .12, .26, 7, 1.1); [k.rod(0xf2e6c8, (x + a, y + .1, z + b), (x + a * 1.8, y + .42 + .03 * i, z + b * 1.6), .028, 5) for i, (a, b) in enumerate(((.04, .03), (-.05, .02), (.0, -.05)))]
def know(k, f, l=0):
    base(k, f, 2.88, 2.88, 10)
    if f == 4:                                                          # Zelt der Erzähler: große bemalte Himmelskarte auf Rahmen
        tipi(k, (-.3, 0, -.5), .88, 2.3, .15, 10, 1, 6, 4, False, pen=2, pins=False)
        with k.at((.82, 0, .35), -.35):
            [k.rod(WOOD, (g * .46, 0, .04), (g * .4, 1.25, -.12), .035, 5) for g in (1, -1)]; [k.rod(WOOD, (-.52, y, -.02 - y * .1), (.52, y, -.02 - y * .1), .028, 4) for y in (.18, 1.15)]; q = lambda x, y, o=0.: (x, y, .03 - y * .12 + o); sheet2(k, [q(-.38, .24), q(.38, .24), q(.36, 1.08), q(-.36, 1.08)], 0x2f4a5c, 'v'); sheet2(k, [q(-.38, .24, .01), q(.38, .24, .01), q(.38, .33, .01), q(-.38, .33, .01)], T); N = [(-.26, .5), (-.1, .72), (.06, .62), (.22, .86), (.02, .95), (-.24, .92), (.26, .48)]; [bud(k, 0xf6e2a0, q(x, y, .03), .032) for x, y in N]; [k.beam(0xf2ead6, q(*N[i], .02), q(*N[i + 1], .02), .012, .006, 0) for i in range(4)]
        k.box(RUST, (-.2, .02, .85), (1.0, .02, .6), b=0); k.box(T, (-.2, .03, .85), (.84, .02, .46), b=0, m='t'); book(k, (-.35, .05, .85), .2, RUST); scrollbin(k, 4, (.3, 0, .95)); hearth(k, (-1.0, 0, .7), .75)
    elif f == 5:                                                        # Rundhaus mit Blattrollen, Wasseruhr aus Krügen
        roundhut(k, (-.12, 0, -.3), .93, .62, 1.15, 7, .22, 3, .4, False, .6); k.cyl(BAM, (-.15, .22, -.35), .5, .62, 8); k.box(BAM2, (-.15, .22, .42), (.8, .3, .2), b=0); book(k, (-.15, .53, .42), 0, 0x4f8a50); [k.rod(BAM2, (x, 0, 1.0), (x, .95, 1.0), .03, 4) for x in (.45, 1.25)]; k.rod(BAM2, (.4, .9, 1.0), (1.3, .9, 1.0), .025, 4)
        for i in range(3): x = .6 + i * .25; sheet2(k, [(x - .09, .34, 1.03), (x + .09, .34, 1.03), (x + .09, .9, 1.02), (x - .09, .9, 1.02)], T if i == 1 else 0xe6dca0, 't' if i == 1 else 'v'); [k.box(0x5a6a38, (x, .46 + j * .13, 1.035), (.11, .025, .006), b=0) for j in range(3)] if i != 1 else None
        k.box(TEAKW, (-1.05, 0, .85), (.3, .5, .3), b=0); urn(k, (-1.05, .5, .85), 1.1, 0xd08a4a); urn(k, (-.75, 0, 1.05), 1.3, 0xb5603a); scrollbin(k, 5, (.35, 0, .72)); perch(k, (1.15, 0, .2), .95, False)
    elif f == 6:                                                        # Sternwarte: Steinhaus mit Goldring auf dem Dach
        Y = stonehall(k, (-.1, 0, -.45), 1.9, 1.15, 1.0, 0, 1, 0, cloth_=2); k.box(JS, (-.1, Y, -.5), (.5, .22, .5), b=0); k.box(JADE, (-.1, Y + .14, -.5), (.52, .05, .52), b=0); k.tube(GOLD, [(-.1 + math.cos(i / 14 * TAU) * .5, Y + .78 + math.sin(i / 14 * TAU) * .5, -.5) for i in range(15)], .045, 5); k.tube(BRONZE, [(-.1, Y + .78 + math.sin(i / 12 * TAU) * .4, -.5 + math.cos(i / 12 * TAU) * .4) for i in range(13)], .03, 4); k.ball(0xffe6a0, (-.1, Y + .78, -.5), .11, 0); k.box(JS2, (.65, 0, .85), (.7, .34, .36), b=0); k.box(T, (.65, .34, .85), (.5, .015, .38), b=0, m='t'); book(k, (.65, .36, .85), 0, JADE); scrollbin(k, 6, (.15, 0, .95)); pool(k, (-.85, 0, .9), .42, .42)
    else:                                                               # Haus der Seekarten: Fernrohr, Globus, Kartentisch
        brickhall(k, (-.1, 0, -.5), 1.95, 1.1, 0, 0, False, .85, .6, .95); table(k, (.1, 0, .85), .75, .42, .36, 0, TMB); k.box(0xf2e6c8, (.1, .365, .85), (.62, .012, .34), b=0); [k.box(c, (.1 + x, .375, .85 + z), (a, .006, b), (0, r, 0), b=0) for c, x, z, a, b, r in ((0x7fb0b8, -.1, .03, .22, .14, .3), (0xa8b26a, .12, -.05, .16, .12, -.2), (0xb5432f, .02, 0, .3, .012, .5))]
        with k.at((.98, 0, .75), -.5): [k.rod(TMB, (math.sin(a) * .22, 0, math.cos(a) * .22), (0, .62, 0), .022, 4) for a in (0, 2.1, 4.2)]; k.rod(BRONZE, (0, .56, -.3), (0, .86, .42), .06, 7, 1.25); k.rod(GOLD, (0, .83, .34), (0, .87, .45), .09, 7); k.rod(GOLD, (0, .54, -.36), (0, .57, -.28), .05, 6)
        with k.at((-.72, 0, .62)): k.cyl(TMB, (0, 0, 0), .14, .05, 7); k.rod(TMB, (0, 0, 0), (0, .34, 0), .03, 5); k.ball(0x6fa8b8, (0, .52, 0), .19, 1); k.tube(GOLD, [(math.sin(i / 10 * TAU) * .22, .52 + math.cos(i / 10 * TAU) * .22, 0) for i in range(11)], .015, 3); [k.blob(0xa8b26a, (math.sin(a) * .15, .52 + y, math.cos(a) * .15), (.07, .06, .07), 0, .1) for a, y in ((.5, .06), (-1.0, .02), (2.6, -.03))]
        scrollbin(k, 7, (-.32, 0, 1.05))
    pole_(k, f, (-1.32, 0, 1.22), 1.65, .4, .8); k.mark('spots', (0, 0, .95), PI)
# ---------- Vorratslager, Holzplatz, Steingrube ----------
def opensack(k, p, c=0xe6b84a, s=1.): x, y, z = p; k.cyl(0xd2b98a, p, .11 * s, .2 * s, 7, 1.12); k.cyl(c, (x, y + .2 * s, z), .112 * s, .04 * s, 7, .5)
def silo(k, p, r, h, f=6):
    """Runder Speicher mit Kegeldach"""
    with k.at(p):
        n = 8; rev(k, [(r * 1.08, 0), (r * 1.08, .12)], JS3, n); rev(k, [(r, .1), (r * .95, h)], JS, n, JS2); [k.add([(math.sin(a) * r * .99 + math.cos(a) * u, y, math.cos(a) * r * .99 - math.sin(a) * u) for u, y in ((-.1, h * v), (.1, h * v), (.1, h * v + .13), (-.1, h * v + .13))], [(0, 1, 2, 3)], mix(JS, JS3, k.R()), jit=.05) for a in [i / n * TAU for i in range(n)] for v in (k.R(.2, .4), k.R(.6, .75))]; rev(k, [(r * .975, h - .2), (r * .97, h - .06)], T, n, None, 't')
        palmroof(k, [(r * 1.3, h - .06), (r * .7, h + r * .75), (.04, h + r * 1.5)], 0, 3, .56, 4, 8, True, ICHU, ICHU2, ICHU3); [k.add([S_(u - .5, .1), S_(u + .5, .1), S_(u + .5, .82), S_(u - .5, .82)], [(0, 1, 2, 3)], T, 't', jit=0) for S_ in (lambda u, v: lsurf([(r * 1.3, h - .06), (r * .7, h + r * .75), (.04, h + r * 1.5)], 0, 4, 8)(u, v, .13),) for u in (0, 4, 8, 12)]; k.box(JADE, (0, h * .28, r * .95), (.34, .42, .08), b=0); k.box(0x1f1a18, (0, h * .3, r * .97), (.22, .34, .08), b=0)
def store(k, f, l=0):
    base(k, f, 4.4, 2.88, 11)
    if f == 4: cache(k, (-1.25, 0, -.7), .0, 1.15, .8); cache(k, (.35, 0, -.75), 0, 1.15, .8); cellar(k, (1.52, 0, -.75), .68, .72); dryrack(k, f, (-1.15, 0, .62), 0, 1.3)
    elif f == 5: palmhall(k, (-.95, 0, -.5), 1.7, .95, .5, .55, 1.1, 0, .22, False, .46, 3); ladder(k, (-.95, 0, .85), (-.95, .52, .5), .26); palmshed(k, (1.15, 0, -.6), 1.5, .95, .9, .7, 0, 3); dryrack(k, f, (.15, 0, .75), 0, .9); banana(k, (1.75, 0, .35), .65)
    elif f == 6: [silo(k, (-1.3 + i * 1.25, 0, -.62 + (i == 1) * .05), .52, [.95, 1.2, .95][i]) for i in range(3)]; dryrack(k, f, (-1.2, 0, .72), 0, 1.2)
    else: brickhall(k, (-.6, 0, -.6), 2.5, 1.2, 0, 0, False, .95, .6, .95); sailshed(k, (1.45, 0, -.6), 1.2, 1.0, .85, 0, .08); dryrack(k, f, (-1.35, 0, .78), 0, 1.05)
    [opensack(k, (x, 0, z), c, 1.25) for x, z, c in ((.75, .95, 0xe6b84a), (1.08, .78, 0xd8c08a), (1.02, 1.12, 0xc86a3a))]; [basket2(k, (x, 0, z), 1.1, c) for x, z, c in ((1.5, 1.0, 0xd0342c), (.3, 1.15, 0x7fae4a))] if f != 7 else (seabarrel(k, (1.45, 0, -.55), 1.2), seabarrel(k, (1.15, 0, -.5), 1.2), seabarrel(k, (1.75, 0, -.45), 1.15), fishbox(k, (1.55, 0, 1.0), .2, .36), fishbox(k, (.3, 0, 1.12), -.1, .36)); [pole_(k, f, (g * 2.05, 0, 1.22), 1.6, .42, .85) for g in (1, -1)]; k.mark('spots', (.2, 0, .9), PI)
def dryrack(k, f, p, ry=0, w=1.2, h=.72):
    """Trockengestell: Fleischstreifen, Fische oder Maiskolben"""
    c = by(f, WOOD, BAM2, WOOD, 0xe8e0cc)
    with k.at(p, ry):
        [(k.rod(c, (g * w / 2, 0, .2), (g * w / 2, h + .06, 0), .026, 4), k.rod(c, (g * w / 2, 0, -.2), (g * w / 2, h + .06, 0), .026, 4)) for g in (1, -1)]; k.rod(c, (-w / 2 - .06, h, 0), (w / 2 + .06, h, 0), .022, 4); n = round(w / .13)
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n
            if f == 4: k.box([0x9a3f2c, 0xb5523a, 0x8a4a30][i % 3], (x, h - k.R(.26, .36), 0), (.07, .3, .02), b=0)
            elif f == 6: k.cone([0xf2c23c, 0xe89a2c, 0xc8503a][i % 3], (x, h - .02, 0), .05, -.26, 5); k.cone(LEAF2, (x, h - .03, 0), .035, .07, 4)
            else: fish8(k, (x, h - .16, 0), .14, .04, True)
def wood(k, f, l=0):
    base(k, f, 4.4, 2.88, 11); shed_(k, f, 0, (-1.0, 0, -.72), 2.1, 1.15, 1.0); [planks_(k, (-1.5 + i * 1.0, 0, -.72), 5 - 2 * i, .5, .9) for i in range(2)]; logs_(k, (1.25, 0, -.72), 3, 4, 1.35, .12, 0)
    [trestle(k, x, .55, .36, .5, 0) for x in (-.45, .45)]; log(k, (0, .47, .55), 1.45, .12, 0); saw2(k, (.1, .3, .55), PI / 2, .8); k.cyl(BARK, (1.35, 0, .7), .2, .28, 8, .92); k.cyl(CUT, (1.35, .27, .7), .18, .02, 8); k.rod(WOOD2, (1.33, .3, .7), (1.62, .62, .78), .022, 4); k.box(STEEL, (1.31, .27, .69), (.05, .16, .12), (0, .2, -.7), b=0); [k.box(mix(CUT, WOOD, k.R(0, .5)), (1.35 + math.cos(a) * .34, .0, .7 + math.sin(a) * .34), (.22, .07, .08), (0, a, 0), b=0) for a in (.6, 1.7, 2.9, 4.2, 5.3)]; chip(k, -.7, .7, .25, .95, 10)
    if f == 5: banana(k, (1.8, 0, .2), .6, False)
    elif f == 7: seabarrel(k, (.35, 0, -.7), 1.1)
    else: stash(k, f, (-1.55, 0, .55), 2)
    [pole_(k, f, (g * 2.05, 0, 1.22), 1.6, .42, .85) for g in (1, -1)]; k.box(T, (-1.25, 0, 1.05), (.55, .16, .3), b=0, m='t'); k.box(0x5a4632, (-1.25, .16, 1.05), (.47, .01, .22), b=0); [k.rod(STEEL if i % 2 else WOOD2, (-1.4 + i * .1, .17, 1.05), (-1.36 + i * .1, .4, 1.0), .016, 4) for i in range(4)]; k.mark('spots', (0, 0, 1.0), PI)
def stone(k, f, l=0):
    base(k, f, 4.4, 2.88, 10); A, B = by(f, (0xb9a27e, 0x9a8463), (0x8f9484, 0x6f7a68), (JS, 0xa79c80), (0x9ba09b, 0x7c8482))                                                 # gestufte Bruchwand hinten
    for x, w, h, z, d in ((-1.55, .95, 1.15, -.95, .85), (-.65, .95, 1.5, -1.0, .8), (.2, .85, 1.2, -1.05, .7), (-1.25, .9, .62, -.4, .6), (-.35, .9, .78, -.5, .6), (.45, .6, .5, -.6, .55)): k.box(mix(A, B, k.R(0, .8)), (x, 0, z), (w, h, d), (0, k.R(-.06, .06), 0), b=.05); k.box(mix(SOD, JUNG, f == 5) if f in (4, 5) else mix(A, B, .3), (x, h - .015, z - .02), (w * .86, .03, d * .8), b=0); [k.box(tint(mix(A, B, .9), .72), (x + k.R(-.3, .3) * w, h * k.R(.15, .7), z + d / 2 + .0), (.03, k.R(.2, .34), .02), b=0) for _ in range(2)]
    [k.rock(mix(A, B, k.R()), (x, .06, z), r, 9) for x, z, r in ((-1.95, .1, .2), (.85, -.2, .15), (-.9, .15, .13), (.15, .05, .12), (-1.5, .25, .1))]
    [k.box(mix(A, CUT if f == 4 else 0xffffff, .12 if f in (4, 5) else 0), (x, y, z), (.4, .24, .3), (0, r, 0), b=.02) for x, y, z, r in ((-1.2, 0, .95, .1), (-.76, 0, .9, -.08), (-.98, .24, .92, .2), (-.3, 0, 1.0, .3))]; shed_(k, f, 0, (1.45, 0, -.62), 1.35, 1.05, .9); table(k, (1.45, 0, -.65), .8, .4, .34); k.box(mix(A, B, .2), (1.4, .34, -.65), (.34, .2, .26), (0, .2, 0), b=.02)
    with k.at((.35, 0, .45), -.75):                                     # Hebebaum mit Block
        c = by(f, WOOD, BAM2, WOOD, TMB); [k.rod(c, (g * .3, 0, .1), (0, 1.5, 0), .05, 5) for g in (1, -1)]; k.rod(c, (0, 0, -.55), (0, 1.5, 0), .05, 5); k.beam(c, (0, 1.38, -.3), (0, 1.58, .55), .07, .07, 0); k.rod(ROPE, (0, 1.54, .5), (0, .78, .5), .014, 4); k.box(A, (0, .5, .5), (.3, .22, .26), b=.02); [k.box(ROPE, (0, .49, .5), q, b=0) for q in ((.32, .24, .03), (.03, .24, .28))]
    cart(k, (1.3, 0, .75), .5, None) if f != 4 else stash(k, 4, (1.35, 0, .75), 3); [k.rock(mix(A, B, k.R()), (1.3 + k.R(-.15, .15), .32, .75 + k.R(-.1, .1)), .1, 7) for _ in range(4)] if f != 4 else None; [k.rod(WOOD2, (-.1 + i * .16, .03, .62), (.02 + i * .16, .42, .42), .016, 4) for i in range(2)]; [pole_(k, f, (g * 2.05, 0, 1.22), 1.6, .42, .85) for g in (1, -1)]; k.mark('spots', (-.4, 0, .5), PI)
# ---------- Festung ----------
def pal5(k, a, b, h=1.0, s=.26):
    """Bambuspalisade mit Tuchband"""
    L = math.dist(a, b); n = max(1, round(L / s))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])):
        for i in range(n): k.rod(mix(BAM2, [TEAKW, BAM][i % 2], k.R(.2, .7)), (-L / 2 + L * (i + .5) / n, 0, 0), (-L / 2 + L * (i + .5) / n + k.R(-.02, .02), h * k.R(.94, 1.1), 0), s * .47, 5, .9)
        k.box(T, (0, h * .52, 0), (L, .2, s * 1.04), b=0, m='t'); [k.box(0xf6e7a8, (0, h * .52 + y, 0), (L, .035, s * 1.08), b=0) for y in (-.03, .2)]
def castle(k, f, l=0):
    base(k, f, 5.9, 5.9, 16); Z = 2.45
    if f == 4:                                                          # Grasburg: Erdwall mit Palisade, vier Spähtürme, Ratshügel mit großem Zelt
        for i in range(4):
            with k.at((0, 0, 0), i * PI / 2):
                for a, b in (((-2.2, 2.2),) if i else ((-2.2, -.72), (.72, 2.2))):
                    c, w = (a + b) / 2, b - a; k.add([(a, 0, Z + .42), (b, 0, Z + .42), (b, .52, Z + .16), (a, .52, Z + .16), (a, .52, Z - .22), (b, .52, Z - .22), (b, 0, Z - .42), (a, 0, Z - .42)], [(0, 1, 2, 3), (3, 2, 5, 4), (4, 5, 6, 7), (0, 3, 4, 7), (1, 6, 5, 2)], SOD, jit=.08); n = round(w / .2)
                    for j in range(n): x = a + w * (j + .5) / n; q = 1.22 * k.R(.93, 1.08); k.rod(mix(BARK, WOOD, k.R()), (x, .3, Z + .12), (x, q, Z + .1), .085, 5, .9); k.cone(CUT, (x, q - .01, Z + .1), .078, .16, 5)
                    [k.box(T, (x, .62, Z + .215), (.5, .42, .03), b=0, m='t') for x in ([c] if w < 2 else [-1.1, 0, 1.1])]; [k.box(CRM, (x, .7, Z + .235), (.5, .06, .02), b=0) for x in ([c] if w < 2 else [-1.1, 0, 1.1])]; [tuft(k, (k.R(a, b), .3, Z + .3), 1.3) for _ in range(2)]
        for a in (1, -1):
            for b in (1, -1): k.cyl(SOD, (a * Z, 0, b * Z), .62, .5, 8, .86); lookout(k, 4, (a * Z, .42, b * Z), 1.55, .88, 0, lad=False, rich=False)
        for g in (1, -1): k.rod(BARK, (g * .62, 0, Z), (g * .55, 2.1, Z), .1, 6, .85); hangp(k, (g * 1.06, 1.75, Z + .3), .5, .95, 0, 4, OCK); k.rod(WOOD, (g * .5, 1.8, Z + .3), (g * 1.4, 1.8, Z + .3), .035, 5)
        k.rod(BARK, (-1.0, 1.82, Z), (1.0, 1.82, Z), .09, 6); k.rod(BARK, (-.8, 1.58, Z), (.8, 1.58, Z), .06, 5); [shield_(k, 4, (x, 1.7, Z + .1), .2) for x in (-.3, .3)]
        lodge(k, (0, 0, -.25), 1.6, 1.5, 0, 14, .45, False, 8, ((.55, 1.0), (-1.0, -.55)), dens=1); tipi(k, (0, 1.4, -.25), .95, 3.75, 0, 10, 1, 7, 4, False, False, pen=3, pins=False); hearth(k, (1.35, 0, 1.45), .9); pony(k, (-1.5, 0, 1.4), .9, 0xa86a3c, .95); rack_(k, 4, (1.7, 0, .5), -PI / 2, 3)
    elif f == 5:                                                        # Strombaumfeste: Palisade, Ecktürme auf Stelzen, zweistufiges Haupthaus
        Z = 2.3
        for i in range(4):
            with k.at((0, 0, 0), i * PI / 2):
                for a, b in (((-1.95, 1.95),) if i else ((-1.95, -.62), (.62, 1.95))): k.box(0x7c8466, ((a + b) / 2, 0, Z), (b - a, .26, .5), b=.03); pal5(k, (a, Z), (b, Z), 1.25)
        for a in (1, -1):
            for b in (1, -1): k.box(0x8b9272, (a * Z, 0, b * Z), (.98, .4, .98), b=.04); lookout(k, 5, (a * Z, .2, b * Z), 1.5, .74, 0, lad=False, rich=False)
        [k.rod(TEAKW, (g * .58, 0, Z), (g * .62, 1.9, Z), .1, 6) for g in (1, -1)]; palmroof(k, [(.48, 1.72), (.26, 2.0), (.06, 2.2)], .62, 2, .36, 2, 6, p=(0, 0, Z)); hangp(k, (0, 1.72, Z + .38), .62, .42, 0, 5, BAM, 2); garland(k, (-.6, 1.5, Z + .2), (.6, 1.5, Z + .2), .12, 5)
        k.cyl(0x7c8466, (0, 0, -.2), 1.75, .42, 12, .95); k.cyl(TEAKW, (0, .4, -.2), 1.55, .07, 12); k.cyl(BAM, (0, .45, -.2), 1.15, 1.05, 10); [k.rod(BARK, (math.sin(a) * 1.42, .4, math.cos(a) * 1.42 - .2), (math.sin(a) * 1.42, 1.55, math.cos(a) * 1.42 - .2), .065, 5) for a in [(i + .5) / 10 * TAU for i in range(10)]]; [k.cyl(T, (0, .95, -.2), 1.165, .16, 10, m='t')]
        with k.at((0, 0, -.2)):
            S = palmroof(k, [(1.85, 1.42), (1.25, 2.0), (.72, 2.4)], 0, 4, .46, 4, 8, False); [flowercloth(k, S, u, .55, .08, .95, .1, 2) for u in range(0, 16, 2)]; k.cyl(BAM, (0, 2.25, 0), .74, .75, 8); k.cyl(T, (0, 2.62, 0), .76, .16, 8, m='t'); [k.box(0x241a10, (math.sin(a) * .7, 2.5, math.cos(a) * .7), (.2, .34, .08), (0, a, 0), b=0) for a in (0, PI / 2, PI, -PI / 2)]; S = palmroof(k, [(1.25, 2.95), (.72, 3.65), (.06, 4.55)], 0, 4, .42, 4, 8); [flowercloth(k, S, u, .6, .1, .95, .1, 2) for u in (0, 4, 8, 12)]; mast(k, (0, 4.55, 0), .85, .62, .4)
        k.box(0x241a10, (0, .46, .93), (.5, .78, .06), b=0); ladder(k, (0, 0, 1.75), (0, .46, 1.38), .42); banana(k, (1.45, 0, 1.4), .7); drum(k, (-1.4, 0, 1.6), 1.2); torch(k, (-.75, 0, 1.75), .7); torch(k, (.75, 0, 1.75), .7)
    elif f == 6:                                                        # Himmelsfeste: gestaffelte Mauerterrassen mit Zinnen, Ecktürme, Tempelburg
        tier(k, (0, 0, 0), 5.5, 5.5, .95, .16, JS, JS2, 3, .6, True); tier(k, (0, .95, -.3), 3.7, 3.5, .8, .12, JS, JS2, 2, .55, True); tier(k, (0, 1.75, -.45), 2.3, 2.1, .95, .12, JS, JS2, 3, .45, False); D = 5.5 / 2 - .16
        for i in range(4):
            with k.at((0, 0, 0), i * PI / 2):
                frieze(k, ((-1.95, .6, D + .07), (1.95, .6, D + .07), (1.95, .88, D + .02), (-1.95, .88, D + .02)), 9, JRED, JOC, JADE) if i != 2 else None
                for x in (-1.5, -.95, .95, 1.5) if not i else (-1.5, -.9, -.3, .3, .9, 1.5): k.box(mix(JS, JS3, k.R()), (x, .95, D - .08), (.34, .26, .2), b=0); k.box(JS2, (x, 1.2, D - .08), (.18, .13, .2), b=0)
        for a in (1, -1):
            for b in (1, -1):
                with k.at((a * 2.3, 0, b * 2.3)): tier(k, (0, 0, 0), 1.25, 1.25, 1.75, .12, JS, JS2, 4, .42, False); k.box(JS2, (0, 1.72, 0), (1.2, .08, 1.2), b=0); k.box(JADE, (0, 1.55, 0), (1.08, .09, 1.08), b=0); [k.box(JS3, (x * .42, 1.78, z * .42), (.16, .5, .16), b=0) for x in (1, -1) for z in (1, -1)]; hipz(k, (0, 2.26, 0), 1.3, .72, ICHU, ICHU2, 3, .32, True, 6); k.ball(GOLD, (0, 3.02, 0), .09, 0); hangp(k, (0, 1.5, .66), .44, .8, 0, 6)
        stair(k, 2.02, .97, .56, .8, .85, 5, .6, JS2, .14); k.add([(-.62, 0, 2.77), (.62, 0, 2.77), (.5, .86, 2.63), (-.5, .86, 2.63)], [(0, 1, 2, 3)], JADE); k.add([(-.46, 0, 2.785), (.46, 0, 2.785), (.36, .74, 2.66), (-.36, .74, 2.66)], [(0, 1, 2, 3)], 0x1f1a18); k.add([(-.02, .03, 2.8), (.34, .03, 2.8), (.3, .72, 2.68), (0, .72, 2.68)], [(0, 1, 2, 3)], T, 't', jit=0); k.box(JOC, (0, .82, 2.64), (1.16, .09, .12), b=0); jdisc(k, (0, 1.06, 2.66), .2); [hang(k, (g * 1.25, 1.7, 1.42), .5, .7, 0, GOLD, 2) for g in (1, -1)]; frieze(k, ((-.98, 2.35, .56), (.98, 2.35, .56), (.96, 2.62, .52), (-.96, 2.62, .52)), 5, JADE, JOC, JRED); k.box(JS2, (0, 2.68, -.45), (2.3, .08, 2.1), b=0); shrine(k, (0, 2.75, -.5), 1.6, 1.2, .72, 1, .95, corn=.26); [fanp(k, (g * .95, 2.75, .35), .9, .3) for g in (1, -1)]; [brazier(k, (g * 1.35, 1.78, 1.05), .9) for g in (1, -1)]; [brazier(k, (g * .75, 0, 2.95), .8) for g in (1, -1)]; tdoor(k, (0, 1.75, .6), .5, .62, 0, False, 0x2a2420, JADE, False); mast(k, (0, 4.6, -.7), .9, .66, .42)
    else:                                                               # Hafenfestung: Backsteinwälle mit Geschützen, Eckbastionen, Wehrhaus mit Treppengiebeln
        w = 5.2; H = 1.25
        for i in range(4):
            with k.at((0, 0, 0), i * PI / 2):
                for a, b in (((-2.0, 2.0),) if i else ((-2.0, -.62), (.62, 2.0))):
                    c, L = (a + b) / 2, b - a
                    with k.at((c, 0, 2.3)): bricks(k, (0, 0, 0), L, H, .6, BRK, 18 if i != 2 else 6, False, (0,)); k.box(QST, (0, 0, .03), (L, .24, .7), b=0); k.box(QST2, (0, H - .02, 0), (L, .08, .7), b=0)
                    crenq(k, (a + .1, 2.55), (b - .1, 2.55), H + .05, QST2, max(2, round(L / .62)), .16, .24, .34); [port(k, (x, .52, 2.62), 0, .75) for x in ((-1.0, 0, 1.0) if L > 2 else (c,)) if i != 2]
        for a in (1, -1):
            for b in (1, -1):
                with k.at((a * 2.25, 0, b * 2.25)):
                    ptier(k, (0, 0, 0), .72, .3, .03, 8, QST, QST2, 1, .4, False); S = rsurf([(.68, .28), (.6, 1.72)], 8); [skin(k, S, [(u * TAU / 8, v / 4), ((u + 1) * TAU / 8, v / 4), ((u + 1) * TAU / 8, (v + 1) / 4), (u * TAU / 8, (v + 1) / 4)], mix(BRK, BRK2, k.R(0, .5)), 'v', 0, .05) for u in range(8) for v in range(4)]; ringband(k, S, 8, .76, .95, T, 't', .02); ringband(k, S, 8, .72, .76, 0xf4efe0, 'v', .03); k.cyl(QST2, (0, 1.7, 0), .68, .1, 8, 1.06, ph=PI / 8)
                    if b > 0: [k.box(QST2, (math.sin(t) * .6, 1.8, math.cos(t) * .6), (.26, .24, .16), (0, t, 0), b=0) for t in [(j + .5) / 8 * TAU for j in range(8)]]; gun2(k, (0, 1.8, 0), a * .5, .72)
                    else: k.cyl(BRK3, (0, 1.8, 0), .52, .5, 8); [k.box(GLOW, (math.sin(t) * .5, 1.92, math.cos(t) * .5), (.16, .22, .06), (0, t, 0), b=0, m='g') for t in (0, PI / 2, -PI / 2)]; rev(k, [(.74, 2.26), (.4, 2.85), (.0, 3.5)], SLT, 8, SLT2); flag(k, (0, 3.75, 0), .55, .32, 'swallow', 0 if a < 0 else PI); k.rod(WOOD, (0, 3.4, 0), (0, 4.1, 0), .025, 4)
        for g in (1, -1): bricks(k, (g * .74, 0, 2.35), .5, 1.9, .8, BRK, 6, True, (0,)); k.box(QST2, (g * .74, 1.88, 2.35), (.58, .08, .88), b=0); hipz(k, (g * .74, 1.96, 2.35), .86, .6, SLT, SLT2, 2, .3, True, 7); hangp(k, (g * .74, 1.75, 2.8), .4, .9, 0, 7)
        k.box(BRK3, (0, 1.35, 2.35), (1.0, .5, .6), b=0); k.box(QST2, (0, 1.84, 2.35), (1.0, .08, .7), b=0); [k.box(IRON, (-.4 + j * .2, .55, 2.5), (.04, .8, .04), b=0) for j in range(5)]; [k.box(IRON, (0, y, 2.5), (.95, .04, .05), b=0) for y in (.7, 1.0)]; shield_(k, 7, (0, 1.6, 2.66), .22)
        with k.at((0, 0, -.45)):                                        # Wehrhaus
            bricks(k, (0, 0, 0), 2.3, 2.7, 1.8, BRK, 34, True, (0, 1, 3)); k.box(QST2, (0, 1.4, 0), (2.36, .08, 1.86), b=0); slateroof(k, (0, 2.7, 0), 2.2, 1.8, 1.35, .05, 0, 4, .38); [sgable(k, (g * 1.12, 2.66, 0), 1.95, 1.7, 4, .2, BRK, g * PI / 2) for g in (1, -1)]; ridgeruns(k, (0, 2.7, 0), 2.1, 1.8, 1.35, 2, .32, .05, .85, 0, .08, 7, False); tdoor(k, (0, .02, .92), .56, .76, 0, True, 0x3f6f78); [win7(k, (x, y, .93), .24, .36, 0, True) for x, y in ((-.75, .55), (.75, .55), (-.75, 1.8), (.75, 1.8))]; hangp(k, (0, 2.45, .98), .56, 1.0, 0, 7); k.box(BRK, (.55, 3.2, -.35), (.3, 1.1, .3), b=0); k.box(QST2, (.55, 4.3, -.35), (.38, .07, .38), b=0); k.mark('smoke', (.55, 4.45, -.35)); mast(k, (0, 3.95, 0), 1.35, .85, .52)
        shot(k, (-1.35, 0, 1.3), 3, .09); seabarrel(k, (1.4, 0, 1.4), 1.1); seabarrel(k, (1.65, 0, 1.2), 1.0)
    k.mark('spots', (0, 0, 2.95), PI)
# ---------- Hafen ----------
def reedboat(k, p, L=.75, ry=0, sail=True):
    """Schilfboot mit hochgezogenen Enden"""
    with k.at(p, ry):
        for z, y, r in ((-.13, .08, .11), (.13, .08, .11), (0, .05, .12)): k.tube(mix(ICHU, ICHU2, k.R()), [(-L * 1.1, y + .42, z * .2), (-L * .8, y + .12, z * .8), (-L * .3, y, z), (L * .3, y, z), (L * .8, y + .12, z * .8), (L * 1.1, y + .42, z * .2)], r, 5)
        [k.cyl(T, (x - .03, .13, 0), .25, .07, 7, 1, (0, 0, -PI / 2), m='t') for x in (-.42 * L, .42 * L)]
        if sail: k.rod(WOOD, (0, .1, 0), (0, 1.15, 0), .025, 5); k.rod(WOOD, (0, 1.08, -.3), (0, 1.08, .3), .018, 4); sheet2(k, [(.02, .42, -.26), (.02, .42, .26), (.02, 1.06, .3), (.02, 1.06, -.3)], T); [sheet2(k, [(.03 * g + .02, .62, -.27), (.03 * g + .02, .62, .27), (.03 * g + .02, .7, .275), (.03 * g + .02, .7, -.275)], JOC, 'v', 0) for g in (1, -1)]
def harbor(k, f, l=0):
    """Werft wie harbor_*: Land z < 0, Plattform y = .22, Stege bis z = 3, Helling rechts der Mitte"""
    k.cull = False; k.ao = .9; k.aos = .62; W = by(f, 0x9a7448, 0xa8854a, 0, 0)
    with k.at((0, 0, -1.5)): base(k, f, 4.42, 2.95, 18)
    if f in (4, 5): plankway(k, -2.2, .42, -.42, .62, .22, W, False); plankway(k, 1.5, 2.2, -.42, .62, .22, W, False); [k.rod(by(f, BARK, BAM2), (x, -1.4, z), (x, .2, z), .08, 6) for x in (-2.1, -1.2, -.4, .35, 1.56, 2.12) for z in (.5,)]; [k.box(DARK, (x, .05, .54), (w, .1, .08), b=0) for x, w in ((-.9, 2.6), (1.85, .7))]; jetty(k, -2.2, -1.42, .62, 3.0, 0); jetty(k, 1.54, 2.2, .62, 3.0, 0)
    else:
        c, c2 = by(f, 0, 0, JS, QST), by(f, 0, 0, JS2, QST2); quay(k, -2.22, .45, -.6, .62, .22, c, c2); quay(k, 1.5, 2.22, -.6, .62, .22, c, c2)
        if f == 6: quay(k, -2.22, -1.44, .62, 2.98, .22, c, c2); quay(k, 1.52, 2.22, .62, 2.98, .22, c, c2); [k.box(T, (x, .222, 2.2), (.4, .014, 1.2), b=0, m='t') for x in (-1.83, 1.87)]
        else: jetty(k, -2.2, -1.42, .62, 3.0, 1); jetty(k, 1.54, 2.2, .62, 3.0, 1)
    if f == 4: vault(k, (-1.0, 0, -1.8), 2.1, 1.5, 1.35, 0, True)
    elif f == 5: palmhall(k, (-1.0, 0, -1.78), 1.85, 1.05, .22, .62, 1.25, 0, .24, False)
    elif f == 6: grasshouse(k, (-1.0, 0, -1.75), 2.0, 1.3, .85, 1.1, 0, .16, 4, True, 2, .24, s=.28)
    else: brickhall(k, (-1.0, 0, -1.8), 2.15, 1.3, 0, 0, False, .95, .6, 1.0); craneg(k, (.1, 1.75, -1.8), PI / 2, .45, 'sack', .75)
    # Helling mit dem Boot des Volks
    if f == 5: slipway(k, 1.05, -2.6, .95, .95, False); canoe(k, (1.05, .22, -1.35), 1.15, PI / 2, 0x9a6a3c, False); [k.rod(BAM2, (1.05 + g * .55, .02, z), (1.05 + g * .22, .42, z), .028, 4) for g in (1, -1) for z in (-.8, -1.9)]
    elif f == 6: slipway(k, 1.05, -2.6, .95, .95, False); reedboat(k, (1.05, .24, -1.35), .95, PI / 2, False); [k.cyl(mix(ICHU, ICHU2, k.R()), (1.9 + (i % 3) * .15 - .12, .07 + (i // 3) * .13, -2.6), .075, .9, 6, 1, (PI / 2, 0, 0)) for i in range(5)]
    else: slipway(k, 1.05, -2.6, .95, .95, True, 0)
    if f == 4: [sheet2(k, [(1.05 + g * .42, .62, z), (1.05 + g * .42, .62, z + .42), (1.05 + g * .22, .26, z + .42), (1.05 + g * .22, .26, z)][::g], T) for g in (1, -1) for z in (-2.1, -1.2)]
    # Liegeplatz, Kran, Ausrüstung
    if f == 4: canoe(k, (-1.02, -.42, 1.75), .72, PI / 2, 0xc9a878, True)
    elif f == 5: canoe(k, (-1.04, -.42, 1.7), .8, PI / 2, 0x7a4e2e); canoe(k, (1.2, -.42, 1.95), .62, PI / 2, 0x8a5a34, False)
    elif f == 6: reedboat(k, (-1.0, -.4, 1.8), .68, PI / 2)
    else: boat(k, (-1.0, -.4, 1.75), .68, .26, .26, PI / 2 + .06, 0x5f7f88, 9, .5)
    towercrane(k, (-.35, .2, .1), 1.4, .95, 0, 1 if f == 7 else 0, 'crate' if f == 7 else 'sack'); fishbox(k, (-1.9, .22, .3), .15); fishbox(k, (-1.42, .22, .32), -.1); netrack(k, (-1.98, .22, 1.45), PI / 2, .95, .66); coil(k, (1.95, .22, .75), .15); stash(k, f, (1.85, .22, .05), 2)
    [lamp(k, f, (x, .22, 2.8), .9) if f != 4 else torch(k, (x, .22, 2.85), .8) for x in (-1.62, 1.72)]
    [pole_(k, f, (x, 0, z), 1.9, .46, .92) for x, z in ((-2.08, -.8), (2.06, -.8))]; f == 7 and gun2(k, (-.95, .22, .22), .1, .62); f == 7 and shot(k, (-.6, .22, -.2), 2, .06); f == 5 and perch(k, (-.1, .22, -.2), .9); f == 6 and pots(k, (-.9, .22, .1), 3, 1.1); f == 4 and dryrack(k, 5, (-.95, .22, .25), 0, .8, .6); k.mark('spots', (-.6, .22, -.2), 0)
# ---------- Mauern und Tor (Maße wie walls.py) ----------
def wcap(k, f, p, s=1.):
    """Spitze des Mauerpfostens in Spielerfarbe"""
    x, y, z = p; q = .13 * s; k.add([(x - q, y, z - q), (x + q, y, z - q), (x + q, y, z + q), (x - q, y, z + q), (x, y + .3 * s, z)], [(0, 4, 1), (1, 4, 2), (2, 4, 3), (3, 4, 0)], T, 't', jit=0); k.ball(by(f, OCK, 0xe84a8f, GOLD, GOLD), (x, y + .31 * s, z), .04, 0)
def wall_c(k, f, l=0):
    k.ao = .6
    if f == 4:
        k.box(SOIL, (0, 0, 0), (.5, .9, .5), b=0); k.box(SOD2, (0, .88, 0), (.5, .05, .5), b=0)
        for a, b in [(x, z) for x in (-.21, 0, .21) for z in (-.21, 0, .21) if x or z]: q = 1.08 * k.R(.95, 1.06) if a and b else .96; k.rod(mix(BARK, WOOD, k.R()), (a * 1.18, 0, b * 1.18), (a * 1.18, q, b * 1.18), .115, 5, .92); a and b and k.cone(CUT, (a * 1.18, q - .01, b * 1.18), .104, .15, 5)
    elif f == 5:
        k.box(0x7c8466, (0, 0, 0), (.64, .2, .64), b=.02); k.box(tint(BAM2, .6), (0, .18, 0), (.5, .74, .5), b=0)
        for i in range(4):
            with k.at((0, 0, 0), i * PI / 2): courses(k, ((-.27, .18, .265), (.27, .18, .265), (.27, .94, .265), (-.27, .94, .265)), 1, .14, BAM, BAM2, .01, .02); k.box(0x8a5a32, (0, .42, .275), (.56, .06, .03), b=0); k.box(T, (0, .66, .275), (.5, .16, .03), b=0, m='t')
        [k.rod(TEAKW, (a * .27, 0, b * .27), (a * .27, 1.08, b * .27), .06, 5) for a in (1, -1) for b in (1, -1)]; k.box(TEAKW, (0, .93, 0), (.64, .06, .64), b=0)
    elif f == 6: tier(k, (0, 0, 0), .64, .64, .94, .05, JS, JS2, 4, .3, False); k.box(JADE, (0, .72, 0), (.59, .07, .59), b=0); k.box(JS2, (0, .92, 0), (.64, .07, .64), b=0); [k.box(mix(JS, JS3, k.R()), (a * .22, .97, b * .22), (.17, .18, .17), b=0) for a in (1, -1) for b in (1, -1)]
    else: k.box(QST, (0, 0, 0), (.64, .16, .64), b=.02); bricks(k, (0, .1, 0), .56, .84, .56, BRK, 12, True, (0, 1, 2, 3), False); k.box(QST2, (0, .92, 0), (.66, .07, .66), b=0); [k.box(QST2, (a * .22, .97, b * .22), (.18, .19, .18), b=0) for a in (1, -1) for b in (1, -1)]
    wcap(k, f, (0, .98, 0))
def wall_a(k, f, l=0, x0=0., w=.75):
    """Arm vom Pfosten bis zum Zellenrand (+x)"""
    k.ao = .6; X = x0 + w / 2
    if f == 4:
        k.box(SOIL, (X, 0, 0), (w, .68, .3), b=0); k.box(mix(SOD, SOD2, .5), (X, .66, 0), (w, .07, .3), b=0); n = max(2, round(w / .19))
        for i in range(n):
            x = x0 + w * (i + .5) / n
            for g in (1, -1): q = .9 * k.R(.95, 1.07); k.rod(mix(BARK, WOOD, k.R()), (x, 0, g * .18), (x, q, g * .18), .097, 4, .95); k.cone(CUT, (x, q - .01, g * .18), .09, .12, 4)
        [k.box(T, (X, .4, g * .262), (w * .5, .26, .02), b=0, m='t') for g in (1, -1)]
    elif f == 5:
        k.box(0x7c8466, (X, 0, 0), (w, .18, .5), b=0); k.box(tint(BAM2, .6), (X, .16, 0), (w, .6, .36), b=0)
        for g in (1, -1):
            with k.at((X, 0, 0), 0 if g > 0 else PI): courses(k, ((-w / 2, .17, .2), (w / 2, .17, .2), (w / 2, .78, .2), (-w / 2, .78, .2)), 1, .13, BAM, BAM2, .01, .02, half=False); k.box(T, (0, .52, .21), (w, .12, .025), b=0, m='t'); k.box(0x8a5a32, (0, .3, .21), (w, .045, .025), b=0)
        for g in (1, -1): m = max(2, round(w / .2)); [k.add([(x0 + w * i / m, .74 + k.R(-.03, .02), g * .3), (x0 + w * (i + 1) / m, .74 + k.R(-.03, .02), g * .3), (x0 + w * (i + 1) / m, .98, 0), (x0 + w * i / m, .98, 0)], [(0, 1, 2, 3) if g > 0 else (3, 2, 1, 0)], mix(PALM, PALM2, k.R()), jit=.08) for i in range(m)]; k.add([(x0, .76, g * .28), (x0 + w, .76, g * .28), (x0 + w, .76, 0), (x0, .76, 0)], [(3, 2, 1, 0) if g > 0 else (0, 1, 2, 3)], 0x4a3c20, jit=0)
        k.rod(PALM3, (x0, .98, 0), (x0 + w, .98, 0), .04, 5)
    elif f == 6:
        with k.at((X, 0, 0)): k.add([(-w / 2, 0, -.25), (w / 2, 0, -.25), (w / 2, 0, .25), (-w / 2, 0, .25), (-w / 2, .78, -.2), (w / 2, .78, -.2), (w / 2, .78, .2), (-w / 2, .78, .2)], [(0, 3, 7, 4), (1, 5, 6, 2), (0, 4, 5, 1), (2, 6, 7, 3)], tint(JS, .68)); [courses(k, (((-w / 2, 0, .25), (w / 2, 0, .25), (w / 2, .78, .2), (-w / 2, .78, .2)) if g > 0 else ((w / 2, 0, -.25), (-w / 2, 0, -.25), (-w / 2, .78, -.2), (w / 2, .78, -.2))), 3, .34, JS, JS2) for g in (1, -1)]; k.box(JADE, (0, .62, 0), (w, .06, .455), b=0); k.box(JS2, (0, .76, 0), (w, .06, .5), b=0); n = max(1, round(w / .375)); [(k.box(mix(JS, JS3, k.R()), (-w / 2 + w * (i + .5) / n, .81, g * .19), (.24, .12, .1), b=0), k.box(JS2, (-w / 2 + w * (i + .5) / n, .92, g * .19), (.12, .09, .1), b=0)) for i in range(n) for g in (1, -1)]; [k.box(T, (0, .24, g * .232), (w * .45, .34, .02), (-g * .06, 0, 0), b=0, m='t') for g in (1, -1)]
    else:
        k.box(QST, (X, 0, 0), (w, .16, .5), b=0); k.box(BRK, (X, .1, 0), (w, .68, .42), b=0); k.box(QST2, (X, .76, 0), (w, .06, .5), b=0); n = max(1, round(w / .375)); [k.box(QST2, (x0 + w * (i + .5) / n, .8, g * .2), (.17, .2, .1), b=0) for i in range(n) for g in (1, -1)]; [k.box(mix(BRK, k.pick([BRK2, BRK3]), k.R(.4, 1)), (x0 + w * u, y, g * .212), (.16, .07, .02), b=0) for g in (1, -1) for u, y in ((.2, .24), (.55, .34), (.8, .56), (.3, .5))]; [k.box(T, (X, .3, g * .215), (w * .4, .34, .02), b=0, m='t') for g in (1, -1)]
def gates(k, f, l=0):
    base(k, f, 4.4, 1.4, 11); k.ao = .9
    for s in (1, -1):
        with k.at((s * 1.955, 0, 0)): wall_a(k, f, 0, -.295, .59)
    k.ao = .9
    for s in (1, -1):
        with k.at((s * 1.22, 0, 0)):
            if f == 4:
                k.box(0x4a3524, (0, 0, 0), (.78, 2.1, 1.16), b=0)
                for i in range(4): W, D = (.42, .6) if i % 2 == 0 else (.6, .42); _logs(k, i, W, D, 2.1)
                k.box(SOD, (0, 2.1, 0), (.98, .12, 1.36), b=0); [tuft(k, (k.R(-.4, .4), 2.2, k.R(-.6, .6)), 1.2) for _ in range(4)]; tipi4(k, (0, 2.2, 0), .62, 1.15)
            elif f == 5:
                k.box(0x7c8466, (0, 0, 0), (.92, .3, 1.34), b=.02); cane(k, (0, .28, 0), .84, 1.85, 1.24, BAM, .16); [k.rod(TEAKW, (a * .43, 0, b * .63), (a * .43, 2.3, b * .63), .065, 5) for a in (1, -1) for b in (1, -1)]; k.box(T, (0, 1.22, 0), (.88, .2, 1.28), b=0, m='t'); k.box(TEAKW, (0, 2.1, 0), (1.0, .07, 1.42), b=0); S = palmroof(k, [(.7, 2.32), (.4, 2.72), (.05, 3.1)], 0, 3, .4, 4, 8); [flowercloth(k, S, u, .7, .1, .95, .09, 2) for u in (0, 4, 8, 12)]
            elif f == 6: tier(k, (0, 0, 0), .92, 1.4, 2.1, .08, JS, JS2, 5, .42, False); k.box(JRED, (0, 1.78, 0), (.82, .2, 1.3), b=0); k.box(JADE, (0, 1.98, 0), (.84, .07, 1.32), b=0); k.box(JS2, (0, 2.1, 0), (1.02, .1, 1.44), b=0); [k.box(mix(JS, JS3, k.R()), (a * .38, 2.2, b * .58), (.2, .26, .2), b=0) for a in (1, -1) for b in (1, 0, -1)]; hipz(k, (0, 2.42, 0), .96, .62, ICHU, ICHU2, 2, .3, True, 6); k.box(WOOD, (0, 2.2, 0), (.5, .26, .5), b=0); k.ball(GOLD, (0, 3.1, 0), .08, 0)
            else: bricks(k, (0, 0, 0), .88, 2.15, 1.3, BRK, 26, True, (0, 1, 2, 3)); k.box(QST2, (0, 2.12, 0), (1.02, .12, 1.42), b=0); [k.box(QST2, (a * .4, 2.22, b * .6), (.2, .22, .2), b=0) for a in (1, -1) for b in (1, 0, -1)]; hipz(k, (0, 2.24, 0), .9, .8, SLT, SLT2, 3, .26, True, 7)
            [hangp(k, (0, 1.75 if f != 6 else 1.68, g * .74), .46, 1.0, 0 if g > 0 else PI, f, by(f, OCK, BAM, GOLD, GOLD)) for g in (1, -1)]; f == 7 and [slit(k, (0, .35, g * .655)) for g in (1, -1)]; mast(k, (0, {4: 3.2, 5: 2.98, 6: 2.95, 7: 2.95}[f], 0), {4: .55, 5: .7, 6: .72, 7: .7}[f], .6, .38)
    for z in (1, -1):
        if f == 4: [k.rod(mix(BARK, WOOD, k.R()), (-.86, y, z * .42), (.86, y, z * .42), .11, 6) for y in (1.35, 1.58, 1.81)]; [shield_(k, 4, (x, 1.56, z * .53), .2, 0 if z > 0 else PI) for x in (-.42, .42)]; k.rod(WOOD, (-.95, 2.02, z * .42), (.95, 2.02, z * .42), .05, 5)
        elif f == 5: k.rod(TEAKW, (-.85, 1.35, z * .42), (.85, 1.35, z * .42), .08, 6); k.rod(TEAKW, (-.85, 2.0, z * .42), (.85, 2.0, z * .42), .07, 6); [k.box(BAM, (-.66 + i * .22, 1.35, z * .42), (.09, .65, .07), (0, 0, 0), b=0) for i in range(7)]; garland(k, (-.75, 1.3, z * .5), (.75, 1.3, z * .5), .1, 5); shield_(k, 5, (0, 1.68, z * .5), .24, 0 if z > 0 else PI)
        elif f == 6:
            k.box(JS, (0, 1.25, z * .42), (1.62, .26, .36), b=0); frieze(k, ((-.8, 1.5, z * .61), (.8, 1.5, z * .61), (.8, 1.8, z * .61), (-.8, 1.8, z * .61)) if z > 0 else ((.8, 1.5, z * .61), (-.8, 1.5, z * .61), (-.8, 1.8, z * .61), (.8, 1.8, z * .61)), 5, JRED, JOC, JADE); k.box(JRED, (0, 1.5, z * .42), (1.6, .32, .36), b=0); k.box(JS2, (0, 1.82, z * .42), (1.66, .1, .44), b=0); [k.box(c, (0, 1.92 + y, z * .42), (w, h, .24), b=0) for w, h, y, c in ((1.0, .2, 0, JS), (.66, .18, .2, JADE), (.32, .16, .38, JS2))]; jdisc(k, (0, 2.12, z * .56), .17, 0 if z > 0 else PI); [k.add([(g * .78, 0, z * .5), (g * .78, 1.25, z * .5), (g * .6, 1.25, z * .5)], [(0, 1, 2), (2, 1, 0)], JS3, jit=0) for g in (1, -1)]
        else: k.box(BRK, (0, 1.2, z * .42), (1.6, 1.0, .34), b=0); k.box(QST2, (0, 2.17, z * .42), (1.62, .1, .42), b=0); [k.box(QST2, (x, 2.25, z * .5), (.2, .2, .13), b=0) for x in (-.54, -.18, .18, .54)]; [k.box(QST2, (x, 1.12 + (.06 if x == 0 else 0), z * .6), (.2, .22, .07), (0, 0, -x * .25), b=0) for x in (-.6, -.3, 0, .3, .6)]; shield_(k, 7, (0, 1.75, z * .6), .24, 0 if z > 0 else PI)
    with k.part('door', (0, 0, 0)):
        if f == 4: [(k.rod(mix(WOOD, BARK, k.R()), (x, .03, 0), (x, 1.12, 0), .1, 5), k.cone(CUT, (x, 1.11, 0), .095, .13, 5)) for x in [-.66 + i * .22 for i in range(7)]]; [k.box(WOOD2, (0, y, z * .09), (1.54, .1, .05), b=0) for y in (.25, .8) for z in (1, -1)]; [shield_(k, 4, (0, .6, z * .12), .24, 0 if z > 0 else PI) for z in (1, -1)]
        elif f == 5: [k.rod(mix(BAM, BAM2, k.R()), (x, .04, 0), (x, 1.14 + (i % 2) * .06, 0), .06, 5) for i, x in enumerate([-.7 + i * .2 for i in range(8)])]; [k.box(TEAKW, (0, y, z * .06), (1.54, .08, .04), b=0) for y in (.22, .9) for z in (1, -1)]; [k.box(T, (0, .42, z * .065), (1.5, .34, .03), b=0, m='t') for z in (1, -1)]; [k.add([(0, .46, z * .084), (z * .2, .59, z * .084), (0, .72, z * .084), (-z * .2, .59, z * .084)], [(0, 1, 2, 3)], 0xf6e7a8, jit=0) for z in (1, -1)]
        elif f == 6: k.box(WOOD2, (0, .04, 0), (1.5, 1.14, .09), b=0); [(k.box(BRONZE, (0, y, z * .05), (1.52, .07, .02), b=0)) for y in (.1, 1.06) for z in (1, -1)]; [k.box(c, (0, .24 + i * .2, z * .055), (1.1 - i * .3, .19, .025), b=0, m=m) for z in (1, -1) for i, (c, m) in enumerate(((T, 't'), (JOC, 'v'), (T, 't')))]; [k.box(JOC, (g * .68, .2, z * .05), (.08, .82, .02), b=0) for g in (1, -1) for z in (1, -1)]
        else: [(k.box(IRON, (x, .06, 0), (.055, 1.14, .055), b=0), k.cone(IRON, (x, .07, 0), .04, -.07, 4)) for x in [-.72 + i * .24 for i in range(7)]]; [k.box(IRON, (0, y, 0), (1.54, .055, .06), b=0) for y in (.22, .52, .82, 1.12)]; [shield_(k, 7, (0, .62, z * .05), .22, 0 if z > 0 else PI) for z in (1, -1)]
def _logs(k, i, W, D, h):
    with k.at((0, 0, 0), i * PI / 2): courses(k, ((-W, 0, D - .01), (W, 0, D - .01), (W, h, D - .01), (-W, h, D - .01)), 8, 1.4, BARK, WOOD, .03, .03); [k.rod(mix(BARK, WOOD, k.R()), (-W, 0, D), (-W, h + .05, D), .085, 5)]
def tipi4(k, p, r, h):
    """Kleines Zeltdach für Tortürme"""
    with k.at(p): n = 8; S = rsurf([(r, 0), (r * .12, h * .8)], n); [(skin(k, S, [((i - .5) * TAU / n, 0), ((i + .5) * TAU / n, 0), ((i + .5) * TAU / n, 1), ((i - .5) * TAU / n, 1)], T if i % 2 == 0 else CRM, 't' if i % 2 == 0 else 'v', 0, .02), i % 2 and skin(k, S, [((i - .5) * TAU / n, .02), ((i + .5) * TAU / n, .02), (i * TAU / n, .45)], RUST, 'v', .02)) for i in range(n)]; [k.rod(WOOD, (math.sin(a) * r * .12, h * .76, math.cos(a) * r * .12), (-math.sin(a) * r * .3, h, -math.cos(a) * r * .3), .022, 4, .7) for a in (.4, 2.0, 3.6, 5.2)]
_A = {'barracks': (barracks, 2), 'range': (range_, 2), 'stable': (stable, 2), 'market': (market, 2), 'temple': (temple, 2), 'siege': (siege, 1), 'tower': (tower, 2), 'arms': (arms, 1), 'know': (know, 1), 'store': (store, 1), 'wood': (wood, 1), 'stone': (stone, 1), 'castle': (castle, 1), 'harbor': (harbor, 1)}
def _mk(fn, f, l): return lambda k: fn(k, f, l)
ALL = {f'n{f}_{a}_{l}': _mk(fn, f, l) for f in (4, 5, 6, 7) for a, (fn, n) in _A.items() for l in range(n)} | {f'n{f}_{n}': _mk(fn, f, 0) for f in (4, 5, 6, 7) for n, fn in (('walls_c', wall_c), ('walls_a', wall_a), ('gates', gates))}
