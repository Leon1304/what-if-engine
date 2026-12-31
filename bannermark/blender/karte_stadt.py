# Die letzte Stadt (js/maps_stadt.js): Häuserruinen, Stadtmauer, Kanal, Terrasse, Aquädukt (vs_) und die Wahrzeichen der Viertel samt Palast → karte_stadt.glb. Gezeichnet von js/mapview_stadt.js
# Heller Kalkstein mit Ziegelbändern, verblichener Putz, Dachziegel, Efeu. Vorderseite +z, Zelle 1,5. Löcher in den Wänden sind echt, durch Fenster und offene Dächer sieht man hinein
from common import *
from karten1 import stein, pal, moss, courses
from karten3 import rund, geroell, fenster, DUNKEL
from karten1 import vine as ranke
KALK, ZIE, DACH, LAUB = (0xd9caa8, 0xe8dcc0, 0xbfae8c, 0xcdb890), (0xb5674a, 0xa3553c, 0xc67c5a), (0xb9573a, 0xcd7449, 0x9c4630, 0xc08a5c), (0x567d38, 0x688f42, 0x7c9f4c, 0x446a30)
PUTZ, HOLZ, GRUEN = (0xe6d2a6, 0xd9a679, 0xe9dec8, 0xc99272, 0xd8c08e, 0xb9b89a), 0x6b4c33, 0x6fa892
def mauer(k, x0, x1, t, top, c, holes=(), z=0, y0=-.5, step=.42, rau=.0):
    """Wand entlang x mit echten Öffnungen: holes = [(x, breite, unten, höhe)], top(x) = Oberkante. Jede Spalte ist ein Prisma, Seiten nur, wo man sie sieht"""
    X = {round(x0, 3), round(x1, 3)}
    for h in holes: X |= {round(h[0] - h[1] / 2, 3), round(h[0] + h[1] / 2, 3)}
    B = sorted(X); P = []
    for a, b in zip(B, B[1:]):
        n = max(1, round((b - a) / step)); P += [a + (b - a) * i / n for i in range(n)]
    P.append(x1); S = []
    for a, b in zip(P, P[1:]):
        m = (a + b) / 2; h = next((h for h in holes if abs(m - h[0]) < h[1] / 2), None); T = (top(a), top(b)); S.append([(y0, (h[2], h[2])), (h[2] + h[3], T)] if h and min(T) > h[2] + h[3] + .05 else [(y0, (min(h[2], T[0]), min(h[2], T[1])))] if h else [(y0, T)])
    for i, (a, b) in enumerate(zip(P, P[1:])):
        for y, (p, q) in S[i]:
            if max(p, q) - y < .03: continue
            V = [(a, y, z - t / 2), (b, y, z - t / 2), (b, y, z + t / 2), (a, y, z + t / 2), (a, p, z - t / 2), (b, q, z - t / 2), (b, q, z + t / 2), (a, p, z + t / 2)]; F = [(3, 2, 6, 7), (1, 0, 4, 5), (4, 7, 6, 5)]
            if i == 0 or len(S[i - 1]) != len(S[i]) or abs(S[i - 1][0][1][1] - p) > .02: F.append((0, 3, 7, 4))
            if i == len(S) - 1 or len(S[i + 1]) != len(S[i]) or abs(S[i + 1][0][1][0] - q) > .02: F.append((2, 1, 5, 6))
            if y > 0: F.append((0, 1, 2, 3))
            k.add(V, F, c, light=(2,), jit=.05)
def rahmen(k, x, y, w, h, z, s=1, laden=None, bogen=False):
    """Gewände um eine Öffnung, dazu Fensterläden, die schief in den Angeln hängen"""
    c = KALK[1]; k.box(c, (x, y - .09, z + s * .03), (w + .24, .09, .14), b=0); [k.box(pal(k, KALK), (x + e * (w / 2 + .045), y, z + s * .02), (.09, h, .1), b=0) for e in (1, -1)]
    if bogen: [k.box(pal(k, KALK), (x + math.sin(a) * (w / 2 + .05), y + h - .02 + math.cos(a) * .13, z + s * .03), (.15, .15, .12), (0, 0, -a), b=0) for a in (-1.15, -.6, 0, .6, 1.15)]
    else: k.box(c, (x, y + h, z + s * .03), (w + .26, .11, .13), b=0)
    if laden: [k.box(laden, (x + e * (w * .78 + .06), y + .01, z + s * .07), (w * .46, h * .96, .035), (0, e * k.R(.05, .5) * -s, k.R(-.07, .07)), b=0) for e in (1, -1) if k.R() > .3]
def ecken(k, w, d, h, sides=((1, 1), (-1, 1), (1, -1), (-1, -1)), top=None):
    for sx, sz in sides:
        n = max(1, int(h / .3))
        for i in range(n): e = i % 2; k.box(pal(k, KALK), (sx * (w / 2 - (.12 if e else .06)), i * .3 - .02, sz * (d / 2 - (.06 if e else .12))), (.32 if e else .2, .275, .2 if e else .32), b=0)
def blank(k, x0, x1, y0, y1, z, n, s=1, L=ZIE):
    """Abgeplatzter Putz: darunter kommen Ziegel zum Vorschein"""
    for _ in range(n):
        x, y = k.R(x0, x1), k.R(y0, y1)
        for j in range(3): [stein(k, pal(k, L), x + (i - .5) * .24 + (j % 2) * .1, y + j * .1, z, .2, .08, .025, s, .012) for i in range(2) if k.R() > .25]
def dach(k, w, d, y, h, loch=(), rows=6, cols=9, L=DACH, over=.16, sparren=True):
    """Satteldach, First entlang x. loch = [(u, v, r, seite)] ausgebrochene Stellen (u quer −1..1, v 0 Traufe .. 1 First); darunter liegen Sparren und Latten frei"""
    H, W = d / 2 + over, w / 2 + over * .7; ty = lambda v: y - h * over / (d / 2) + (h + h * over / (d / 2)) * v; tz = lambda v: H * (1 - v)
    k.box(0x4a3728, (0, y - .06, 0), (w - .12, .05, d - .12), b=0)
    for s in (1, -1):
        if sparren: [k.beam(HOLZ, (x, ty(0) - .07, s * tz(0)), (x, ty(1) - .06, 0), .07, .07, 0) for x in [-w / 2 + .08 + (w - .16) * i / 5 for i in range(6)]]
        for j in range(rows):
            for i in range(cols):
                u, v = (i + .5) / cols * 2 - 1, (j + .5) / rows
                if any(q == s and (u - a) ** 2 + ((v - b) * 1.5) ** 2 < r * r * k.R(.7, 1.3) for a, b, r, q in loch): continue
                q = W * 2 / cols; x = u * W + k.R(-.012, .012); a0, a1 = j / rows - .02, (j + 1.18) / rows; a1 = min(1.0, a1); l = k.R(0, .03); f = lambda X, v, e: (X, ty(v) + e, s * tz(v)); V = [f(x - q / 2, a0, .03 + l), f(x, a0, .12 + l), f(x + q / 2, a0, .03 + l), f(x - q * .44, a1, .0), f(x, a1, .07), f(x + q * .44, a1, .0)]
                F = [(0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 1)]; k.add(V, F if s > 0 else [tuple(reversed(g)) for g in F], mix(pal(k, L), 0x8a8a5a, k.R(0, .3)), jit=.09)
    [k.cyl(pal(k, L), (-W + W * 2 * (i + .1) / cols, ty(1) + .02, 0), .09, W * 1.9 / cols, 6, 1, (0, 0, -PI / 2)) for i in range(cols) if not any(b > .7 and abs((i + .5) / cols * 2 - 1 - a) < r for a, b, r, _ in loch)]
def giebel(k, w, d, y, h, c, t=.2):
    for s in (1, -1):
        with k.at((s * (w / 2 - t / 2), y, 0), PI / 2): k.gablewall(c, (0, 0, 0), d, h, t)
def efeu(k, p, w, h, ry=0, n=70):
    """Efeu als dichter Blätterteppich an einer Wand, nach unten breiter"""
    with k.at(p, ry):
        for _ in range(n):
            v = k.R() ** .8; x, y = k.R(-.5, .5) * w * (1.15 - v * .75) + math.sin(v * 5) * .08, v * h; s = k.R(.07, .13); a = k.R(-.5, .5); z = k.R(.015, .07); k.add([(x, y + s, z), (x - s, y, z + .035), (x + a * .05, y - s, z + .06), (x + s, y, z + .035)], [(0, 1, 2, 3)], mix(k.pick(LAUB), 0x9ab85a, k.R(0, .35)))
def busch(k, p, r=.3, n=3):
    """Strauch: dunkler Kern, darüber einzelne Blätter. Bäume setzt mapview_stadt.js aus dem Wald der Landschaft dazu"""
    for i in range(n):
        q, h, e = r * k.R(.55, .8), r * k.R(.5, .72), (p[0] + k.R(-.7, .7) * r, p[1] + r * k.R(.3, .6), p[2] + k.R(-.7, .7) * r); k.blob(tint(LAUB[3], .8), e, (q * .86, h * .86, q * .86), 1, .15)
        for _ in range(22): a, v = k.R(0, TAU), k.R(-.15, 1); w = math.sqrt(1 - v * v); l = k.R(.07, .12); o = (e[0] + math.cos(a) * w * q, e[1] + v * h, e[2] + math.sin(a) * w * q); t = (-math.sin(a) * l * .6, 0, math.cos(a) * l * .6); u = (math.cos(a) * l * (.4 + v), l * (1 - v * .8), math.sin(a) * l * (.4 + v)); k.add([(o[0] - u[0] * .5, o[1] - u[1] * .5, o[2] - u[2] * .5), tuple(o[g] + t[g] for g in range(3)), tuple(o[g] + u[g] for g in range(3)), tuple(o[g] - t[g] for g in range(3))], [(0, 1, 2, 3), (3, 2, 1, 0)], mix(k.pick(LAUB), 0x9ab85a, k.R(0, .3)))
def saeule(k, p, h, r=.12, c=None, hat=True):
    c = c or KALK[1]
    with k.at(p): k.box(pal(k, KALK), (0, 0, 0), (r * 2.9, .1, r * 2.9), b=.015); k.cyl(c, (0, .1, 0), r * 1.2, .06, 10); k.cyl(c, (0, .15, 0), r, h - .15 - (.16 if hat else 0), 10, .88); [k.box(tint(c, .8), (math.sin(a) * r * .93, .22, math.cos(a) * r * .93), (.025, h * .72, .02), (0, a, 0), b=0) for a in (.4, 1.4, 2.5, 3.6, 4.6, 5.7)]; hat and (k.cyl(c, (0, h - .17, 0), r * .9, .1, 8, 1.4), k.box(c, (0, h - .08, 0), (r * 2.8, .09, r * 2.8), b=.012))
def balken(k, w, d, y, n=4): [k.beam(HOLZ, (-w / 2 + .1 + (w - .2) * (i + .5) / n, y + k.R(-.03, .03), -d / 2 + .1), (-w / 2 + .1 + (w - .2) * (i + .5) / n + k.R(-.06, .06), y - (k.R(.5, .9) if i % 3 == 1 else 0), d / 2 - .1 - (d * .4 if i % 3 == 1 else 0)), .1, .1, 0) for i in range(n)]
def boden(k, w, d, y=.02):
    k.box(0x9c8a68, (0, -.4, 0), (w, .4 + y, d), b=0); [k.box(pal(k, KALK), (k.R(-.42, .42) * w, y, k.R(-.42, .42) * d), (k.R(.25, .45), .03, k.R(.25, .4)), (0, k.R(-.2, .2), 0), b=0) for _ in range(6)]
def sockel(k, w, d): k.box(pal(k, KALK), (0, -.6, 0), (w + .1, .78, d + .1), b=0)
# ---------- Häuser: groß 3,7 × 3,5, klein 2,5 × 2,6. Ursprung in der Mitte, Tür nach +z ----------
def huelle(k, w, d, h, c, tops, vorn=(), hinten=(), seite=(), t=.2, laden=None):
    """Vier Wände: tops = Oberkanten (vorn, hinten, links, rechts) als Zahl oder Funktion"""
    f = [(q if callable(q) else (lambda x, q=q: q)) for q in tops]; mauer(k, -w / 2, w / 2, t, f[0], c, vorn, d / 2 - t / 2); mauer(k, -w / 2, w / 2, t, f[1], c, hinten, -d / 2 + t / 2)
    for s, g in ((-1, f[2]), (1, f[3])):
        with k.at((s * (w / 2 - t / 2), 0, 0), PI / 2): mauer(k, -d / 2 + t, d / 2 - t, t, g, c, seite)
    for x, b, y, H in vorn: rahmen(k, x, y, b, H, d / 2, 1, laden if y > .1 else None, y < .1) if f[0](x) > y + H else None
    for x, b, y, H in hinten: rahmen(k, x, y, b, H, -d / 2, -1, laden) if f[1](x) > y + H else None
    for s, g in ((-1, f[2]), (1, f[3])):
        with k.at((s * w / 2, 0, 0), s * PI / 2): [rahmen(k, -s * x if s < 0 else -x, y, b, H, 0, 1, laden) for x, b, y, H in seite if g(x) > y + H]
def fen(k, p, w, h, ry=0):
    with k.at(p, ry): k.box(DUNKEL, (0, 0, 0), (w, h - w * .3, .04), b=0); k.cyl(DUNKEL, (0, h - w * .3, -.02), w / 2, .04, 8, 1, (PI / 2, 0, 0)); [k.box(KALK[1], (s * (w / 2 + .035), 0, .02), (.07, h - w * .2, .08), b=0) for s in (1, -1)]; k.box(KALK[1], (0, -.08, .04), (w + .2, .08, .13), b=0); [k.box(pal(k, KALK), (math.sin(a) * w * .6, h - w * .36 + math.cos(a) * w * .6, .02), (.12, .1, .08), (0, 0, -a), b=0) for a in (-1.0, 0, 1.0)]
def zacken(h, a, f=3., ph=0.): return lambda x: h - a * abs(math.sin(x * f + ph)) - a * .5 * abs(math.sin(x * f * 2.7 + ph * 2))
def tuer(k, x, z, c=0x5f7f86, w=.5, h=.86): k.box(DUNKEL, (x, 0, z - .1), (w, h, .04), b=0); k.box(c, (x - w * .2, 0, z + .02), (w * .62, h * .97, .05), (0, -.5, .03), b=.01); [k.box(IRON, (x - w * .2, y, z + .06), (w * .5, .04, .02), (0, -.5, .03), b=0) for y in (.18, .62)]; k.box(KALK[1], (x, -.05, z + .16), (w + .3, .1, .34), b=.02)
def schutt(k, w, d, n=7, r=.24, y=.0):
    for _ in range(n): k.rock(pal(k, KALK + ZIE), (k.R(-.5, .5) * w, y, k.R(-.5, .5) * d), k.R(.5, 1) * r, 8)
def h_dach(k):                                                          # Bürgerhaus: Dach mit großem Loch, Balkon, Efeu bis zum First
    k.ao = 1.1; w, d, h, c = 3.6, 3.3, 2.05, PUTZ[0]; sockel(k, w, d); V = [(-1.0, .5, 0, .86), (.25, .42, .3, .5), (1.2, .42, .3, .5), (-1.0, .4, 1.28, .5), (0, .4, 1.28, .5), (1.1, .4, 1.28, .5)]; huelle(k, w, d, h, c, (h, h, h, h), V, [(-.9, .4, 1.25, .5), (.8, .4, 1.25, .5)], [(0, .4, 1.25, .5)], laden=0x5f8a8a); giebel(k, w, d, h, .95, c); k.box(KALK[1], (0, 1.06, d / 2 + .01), (w + .06, .09, .1), b=0)
    k.box(DUNKEL, (0, .02, 0), (w - .4, 1.9, d - .42), b=0); dach(k, w, d, h, .95, [(.35, .55, .42, 1), (-.8, .1, .25, 1), (-.4, .6, .3, -1)]); tuer(k, -1.0, d / 2 - .1); ecken(k, w, d, h); blank(k, -.4, 1.5, .2, 1.7, d / 2, 4); blank(k, -1.5, 1.5, .2, 1.7, -d / 2, 3, -1)
    k.box(HOLZ, (.55, 1.14, d / 2 + .2), (1.7, .06, .4), b=0); [k.box(HOLZ, (x, 1.2, d / 2 + .37), (.05, .34, .05), b=0) for x in (-.27, .0, .28, .55, .82, 1.1, 1.37)]; k.box(HOLZ, (.55, 1.52, d / 2 + .37), (1.72, .05, .07), b=0); efeu(k, (w / 2 + .01, 0, .5), 1.7, 2.6, PI / 2, 80); efeu(k, (1.45, 0, d / 2), .8, 2.0, 0, 45); chimney(k, (-1.1, 2.4, -.6), .8, 0xb5674a); busch(k, (1.55, 0, d / 2 + .1), .22, 2)
def h_offen(k):                                                         # Ohne Dach: Mauern mit Zacken, Deckenbalken hängen, drinnen wächst ein Baum
    k.ao = 1.1; w, d, c = 3.6, 3.3, PUTZ[2]; sockel(k, w, d); boden(k, w - .2, d - .2); V = [(-1.05, .42, .3, .5), (.05, .54, 0, .9), (1.1, .42, .3, .5), (-1.05, .4, 1.3, .5), (.05, .4, 1.3, .5)]; huelle(k, w, d, 2, c, (lambda x: 2.25 - .5 * abs(math.sin(x * 3)) - max(0, x - .45) * 1.05, zacken(2.3, .35, 2.4, 1), zacken(2.0, .45, 2.2, .4), zacken(1.2, .5, 2.6, 0)), V, [(-.8, .4, 1.2, .5), (.8, .4, 1.2, .5), (0, .4, .3, .5)], [(.2, .42, .35, .5)], laden=0x9a5a3c)
    balken(k, w - .2, d - .2, 1.12, 5); k.box(KALK[1], (-.75, 1.06, d / 2 + .01), (2.1, .09, .1), b=0); schutt(k, w * .7, d * .7, 9, .3); schutt(k, w * .8, .3, 4, .15, 0); ecken(k, w, d, 1.5, ((-1, 1), (-1, -1))); ecken(k, w, d, .9, ((1, 1), (1, -1))); blank(k, -1.5, .8, .2, 1.6, d / 2, 5); blank(k, -1.5, 1.5, .2, 1.6, -d / 2, 3, -1); efeu(k, (-w / 2, 0, .3), 1.9, 1.9, -PI / 2, 75); efeu(k, (-1.5, 0, d / 2), .7, 2.0, 0, 40); [busch(k, p, .26, 2) for p in ((1.2, .1, .8), (-1.1, .1, -.8), (1.6, 0, 1.7))]
def h_halb(k):                                                          # Eine Hälfte steht mit Dachrest, die andere ist in sich zusammengefallen
    k.ao = 1.1; w, d, c = 3.6, 3.3, PUTZ[1]; sockel(k, w, d); boden(k, w - .2, d - .2); V = [(-1.2, .42, .3, .5), (-.35, .5, 0, .86), (-1.2, .42, 1.3, .5), (-.35, .42, 1.3, .5)]; f = lambda x: 2.1 if x < 0 else max(.35, 2.05 - x * 1.7 + .2 * math.sin(x * 9)); huelle(k, w, d, 2, c, (f, lambda x: f(x) + (.1 if x > 0 else 0), 2.1, zacken(.55, .3, 3)), V, [(-1.0, .4, 1.25, .5)], [(0, .42, 1.25, .5)], laden=0x6a7f9a)
    with k.at((-1.0, 0, 0)): dach(k, 1.5, d, 2.1, .9, [(.95, .5, .5, 1), (.95, .4, .55, -1)], 6, 4)
    with k.at((-w / 2 + .1, 2.1, 0), PI / 2): k.gablewall(c, (0, 0, 0), d, .9, .2)
    tuer(k, -.35, d / 2 - .1, 0x8a4a3a); [k.beam(HOLZ, (-.2 + i * .25, 2.05 - i * .1, z), (1.2 + i * .1, .25, z + k.R(-.3, .3)), .1, .1, 0) for i, z in enumerate((-1.1, -.4, .3, 1.0))]; [k.rock(pal(k, KALK + ZIE + DACH), (1.0 + k.R(-.7, .6), .05 + k.R(0, .3), k.R(-1.3, 1.3)), k.R(.2, .42), 9) for _ in range(15)]; [k.box(pal(k, DACH), (k.R(.3, 1.6), k.R(.35, .5), k.R(-1.2, 1.2)), (.28, .05, .24), (k.R(-.5, .5), k.R(0, 3), k.R(-.5, .5)), b=0) for _ in range(9)]; ecken(k, w, d, 2.0, ((-1, 1), (-1, -1))); efeu(k, (-w / 2, 0, -.2), 2.0, 2.2, -PI / 2, 80); blank(k, -1.6, .2, .2, 1.8, d / 2, 4); [busch(k, p, .3, 3) for p in ((.9, .35, .4), (1.4, .1, -.9), (.5, .2, -.9))]
def h_arkade(k):                                                        # Ladenhaus: unten ein Bogengang mit Tuch und Waren, oben zwei Fensterreihen, flaches Dach voller Grün
    k.ao = 1.1; w, d, c = 3.6, 3.3, PUTZ[4]; sockel(k, w, d); k.box(DUNKEL, (0, .02, -.3), (w - .4, 2.6, d - .9), b=0); mauer(k, -w / 2, w / 2, .24, lambda x: 1.12, KALK[0], [(-1.15, .82, 0, .78), (0, .82, 0, .78), (1.15, .82, 0, .78)], d / 2 - .12)
    for x in (-1.15, 0, 1.15): [k.box(pal(k, KALK), (x + math.sin(a) * .46, .74 + math.cos(a) * .26, d / 2 + .02), (.2, .2, .1), (0, 0, -a), b=0) for a in (-1.35, -.8, -.27, .27, .8, 1.35)]
    [saeule(k, (x, 0, d / 2 + .1), 1.02, .09) for x in (-1.72, -.575, .575, 1.72)]; k.box(c, (0, 1.1, 0), (w, 1.7, d), b=0); k.box(KALK[1], (0, 1.08, 0), (w + .16, .12, d + .16), b=.02); k.box(KALK[1], (0, 2.76, 0), (w + .2, .13, d + .2), b=.02); [k.box(pal(k, KALK), (0 if a % 2 == 0 else (1 if a == 1 else -1) * w / 2, 2.87, (1 if a == 0 else -1) * d / 2 if a % 2 == 0 else 0), (w + .1, k.R(.18, .3), .16) if a % 2 == 0 else (.16, k.R(.15, .3), d), b=.02) for a in range(4)]
    for x in (-1.15, 0, 1.15):
        for y in (1.42, 2.12): [fen(k, (x, y, s * (d / 2 + .01)), .26, .46, 0 if s > 0 else PI) for s in (1, -1)]
    [fen(k, (s * (w / 2 + .01), 1.6, z), .28, .55, s * PI / 2) for s in (1, -1) for z in (-.8, .6)]; awn(k, (-1.15, .98, d / 2 + .05), .95, .5, .2, 4, 0xb5533c, 0xe3d3b0, 0, 'v'); [busch(k, (k.R(-1.4, 1.4), 2.86, k.R(-1.2, 1.2)), .32, 2) for _ in range(5)]; efeu(k, (.6, .9, d / 2), 1.2, 1.9, 0, 60); k.box(DUNKEL, (-.75, 2.85, .4), (.7, .06, .6), b=0); [k.box(HOLZ, (-.75 + i * .22, 2.88, .4), (.07, .05, .7), (0, k.R(-.2, .2), 0), b=0) for i in (-1, 0, 1)]; schutt(k, 2.6, 2.4, 7, .16, 2.86); [k.box(pal(k, KALK), (-1.35 + i * .5, 2.86, -.3 + j * .5), (.46, .04, .46), b=0) for i in range(6) for j in range(4) if k.R() > .5]; efeu(k, (-w / 2, 0, 0), 2.0, 2.4, -PI / 2, 70); jar(k, (.45, 0, d / 2 + .3), 1.2); barrel(k, (1.5, 0, d / 2 + .3), .8); crate(k, (-.3, 0, d / 2 + .28), .24, .3); blank(k, -1.5, 1.5, 1.3, 2.4, -d / 2, 5, -1); blank(k, -1.4, 1.4, 1.3, 2.4, d / 2, 2)
def h_villa(k):                                                         # Stadtpalais: Säulenvorbau, Giebel, Walmdach mit Löchern, Statue auf dem Dach
    k.ao = 1.2; w, d, c, h = 3.6, 3.2, PUTZ[2], 2.2; sockel(k, w, d); V = [(-1.25, .4, .35, .6), (0, .6, 0, 1.05), (1.25, .4, .35, .6), (-1.25, .4, 1.4, .5), (1.25, .4, 1.4, .5)]; huelle(k, w, d, h, c, (h,) * 4, V, [(-1.0, .4, 1.3, .55), (0, .4, 1.3, .55), (1.0, .4, 1.3, .55)], [(-.6, .4, 1.3, .55), (.6, .4, 1.3, .55)]); k.box(DUNKEL, (0, .02, 0), (w - .4, 2.1, d - .42), b=0); k.box(KALK[1], (0, h - .02, 0), (w + .3, .14, d + .3), b=.02)
    with k.at((0, 0, -.1)): dach(k, w, d, h + .1, .75, [(-.45, .5, .4, 1), (.7, .75, .3, 1), (.2, .4, .45, -1)], 5, 9)
    giebel(k, w, d, h + .1, .72, c); [saeule(k, (x, .1, d / 2 + .34), 1.72, .13) for x in (-.78, .78, -.27, .27)]; k.box(KALK[1], (0, 1.8, d / 2 + .2), (1.95, .17, .62), b=.02); k.box(KALK[2], (0, -.1, d / 2 + .3), (2.1, .2, .75), b=.02); steps(k, (0, 0, d / 2 + .72), 1.5, 2, KALK[0], 0, .13, .06)
    k.gablewall(KALK[0], (0, 1.97, d / 2 + .24), 1.95, .55, .46); k.cyl(KALK[1], (0, 2.14, d / 2 + .47), .13, .05, 10, 1, (PI / 2, 0, 0)); ecken(k, w, d, 2.1); efeu(k, (1.4, 0, d / 2), 1.0, 2.2, 0, 60); efeu(k, (-w / 2, 0, .4), 1.7, 2.1, -PI / 2, 65); ranke(k, (-.78, 1.8, d / 2 + .5), 1.3, 0, 6); blank(k, -1.6, 1.6, .2, 1.8, -d / 2, 4, -1); busch(k, (-1.55, 0, d / 2 + .15), .25, 2); tuer(k, 0, d / 2 - .1, 0x7a4632, .6, 1.02)
def h_grund(k):                                                         # Nur noch Grundmauern: Mosaikboden, zwei Säulenstümpfe, Garten darin
    k.ao = .8; w, d, c = 3.6, 3.3, KALK[2]; sockel(k, w, d); boden(k, w - .2, d - .2); huelle(k, w, d, 1, c, (zacken(.85, .4, 2.3), zacken(1.35, .7, 1.7, 1), zacken(1.0, .45, 2.1, 2), zacken(.7, .4, 2.6)), [(-.6, .6, 0, 2)]); mauer(k, -.2, 1.6, .18, zacken(.8, .5, 2.6), pal(k, KALK), (), -.2)
    for i in range(6):
        for j in range(6): k.box((0x4f7f8c, 0xd9caa8, 0xb5674a)[(i + j) % 3 if max(abs(i - 2.5), abs(j - 2.5)) > 1.6 else (i * j) % 3], (-1.45 + i * .24, .02, .1 + j * .22), (.22, .035, .2), b=0) if k.R() > .16 else None
    [stein(k, pal(k, KALK), -1.6 + i * .37, j * .22, s * d / 2, .34, .2, .04, s, .02) for i in range(9) for j in range(2) for s in (1, -1) if k.R() > .35 and not (s > 0 and 1 < i < 5)]; saeule(k, (.4, 0, 1.0), .8, .15, None, False); saeule(k, (1.3, 0, 1.0), 1.5, .15); k.cyl(KALK[1], (.9, .15, .4), .14, .9, 10, 1, (PI / 2, 0, 1.1)); schutt(k, w * .8, d * .8, 9, .24); [busch(k, p, .27, 3) for p in ((-1.2, 0, -.9), (-.3, 0, -1.1), (1.5, 0, .5))]; [flower(k, (k.R(-.2, 1.5), .02, k.R(-1.3, 0)), None, .2) for _ in range(8)]; efeu(k, (.2, 0, -d / 2), 2.4, 1.1, PI, 60)
def h_turm(k):                                                          # Geschlechterturm, schmal und hoch, Krone ausgebrochen
    k.ao = 1.1; w, d, c, h = 2.35, 2.35, KALK[0], 4.3; sockel(k, w, d); huelle(k, w, d, h, c, (lambda x: h - .3 * abs(math.sin(x * 5)) - max(0, x) * .75, zacken(h, .35, 3, 1), zacken(h + .1, .3, 4), zacken(h - .6, .5, 3)), [(-.4, .5, 0, .9), (.5, .3, 1.6, .55), (-.3, .3, 2.7, .55)], [(0, .3, 1.5, .5), (0, .3, 2.7, .5)], [(0, .3, 2.1, .5)]); k.box(DUNKEL, (0, .02, 0), (w - .42, 3.0, d - .42), b=0); balken(k, w - .2, d - .2, 3.4, 4)
    for a in range(4):
        with k.at((0, 0, 0), a * PI / 2):
            for y in (1.2, 2.4, 3.55): k.box(ZIE[y > 2], (0, y, d / 2 + .005), (w + .03, .13, .05), b=0); k.box(ZIE[0], (0, y + .18, d / 2 + .003), (w + .02, .05, .04), b=0)
            [stein(k, pal(k, KALK), k.R(-.8, .8), k.R(.1, 3.3), d / 2, k.R(.3, .5), .2, .045, 1, .025) for _ in range(11)]
    ecken(k, w, d, 3.5); tuer(k, -.4, d / 2 - .1, 0x5a6f4a); efeu(k, (w / 2, 0, 0), 1.7, 3.1, PI / 2, 110); efeu(k, (.8, 0, d / 2), .8, 2.3, 0, 45); schutt(k, 1.6, 1.4, 4, .2, 3.3); busch(k, (.4, 3.45, .2), .3, 3)
def h_kate(k):                                                          # Kleines Haus mit Ziegeldach, eine Ecke fehlt
    k.ao = 1.; w, d, c, h = 2.4, 2.4, PUTZ[3], 1.35; sockel(k, w, d); huelle(k, w, d, h, c, (h,) * 4, [(-.55, .5, 0, .84), (.5, .42, .4, .48)], [(0, .4, .5, .45)], [(0, .4, .5, .45)], laden=0x5f7f5a); k.box(DUNKEL, (0, .02, 0), (w - .4, 1.25, d - .42), b=0); giebel(k, w, d, h, .85, c); dach(k, w, d, h, .85, [(.75, .15, .5, 1), (-.3, .7, .28, 1), (-.6, .4, .4, -1)], 6, 7); tuer(k, -.55, d / 2 - .1, 0x6a5a80); ecken(k, w, d, 1.3); chimney(k, (.6, 1.65, -.4), .7, 0xa3553c); efeu(k, (-w / 2, 0, 0), 1.6, 1.9, -PI / 2, 65); efeu(k, (1.0, 0, d / 2), .6, 1.3, 0, 30); blank(k, -.2, 1.0, .2, 1.0, d / 2, 3); busch(k, (1.05, 0, d / 2 + .1), .2, 2); bench(k, (.5, 0, d / 2 + .16), 0, .5)
def h_stumpf(k):                                                        # Kleine Ruine: zwei Wände, Bogenfenster gegen den Himmel, Schutt und Busch
    k.ao = 1.; w, d, c = 2.4, 2.4, PUTZ[5]; sockel(k, w, d); boden(k, w - .2, d - .2); huelle(k, w, d, 2, c, (zacken(.95, .5, 3), lambda x: 2.3 - .7 * abs(x + .1), lambda x: 1.6 + x * .7 * -1 - .2 * abs(math.sin(x * 6)), zacken(.7, .4, 3)), [(-.4, .55, 0, 2)], [(0, .6, .95, .7)], [(.1, .4, .4, .5)]); rahmen(k, 0, .95, .6, .7, -d / 2 + .2, 1, None, True); [stein(k, pal(k, ZIE + KALK), k.R(-1, 1), k.R(.1, 1.1), -d / 2 + .2, .3, .14, .04, 1, .02) for _ in range(9)]; schutt(k, w * .7, d * .7, 9, .3); [k.box(pal(k, DACH), (k.R(-.9, .9), .1 + k.R(0, .1), k.R(-.8, .9)), (.26, .05, .22), (k.R(-.4, .4), k.R(0, 3), k.R(-.4, .4)), b=0) for _ in range(8)]; [k.beam(HOLZ, (a, 1.4, -.9), (b, .1, .7), .09, .09, 0) for a, b in ((-.7, -.3), (.3, .75))]; efeu(k, (0, 0, -d / 2), 1.7, 2.0, PI, 70); ecken(k, w, d, 1.2, ((-1, -1), (1, -1))); [busch(k, p, .3, 3) for p in ((.8, .05, .7), (-.85, .05, -.7))]
def h_garten(k):                                                        # Hinterhof, längst ein Wäldchen: niedrige Mauer, Baum, Brunnenrest, Blumen
    k.ao = .8; w, d, c = 2.4, 2.4, KALK[3]; sockel(k, w, d); k.box(0x7d8a4c, (0, -.3, 0), (w - .3, .34, d - .3), b=0); huelle(k, w, d, .7, c, (zacken(.6, .25, 3), zacken(.75, .3, 2.2), zacken(.6, .3, 3, 1), zacken(.7, .4, 2.5)), [(.1, .6, 0, 2)]); [busch(k, p, .3, 3) for p in ((.7, .05, -.7), (.8, .05, .5), (-.8, .05, .8))]; [flower(k, (k.R(-1, 1), .04, k.R(-1, 1)), None, .22) for _ in range(10)]; k.cyl(KALK[1], (.45, 0, .1), .36, .3, 10); k.cyl(0x4f7f8c, (.45, .27, .1), .27, .05, 10); efeu(k, (-w / 2, 0, 0), 1.8, .75, -PI / 2, 40); [tuft(k, (k.R(-1, 1), .04, k.R(-1, 1)), 1.) for _ in range(5)]
def rest(v):
    def f(k):                                                           # Überwucherte Trümmer auf einer Zelle, 1,5 × 1,5
        k.ao = .7; k.box(0x8d8560, (0, -.4, 0), (1.46, .46, 1.46), b=0); schutt(k, 1.1, 1.1, 7, .3)
        if v == 0: mauer(k, -.7, .7, .22, zacken(1.15, .5, 3), PUTZ[4], [(0, .34, .35, .45)], -.35); busch(k, (.4, .05, .3), .36, 3); efeu(k, (-.4, 0, -.23), .7, .9, 0, 30)
        if v == 1: busch(k, (.45, .05, .4), .26, 2)
        if v == 2: busch(k, (-.2, .1, -.1), .5, 5); saeule(k, (.4, 0, .4), .9, .13, None, False); k.cyl(KALK[1], (-.1, .17, .5), .13, .7, 10, 1, (PI / 2, 0, 1.3)); [flower(k, (k.R(-.6, .6), .05, k.R(-.6, .6)), None, .2) for _ in range(4)]
        if v == 3: [k.box(pal(k, KALK + ZIE), (k.R(-.4, .4), .02 + i * .16, k.R(-.4, .4)), (k.R(.3, .55), .24, k.R(.25, .45)), (k.R(-.25, .25), k.R(0, 3), k.R(-.25, .25)), b=.025) for i in range(5)]; k.beam(HOLZ, (-.6, .05, .5), (.5, .95, -.3), .11, .11, 0); busch(k, (-.45, .05, -.45), .3, 3); [tuft(k, (k.R(-.6, .6), .06, k.R(-.6, .6)), 1.1) for _ in range(3)]
    return f
# ---------- Stadtmauer: Quader mit roten Ziegelbändern, 1,6 lang, 1,75 tief, 3,4 hoch, +z zeigt nach außen ----------
def baender(k, x0, x1, z, y, s): [k.box(ZIE[i], ((x0 + x1) / 2, y + i * .085, z + s * .01), (x1 - x0, .07, .09), b=0) for i in range(2)]
def wall(v):
    def f(k):
        k.ao = 1.1; H = (3.3, 2.5, 3.3)[v]; t = (lambda x: 2.65 - .6 * abs(math.sin(x * 2.4 + .7))) if v == 1 else None; k.box(tint(KALK[2], .85), (0, -.6, 0), (1.62, H * (.72 if v == 1 else 1) + .58, 1.5), b=0); courses(k, -.81, .81, H, 1.75, 0, KALK, t, .33, .4, .66); [k.box(pal(k, KALK), (0, -.2, s * .86), (1.62, .42, .3), b=.03) for s in (1, -1)]; [baender(k, -.81, .81, s * .87, y, s) for s in (1, -1) for y in (1.0, 2.05) if v != 1 or y < 2]
        if v != 1: k.box(KALK[1], (0, H, 0), (1.62, .13, 1.9), b=.02); [k.box(pal(k, KALK), (x, H + .12, .8), (.52, .58, .26), b=.03) for x in ((-.4, .42) if v == 0 else (-.4,))]; k.box(ZIE[0], (0, H + .13, -.85), (1.6, .12, .14), b=0); [k.box(pal(k, KALK), (-.6 + i * .4, H + .12, -.02), (.37, .04, 1.3), b=0) for i in range(4)]
        else: geroell(k, [(0, 1.95, 0, .5)], KALK, 9); busch(k, (.2, 2.05, .1), .34, 3); efeu(k, (0, .1, .9), 1.5, 2.2, 0, 85); efeu(k, (.2, .1, -.9), 1.3, 1.9, PI, 55)
        if v == 2: k.box(DUNKEL, (0, 1.35, .9), (.1, .55, .06), b=0); k.box(KALK[1], (0, 1.92, .92), (.36, .1, .1), b=.015); efeu(k, (-.4, 0, .9), .7, 2.6, 0, 50); k.box(KALK[3], (.62, H + .12, .8), (.24, .2, .26), b=.02)
        [tuft(k, (k.R(-.7, .7), -.02, s * 1.05), 1.) for s in (1, -1)]
    return f
def wall_end(k):                                                        # Abgebrochenes Mauerende, fällt nach +x zur Öffnung ab
    k.ao = 1.; t = lambda x: 2.9 - 1.9 * max(0, (x + .8) / 1.6) ** 1.2 - .2 * abs(math.sin(x * 7)); [k.box(tint(KALK[2], .85), (-.6 + i * .4, -.6, 0), (.4, t(-.6 + i * .4) + .35, 1.45), b=0) for i in range(4)]; courses(k, -.81, .81, 3.0, 1.75, 0, KALK, t, .33, .4, .66); [baender(k, -.81, .55, s * .87, 1.0, s) for s in (1, -1)]; [k.rock(pal(k, KALK), (k.R(.45, .9), -.02, k.R(-.7, .7)), k.R(.2, .36), 9) for _ in range(6)]; busch(k, (.2, 1.7, 0), .3, 3); efeu(k, (-.3, 0, .9), 1.0, 2.3, 0, 60); efeu(k, (-.3, 0, -.9), .9, 2.0, PI, 40)
def turm(v):
    def f(k):                                                           # Achteckiger Mauerturm, Halbmesser 1,45, mit Ziegelbändern. v 0 Zinnen und Dachrest · 1 von oben bis unten aufgerissen
        k.ao = 1.3; H, r = (5.0, 4.0)[v], 1.42
        for i in range(8):
            a = (i + .5) / 8 * TAU
            if v and i in (0, 1): continue
            top = H - (.0 if not v else (1.5, 1.5, 1.2, .4, 0, .3, .9, 1.5)[i])
            with k.at((0, 0, 0), a):
                q = r * math.tan(PI / 8) * 2; mauer(k, -q / 2, q / 2, .34, (lambda x: top) if not v else (lambda x: top - .35 * abs(math.sin(x * 5 + i))), pal(k, KALK), [(0, .16, 2.6, .6)] if i % 2 == 0 and top > 3.4 else (), r - .17)
                for j in range(int(top / .36)): [stein(k, pal(k, KALK), (e - .5) * q * .5 + (.12 if j % 2 else -.06), j * .36, r, q * .46, .33, .06, 1, .03) for e in (0, 1) if k.R() > .22]
                for y in (1.0, 2.05, 3.4): y < top - .4 and [k.box(ZIE[b], (0, y + b * .085, r + .035), (q + .06, .07, .09), b=0) for b in (0, 1)]
                if not v: k.box(KALK[1], (0, H, r - .1), (q + .22, .15, .5), b=.02); k.box(pal(k, KALK), (0, H + .15, r + .02), (.5, .5, .24), b=.03) if i != 5 else None; [k.box(KALK[2], (x, H - .26, r + .08), (.13, .26, .24), b=.015) for x in (-.3, .3)]
        k.cyl(0x8d7f62, (0, -.5, 0), 1.2, .56 if v else H + .3, 8, 1, ph=PI / 8)
        if v: [k.rock(pal(k, KALK + ZIE), (math.sin(a) * q, k.R(-.05, .5), math.cos(a) * q), k.R(.25, .5), 9) for a, q in [(k.R(-.2, 1.7), k.R(.1, 1.45)) for _ in range(13)]]; busch(k, (-.3, .5, -.2), .5, 5); [efeu(k, (math.sin(a) * 1.45, 0, math.cos(a) * 1.45), 1.0, 2.6, a, 50) for a in (2.7, 3.6)]
        else: conic(k, DACH[0], DACH[2], (0, H + .5, 0), .95, .95, 10, 4); k.cyl(HOLZ, (0, H + .1, 0), .7, .45, 8); [k.box(DUNKEL, (math.sin(a) * .7, H + .2, math.cos(a) * .7), (.22, .3, .03), (0, a, 0), b=0) for a in (0, PI / 2, PI, -PI / 2)]; efeu(k, (0, 0, 1.45), 1.1, 3.2, 0, 80); efeu(k, (-1.05, 0, -1.05), 1.0, 2.4, -2.36, 45)
        k.cyl(pal(k, KALK), (0, -.3, 0), r * 1.17, .5, 8, .96, ph=PI / 8); [tuft(k, (math.sin(a) * 1.7, 0, math.cos(a) * 1.7), 1.) for a in (.5, 2, 3.5, 5)]
    return f
def tor(k):                                                             # Triumphtor über der Prachtstraße: lichte Weite 7,3, Bogen 4,1 hoch, Attika mit Inschrift und Viergespann-Rest
    k.ao = 1.6; R, n = 3.72, 21; sp, hh = 1.55, 2.5
    for s in (1, -1):
        with k.at((s * 4.35, 0, 0)):
            k.box(tint(KALK[2], .85), (0, -.6, 0), (1.05, 6.0, 1.75), b=0); courses(k, -.6, .6, 5.3, 2.1, 0, KALK, None, .33, .4, .62)
            for z in (1, -1): saeule(k, (0, 0, z * 1.32), 4.1, .2); k.box(KALK[1], (0, 4.1, z * 1.2), (.75, .24, .6), b=.03); k.box(KALK[2], (0, -.2, z * 1.3), (.8, .3, .7), b=.03); [k.box(KALK[1], (0, 2.0 - .02, z * 1.0), (.9, .12, .25), b=.02)]
            [stein(k, pal(k, KALK), z, j * .33, 0, .01, .01, .01) for z, j in ()]
            for y in (1.45, 3.0): baender(k, -.6, .6, 1.06, y, 1); baender(k, -.6, .6, -1.06, y, -1)
            with k.at((-s * .52, 0, 0), -s * PI / 2): [stein(k, pal(k, KALK), (e - 1) * .68 + (.15 if j % 2 else 0), j * .31, 0, .6, .29, .07, 1, .03) for j in range(5) for e in range(3)]
    for i in range(n):                                                  # Keilsteine; zwei sind auf der Rückseite gerissen
        a = -PI / 2 + (i + .5) / n * PI; x, y = math.sin(a) * R, sp + math.cos(a) * hh; an = math.atan2(math.sin(a) / R, math.cos(a) / hh); q = .56; k.box(pal(k, KALK if i % 2 else KALK[:2]), (x, y - .04, 0), (q * 1.12, .62 if i != n // 2 else .85, 2.02 + (.12 if i % 2 else 0) + (.2 if i == n // 2 else 0)), (0, 0, -an), b=.035)
    for i in range(16):                                                 # Zwickel und Attika
        x = -3.75 + i * .5; y = sp + hh * math.sqrt(max(0, 1 - (x / R) ** 2)) + .45; top = 5.25; [k.box(pal(k, KALK), (x, y + j * (top - y) / max(1, round((top - y) / .4)), 0), (.485, (top - y) / max(1, round((top - y) / .4)) - .015, 1.8), b=.02) for j in range(max(1, round((top - y) / .4)))] if top - y > .12 else None
    k.box(KALK[1], (0, 5.22, 0), (10.2, .2, 2.5), b=.04); k.box(ZIE[0], (0, 5.4, 0), (9.9, .09, 2.2), b=0)
    for i in range(18): x = -4.6 + i * .54; h = 1.0 if x < 1.6 else max(.2, 1.0 - (x - 1.6) * .38 + .15 * math.sin(x * 9)); k.box(pal(k, KALK), (x, 5.48, 0), (.53, h, 1.6), b=.03)
    [k.box(pal(k, KALK[:2] if s else KALK), (-4.35 + i * .72, 6.46 + k.R(-.015, .015), s * .64), (.7, .13 + (0 if s else .02), .62), (0, k.R(-.02, .02), 0), b=.025) for i in range(9) for s in (-1, 0, 1) if (i, s) not in ((8, 0), (8, 1), (7, 1), (3, -1))]; busch(k, (-1.9, 6.45, -.6), .22, 2); efeu(k, (-3.2, 5.0, .9), 1.3, 1.5, 0, 45); [k.box(KALK[1], (-1.5, 5.66, s * .82), (4.6, .62, .06), b=.015) for s in (1, -1)]; [k.box(0x8a7a5a, (-3.5 + i * .27, 5.8 + (.26 if j else 0), s * .86), (.17 if (i * 7 + j) % 5 else .08, .17, .03), b=0) for s in (1, -1) for i in range(16) for j in (0, 1) if (i + j * 3) % 7]
    for x in (-3.6, -2.4): statue(k, (x, 6.58, 0), 1.7, GRUEN)
    with k.at((-.9, 6.58, 0), 0, 1.3): k.blob(GRUEN, (0, .72, 0), (.27, .27, .5), 1, .04); [k.tube(GRUEN, [(sx * .15, .7, z), (sx * .17, .36, z + .06), (sx * .16, 0, z + b)], [.11, .065, .05], 6) for sx, z, b in ((1, .32, .02), (-1, .32, .34), (1, -.34, -.1), (-1, -.34, .06))]; k.tube(GRUEN, [(0, .82, .36), (0, 1.12, .56), (0, 1.36, .66)], [.2, .15, .11], 7); k.box(GRUEN, (0, 1.26, .8), (.17, .19, .4), (.5, 0, 0), b=.04); [k.cone(GRUEN, (e * .06, 1.48, .66), .035, .13, 4) for e in (1, -1)]; [k.box(tint(GRUEN, .8), (0, 1.0 + i * .11, .36 + i * .055), (.05, .15, .13), (-.5, 0, 0), b=0) for i in range(5)]; k.tube(GRUEN, [(0, .85, -.45), (0, .72, -.68), (0, .3, -.74)], [.06, .08, .03], 5)
    efeu(k, (3.6, 2.2, 1.12), 2.6, 3.3, 0, 130); efeu(k, (-4.4, 0, -1.12), 1.4, 4.2, PI, 90); efeu(k, (4.4, 0, 1.6), 1.2, 3.0, 0, 50); [ranke(k, (x, sp + hh * math.sqrt(1 - (x / R) ** 2) + .05, 1.06), l, 0, 7) for x, l in ((1.2, 1.3), (1.9, 1.6), (2.4, .9), (-.7, .8))]; busch(k, (3.9, 5.7, 0), .45, 4); busch(k, (2.6, 6.0, .2), .3, 3); [busch(k, (s * 4.7, 0, z), .3, 3) for s in (1, -1) for z in (1.6, -1.6)]
def bresche(k):                                                         # Geröll in Bresche und Nebentor, 5 lang, flach: man läuft darüber
    k.ao = .4
    for _ in range(46): x = k.R(-1, 1); k.box(pal(k, KALK + ZIE), (x * 2.5, -.12, k.R(-1.1, 1.1)), (k.R(.2, .5), k.R(.14, .22), k.R(.18, .4)), (k.R(-.12, .12), k.R(0, 3), k.R(-.12, .12)), b=.02)
    [k.rock(pal(k, KALK), (s * k.R(2.2, 2.6), -.03, k.R(-1, 1)), k.R(.16, .3), 8) for s in (1, -1) for _ in range(5)]; [tuft(k, (k.R(-2.4, 2.4), 0, k.R(-1.1, 1.1)), .9) for _ in range(6)]
# ---------- Kanal, Terrasse, Brücke, Treppe ----------
def kai(v):
    def f(k):                                                           # Kaimauer, 1,45 lang, +z zum Wasser, Oberkante y = 0. v 0 Poller und Ring · 1 hoch mit Brüstung (Palastinsel)
        k.ao = .8; H = (1.6, 2.9)[v]; k.box(tint(KALK[2], .8), (0, -H, -.33), (1.46, H, .86), b=0); n = round(H / .3)
        for j in range(n): x = -.73 - (.2 if j % 2 else 0); [stein(k, mix(pal(k, KALK), 0x6f7f5a, .55 if j < n - 3 else k.R(0, .2)), x + (i + .5) * .5, -H + j * H / n, .1, .485, H / n - .015, .08, 1, .025) for i in range(4) if -.74 < x + i * .5 + .25 < .74]
        [k.box(pal(k, KALK[:2]), (-.485 + i * .485, -.02, z), (.47, .13 + z * .02, q), (0, k.R(-.02, .02), 0), b=.025) for i in range(3) for z, q in ((-.02, .62), (-.63, .56))]
        if v == 0: k.cyl(KALK[2], (.4, .1, 0), .1, .3, 8, .85, b=.02); k.ball(KALK[1], (.4, .43, 0), .09, 0); k.cyl(IRON, (-.35, -.42, .2), .1, .03, 8, 1, (PI / 2, 0, 0)); efeu(k, (-.3, -1.0, .19), .8, .95, 0, 28)
        else: [k.cyl(KALK[1], (-.6 + i * .3, .1, 0), .055, .36, 6, .8) for i in range(5)]; k.box(KALK[0], (0, .45, 0), (1.46, .1, .22), b=.02); efeu(k, (.2, -1.9, .19), 1.2, 2.0, 0, 55)
        [k.add([(x, -.9, .2), (x + .1, -1.0, .23), (x, -1.25, .24), (x - .1, -1.05, .23)], [(0, 3, 2, 1)], 0x5f7a3a) for x in (-.5, .1, .55)]
    return f
def terrasse(k):                                                        # Stützmauer des Palasthügels, 1,45 lang, 1,95 hoch, +z talwärts, Oberkante y = 1.95, Balustrade darauf
    k.ao = 1.; k.box(tint(KALK[2], .85), (0, -.5, -.2), (1.46, 2.42, 1.0), b=0); k.box(KALK[2], (0, -.2, .36), (1.46, .42, .22), b=.03); [stein(k, pal(k, KALK), -.73 + (i + .5) * .487 , .2 + j * .32, .3, .47, .305, .07, 1, .03) for i in range(3) for j in range(5) if not (i == 1 and 0 < j < 4)]; k.box(DUNKEL, (0, .5, .31), (.46, .75, .04), b=0); k.cyl(DUNKEL, (0, 1.25, .29), .23, .04, 10, 1, (PI / 2, 0, 0)); [k.box(KALK[1], (math.sin(a) * .28, 1.22 + math.cos(a) * .28, .36), (.15, .13, .13), (0, 0, -a), b=.015) for a in (-1.3, -.65, 0, .65, 1.3)]; k.box(KALK[0], (0, .46, .4), (.62, .08, .2), b=.015); jar(k, (0, .54, .36), .8)
    [k.box(KALK[1], (s * .69, -.1, .38), (.16, 2.0, .14), b=.02) for s in (1,)]; k.box(KALK[1], (0, 1.84, .1), (1.46, .14, .76), b=.025); [k.cyl(KALK[1], (-.58 + i * .29, 1.97, .3), .055, .34, 6, .8) for i in range(5) if i != 3]; k.box(KALK[0], (-.1, 2.3, .3), (1.26, .1, .22), b=.02); efeu(k, (.45, 0, .42), .7, 2.0, 0, 38); busch(k, (-.5, 0, .55), .2, 2)
def bruecke(k):                                                         # Eine Seite der Kanalbrücke, 4,2 lang (z), +x zum Wasser: Bogen, Gesims, Balustrade, zwei Sockel mit Feuerschale
    k.ao = 1.; L = 4.2; R = 1.25
    with k.at((0, 0, 0), PI / 2):
        mauer(k, -L / 2, L / 2, .5, lambda x: -1.45 + math.sqrt(max(0, 1.21 * 1.21 - x * x)) * .0 + 1.45, KALK[2], [(-1.0 + i * .25, .25, -2, 2 - 1.5 + math.sqrt(max(.01, R * R - (-1.0 + i * .25) ** 2)) - .15) for i in range(9)], 0, -1.7, .5); [k.box(pal(k, KALK), (math.sin(a) * R, -1.5 + math.cos(a) * R - .1, .27), (.34, .3, .16), (0, 0, -a), b=.02) for a in [-1.45 + i * .29 for i in range(11)]]
        [stein(k, pal(k, KALK), s * (1.65 + (i % 2) * .15), -1.4 + j * .3, .25, .5, .28, .05, 1, .025) for s in (1, -1) for j in range(4) for i in (j,)]; k.box(KALK[1], (0, -.02, 0), (L, .15, .7), b=.03); [k.cyl(KALK[1], (-1.6 + i * .29, .12, 0), .06, .4, 6, .8) for i in range(12) if i not in (7, 8)]; k.box(KALK[0], (-.55, .5, 0), (2.5, .12, .26), b=.02); k.box(KALK[0], (1.35, .5, 0), (.75, .12, .26), (0, 0, -.05), b=.02)
        for s in (1, -1): k.box(KALK[0], (s * 1.92, .1, 0), (.42, .62, .42), b=.03); k.box(KALK[1], (s * 1.92, .7, 0), (.54, .1, .54), b=.02)
        efeu(k, (.9, -1.3, .28), 1.3, 1.6, 0, 55)
def deck(k):                                                            # Fahrbahn der Kanalbrücke, 7 breit (x), 4,2 lang (z), Oberkante y = .03: Platten, in der Mitte zwei ausgefahrene Karrenspuren
    k.ao = .5; k.box(tint(KALK[2], .7), (0, -.42, 0), (7.0, .36, 4.2), b=0); n = 9
    for j in range(n):
        z, x = -2.1 + (j + .5) * 4.2 / n, -3.5 - (.3 if j % 2 else 0)
        while x < 3.45: w = k.R(.5, .85); a, e = max(-3.5, x), min(3.5, x + w); x += w; e - a > .08 and k.box(tint(pal(k, KALK), .8 if .75 < abs((a + e) / 2) < 1.25 else .95), ((a + e) / 2, -.1, z), (e - a - .025, .13 + k.R(-.015, .01), 4.2 / n - .02), (0, k.R(-.015, .015), 0), b=.015)
    [tuft(k, (s * k.R(2.6, 3.4), 0, k.R(-1.9, 1.9)), .9) for s in (1, -1) for _ in range(4)]
def treppe(k):                                                          # Freitreppe zum Palast: 5,4 lang, 7 breit, 1,97 hoch, steigt nach −z. Ursprung unten in der Mitte der Länge
    k.ao = .8; n, L, H, W = 15, 5.4, 1.97, 7.0
    for i in range(n):
        z, y, x = L / 2 - (i + .5) * L / n, H * (i + .62) / n, -W / 2
        while x < W / 2 - .05: w = min(k.R(.7, 1.4), W / 2 - x); w = W / 2 - x if W / 2 - x - w < .4 else w; k.box(pal(k, KALK), (x + w / 2, y - .5, z), (w - .02, .5 - (.05 if k.R() < .08 else 0), L / n + .02), b=0); x += w
    for s in (1, -1):
        for i in range(6): z = L / 2 - (i + .5) * L / 6; k.box(pal(k, KALK), (s * (W / 2 + .22), H * (i + .5) / 6 - .7, z), (.46, 1.12, L / 6 - .02), b=.03)
        for z, y in ((L / 2 + .1, -.1), (-L / 2 - .1, H - .1)): k.box(KALK[1], (s * (W / 2 + .22), y - .4, z), (.7, 1.25, .7), b=.04); k.box(KALK[0], (s * (W / 2 + .22), y + .85, z), (.84, .13, .84), b=.03)
        with k.at((s * (W / 2 + .22), H + .85, -L / 2 - .1), 0): statue(k, (0, 0, 0), 1.25, KALK[1])
    [tuft(k, (k.R(-3.3, 3.3), H * (.5 - z / L), z), .8) for z in [k.R(-2.4, 2.4) for _ in range(9)]]; efeu(k, (-W / 2 - .46, -.2, 0), 2.6, 1.3, -PI / 2, 60)
# ---------- Aquädukt: Pfeilerabstand 4,5 (x), Rinne auf 6,4 ----------
def aq_pfeiler(k, h=4.6):
    k.ao = 1.2; k.box(tint(KALK[2], .85), (0, -2.4, 0), (.95, h + 2.4, 1.05), b=0)
    for a in range(4):
        with k.at((0, 0, 0), a * PI / 2): [stein(k, pal(k, KALK), (e - .5) * .56 + (.1 if j % 2 else -.05), j * .36, .5 if a % 2 else .55, .54, .345, .07, 1, .03) for j in range(int(h / .36)) for e in (0, 1)]
    k.box(KALK[1], (0, -.25, 0), (1.35, .45, 1.45), b=.04); k.box(KALK[1], (0, 2.5, 0), (1.25, .13, 1.4), b=.02); baender(k, -.55, .55, .6, 1.4, 1); baender(k, -.55, .55, -.6, 1.4, -1); efeu(k, (0, 0, .64), 1.0, 3.6, 0, 85); efeu(k, (.55, 0, 0), .8, 2.2, PI / 2, 35)
def vs_aq(k): aq_pfeiler(k, 4.6); k.box(KALK[1], (0, 4.5, 0), (1.3, .16, 1.35), b=.03); [k.box(pal(k, KALK), (0, 4.66 + i * .45, 0), (.95, .44, 1.05), b=.03) for i in range(3)]; k.box(KALK[1], (0, 6.0, 0), (1.05, .14, 1.4), b=.02); [k.box(pal(k, KALK), (0, 6.14, s * .5), (.95, .34, .2), b=.02) for s in (1, -1)]; k.box(0x5f8f94, (0, 6.14, 0), (.95, .12, .8), b=0)
def vs_bogen(k):                                                        # Bogen von Pfeiler zu Pfeiler, 3,55 licht, sitzt zwischen x = .47 und 4,03
    k.ao = 1.; R = 1.62
    with k.at((2.25, 0, 0)):
        [k.box(pal(k, KALK if i % 2 else ZIE), (math.sin(a) * R, 4.3 + math.cos(a) * R * .86 - .16, 0), (.45, .36, 1.08), (0, 0, -a), b=.025) for i, a in enumerate([-1.5 + j * .3 for j in range(11)])]
        for i in range(8): x = -1.55 + i * .443; y = 4.3 + math.sqrt(max(0, R * R - x * x)) * .86 + .1; k.box(pal(k, KALK), (x, y, 0), (.43, 6.0 - y, .92), b=.02) if y < 5.95 else None
        k.box(KALK[1], (0, 6.0, 0), (3.6, .14, 1.4), b=.02); [k.box(pal(k, KALK), (-1.35 + i * .9, 6.14, s * .5), (.88, .34 - (.18 if (i, s) == (2, 1) else 0), .2), b=.02) for i in range(4) for s in (1, -1)]; k.box(0x5f8f94, (0, 6.14, 0), (3.6, .12, .8), b=0); [ranke(k, (x, 6.05, .72), l, 0, 7) for x, l in ((-1.0, 1.4), (-.6, .8), (1.1, 1.7))]; busch(k, (.9, 6.15, -.3), .3, 3)
def vs_aqend(k):                                                        # Pfeiler, an dem der Bogen (nach +x) abgerissen ist
    vs_aq(k); R = 1.62; [k.box(pal(k, KALK if i % 2 else ZIE), (2.25 + math.sin(a) * R, 4.3 + math.cos(a) * R * .86 - .16, 0), (.45, .36, 1.08 - i * .1), (0, 0, -a + i * .03), b=.025) for i, a in enumerate((-1.5, -1.2, -.92))]; [k.rock(pal(k, KALK), (1.6 + k.R(-.7, .9), -.05, k.R(-.6, .6)), k.R(.18, .4), 9) for _ in range(9)]; k.cyl(KALK[1], (1.9, .2, .2), .2, .6, 8, 1, (PI / 2, 0, .4)); busch(k, (0, 6.3, 0), .36, 3)
def vs_aqstumpf(k):                                                     # Umgestürzter Pfeiler
    k.ao = 1.; k.box(tint(KALK[2], .85), (0, -2, 0), (.95, 3.9, 1.05), b=0); [stein(k, pal(k, KALK), (e - .5) * .56, j * .36, .55 * s, .54, .345, .07, s, .03) for j in range(5) for e in (0, 1) for s in (1, -1)]; [k.box(pal(k, KALK), (s * .3, 1.85, z), (.4, k.R(.2, .6), .4), (0, k.R(-.1, .1), 0), b=.03) for s in (1, -1) for z in (.3, -.3)]; k.box(KALK[1], (0, -.25, 0), (1.35, .45, 1.45), b=.04); busch(k, (0, 2.1, 0), .4, 4); efeu(k, (0, 0, .64), 1.0, 1.9, 0, 50); efeu(k, (-.5, 0, 0), .9, 1.6, -PI / 2, 35)
# ---------- Zeichen der Herrschaft ----------
def vs_banner(k):                                                       # Bannermast auf Steinsockel, 3 hoch, Tuch in Spielerfarbe
    k.ao = .5; k.box(KALK[2], (0, -.15, 0), (.52, .3, .52), b=.03); k.box(KALK[1], (0, .14, 0), (.36, .2, .36), b=.03); k.rod(HOLZ, (0, .3, 0), (0, 3.0, 0), .05, 7, .8); k.ball(GOLD, (0, 3.06, 0), .09, 1); k.rod(GOLD, (-.46, 2.75, .06), (.46, 2.75, .06), .028, 6); [k.ball(GOLD, (s * .48, 2.75, .06), .045, 0) for s in (1, -1)]; drape(k, (0, 2.74, .07), .8, 1.55, 0, 3); [k.rod(GOLD, (s * .4, 2.74, .06), (0, 2.95, 0), .012, 4) for s in (1, -1)]
def vs_schale(k):                                                       # Feuerschale auf Säulenstumpf
    k.ao = .5; k.box(KALK[2], (0, -.15, 0), (.5, .28, .5), b=.03); saeule(k, (0, .1, 0), .72, .14, KALK[1]); k.cyl(BRONZE, (0, .82, 0), .13, .22, 10, 2.3); k.cyl(tint(BRONZE, .7), (0, 1.02, 0), .31, .05, 12); [k.box(GOLD, (math.sin(a) * .3, .95, math.cos(a) * .3), (.05, .14, .05), (0, a, 0), b=0) for a in (0, 1.57, 3.14, 4.71)]; [k.rod(WOOD, (math.sin(a) * .2, 1.05, math.cos(a) * .2), (-math.sin(a) * .12, 1.16, -math.cos(a) * .12), .035, 5) for a in (0, 1, 2)]
def vs_glut(k): k.ao = .1; [k.cone((0xffc24a, 0xff8a2a, 0xffe08a)[i % 3], (math.sin(i * 2.4) * .12, 1.05, math.cos(i * 2.4) * .12), .1, .28 + (i % 3) * .1, 5, (k.R(-.2, .2), 0, k.R(-.2, .2)), m='g') for i in range(6)]; k.cyl(EMBER, (0, 1.04, 0), .27, .04, 10, m='g')
def platten(k):                                                        # Pflaster der Prachtstraße, 3 lang (z), 4,6 breit (x): große helle Platten mit dunklem Randstreifen, ausgetreten, einzelne fehlen. Flach, wird überlaufen
    k.ao = .25; q = 4.6 / 6
    for j in range(4):
        for i in range(6):
            if k.R() < .13: continue
            c = mix(KALK[2], 0xa3705a, k.R(.15, .7)) if i in (0, 5) else mix(pal(k, KALK[:2] + KALK[3:]), 0xf0e6cf, k.R(0, .4)); k.box(c, (-2.3 + (i + .5) * q, -.12, -1.5 + (j + .5) * .75), (q - .03, .15 + k.R(-.012, .008), .72), (0, k.R(-.02, .02), 0), b=.018)
    [tuft(k, (k.R(-2.2, 2.2), 0, k.R(-1.4, 1.4)), .8) for _ in range(3)]
def allee(v):
    def f(k):                                                           # Säule der Prachtstraße, 3,1 hoch. v 0 ganz, mit Gebälkstück · 1 abgebrochen, Trommeln daneben
        k.ao = .6; k.box(KALK[2], (0, -.2, 0), (.62, .42, .62), b=.03)
        if v == 0: saeule(k, (0, .2, 0), 2.6, .19); [k.cone(KALK[1], (math.sin(a) * .2, 2.55, math.cos(a) * .2), .07, .22, 5, (.5 * math.cos(a), 0, -.5 * math.sin(a))) for a in [i / 6 * TAU for i in range(6)]]; k.box(KALK[0], (0, 2.8, 0), (.62, .16, .62), b=.02); k.ball(GRUEN, (0, 3.1, 0), .17, 1); ranke(k, (.05, 2.6, .24), 1.2, 0, 6)
        else: saeule(k, (0, .2, 0), 1.2, .19, None, False); k.box(pal(k, KALK), (0, 1.36, 0), (.26, .14, .24), (.2, .4, .15), b=.03); k.cyl(KALK[1], (.1, .17, .34), .17, .42, 10, 1, (PI / 2, 0, 1.2)); efeu(k, (0, .1, .24), .4, 1.1, 0, 18)
    return f
def vs_kraut(k):                                                        # Was in den Fugen wächst: Grasbüschel, Farn, Mohn, ein paar Steine. Flach, wird überlaufen
    k.ao = .3; [tuft(k, (k.R(-.6, .6), -.03, k.R(-.6, .6)), k.R(1., 1.7)) for _ in range(6)]; [plant(k, (k.R(-.5, .5), 0, k.R(-.5, .5)), k.R(.2, .32), k.pick(LAUB), 6) for _ in range(4)]; [flower(k, (k.R(-.6, .6), 0, k.R(-.6, .6)), k.pick((0xd9482c, 0xe9c84a, 0xf2ead8)), .22) for _ in range(5)]; schutt(k, 1.2, 1.2, 3, .12); k.blob(LAUB[0], (k.R(-.3, .3), .04, k.R(-.3, .3)), (.26, .16, .22), 1, .2)
def vs_brunnen(k):                                                      # Trockener Schmuckbrunnen
    k.ao = .6; [k.box(pal(k, KALK), (math.sin(a) * .7, -.1, math.cos(a) * .7), (.5, .42, .2), (0, a, 0), b=.03) for a in [i / 9 * TAU for i in range(9)]]; k.cyl(0x7f8f6a, (0, -.1, 0), .66, .2, 12); saeule(k, (0, .05, 0), .8, .14); k.cyl(KALK[1], (0, .85, 0), .12, .16, 12, 3.2); statue(k, (0, 1.0, 0), .75, GRUEN); efeu(k, (.6, 0, .5), .6, .4, .8, 18)
# ---------- Wahrzeichen: 4,4 × 4,4, Vorderseite +z, Banner in Spielerfarbe (t) ----------
def platz(k, r=2.15, L=KALK):
    k.box(tint(L[2], .85), (0, -.6, 0), (r * 2 - .1, .62, r * 2 - .1), b=0); n = 7; q = r * 2 / n; [k.box(pal(k, L), ((i - 3) * q, -.02, (j - 3) * q), (q - .02, .1, q - .02), (k.R(-.015, .015), 0, k.R(-.015, .015)), b=.015) for i in range(n) for j in range(n) if k.R() > .06]
def vmarkt(k):                                                          # Rundmarkt: Säulenkranz, Kuppel aus Grünspan mit Loch, Buden mit Tüchern, goldene Waage
    k.ao = 1.2; platz(k); r = 1.22
    for i in range(10): a = i / 10 * TAU; saeule(k, (math.sin(a) * r, .08, math.cos(a) * r), 1.85, .11); k.box(pal(k, KALK), (math.sin(a + PI / 10) * r * .97, 1.9, math.cos(a + PI / 10) * r * .97), (.82, .26, .32), (0, a + PI / 10, 0), b=.025); k.box(KALK[1], (math.sin(a + PI / 10) * r, 2.15, math.cos(a + PI / 10) * r), (.88, .1, .46), (0, a + PI / 10, 0), b=.02)
    P = [(1.24 * math.cos(j / 6 * PI / 2), 2.22 + 1.15 * math.sin(j / 6 * PI / 2)) for j in range(6)] + [(.12, 3.38)]
    for i in range(16):
        for j in range(6):
            if (i in (2, 3) and j < 4) or (i in (1, 4) and j in (1, 2)): continue
            a, b = i / 16 * TAU, (i + 1) / 16 * TAU; (r0, y0), (r1, y1) = P[j], P[j + 1]; k.add([(math.sin(a) * r0, y0, math.cos(a) * r0), (math.sin(b) * r0, y0, math.cos(b) * r0), (math.sin(b) * r1, y1, math.cos(b) * r1), (math.sin(a) * r1, y1, math.cos(a) * r1)], [(0, 1, 2, 3), (3, 2, 1, 0)], mix(GRUEN, (0x5a9484, 0x8fc0a8, 0x9a7a52)[(i + j) % 3], k.R(0, .6)))
    for i in range(8): a = i / 8 * TAU; Q = [(math.sin(a) * (R + .03), y + .02, math.cos(a) * (R + .03)) for R, y in P]; k.tube(BRONZE, Q, .028, 4)
    k.cyl(GOLD, (0, 3.36, 0), .16, .12, 10); k.rod(GOLD, (0, 3.45, 0), (0, 4.15, 0), .035, 6); k.rod(GOLD, (-.42, 4.05, 0), (.42, 4.05, 0), .025, 6); [(k.rod(GOLD, (s * .42, 4.05, 0), (s * .42, 3.78, 0), .01, 4), k.cyl(GOLD, (s * .42, 3.72, 0), .1, .07, 10, 1.5)) for s in (1, -1)]; k.ball(GOLD, (0, 4.18, 0), .06, 1)
    for x, z, ry in ((-1.55, 1.45, .5), (1.55, 1.45, -.5), (-1.6, -1.35, 2.5), (1.6, -1.35, -2.5)):
        with k.at((x, .06, z), ry): [k.rod(WOOD, (sx * .5, 0, sz * .32), (sx * .5, .98 - (.12 if sz > 0 else 0), sz * .32), .03, 5) for sx in (1, -1) for sz in (1, -1)]; awn(k, (0, 1.02, -.38), 1.15, .8, .16, 6); table(k, (0, 0, .1), .95, .4, .36); basket(k, (-.3, .37, .1), .8, 0xd9852c); basket(k, (0, .37, .12), .8, 0xb5382e); basket(k, (.3, .37, .1), .8, 0x7fae4a); jar(k, (.45, 0, -.2), .9); sack(k, (-.4, 0, -.2))
    table(k, (0, .08, 0), .8, .8, .34); [k.cyl(GOLD, (k.R(-.3, .3), .43 + k.R(0, .05), k.R(-.3, .3)), .05, .03, 8) for _ in range(12)]; [standard(k, (s * .95, .06, 1.95), 2.3, .62, 1.2) for s in (1, -1)]; hang(k, (0, 1.86, 1.42), .62, .8); efeu(k, (.9, .3, .95), .5, 2.0, .78, 35); barrel(k, (0, .06, -1.95), .9); crate(k, (.45, .06, -1.95), .3, .3)
def schlot(k, p, r, h):
    with k.at(p):
        for j in range(int(h / .3)): q = r * (1 - .3 * j * .3 / h); [k.box(pal(k, ZIE), (math.sin(a) * q * .9, j * .3, math.cos(a) * q * .9), (q * .82, .285, q * .34), (0, a, 0), b=0) for a in [(i + (j % 2) * .5) / 8 * TAU for i in range(8)]]
        k.cyl(KALK[2], (0, h - .02, 0), r * .92, .16, 10); k.cyl(DUNKEL, (0, h + .13, 0), r * .62, .03, 10); k.cyl(EMBER, (0, h + .14, 0), r * .5, .03, 8, m='g'); k.mark('smoke', (0, h + .3, 0))
def vschmied(k):                                                        # Große Schmiede: Ziegelhalle mit zwei Schloten, glühender Esse unter dem Bogen, davor ein Riesenamboss mit Hammer
    k.ao = 1.2; platz(k, 2.15, (0xb8a88a, 0xc9bb9a, 0x9a8a70, 0xa89878)); w, d = 3.6, 2.0
    with k.at((0, .06, -.95)):
        huelle(k, w, d, 1.7, ZIE[0], (1.7,) * 4, [(0, 1.3, 0, 1.1), (-1.25, .4, .5, .6), (1.25, .4, .5, .6)], [(-1, .4, .7, .5), (1, .4, .7, .5)], [(0, .4, .6, .5)], .26); k.box(0x2a1a14, (0, .02, -.1), (w - .55, 1.6, d - .7), b=0); k.box(EMBER, (0, .2, d / 2 - .42), (1.1, .5, .06), b=0, m='g'); [k.ball((0xffb04a, 0xff7a2a)[i % 2], (k.R(-.45, .45), .3 + k.R(0, .2), d / 2 - .36), .1, 0, m='g') for i in range(8)]; [k.box(pal(k, KALK), (math.sin(a) * .72, 1.0 + math.cos(a) * .3, d / 2 + .02), (.27, .26, .16), (0, 0, -a), b=.02) for a in (-1.4, -.93, -.46, 0, .46, .93, 1.4)]
        giebel(k, w, d, 1.7, .8, ZIE[1], .24); dach(k, w, d, 1.7, .8, [(-.35, .55, .28, 1), (.5, .4, .3, -1)], 6, 11, (0x6a5a52, 0x7d6a5c, 0x584a44)); ecken(k, w, d, 1.6); [baender(k, -w / 2, -.7, d / 2, 1.3, 1), baender(k, .7, w / 2, d / 2, 1.3, 1)]
        [fenster(k, (s * 1.25, .55, d / 2 - .06), .32, .5, 0, 0xff9a4a) for s in (1, -1)]
    schlot(k, (-1.15, 1.9, -1.35), .4, 2.3); schlot(k, (1.15, 1.9, -1.35), .4, 1.7)
    with k.at((0, .06, 1.2)): k.box(KALK[2], (0, 0, 0), (1.35, .32, .85), b=.04); k.box(KALK[1], (0, .3, 0), (1.1, .14, .66), b=.03); k.box(IRON, (0, .44, 0), (.72, .12, .42), b=.03); k.box(0x555c66, (0, .55, 0), (.4, .26, .28), b=.05); k.box(0x717a86, (.02, .79, 0), (1.05, .24, .42), b=.05); k.cone(0x717a86, (-.48, .91, 0), .16, .5, 8, (0, 0, PI / 2)); k.rod(HOLZ, (.25, 1.12, 0), (1.15, 1.85, .1), .055, 7); k.box(0x8a939e, (.12, .98, 0), (.36, .3, .32), (0, 0, .68), b=.04); [k.box(GOLD, (.12, .98, s * .17), (.2, .16, .02), (0, 0, .68), b=0) for s in (1, -1)]
    anvil(k, (-1.5, .06, .55), .4); grindstone_(k, (1.55, .06, .6)); rackw(k, (-1.85, .06, 1.6), PI / 2, 'spear', 5, .8); barrel(k, (1.85, .06, 1.7), .9); [standard(k, (s * 1.05, .06, 1.95), 2.3, .62, 1.2) for s in (1, -1)]; [hang(k, (s * 1.25, 1.62, .14), .4, .6) for s in ()]; [k.box(IRON, (1.3 + i * .12, .08 + (i % 2) * .08, 1.95), (.1, .08, .5), b=.01) for i in range(4)]; efeu(k, (-1.82, 0, -1.2), 1.0, 1.9, -PI / 2, 45)
def grindstone_(k, p):
    from settle import grindstone; grindstone(k, p, .6)
def vtempel(k):                                                         # Tempel der Heilung: Säulenfront, offener Giebel, Quelle fließt die Stufen hinab in ein Becken
    k.ao = 1.3; platz(k); [k.box(pal(k, KALK), (0, -.02 + i * .14, -.55 - i * .06), (4.1 - i * .3, .16, 3.0 - i * .22), b=.02) for i in range(3)]; y = .4
    for x in (-1.5, -.9, -.3, .3, .9, 1.5): saeule(k, (x, y, .55), 2.05, .15); (x, 1) and saeule(k, (x, y, -1.75), 2.05 if x != .9 else .9, .15, None, x != .9)
    [saeule(k, (s * 1.5, y, z), 2.05, .15) for s in (1, -1) for z in (-.6, -1.17, -.03)]
    with k.at((0, y, -.75)): huelle(k, 2.2, 1.7, 2, PUTZ[2], (2.05, 2.05, 2.05, 2.05), [(0, .7, 0, 1.35)], [], [], .18); k.box(0x9adfc0, (0, .3, .2), (.5, .9, .04), b=0, m='g'); k.box(0x3a3a34, (0, .02, 0), (1.8, 1.9, 1.3), b=0)
    k.box(KALK[1], (0, y + 2.03, -.6), (3.5, .26, 2.85), b=.03); [k.box((ZIE[0], 0x4f8f8a)[i % 2], (-1.55 + i * .282, y + 2.08, .84), (.2, .15, .03), b=0) for i in range(12)]; giebelh = .8
    with k.at((0, y + 2.28, .55)): k.gablewall(KALK[0], (0, 0, 0), 3.4, giebelh, .24); [k.beam(KALK[1], (s * 1.78, .02, .06), (0, giebelh + .12, .06), .14, .4, .02) for s in (1, -1)]; k.cyl(GOLD, (0, .3, .13), .2, .06, 14, 1, (PI / 2, 0, 0)); k.box(0x4fae7a, (0, .22, .2), (.09, .26, .03), b=0); k.box(0x4fae7a, (0, .305, .2), (.26, .09, .03), b=0); [k.cone(GOLD, (x, h, .06), .1, .3, 6) for x, h in ((-1.72, .1), (0, .95), (1.72, .1))]
    with k.at((0, y + 2.28, -.68), PI / 2): dach(k, 2.5, 3.3, 0, .8, [(-.35, .5, .5, 1), (.45, .5, .35, -1)], 6, 7)
    for i in range(3): k.box(0x7fd8d0, (0, .14 * (2 - i) + .13, .97 + i * .1), (.5, .035, .14), b=0)      # Quelle über die Stufen
    with k.at((0, .06, 1.62)): [k.box(pal(k, KALK), (math.sin(a) * .62, 0, math.cos(a) * .42), (.36, .3, .16), (0, a, 0), b=.025) for a in [i / 12 * TAU for i in range(12)]]; k.cyl(0x6fd3cc, (0, .02, 0), .6, .2, 14, 1, sq=.66); k.cyl(0xb8fff0, (0, .225, 0), .3, .01, 12, 1, sq=.66, m='g'); [k.cyl(0x4f8a4a, (x, .23, z), .09, .015, 7) for x, z in ((.3, .1), (-.25, -.12), (.05, .2))]; k.ball(0xf4c6d8, (.3, .27, .1), .05, 0)
    [standard(k, (s * 1.85, .06, 1.35), 2.4, .62, 1.25) for s in (1, -1)]; [bed(k, (s * 1.45, .06, 1.9), .8, .35, 0, 8) for s in (1, -1)]; efeu(k, (1.65, .3, .3), 1.0, 2.2, PI / 2, 45); efeu(k, (-1.68, .3, -1.2), 1.2, 2.3, -PI / 2, 50); [ranke(k, (x, 2.7, .72), 1.2, 0, 6) for x in (-1.5, .9)]
def vkorn(k):                                                           # Kornspeicher: hohe Halle auf Pfeilern, drei Rundspeicher mit Strohkegeln, Säcke, Karren, Windfähnchen
    k.ao = 1.2; platz(k, 2.15, (0xcdb890, 0xd9c8a0, 0xb5a27c, 0xc2ad84)); w, d = 2.7, 1.9
    with k.at((-.55, .06, -.95)):
        [k.box(pal(k, KALK), (x, 0, z), (.3, .42, .3), b=.03) for x in (-1.1, -.37, .37, 1.1) for z in (-.7, 0, .7)]; k.box(HOLZ, (0, .42, 0), (w + .2, .12, d + .2), b=.02)
        with k.at((0, .54, 0)): huelle(k, w, d, 1.5, 0xc98a55, (1.5,) * 4, [(0, .7, 0, .95), (-.95, .3, .75, .35), (.95, .3, .75, .35)], [], [], .16); k.box(0x3a2a1c, (0, .02, 0), (w - .4, 1.4, d - .4), b=0); [k.box(HOLZ, (x, 0, s * (d / 2 + .02)), (.1, 1.5, .07), b=0) for x in (-1.3, -.55, .55, 1.3) for s in (1, -1)]; [k.box(HOLZ, (0, y, s * (d / 2 + .03)), (w, .09, .05), b=0) for y in (.02, 1.02, 1.42) for s in (1, -1)]; giebel(k, w, d, 1.5, .95, 0xb87c4a, .16); dach(k, w, d, 1.5, .95, [(.45, .5, .3, 1), (-.5, .5, .35, -1)], 7, 9); k.blob(0xe6bf5a, (0, .1, d / 2 - .2), (.5, .5, .2), 1, .06)
        k.beam(HOLZ, (0, 2.75, d / 2 - .1), (0, 2.75, d / 2 + .65), .1, .1, 0); k.rod(ROPE, (0, 2.72, d / 2 + .55), (0, 1.75, d / 2 + .55), .015, 4); sack(k, (0, 1.45, d / 2 + .55), 0xd2b98a, 1.4); [k.box(HOLZ, (x, .05 + i * .17, d / 2 + .7 - i * .14), (.75, .06, .2), b=0) for x in (0,) for i in range(4)]
    for x, z, r, h in ((1.45, -1.35, .62, 1.75), (1.5, .1, .58, 1.45), (.72, 1.45, .5, 1.15)):
        with k.at((x, .06, z)):
            for j in range(int(h / .23)): [k.box(pal(k, (0xd9b88a, 0xe3c79a, 0xc4a070)), (math.sin(a) * r * .93, j * .23, math.cos(a) * r * .93), (r * .62, .215, .14), (0, a, 0), b=0) for a in [(i + (j % 2) * .5) / 11 * TAU for i in range(11)]]
            k.cyl(0xb89a68, (0, 0, 0), r * .9, h, 11); k.cyl(HOLZ, (0, h * .5, 0), r * 1.04, .06, 14); conic(k, 0xe0b95a, 0xc99a40, (0, h - .05, 0), r * 1.3, r * 1.25, 12, 5); k.box(0x4a3322, (0, .15, r * .98), (.3, .45, .06), b=.01); k.ball(GOLD, (0, h + r * 1.25, 0), .06, 1)
    [sack(k, p, 0xd2b98a, 1.35) for p in ((-.2, .06, 1.25), (-.45, .06, 1.15), (-.3, .28, 1.2), (-.05, .06, 1.0))]; cart(k, (-1.5, .06, 1.2), .5); wheat(k, (-1.5, .06, 1.95), .9, .32); [standard(k, (x, .06, 1.95), 2.3, .62, 1.2) for x in (-.55, 1.65)]; hang(k, (-.55, 1.95, .13), .55, .75); haystack(k, (1.85, .06, 1.0), .7); efeu(k, (-1.95, .5, -.9), 1.0, 1.7, -PI / 2, 40)
def vbau(k):                                                            # Bauhütte: halbfertiger Turm im Gerüst, großer Tretradkran, Quader, Sägebock
    k.ao = 1.2; platz(k); r = .95
    with k.at((-.8, .06, -.85)):
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2):
                H = (2.3, 3.2, 3.2, 2.7)[a]; mauer(k, -r, r, .24, lambda x: H - .33 * math.floor((x + r) * 2.2) * (1 if a in (0, 3) else 0) * .5, KALK[0], [(0, .5, 0, .9)] if a == 0 else [(0, .3, 1.3, .55)], r - .12); [stein(k, pal(k, KALK), -.72 + e * .48 + (.12 if j % 2 else 0), j * .3, r, .45, .28, .05, 1, .025) for j in range(8) for e in range(4) if abs(-.72 + e * .48) > .3 or j > 6]; baender(k, -r, r, r, 1.75, 1)
        for sx in (1, -1):                                              # Gerüst
            for sz in (1, -1): k.rod(WOOD, (sx * 1.25, 0, sz * 1.25), (sx * 1.25, 3.7, sz * 1.25), .045, 6)
        for y in (1.0, 2.0, 3.0): [k.box(pal(k, (WOOD2, WOOD)), (s * 1.12 if ax else 0, y, 0 if ax else s * 1.12), (.28, .05, 2.6) if ax else (2.6, .05, .28), b=0) for s in (1, -1) for ax in (0, 1)]; [k.rod(WOOD, (-1.25, y + .35, s * 1.25), (1.25, y + .35, s * 1.25), .025, 5) for s in (1, -1)]
        [k.rod(WOOD, (-1.25, y, 1.27), (1.25, y + 1.0, 1.27), .03, 5) for y in (0, 1.0, 2.0)]; ladder(k, (1.0, 0, 1.6), (1.0, 2.05, 1.27)); [k.box(pal(k, KALK), (-.6 + i * .5, 3.05, 1.1), (.36, .24, .24), (0, k.R(-.2, .2), 0), b=.02) for i in range(2)]
    with k.at((1.25, .06, -.5)):                                        # Kran mit Tretrad
        k.box(HOLZ, (0, 0, 0), (1.2, .14, 1.2), b=.02); [k.beam(HOLZ, (s * .5, .1, z * .5), (s * .1, 2.6, 0), .11, .11, 0) for s in (1, -1) for z in (1, -1)]; k.box(HOLZ, (0, 2.5, 0), (.4, .3, .4), b=.03); k.beam(WOOD2, (.45, 2.35, -.55), (-1.15, 4.55, 1.4), .14, .16, 0); k.beam(HOLZ, (0, 2.8, 0), (-.5, 3.75, .55), .08, .08, 0); k.rod(ROPE, (-1.1, 4.45, 1.33), (-1.1, 1.65, 1.33), .018, 4); k.rod(ROPE, (-1.1, 4.5, 1.33), (.3, .8, -.2), .014, 4); k.box(KALK[1], (-1.1, 1.2, 1.33), (.55, .38, .42), (0, .4, 0), b=.03); [k.rod(ROPE, (-1.1, 1.75, 1.33), (-1.1 + s * .24, 1.55, 1.33), .014, 4) for s in (1, -1)]
        with k.at((.62, .75, 0), PI / 2): [k.box(WOOD2, (math.sin(a) * .62, math.cos(a) * .62, 0), (.34, .06, .42), (0, 0, -a), b=0) for a in [i / 12 * TAU for i in range(12)]]; [k.rod(WOOD, (0, 0, z), (math.sin(a) * .6, math.cos(a) * .6, z), .025, 5) for a in [i / 6 * TAU for i in range(6)] for z in (.18, -.18)]; k.cyl(IRON, (0, 0, -.3), .06, .6, 8, 1, (PI / 2, 0, 0))
    [k.box(pal(k, KALK), p, (.5, .3, .36), (0, k.R(-.15, .15), 0), b=.03) for p in ((1.4, .06, 1.35), (1.95, .06, 1.4), (1.65, .36, 1.38), (1.5, .06, 1.8))]; planks(k, (-.6, .06, 1.35), 4, .5, 1.2, PI / 2); trestle_(k, -1.65, 1.2); [k.cyl(KALK[1], (.45, .06 + i * .0, 1.7 - i * .45), .17, .38, 10, b=.02) for i in range(1)]; [standard(k, (s * 1.0 - .2, .06, 1.95), 2.3, .62, 1.2) for s in (1, -1)]; hang(k, (-.8, 2.6, .34), .6, .9); efeu(k, (-2.05, 0, -.9), .9, 1.0, -PI / 2, 20)
def trestle_(k, x, z):
    from settle import trestle; trestle(k, x, z, .45, .7, .3); k.box(CUT_, (x, .5, z), (1.0, .1, .12), (0, .3, 0), b=.01)
CUT_ = 0xd9b27a
def vstern(k):                                                          # Sternwarte: runder Turm, offene Kupferkuppel mit goldenem Fernrohr, Ringkugel davor
    k.ao = 1.3; platz(k); r = 1.2
    with k.at((-.35, .06, -.55)):
        k.cyl(KALK[2], (0, -.1, 0), r * 1.16, .4, 14, .95); k.cyl(tint(KALK[2], .9), (0, 0, 0), r * .9, 2.5, 14); rund(k, r, 2.5, KALK, 0, None, .3, .46, .07); [k.cyl(ZIE[i % 2], (0, 1.25 + i * .1, 0), r + .04, .08, 16) for i in range(2)]; [fenster(k, (math.sin(a) * (r + .02), 1.55, math.cos(a) * (r + .02)), .24, .55, a, 0xffd98a, KALK[1]) for a in (.75, 2.2, 3.7, 5.3)]; tuer(k, 0, r + .06, 0x3f5f8a); k.cyl(KALK[1], (0, 2.48, 0), r * 1.14, .16, 16); [k.box(KALK[1], (math.sin(a) * r * 1.02, 2.28, math.cos(a) * r * 1.02), (.14, .22, .2), (0, a, 0), b=.02) for a in [i / 12 * TAU for i in range(12)]]
        P = [(1.14 * math.cos(j / 6 * PI / 2), 2.64 + 1.14 * math.sin(j / 6 * PI / 2)) for j in range(6)] + [(.03, 3.78)]
        for i in range(18):
            for j in range(6):
                if i in (0, 1, 17): continue
                a, b = (i - .5) / 18 * TAU, (i + .5) / 18 * TAU; (r0, y0), (r1, y1) = P[j], P[j + 1]; k.add([(math.sin(a) * r0, y0, math.cos(a) * r0), (math.sin(b) * r0, y0, math.cos(b) * r0), (math.sin(b) * r1, y1, math.cos(b) * r1), (math.sin(a) * r1, y1, math.cos(a) * r1)], [(0, 1, 2, 3), (3, 2, 1, 0)], mix((0x3f6f9a, 0x5a8fb5)[(i + j) % 2], GRUEN, k.R(0, .4)))
        for i in (2, 5, 8, 10, 13, 16): a = i / 18 * TAU; k.tube(GOLD, [(math.sin(a) * (R + .02), y + .02, math.cos(a) * (R + .02)) for R, y in P], .025, 4)
        [k.ball(0xffe9a0, (math.sin(a) * 1.16 * math.cos(b), 2.64 + 1.16 * math.sin(b), math.cos(a) * 1.16 * math.cos(b)), .04, 0) for a, b in ((1.2, .4), (1.9, .7), (2.6, .3), (3.5, .6), (4.3, .35), (5.0, .75))]
        k.beam(GOLD, (0, 2.9, -.25), (0, 4.05, 1.3), .3, .3, .06); k.beam(BRONZE, (0, 3.86, 1.04), (0, 4.12, 1.4), .4, .4, .06); k.beam(0x9ad0e8, (0, 4.11, 1.39), (0, 4.14, 1.43), .3, .3, 0, 'g'); k.box(IRON, (0, 2.6, .2), (.16, .6, .16), b=.02)
    with k.at((1.35, .06, 1.05)):
        k.box(KALK[1], (0, 0, 0), (.75, .3, .75), b=.04); k.cyl(BRONZE, (0, .3, 0), .12, .3, 10, .6)
        with k.at((0, 1.22, 0)):
            k.ball(0x4f8fc0, (0, 0, 0), .16, 1)
            for rx, rz, q, c in ((0, 0, .66, GOLD), (1.1, .3, .62, BRONZE), (PI / 2, 0, .58, GOLD), (.6, 1.1, .54, GOLD)):
                with k.at((0, 0, 0), 0, 1, rx, rz): [k.box(c, (math.sin(a) * q, -.03, math.cos(a) * q), (q * .34, .06, .035), (0, a, 0), b=0) for a in [i / 20 * TAU for i in range(20)]]
            k.rod(GOLD, (-.3, -.62, 0), (.3, .62, 0), .022, 5)
    [standard(k, (x, .06, 1.95), 2.4, .62, 1.25) for x in (-1.55, .55)]; hang(k, (-.35, 2.2, .72), .55, .62); efeu(k, (-1.5, 0, -.9), 1.0, 2.3, -PI / 2 - .3, 55); table(k, (1.5, .06, -.9), .8, .5, .4); k.box(0xf0e4c4, (1.5, .47, -.9), (.6, .02, .36), (0, .2, 0), b=0); k.ball(0x4f8fc0, (1.75, .58, -1.0), .11, 1); busch(k, (-1.8, .06, 1.2), .3, 3)
def vwache(k):                                                          # Alte Garnison: runder Fechtplatz mit Rängen, Trophäensäule aus Schild und gekreuzten Schwertern, Übungspuppen
    k.ao = 1.2; platz(k); R = 1.95
    for i in range(20):
        a = i / 20 * TAU
        if abs((a + PI) % TAU - PI) < .42: continue
        lv = 3 if 5 < i < 16 else 2; lv = 1 if i in (12, 13) else lv
        with k.at((0, .06, 0), a):
            for j in range(lv): k.box(pal(k, KALK), (0, 0, 1.18 + j * .29), (.42 + j * .1, .26 * (j + 1), .3), b=.02)
            if lv == 3: mauer(k, -.33, .33, .22, lambda x: 1.95 if i not in (6, 10, 15) else 1.4, KALK[0], [(0, .3, .95, .55)], R + .02, 0); k.box(KALK[1], (0, 1.95, R + .02), (.68, .12, .32), b=.02) if i not in (6, 10, 15) else None; [k.box(pal(k, ZIE), (math.sin(b) * .19, 1.42 + math.cos(b) * .17, R + .14), (.11, .12, .06), (0, 0, -b), b=0) for b in (-1.2, -.4, .4, 1.2)]
    k.cyl(0xd8c08a, (0, .07, 0), 1.2, .05, 20); k.cyl(0xc9ae76, (0, .1, 0), .8, .03, 16)
    with k.at((0, .1, -.35)):
        k.box(KALK[2], (0, 0, 0), (.8, .3, .8), b=.04); k.box(KALK[1], (0, .28, 0), (.6, .16, .6), b=.03); saeule(k, (0, .42, 0), 1.7, .2)
        with k.at((0, 2.75, .08)): k.cyl(BRONZE, (0, 0, -.06), .56, .1, 20, 1, (PI / 2, 0, 0)); k.cyl(T, (0, 0, .03), .47, .05, 20, .96, (PI / 2, 0, 0), m='t'); k.ball(GOLD, (0, 0, .1), .14, 1); [k.ball(GOLD, (math.sin(a) * .5, math.cos(a) * .5, .06), .04, 0) for a in [i / 8 * TAU for i in range(8)]]
        for s in (1, -1): k.beam(STEEL, (-s * .5, 2.05, -.06), (s * .62, 3.7, -.06), .13, .05, .01); k.beam(GOLD, (-s * .62, 2.24, -.06), (-s * .28, 2.02, -.06), .07, .09, .01); k.beam(HOLZ, (-s * .5, 2.05, -.06), (-s * .66, 1.82, -.06), .07, .07, .01)
    [dummy(k, p, 2, q) for p, q in (((-.75, .1, .5), .5), ((.75, .1, .5), -.5))]; rackw(k, (-1.0, .1, -.55), .9, 'spear', 5, .7); rackw(k, (1.0, .1, -.55), -.9, 'sword', 5, .7); [standard(k, (s * .98, .06, 1.95), 2.5, .62, 1.3) for s in (1, -1)]; [(k.box(KALK[1], (s * 1.35, .06, 1.75), (.55, .8, .55), b=.04), helmet(k, (s * 1.35, .98, 1.75), BRONZE, 0xb5382e, 2.2)) for s in (1, -1)]; [hang(k, (math.sin(a) * 1.78, 1.9, math.cos(a) * 1.78), .4, .85, a + PI) for a in (2.5, 3.77)]; efeu(k, (-2.0, 0, -.7), .9, 1.6, -PI / 2, 35); busch(k, (1.7, .1, -1.2), .3, 3)
def vbuch(k):                                                           # Bibliothek: zweistöckige Säulenfront mit Nischen, blaues Dach, davor ein steinernes Buch
    k.ao = 1.3; platz(k); [k.box(pal(k, KALK), (0, -.02 + i * .12, -.55), (4.2 - i * .24, .14, 2.9 - i * .2), b=.02) for i in range(3)]; y = .34
    with k.at((0, y, -.85)): huelle(k, 3.5, 1.9, 2.9, PUTZ[0], (2.9,) * 4, [(-1.1, .45, 0, .95), (0, .6, 0, 1.15), (1.1, .45, 0, .95), (-1.1, .4, 1.65, .7), (0, .5, 1.6, .8), (1.1, .4, 1.65, .7)], [(-.9, .4, 1.5, .7), (.9, .4, 1.5, .7)], [(0, .4, 1.5, .7)], .22); k.box(0x3a2c20, (0, .02, -.05), (3.0, 2.8, 1.3), b=0); [k.box((0x8a3a2c, 0x3f6f5a, 0xc99a3c, 0x4a5f8a, 0x6a4a7a)[(i * 3 + j) % 5], (-1.3 + i * .13, 1.72 + j * .32, .64), (.1, .26, .05), b=0) for i in range(21) for j in range(2)]
    z = .32
    for x in (-1.62, -.62, .62, 1.62): saeule(k, (x, y, z), 1.38, .13); saeule(k, (x, y + 1.55, z), 1.25 if x < 1 else .6, .11, None, x < 1); k.box(KALK[1], (x, y + 1.38, z - .12), (.5, .17, .62), b=.02)
    k.box(KALK[1], (0, y + 1.36, .14), (3.6, .1, .2), b=.02); [k.box(KALK[1], (x, y + 2.8, z - .12), (1.45, .17, .62), b=.02) for x in (-1.12,)]; k.box(KALK[1], (.3, y + 2.8, z - .12), (1.1, .17, .62), b=.02); k.gablewall(KALK[0], (-1.12, y + 2.97, z - .1), 1.45, .42, .5); k.box(KALK[1], (0, y + 2.88, -.85), (3.75, .13, 2.15), b=.02); [statue(k, (x, y, .24), .82, KALK[1]) for x in (-1.62 + .0,) if 0]
    with k.at((0, y + 3.0, -.85)): dach(k, 3.5, 1.9, 0, .75, [(.6, .5, .32, 1), (-.4, .5, .3, -1)], 6, 11, (0x4f7396, 0x6a8fb0, 0x3f5f80, 0x7a9a9a)); giebel(k, 3.5, 1.9, 0, .73, PUTZ[0], .2)
    with k.at((0, .06, 1.55)):                                          # Buch auf Sockel, Seiten nach oben geschlagen
        k.box(KALK[2], (0, 0, 0), (1.3, .3, .85), b=.04); k.box(KALK[1], (0, .28, 0), (1.1, .16, .66), b=.03); q = .38
        with k.at((0, .62, 0), 0, 1, .45):
            for s in (1, -1):
                V = [(0, 0, -.45), (0, 0, .45), (s * .4, .13, -.45), (s * .4, .13, .45), (s * .85, .05, -.45), (s * .85, .05, .45)]; F = [(0, 1, 3, 2), (2, 3, 5, 4)]; k.add(V + [(a, b - .12, c) for a, b, c in V], [f if s > 0 else tuple(reversed(f)) for f in F] + [(tuple(reversed(f)) if s > 0 else f) for f in [(6, 7, 9, 8), (8, 9, 11, 10)]] + ([(1, 7, 9, 3), (3, 9, 11, 5), (5, 11, 10, 4), (0, 2, 8, 6), (2, 4, 10, 8)] if s > 0 else [(3, 9, 7, 1), (5, 11, 9, 3), (4, 10, 11, 5), (6, 8, 2, 0), (8, 10, 4, 2)]), 0xf6ecd2); [k.box(0x6a5a48, (s * .45, .135 - abs(j % 2) * .0, -.3 + j * .13), (.5 - (j % 3) * .08, .012, .035), (0, 0, -s * .17), b=0) for j in range(5)]; k.box(0x4a5f8a, (s * .45, -.12, 0), (.95, .05, 1.0), (0, 0, s * -.0), b=.01)
            k.box(GOLD, (0, -.1, .47), (.1, .13, .03), b=0)
    [standard(k, (s * 1.5, .06, 1.95), 2.4, .62, 1.25) for s in (1, -1)]; efeu(k, (1.76, .3, -.7), 1.5, 2.8, PI / 2, 80); efeu(k, (1.5, .3, .15), .5, 2.0, 0, 25); [ranke(k, (x, y + 1.36, .45), 1.0, 0, 6) for x in (-.62, 1.2)]; busch(k, (-1.85, .06, 1.3), .28, 3); [k.box((0x8a3a2c, 0xc99a3c, 0x4a5f8a)[i], (1.0 + i * .03, .07 + i * .07, 1.5), (.3, .07, .22), (0, i * .3, 0), b=0) for i in range(3)]
def vpalast(k):                                                         # Palast, 6 × 6: Säulenhalle, goldene Kuppel mit Bruch, vier Ecktürme, Freitreppe, Thronbanner
    k.ao = 1.7; platz(k, 2.95); [k.box(pal(k, KALK), (0, -.02 + i * .16, -.35), (5.7 - i * .3, .18, 4.7 - i * .3), b=.03) for i in range(3)]; y = .46; w, d, h = 4.3, 3.0, 2.5
    with k.at((0, y, -.55)):
        huelle(k, w, d, h, PUTZ[0], (h,) * 4, [(0, 1.0, 0, 1.6), (-1.35, .45, .4, .95), (1.35, .45, .4, .95)], [(-1.2, .45, .8, .9), (0, .45, .8, .9), (1.2, .45, .8, .9)], [(-.7, .45, .8, .9), (.7, .45, .8, .9)], .26); k.box(0x3a2a20, (0, .02, 0), (w - .55, h - .1, d - .55), b=0); [k.box(0xffcf7a, (x, .45, d / 2 - .24), (.4, .85, .03), b=0, m='g') for x in (-1.35, 1.35)]; k.box(0xffb85a, (0, .05, d / 2 - .24), (.9, 1.45, .03), b=0, m='g'); [baender(k, -w / 2, w / 2, s * d / 2, 2.1, s) for s in (1, -1)]; ecken(k, w, d, h); blank(k, -2, 2, .3, 2, -d / 2, 5, -1)
        k.box(KALK[1], (0, h, 0), (w + .35, .18, d + .35), b=.03); [k.box(pal(k, KALK), (x, h + .17, s * (d / 2 + .05)), (.34, k.R(.22, .34), .18), b=.02) for x in [-1.9 + i * .54 for i in range(8)] for s in (1, -1) if k.R() > .15]
    for x in (-1.6, -.95, .95, 1.6): saeule(k, (x, y, 1.45), 2.42, .17)
    k.box(KALK[1], (0, y + 2.4, 1.28), (3.95, .28, .9), b=.03); k.gablewall(KALK[0], (0, y + 2.68, 1.4), 3.8, .85, .5); [k.beam(KALK[1], (s * 1.98, y + 2.7, 1.5), (0, y + 3.65, 1.5), .15, .62, .02) for s in (1, -1)]; sundisc(k, (0, y + 3.0, 1.7), .34); [k.box((ZIE[0], GOLD)[i % 2], (-1.7 + i * .283, y + 2.46, 1.745), (.18, .15, .03), b=0) for i in range(13)]
    with k.at((0, y + h + .15, -.55)):                                  # Tambour mit Fenstern, Kuppel mit Bruch hinten rechts
        r = 1.3; k.cyl(KALK[2], (0, 0, 0), r * .9, .95, 16); [saeule(k, (math.sin(a) * r, 0, math.cos(a) * r), .95, .08) for a in [i / 12 * TAU for i in range(12)]]; [fenster(k, (math.sin(a) * r * .92, .15, math.cos(a) * r * .92), .28, .6, a, 0xffcf7a if i % 3 else DUNKEL) for i, a in enumerate([(j + .5) / 12 * TAU for j in range(12)])]; [k.cyl(KALK[1], (0, .93 + i * .12, 0), r * (1.13 - i * .05), .13, 20) for i in range(2)]
        P = [(1.3 * math.cos(j / 7 * PI / 2), 1.17 + 1.45 * math.sin(j / 7 * PI / 2)) for j in range(7)] + [(.1, 2.62)]
        for i in range(24):
            for j in range(7):
                if (i in (2, 3, 4) and 0 < j < 5) or (i in (1, 5) and 1 < j < 4) or (i == 15 and j == 3): continue
                a, b = i / 24 * TAU, (i + 1) / 24 * TAU; (r0, y0), (r1, y1) = P[j], P[j + 1]; k.add([(math.sin(a) * r0, y0, math.cos(a) * r0), (math.sin(b) * r0, y0, math.cos(b) * r0), (math.sin(b) * r1, y1, math.cos(b) * r1), (math.sin(a) * r1, y1, math.cos(a) * r1)], [(0, 1, 2, 3), (3, 2, 1, 0)], mix((0xe0b04a, 0xc98f34, 0xf0cc70)[(i * 5 + j * 3) % 3], GRUEN, k.R(0, .3) if j > 1 else k.R(.1, .5)))
        [k.tube(0xb07a2c, [(math.sin(a) * (R + .03), Y + .02, math.cos(a) * (R + .03)) for R, Y in P], .035, 4) for a in [i / 8 * TAU for i in range(8)]]; k.cyl(KALK[1], (0, 2.6, 0), .28, .35, 10); [k.rod(GOLD, (math.sin(a) * .22, 2.9, math.cos(a) * .22), (math.sin(a) * .22, 3.2, math.cos(a) * .22), .03, 5) for a in (0, 1.57, 3.14, 4.71)]; k.cone(GOLD, (0, 3.18, 0), .32, .4, 10); mast(k, (0, 3.5, 0), 1.2, .95, .55)
    for sx in (1, -1):
        for sz in (1, -1):
            H = 3.6 if not (sx > 0 and sz < 0) else 2.4
            with k.at((sx * 2.4, .1, sz * 2.0 - .45)):
                k.cyl(tint(KALK[2], .9), (0, -.3, 0), .5, H + .3, 10); rund(k, .56, H, KALK, 0, None, .32, .38, .06); [k.cyl(ZIE[i], (0, 1.6 + i * .1, 0), .6, .08, 12) for i in (0, 1)]; [fenster(k, (math.sin(a) * .58, H - .85, math.cos(a) * .58), .16, .42, a) for a in (0, PI / 2, PI, -PI / 2)]
                if H > 3: k.cyl(KALK[1], (0, H, 0), .68, .13, 12); conic(k, DACH[0], DACH[1], (0, H + .12, 0), .72, 1.05, 12, 5); k.ball(GOLD, (0, H + 1.22, 0), .07, 1); hang(k, (0, H - 1.0, .66), .45, 1.1) if sz > 0 else None
                else: geroell(k, [(0, H, 0, .3)], KALK, 7); busch(k, (0, H, 0), .4, 4); efeu(k, (.6, 0, 0), .8, 2.3, PI / 2, 45)
    steps(k, (0, .06, 2.12), 2.3, 5, KALK[1], 0, .15, .085); [k.box(KALK[0], (s * 1.35, .0, 2.35), (.34, .55, 1.0), b=.04) for s in (1, -1)]; [(k.cyl(BRONZE, (s * 1.35, .55, 2.65), .1, .2, 10, 2.2), k.cyl(EMBER, (s * 1.35, .74, 2.65), .19, .03, 10, m='g'), k.mark('fire', (s * 1.35, .78, 2.65))) for s in (1, -1)]; [hang(k, (s * 1.28, y + 2.36, 1.72), .52, 1.5) for s in (1, -1)]; hang(k, (0, y + 2.36, 1.74), .8, .7); [standard(k, (s * 2.05, .06, 2.7), 2.9, .75, 1.6) for s in (1, -1)]
    efeu(k, (-2.16, y, -.6), 1.8, 2.5, -PI / 2, 80); efeu(k, (2.16, y, 0), 1.2, 1.9, PI / 2, 45); [ranke(k, (x, y + 2.4, 1.75), l, 0, 7) for x, l in ((-1.6, 1.4), (.95, 1.0))]; [busch(k, p, .32, 3) for p in ((-2.6, .06, 2.2), (2.6, .06, 1.1), (-2.6, .06, -2.7))]
ALL = {'vs_h0': h_dach, 'vs_h1': h_offen, 'vs_h2': h_halb, 'vs_h3': h_arkade, 'vs_h4': h_villa, 'vs_h5': h_grund, 'vs_k0': h_turm, 'vs_k1': h_kate, 'vs_k2': h_stumpf, 'vs_k3': h_garten, 'vs_r0': rest(0), 'vs_r1': rest(1), 'vs_r2': rest(2), 'vs_r3': rest(3), 'vs_wall0': wall(0), 'vs_wall1': wall(1), 'vs_wall2': wall(2), 'vs_end': wall_end, 'vs_turm0': turm(0), 'vs_turm1': turm(1), 'vs_tor': tor, 'vs_bresche': bresche, 'vs_kai0': kai(0), 'vs_kai1': kai(1), 'vs_terr': terrasse, 'vs_brueck': bruecke, 'vs_deck': deck, 'vs_treppe': treppe, 'vs_aq': vs_aq, 'vs_bogen': vs_bogen, 'vs_aqend': vs_aqend, 'vs_aqstumpf': vs_aqstumpf, 'vs_banner': vs_banner, 'vs_schale': vs_schale, 'vs_glut': vs_glut, 'vs_brunnen': vs_brunnen, 'vs_kraut': vs_kraut, 'vs_platten': platten, 'vs_allee0': allee(0), 'vs_allee1': allee(1), 'vmarkt': vmarkt, 'vschmied': vschmied, 'vtempel': vtempel, 'vkorn': vkorn, 'vbau': vbau, 'vstern': vstern, 'vwache': vwache, 'vbuch': vbuch, 'vpalast': vpalast}
