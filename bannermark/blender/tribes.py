# Völker 4–7: 4 Weitgras (Steppe), 5 Grünstrom (Regenwald), 6 Jadehöh (Bergland), 7 Sturmküste (Seefahrer).
# Haupthallen (4×4 Zellen), Wohnhäuser (2×2), Volksbauten (3×3), dazu für alle Völker Häfen (3×4) und der Geschützturm (2×2). Alle Muster sind frei erfunden.
from common import *
from mathutils import Vector
import age0 as A0
# ---------- Flächen und Muster auf gewölbten Körpern ----------
def tdoor(k, p, w=.5, h=.8, ry=0, arch=False, c=WOOD2, fr=STONE2, step=True):
    """Tür mit Rahmen und Beschlägen (sparsamer als door)"""
    with k.at(p, ry):
        F = lambda x0, y0, x1, y1, z, c, m='v': k.add([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)], c, m, jit=.05); a = lambda q, y, n=6: [(math.cos(i / n * PI) * q, y + math.sin(i / n * PI) * q * .75) for i in range(n + 1)]; k.box(fr, (0, 0, 0), (w + .2, h, .1), b=0)
        if arch: A = a(w / 2 + .1, h); n = len(A); k.add([(x, y, z) for z in (-.05, .05) for x, y in A], [tuple(range(n, 2 * n))] + [(i, n + i, n + i + 1, i + 1)[::-1] for i in range(n - 1)], fr); k.add([(x, y, .056) for x, y in a(w / 2, h - .01)], [tuple(range(n))], mix(c, DARK, .4)); k.box(tint(fr, 1.15), (0, h + w * .36, .01), (.12, .15, .12), b=0)
        F(-w / 2, 0, w / 2, h - (0 if arch else .04), .052, DARK); [F(-w / 2 + w * i / 4 + .008, .01, -w / 2 + w * (i + 1) / 4 - .008, h - (0 if arch else .05), .06, mix(c, DARK, k.R(0, .35))) for i in range(4)]; [F(-w / 2 + .02, h * y, w / 2 - .02, h * y + .04, .066, IRON) for y in (.2, .7)]; k.box(0xd9b04a, (w * .3, h * .45, .07), (.04, .05, .03), b=0); step and k.box(fr, (0, -.01, .16), (w + .24, .07, .24), b=0)
def hearth(k, p, s=1.):
    """Feuerstelle (sparsamer als fire)"""
    with k.at(p, 0, s): [k.box(mix(STONE, STONE3, k.R()), (math.cos(i / 8 * TAU) * .2, 0, math.sin(i / 8 * TAU) * .2), (.1, .07, .09), (0, k.R(0, 3), 0), b=0) for i in range(8)]; k.cyl(0x2a211c, (0, 0, 0), .16, .02, 7); [k.rod(BARK, (math.cos(a) * .15, .02, math.sin(a) * .15), (-math.cos(a) * .04, .17, -math.sin(a) * .04), .026, 4) for a in (0, 1.3, 2.6, 3.9, 5.1)]; k.ball(EMBER, (0, .04, 0), .08, 0, .2, m='g'); k.mark('fire', (0, .05, 0))
def rsurf(P, n, lean=0., ph=0.):
    """Oberfläche eines n-eckigen Drehkörpers mit Profil P = [(r, y), …]: S(Winkel, 0…1, Abstand) → Punkt. Facette 0 liegt vorn (+z)"""
    s = TAU / n; m = len(P) - 1
    def S(a, f, o=0.):
        x = min(m - 1e-6, max(0, f * m)); j = int(x); t = x - j; (r0, y0), (r1, y1) = P[j], P[j + 1]; dr, dy = r1 - r0, y1 - y0; L = math.hypot(dr, dy); g = ((a - ph + s / 2) % s) - s / 2
        r = (r0 + dr * t + o * dy / L) * math.cos(s / 2) / math.cos(g); y = y0 + dy * t - o * dr / L; return (math.sin(a) * r, y, math.cos(a) * r - lean * y)
    return S
def skin(k, S, P, c=T, m='t', o=.022, jit=0, back=False):
    """Flacher Aufleger auf der Oberfläche S; P = Ecken (u, v). Die Sichtseite zeigt immer nach außen"""
    V = [Vector(S(u, v, o)) for u, v in P]; n = sum((V[i].cross(V[(i + 1) % len(V)]) for i in range(len(V))), Vector()); u, v = (sum(q[i] for q in P) / len(P) for i in (0, 1)); d = Vector(S(u, v, o + .1)) - Vector(S(u, v, o))
    if n.dot(d) < 0: V.reverse()
    F = [tuple(range(len(V)))]; k.add([tuple(q) for q in V], F + ([tuple(reversed(F[0]))] if back else []), c, m, jit=jit)
def cover(k, S, a0, a1, v0, v1, c=T, m='t', nu=3, nv=2, o=.05, jit=.02):
    """Tuch, das der Wölbung folgt"""
    for i in range(nu):
        for j in range(nv): u = lambda t: a0 + (a1 - a0) * t / nu; v = lambda t: v0 + (v1 - v0) * t / nv; skin(k, S, [(u(i), v(j)), (u(i + 1), v(j)), (u(i + 1), v(j + 1)), (u(i), v(j + 1))], c, m, o, jit)
def ringband(k, S, n, v0, v1, c=T, m='t', o=.022, skip=(), jit=.01):
    s = TAU / n; [skin(k, S, [(i * s - s / 2, v0), (i * s + s / 2, v0), (i * s + s / 2, v1), (i * s - s / 2, v1)], c, m, o, jit) for i in range(n) if i not in skip]
def sheet2(k, P, c=T, m='t', jit=.02, n=None):
    """Freies Tuch aus Punkten, von beiden Seiten sichtbar"""
    q = tuple(range(len(P))); k.add(P, [q, tuple(reversed(q))], c, m, jit=jit)
def exx(k, c, P, x0, x1, m='v', jit=None, p=(0, 0, 0)):
    """Umriss P = [(z, y), …] entlang x ausgezogen (z. B. Treppenwangen, Giebel)"""
    n = len(P); A = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); P = list(P) if A > 0 else list(reversed(P))
    V = [(p[0] + x0, p[1] + y, p[2] + z) for z, y in P] + [(p[0] + x1, p[1] + y, p[2] + z) for z, y in P]; k.add(V, [tuple(range(n)), tuple(reversed(range(n, 2 * n)))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], c, m, jit=jit)
def courses(k, P, rows, s, c, c2, o=.013, gap=.016, jit=.05, half=True):
    """Quaderlagen auf der Viereckfläche P = (unten links, unten rechts, oben rechts, oben links), von außen gesehen"""
    A, B, C, D = map(Vector, P); n = (B - A).cross(D - A).normalized() * o; L, H = (B - A).length, (D - A).length; q = lambda u, v: tuple((A * (1 - u) + B * u) * (1 - v) + (D * (1 - u) + C * u) * v + n); m = max(1, round(L / s)); g, h = gap / L / 2, gap / H / 2
    for j in range(rows):
        U = [0] + [(i + (.5 if half and j % 2 else 1)) / m + k.R(-.12, .12) / m for i in range(m if half and j % 2 else m - 1)] + [1]
        for a, b in zip(U, U[1:]): k.add([q(a + g, j / rows + h), q(b - g, j / rows + h), q(b - g, (j + 1) / rows - h), q(a + g, (j + 1) / rows - h)], [(0, 1, 2, 3)], mix(c, c2, k.R()), jit=jit)
def tier(k, p, w, d, h, tap, c, c2, rows=2, s=.42, top=True, joint=.68, sides=(0, 1, 2, 3)):
    """Stufe aus fugengenauen Quadern mit geneigten Wänden"""
    with k.at(p):
        a, b = w / 2, d / 2; e, f = a - tap, b - tap; k.add([(-a, 0, -b), (a, 0, -b), (a, 0, b), (-a, 0, b), (-e, h, -f), (e, h, -f), (e, h, f), (-e, h, f)], [(4, 7, 6, 5), (3, 2, 6, 7), (1, 0, 4, 5), (2, 1, 5, 6), (0, 3, 7, 4)], tint(c, joint), jit=.03)
        for q in sides:
            W, D = (a, b) if q % 2 == 0 else (b, a)
            with k.at((0, 0, 0), q * PI / 2): courses(k, ((-W, 0, D), (W, 0, D), (W - tap, h, D - tap), (-W + tap, h, D - tap)), rows, s, c, c2)
        if top:                                                         # Deckplatte mit Randplatten, die Mitte bleibt glatt
            k.box(mix(c, c2, .3), (0, h - .02, 0), (2 * e + .1, .06, 2 * f + .1), b=0)
            for q in range(4):
                W, D = (e + .05, f + .05) if q % 2 == 0 else (f + .05, e + .05); b_ = min(.52, D * .8)
                with k.at((0, h + .04, 0), q * PI / 2): courses(k, ((-W, 0, D), (W - b_, 0, D), (W - b_, 0, D - b_), (-W, 0, D - b_)), 1, .5, c, c2, .006, .03, .06, False)
def hangp(k, p, w=.5, h=.9, ry=0, kind=4, rod=GOLD, tail=3, two=False):
    """Hängendes Banner in Spielerfarbe mit dem Muster des Volks"""
    with k.at(p, ry):
        hang(k, (0, 0, 0), w, h, 0, rod, tail); z = .052; q = w * .2; m = -h * .48; C, D = {4: (0xf2e6c8, 0xa8452e), 5: (0xf6e7a8, 0x3f8a4a), 6: (0xf0c24a, 0x2f8f7c), 7: (0xf4efe0, 0xd9b04a)}[kind]
        if kind == 4: [k.add([(-q, m + y, z), (0, m + y - q * .9, z), (q, m + y, z), (q, m + y + q * .4, z), (0, m + y - q * .5, z), (-q, m + y + q * .4, z)], [(0, 1, 4, 5), (1, 2, 3, 4)], c, jit=0) for y, c in ((q * 1.5, C), (q * .7, D), (-q * .1, C))]
        elif kind == 5: [k.add([(0, m, z), (math.sin(a - .4) * q, m + math.cos(a - .4) * q, z), (math.sin(a) * q * 1.5, m + math.cos(a) * q * 1.5, z), (math.sin(a + .4) * q, m + math.cos(a + .4) * q, z)], [(0, 3, 2, 1)], C if i % 2 else D, jit=0) for i, a in enumerate([i / 6 * TAU for i in range(6)])]
        elif kind == 6: [k.box(c, (0, m + (i - 1) * q * .62, z), (q * 2.2 * (1 - i * .3), q * .56, .012), b=0) for i, c in enumerate((D, C, D))]
        else: [k.beam(C, (-q, m + y, z), (0, m + y + q * .6, z), q * .34, .012, 0) or k.beam(C, (0, m + y + q * .6, z), (q, m + y, z), q * .34, .012, 0) for y in (0, -q * .8)]; k.cyl(D, (0, m + q * 1.7, z - .006), q * .42, .014, 8, 1, (PI / 2, 0, 0))
# ---------- 4 Weitgras ----------
CRM, TAN, SMK, RUST, OCK, INK = 0xeadcbc, 0xd0ae7a, 0x9c8460, 0xa8452e, 0xd48e36, 0x35474f
SOD, SOD2, SOIL, STEP = 0x86984a, 0xa9a655, 0x8a6a44, 0xa39456
def tipi(k, p, r, h, ry=0, n=14, pat=0, poles=8, rows=5, flaps=True, door=True, c=CRM, c2=TAN, pen=2, pins=True, S_=None):
    """Großes Stangenzelt: Fellbahnen mit Erdfarben-Mustern, gekreuzte Stangen, Rauchklappen, Eingang nach +z"""
    with k.at(p, ry):
        s = TAU / n; e = .83 * h; ln = .13 * r / e; S = rsurf([(r, 0), (r * .1, e)], n, ln)
        for j in range(rows):
            for i in range(n): a = i * s; g = (j + .5) / rows; skin(k, S, [(a - s / 2, j / rows), (a + s / 2, j / rows), (a + s / 2, (j + 1) / rows), (a - s / 2, (j + 1) / rows)], mix(mix(c, c2, k.R(0, .6)), SMK, max(0, g - .55) * 1.6), 'v', 0, .05)
        tri = lambda v0, v1, c, m='v', o=.03, st=1, w=.5: [skin(k, S, [(i * s - s * w, v0), (i * s + s * w, v0), (i * s, v1)], c, m, o) for i in range(n) if i % st == 0 and (i or v0 > .34)]; dia = lambda v, q, w, c, m='v', o=.028, st=2: [skin(k, S, [(i * s, v - q), (i * s + s * w, v), (i * s, v + q), (i * s - s * w, v)], c, m, o) for i in range(1, n) if i % st == 0]
        if pat == 0: ringband(k, S, n, .045, .185, skip=(0,)); ringband(k, S, n, .2, .222, INK, 'v', skip=(0,)); tri(.222, .34, RUST); ringband(k, S, n, .6, .72); ringband(k, S, n, .58, .6, OCK, 'v'); ringband(k, S, n, .72, .74, OCK, 'v'); dia(.465, .065, .34, INK); dia(.465, .035, .18, OCK, o=.04)
        elif pat == 1: ringband(k, S, n, .02, .06, INK, 'v', skip=(0,)); tri(.06, .33, T, 't'); tri(.06, .17, OCK, o=.045, w=.28); ringband(k, S, n, .66, .93); ringband(k, S, n, .62, .645, RUST, 'v'); dia(.5, .05, .25, RUST, st=1)
        else: ringband(k, S, n, .03, .07, RUST, 'v', skip=(0,)); ringband(k, S, n, .09, .25, skip=(0,)); dia(.17, .06, .3, CRM, o=.034, st=1); ringband(k, S, n, .27, .295, OCK, 'v', skip=(0,)); ringband(k, S, n, .52, .64); ringband(k, S, n, .5, .52, INK, 'v'); tri(.64, .74, RUST)
        if door:
            q = .34 * s; skin(k, S, [(-q, 0), (q, 0), (q * 1.1, .2), (q * .6, .3), (-q * .6, .3), (-q * 1.1, .2)], 0x2a1b12, 'v', .03); skin(k, S, [(-q, 0), (-q * 1.1, .2), (-q * .6, .3), (q * .6, .3), (q * .3, .33), (-q * .5, .34), (-q * 1.5, .22), (-q * 1.45, 0)], c2, 'v', .045)
            A, B = S(q * 1.05, .02, .03), S(q * .9, .27, .03); k.add([A, (A[0] + r * .2, A[1] + .02, A[2] + r * .16), (B[0] + r * .12, B[1] - .02, B[2] + r * .12), B], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0); k.rod(WOOD, (A[0] + r * .2, 0, A[2] + r * .16), (B[0] + r * .12, B[1] + .06, B[2] + r * .12), .018, 4)
        if pins: [k.rod(BONE, S(-.1 * s, v, .03), S(.1 * s, v, .03), .012, 3) for v in (.39, .45, .51, .57, .77, .83)]
        if flaps:
            for g in (1, -1): A, B = S(g * .12, .97, .01), S(g * .3 * s, .64, .02); D, C = (g * r * .33, e * .97, A[2] + r * .16), (g * r * .27, e * .7, B[2] + r * .05); sheet2(k, [A, B, C, D], mix(c, c2, .5), 'v'); sheet2(k, [(D[0] * .86, D[1] + .004, D[2] + .012), (C[0] * .84, C[1] + .01, C[2] + .012), (C[0] * 1.02, C[1], C[2] + .012), (D[0] * 1.02, D[1] + .01, D[2] + .012)], T); k.rod(WOOD2, D, (g * r * 1.04, 0, -r * .5), .016, 4)
        for i in range(poles):
            a = (i + .5) / poles * TAU; z = -ln * e; b = (-math.sin(a) * r * .26, h * k.R(.97, 1.02), z - math.cos(a) * r * .26); k.rod(mix(WOOD, BARK, k.R()), (math.sin(a) * r * .07, e * .95, z + math.cos(a) * r * .07), b, .024 + r * .008, 5, .7)
            if i < pen: d = 1 if b[0] > 0 else -1; sheet2(k, [b, (b[0], b[1] - .13, b[2]), (b[0] + d * .34, b[1] - .05, b[2] + .04)], T)
        k.cyl(ROPE, (0, e * .97, -ln * e), r * .12, .07, 8); [k.box(WOOD, S(i * s + s / 2, 0, .05), (.035, .09, .035), b=0) for i in range(n)]; k.mark('smoke', (0, e * 1.02, -ln * e))
def lodge(k, p, r, h, ry=0, n=16, ent=.8, hole=True, sods=26, rugs=((.5, 1.05), (-1.05, -.5)), w=.62, dh=.84, P=None, door=True, dens=2):
    """Rundes Erdhaus: Grassodendach über schrägen Stämmen, Eingangstunnel, gewebte Decken auf dem Dach"""
    with k.at(p, ry):
        P = P or [(r, 0), (r * .97, h * .22), (r * .91, h * .42), (r * .76, h * .65), (r * .52, h * .85), (r * .2, h)]; S = rsurf(P, n); m = len(P) - 1; s = TAU / n; gap = math.asin(min(.9, (w / 2 + .12) / r))
        for j in range(m):
            for i in range(n): a = i * s; skin(k, S, [(a - s / 2, j / m), (a + s / 2, j / m), (a + s / 2, (j + 1) / m), (a - s / 2, (j + 1) / m)], mix(SOIL, SOD, k.R(0, .35)) if j == 0 else mix(SOD, SOD2, k.R()), 'v', 0, .09)
        for i in range(n * dens):
            a = (i + .5) * s / dens; b = (a + PI) % TAU - PI
            if abs(b) > gap or not door: k.rod(mix(BARK, WOOD, k.R()), S(a, 0, .09), S(a, 1.28 / m, .05), .055, 5, .8)
        [skin(k, S, [(a + math.sin(t) * q / r, v + math.cos(t) * q * .28) for t in [i / 6 * TAU + k.R(-.2, .2) for i in range(6)]], mix(SOD, k.pick([0x9fb253, 0xb9ad5c, 0x74883f]), k.R(.3, .9)), 'v', .025, .05) for a, v, q in [(k.R(0, TAU), k.R(.36, .88), k.R(.14, .26)) for _ in range(sods)]]
        [tuft(k, S(k.R(0, TAU), k.R(.3, .85), 0), k.R(1.1, 1.8)) for _ in range(sods // 2)]
        for a0, a1 in rugs: rug(k, S, a0, a1, .4, .8)
        if hole:
            y = P[-1][1]; R = P[-1][0]; k.cyl(0x2a211c, (0, y - .02, 0), R, .05, 8); k.cyl(EMBER, (0, y + .03, 0), R * .5, .01, 6, m='g'); [k.rod(BARK, (math.sin(a) * R * 1.15 - math.cos(a) * R * .6, y + .05, math.cos(a) * R * 1.15 + math.sin(a) * R * .6), (math.sin(a) * R * 1.15 + math.cos(a) * R * .6, y + .05, math.cos(a) * R * 1.15 - math.sin(a) * R * .6), .05, 5) for a in [i / 6 * TAU for i in range(6)]]; k.mark('smoke', (0, y + .2, 0))
        if door: tunnel(k, (0, 0, r * .86), w, dh, ent + r * .1)
def tunnel(k, p, w, h, L):
    """Eingangstunnel aus Stämmen mit Grasdach und Türdecke in Spielerfarbe"""
    with k.at(p):
        for g in (1, -1): k.box(0x4a3524, (g * w / 2, 0, L / 2), (.1, h, L), b=0); [k.rod(mix(BARK, WOOD, k.R()), (g * (w / 2 + .05), (i + .5) * h / 4, 0), (g * (w / 2 + .05), (i + .5) * h / 4, L), h / 8.4, 5) for i in range(4)]; k.rod(WOOD, (g * (w / 2 + .04), 0, L + .02), (g * (w / 2 - .02), h + .16, L + .02), .075, 6)
        k.box(0x241811, (0, 0, L - .1), (w, h, .04), b=0); k.rod(WOOD, (-w / 2 - .22, h + .07, L + .02), (w / 2 + .22, h + .07, L + .02), .075, 6); q = w / 2 + .2; k.add([(-q, h + .05, 0), (q, h + .05, 0), (q, h + .05, L), (-q, h + .05, L), (-q * .7, h + .24, 0), (q * .7, h + .24, 0), (q * .7, h + .22, L - .05), (-q * .7, h + .22, L - .05)], [(4, 7, 6, 5), (3, 2, 6, 7), (2, 1, 5, 6), (0, 3, 7, 4)], SOD, jit=.08); [tuft(k, (k.R(-.6, .6) * q, h + .22, k.R(.1, .9) * L), 1.4) for _ in range(5)]
        sheet2(k, [(-w * .48, h - .02, L - .03), (-w * .06, h - .02, L - .03), (-w * .22, .06, L + .04), (-w * .48, .04, L + .02)], T); sheet2(k, [(w * .48, h - .02, L - .03), (w * .14, h - .02, L - .03), (w * .34, .5 * h, L + .03), (w * .48, .06, L + .02)], T); k.box(T, (0, h + .232, L * .55), (w * .72, .015, L * .62), b=0, m='t'); [k.box(OCK, (0, h + .238, L * .55 + g * L * .25), (w * .72, .016, .05), b=0) for g in (1, -1)]
def rug(k, S, a0, a1, v0, v1, nu=2, nv=2, o=.06):
    """Gewebte Decke mit eigenem Streifen- und Rautenmuster"""
    cover(k, S, a0, a1, v0, v1, T, 't', nu, nv, o); d = v1 - v0; [cover(k, S, a0, a1, v0 + d * x, v0 + d * (x + w), c, 'v', nu, 1, o + .012) for x, w, c in ((0, .06, CRM), (.1, .09, RUST), (.82, .09, RUST), (.94, .06, CRM))]
    for i in range(nu): u = a0 + (a1 - a0) * (i + .5) / nu; e = (a1 - a0) / nu; skin(k, S, [(u, v0 + d * .3), (u + e * .3, v0 + d * .5), (u, v0 + d * .7), (u - e * .3, v0 + d * .5)], OCK, 'v', o + .016); skin(k, S, [(u, v0 + d * .4), (u + e * .15, v0 + d * .5), (u, v0 + d * .6), (u - e * .15, v0 + d * .5)], INK, 'v', o + .024)
def blankets(k, a, b, h=.75, n=3):
    """Leine mit gewebten Decken"""
    L = math.dist(a, b)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])):
        [(k.rod(WOOD, (g * L / 2, 0, .12), (g * L / 2 - g * .02, h + .06, -.02), .028, 5), k.rod(WOOD, (g * L / 2, 0, -.14), (g * L / 2 - g * .02, h + .06, .02), .028, 5)) for g in (1, -1)]; k.rod(WOOD2, (-L / 2 - .08, h, 0), (L / 2 + .08, h, 0), .024, 5); w = (L - .12) / n
        for i in range(n):
            x = -L / 2 + .06 + w * (i + .5); t = i % 2 == 0; q = w * .44; y = h - k.R(.48, .58)
            for z in (.035, -.035): sheet2(k, [(x - q, h + .03, 0), (x + q, h + .03, 0), (x + q, y, z * 2.4), (x - q, y, z * 2.4)], T if t else OCK, 't' if t else 'v', 0)
            [k.box(c, (x, h - u, .032 + u * .085), (q * 2.02, .045, .012), b=0) for u, c in ((.16, RUST if t else INK), (.26, CRM), (.36, RUST if t else INK))]
def bowrack(k, p, ry=0, n=4):
    """Gestell mit Bögen und Köchern"""
    with k.at(p, ry):
        w = n * .16 + .1; [k.rod(WOOD, (g * w / 2, 0, 0), (g * w / 2, .62, 0), .028, 5) for g in (1, -1)]; [k.rod(WOOD2, (-w / 2 - .05, y, 0), (w / 2 + .05, y, 0), .022, 4) for y in (.2, .58)]
        for i in range(n):
            x = -w / 2 + .13 + i * .16; B = [(x, .06, .06), (x, .24, .15), (x, .44, .16), (x, .64, .15), (x, .82, .05)]; k.tube(mix(WOOD2, 0xb0703c, k.R()), B, .017, 4); k.rod(0xf0e8d0, B[0], B[-1], .006, 3)
        k.cyl(HIDE2, (w / 2 + .1, .16, .05), .05, .36, 6, 1.15, (-.1, 0, -.15)); k.cyl(T, (w / 2 + .13, .38, .035), .062, .08, 6, 1, (-.1, 0, -.15), m='t'); [k.rod(CUT, (w / 2 + .14 + u, .48, .02), (w / 2 + .18 + u, .66, .0), .01, 3) for u in (-.03, 0, .03)]
def screen(k, a, b, h=.8, n=3, lean_=.16):
    """Windschirm aus bemalten Fellbahnen; die Vorderseite liegt rechts der Strecke a → b"""
    L = math.dist(a, b)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])):
        w = L / n; [(k.rod(mix(WOOD, BARK, k.R()), (-L / 2 + i * w, 0, .03), (-L / 2 + i * w, h + .2, -lean_ - .04), .03, 5, .8), k.rod(WOOD, (-L / 2 + i * w, 0, -.42), (-L / 2 + i * w, h * .9, -lean_ + .02), .024, 4)) for i in range(n + 1)]
        for i in range(n):
            x0, x1 = -L / 2 + i * w + .02, -L / 2 + (i + 1) * w - .02; q = lambda x, t, o=.0: (x, .05 + t * h, -lean_ * t + o); sheet2(k, [q(x0, 0), q(x1, 0), q(x1, 1), q((x0 + x1) / 2, .95), q(x0, 1)], mix(CRM, TAN, k.R()), 'v', .04); [sheet2(k, [q(x0, u, g * .014), q(x1, u, g * .014), q(x1, v, g * .014), q(x0, v, g * .014)], T) for u, v in ((.58, .88),) for g in (1, -1)]; q_ = (x0 + x1) / 2; sheet2(k, [q(q_ - w * .4, .1, .014), q(q_ + w * .4, .1, .014), q(q_, .46, .014)], RUST, 'v', 0); sheet2(k, [q(q_ - w * .2, .1, .024), q(q_ + w * .2, .1, .024), q(q_, .28, .024)], OCK, 'v', 0)
def pen(k, P, c=BARK, h=.42):
    """Koppelzaun aus Stangen entlang der Punkte P"""
    for a, b in zip(P, P[1:]):
        n = max(1, round(math.dist(a, b) / .62)); Q = [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]; [k.rod(mix(c, WOOD, k.R()), (x, 0, z), (x + k.R(-.03, .03), h * k.R(1.0, 1.2), z), .036, 5, .8) for x, z in Q]; [k.rod(mix(WOOD, WOOD2, k.R()), (a[0], h * f + k.R(-.02, .02), a[1]), (b[0], h * f + k.R(-.02, .02), b[1]), .024, 4) for f in (.45, .85)]
def pony(k, p, ry=0, c=0x9a6238, s=1., rug_=True, patch=None):
    """Steppenpferd mit Satteldecke in Spielerfarbe"""
    from war import horse
    with k.at(p, ry, s):
        horse(k, (0, 0, 0), 0, c); patch and [k.blob(patch, (x, y, z), (.05, .075, .08), 0, .1) for x, y, z in ((.085, .47, -.14), (-.085, .46, .12), (.07, .5, .17))]
        if rug_: k.cyl(T, (0, .44, -.1), .138, .2, 8, 1, (PI / 2, 0, 0), m='t'); k.cyl(OCK, (0, .44, -.12), .134, .025, 8, 1, (PI / 2, 0, 0)); k.cyl(OCK, (0, .44, .115), .134, .025, 8, 1, (PI / 2, 0, 0))
def stakes(k, P, h=.95, s=.21, r=.075):
    """Palisade entlang der Punkte P"""
    for a, b in zip(P, P[1:]):
        n = max(1, round(math.dist(a, b) / s))
        for i in range(n): f = (i + .5) / n; x, z = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f; q = h * k.R(.92, 1.08); k.rod(mix(WOOD, BARK, k.R()), (x, 0, z), (x, q, z), r, 5, .95); k.cone(CUT, (x, q - .01, z), r * .98, .15, 5)
        k.rod(WOOD2, (a[0], h * .6, a[1]), (b[0], h * .6, b[1]), .035, 4)
def cache(k, p, ry=0, w=.9, h=.75):
    """Vorratsgestell auf Pfosten mit Dach aus Fell"""
    with k.at(p, ry):
        d = w * .62; [k.rod(BARK, (x * w / 2, 0, z * d / 2), (x * w / 2, h + .5 + (z < 0) * .18, z * d / 2), .035, 5) for x in (1, -1) for z in (1, -1)]; [k.box(mix(WOOD2, WOOD, k.R()), (0, h, (i - 1.5) * d / 4), (w + .12, .045, d / 4 * .9), b=0) for i in range(4)]; sack(k, (-w * .28, h + .04, 0), 0xd8bf90, 1.0); sack(k, (-w * .02, h + .04, -.06), 0xc9a878, .95); k.cyl(HIDE, (w * .12, h + .1, .05), .07, w * .3, 6, 1, (0, 0, -PI / 2)); k.cyl(RUST, (w * .12, h + .22, -.04), .06, w * .3, 6, 1, (0, 0, -PI / 2))
        y = h + .5; sheet2(k, [(-w * .62, y - .02, d * .66), (w * .62, y - .02, d * .66), (w * .58, y + .2, -d * .6), (-w * .58, y + .2, -d * .6)], T); sheet2(k, [(-w * .62, y - .004, d * .6), (w * .62, y - .004, d * .6), (w * .615, y + .02, d * .46), (-w * .615, y + .02, d * .46)], CRM, 'v')
def h04(k):                                                             # Häuptlingslager: großes bemaltes Stangenzelt, zwei kleine Zelte, Pferde
    yard(k, 5.8, 5.8, STEP); tipi(k, (0, 0, -.5), 1.5, 3.45, 0, 16, 0, 9); tipi(k, (-2.05, 0, .75), .78, 1.75, .5, 10, 1, 6, 4, False, pen=1, pins=False); tipi(k, (2.0, 0, -1.75), .8, 1.8, -.35, 10, 2, 6, 4, False, pen=1, pins=False)
    [standard(k, (s * 1.02, 0, 1.6), 1.75, .46, .95, WOOD, OCK) for s in (1, -1)]; [k.box(c, (0, .035 + i * .008, 1.75), (w, .02, d), b=0, m=m) for i, (c, w, d, m) in enumerate(((T, .74, 1.15, 't'), (RUST, .74, .1, 'v'), (CRM, .3, .62, 'v'), (T, .18, .42, 't')))]
    pen(k, [(1.25, .55), (2.75, .45), (2.78, 2.35), (1.45, 2.6)], BARK, .4); pony(k, (2.05, 0, 1.15), -.7, 0xa86a3c, 1.12); pony(k, (2.0, 0, 1.95), 1.9, 0xe6dccb, 1.05, True, 0x8a5a38)
    hearth(k, (-.95, 0, 2.35), 1.15); bench(k, (-1.5, 0, 2.5), PI / 2 - .3, .5); A0.rack(k, (-2.45, 0, -.75), PI / 2 - .2, 'hide', .8); blankets(k, (-2.35, 2.1), (-1.6, 1.65), .62, 2); basket(k, (.75, 0, .95), 1.1, 0xc06a3a); jar(k, (-.8, 0, .95), 1.05, 0xb0703c); sack(k, (-2.2, 0, -1.5), 0xd8bf90, 1.1); k.mark('spots', (0, 0, 2.35), PI)
def h14(k):                                                             # Erdhaus der Ältesten: Grassodenkuppel zwischen zwei hohen Zelten
    yard(k, 5.85, 5.85, STEP); [tipi(k, (s * 1.85, 0, -1.75), 1.05, 4.15 if s < 0 else 3.85, s * .25, 14, 1 if s > 0 else 2, 8) for s in (1, -1)]; lodge(k, (0, 0, -.15), 1.78, 2.0, 0, 18, .75, True, 30, ((.48, 1.12), (-1.12, -.48)), .7, .95)
    with k.at((0, 1.95, -.15)): [k.rod(BARK, (x * .42, -.25, z * .42), (x * .3, .55, z * .3), .05, 5) for x in (1, -1) for z in (1, -1)]; S = rsurf([(.68, .5), (.06, 1.15)], 8); ringband(k, S, 8, 0, 1, HIDE, 'v', 0, jit=.08); ringband(k, S, 8, .1, .45); ringband(k, S, 8, .5, .56, RUST, 'v'); [k.rod(WOOD, (math.sin(a) * .07, 1.05, math.cos(a) * .07), (-math.sin(a) * .22, 1.55, -math.cos(a) * .22), .025, 4) for a in [(i + .5) / 6 * TAU for i in range(6)]]
    [standard(k, (s * 1.15, 0, 2.4), 2.0, .56, 1.15, WOOD, OCK) for s in (1, -1)]; pen(k, [(-2.8, .35), (-1.75, .6), (-1.65, 2.35), (-2.65, 2.6), (-2.8, .35)], BARK, .42); pony(k, (-2.25, 0, 1.15), .5, 0x6e4630, 1.12); pony(k, (-2.2, 0, 1.95), 2.2, 0xd9a866, 1.05)
    cache(k, (2.35, 0, .55), -PI / 2 + .25, .95, .6); blankets(k, (1.75, 2.45), (2.65, 1.75), .72, 3); hearth(k, (.0, 0, 2.6), .95); bowrack(k, (1.75, 0, 1.45), .25, 3); basket(k, (-1.35, 0, 1.75), 1.1, 0xd9a23a); jar(k, (1.1, 0, 1.7), 1.15, 0xa9683a); jar(k, (1.32, 0, 1.6), .9, 0xc98a4a); k.mark('spots', (.0, 0, 2.2), PI)
def h24(k):                                                             # Große Ratshalle: Erdwall, Laterne aus Stämmen, hohes Zeltdach, Palisadenring
    yard(k, 5.9, 5.9, STEP); n = 16; R = 2.12; P = [(R, 0), (R * .97, .5), (R * .93, .95), (R * .8, 1.45), (R * .64, 1.85)]; z0 = -.35; lodge(k, (0, 0, z0), R, 1.8, 0, n, .75, False, 30, ((.6, 1.3), (-1.3, -.6), (2.0, 2.7), (-2.7, -2.0)), .9, 1.15, P)
    with k.at((0, 0, z0)):
        S = rsurf([(1.28, 1.7), (1.24, 2.65)], n); ringband(k, S, n, 0, 1, 0x4e3622, 'v', 0, jit=.05); s = TAU / n; [k.rod(mix(WOOD, BARK, k.R()), S(i * s + s / 2, 0, .04), S(i * s + s / 2, 1, .05), .075, 6) for i in range(n)]
        [(skin(k, S, [(i * s - s * .28, .3), (i * s + s * .28, .3), (i * s + s * .28, .78), (i * s - s * .28, .78)], GLOW, 'g', .02), k.rod(DARK, S(i * s, .3, .03), S(i * s, .78, .03), .018, 4)) for i in range(n) if i % 2 == 0]; [k.cyl(mix(WOOD, DARK, .3), (0, y, 0), 1.36, .1, n, 1, ph=s / 2) for y in (1.78, 2.56)]
        e, H = 4.75, 5.55; C = rsurf([(1.68, 2.52), (1.0, 3.45), (.5, 4.2), (.13, e)], n); m = 6
        for j in range(m):
            for i in range(n): a = i * s; skin(k, C, [(a - s / 2, j / m), (a + s / 2, j / m), (a + s / 2, (j + 1) / m), (a - s / 2, (j + 1) / m)], mix(mix(CRM, TAN, k.R(0, .65)), SMK, max(0, j - 3) * .25), 'v', 0, .05); j == 0 and skin(k, C, [(a - s / 2, 0), (a + s / 2, 0), (a + s * .25, -.0001), (a, 0)], RUST, 'v', 0)
        ringband(k, C, n, .05, .21); ringband(k, C, n, .215, .24, INK, 'v'); ringband(k, C, n, .0, .035, RUST, 'v'); [skin(k, C, [(i * s - s / 2, .24), (i * s + s / 2, .24), (i * s, .4)], RUST if i % 2 else OCK, 'v', .03) for i in range(n)]; ringband(k, C, n, .55, .72); ringband(k, C, n, .52, .55, OCK, 'v'); ringband(k, C, n, .72, .745, INK, 'v'); [skin(k, C, [(i * s, .075), (i * s + s * .25, .13), (i * s, .185), (i * s - s * .25, .13)], CRM, 'v', .034) for i in range(n)]
        for i in range(10): a = (i + .5) / 10 * TAU; b = (-math.sin(a) * .46, H * k.R(.98, 1.03), -math.cos(a) * .46); k.rod(mix(WOOD, BARK, k.R()), (math.sin(a) * .1, e - .12, math.cos(a) * .1), b, .04, 5, .7); d = 1 if b[0] > 0 else -1; i in (1, 3, 6) and sheet2(k, [b, (b[0], b[1] - .17, b[2]), (b[0] + d * .44, b[1] - .07, b[2] + .05)], T)
        k.cyl(ROPE, (0, e - .08, 0), .17, .1, 8); k.mark('smoke', (0, e + .1, 0)); [k.beam(BARK, (math.sin(a) * 1.3, 2.1, math.cos(a) * 1.3), (math.sin(a) * 1.62, 2.55, math.cos(a) * 1.62), .07, .07, 0) for a in [(i + .5) * PI / 4 for i in range(8)]]
    for s in (1, -1):                                                   # Torgiebel aus gekreuzten Stämmen
        k.rod(BARK, (s * 1.0, 0, 2.5), (-s * .32, 2.75, 2.28), .09, 6, .8); k.rod(BARK, (s * 1.0, 0, 2.5), (s * 1.02, .4, 2.5), .12, 6)
    k.rod(WOOD, (-.82, 1.45, 2.36), (.82, 1.45, 2.36), .07, 6); hangp(k, (0, 2.0, 2.44), .56, .62, 0, 4, OCK, 2)
    stakes(k, [(-1.35, 2.72), (-2.35, 2.45), (-2.75, 1.5), (-2.78, -1.6), (-2.2, -2.6), (2.2, -2.6), (2.78, -1.6), (2.75, 1.5), (2.35, 2.45), (1.35, 2.72)], .8, .235, .075); [(k.rod(WOOD, (x, 0, z), (x, 2.15, z), .075, 6), k.ball(OCK, (x, 2.2, z), .1, 0), hangp(k, (x, 1.95, z + .1), .56, 1.15, 0, 4, OCK)) for x, z in ((-1.35, 2.72), (1.35, 2.72))]; [mast(k, (s * 2.6, 0, -2.2), 2.1, .72, .46, knob=OCK) for s in (1, -1)]
    pony(k, (2.15, 0, 1.75), -.5, 0xe6dccb, 1.1, True, 0x7a5236); bowrack(k, (-2.2, 0, 1.85), .35, 4); [(k.cyl(STONE3, (s * .72, 0, 2.75), .14, .22, 8, .8), k.cyl(0x6b5140, (s * .72, .2, 2.75), .1, .1, 8, 1.6), k.ball(EMBER, (s * .72, .34, 2.75), .1, 0, .1, m='g'), k.mark('fire', (s * .72, .32, 2.75))) for s in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
def fhome_4_0(k):                                                       # Zelt einer Reiterfamilie
    yard(k, 2.8, 2.8, STEP, 13); tipi(k, (-.1, 0, -.2), 1.02, 2.3, .15, 12, 0, 7, 4, True, pen=1); A0.rack(k, (1.08, 0, .55), PI / 2, 'meat', .6); basket(k, (-.95, 0, .85), 1., 0xc06a3a); k.box(T, (.15, .04, 1.1), (.5, .02, .42), (0, .2, 0), b=0, m='t'); k.box(OCK, (.15, .045, 1.1), (.5, .02, .08), (0, .2, 0), b=0); [k.rock(STONE, (math.sin(a) * 1.12 - .1, 0, math.cos(a) * 1.12 - .2), k.R(.06, .09), 7) for a in (1.2, 2.2, 3.4, 4.4, 5.2)]
def fhome_4_1(k):                                                       # Erdhaus mit Deckenleine
    yard(k, 2.85, 2.85, STEP, 13); lodge(k, (-.08, 0, -.3), 1.06, 1.25, .12, 12, .42, True, 8, ((.6, 1.45), (-1.45, -.6)), .5, .68, None, True, 1); blankets(k, (.55, 1.22), (1.28, .72), .62, 2); jar(k, (-.75, 0, 1.0), 1.05, 0xa9683a); basket(k, (-1.05, 0, .7), 1., 0xd9a23a); mast(k, (-1.15, 0, -1.0), 1.75, .5, .32, knob=OCK)
def fhome_4_2(k):                                                       # Erdhaus mit Zeltlaterne und Pferd
    yard(k, 2.9, 2.9, STEP, 13); P = [(1.14, 0), (1.1, .36), (1.02, .68), (.8, .98), (.6, 1.14)]; lodge(k, (0, 0, -.28), 1.14, 1.15, 0, 12, .42, False, 5, ((.62, 1.4), (-1.4, -.62)), .54, .74, P, True, 1)
    with k.at((0, 0, -.28)): n = 12; s = TAU / n; S = rsurf([(.58, 1.08), (.56, 1.4)], n); ringband(k, S, n, 0, 1, 0x4e3622, 'v', 0); [k.rod(mix(WOOD, BARK, k.R()), S(i * s + s / 2, 0, .03), S(i * s + s / 2, 1, .03), .045, 5) for i in range(n)]; C = rsurf([(.86, 1.32), (.44, 1.9), (.07, 2.45)], n); [ringband(k, C, n, j / 4, (j + 1) / 4, mix(CRM, TAN, k.R()), 'v', 0, jit=.06) for j in range(4)]; ringband(k, C, n, .06, .28); ringband(k, C, n, .3, .33, INK, 'v'); ringband(k, C, n, .6, .75); [skin(k, C, [(i * s - s / 2, .33), (i * s + s / 2, .33), (i * s, .48)], RUST, 'v', .03) for i in range(n)]; [k.rod(WOOD, (math.sin(a) * .06, 2.35, math.cos(a) * .06), (-math.sin(a) * .24, 2.85, -math.cos(a) * .24), .024, 4) for a in [(i + .5) / 6 * TAU for i in range(6)]]; k.mark('smoke', (0, 2.6, 0))
    pony(k, (1.12, 0, .85), -.35, 0xa86a3c, .95); pen(k, [(.72, 1.32), (1.35, 1.2)], BARK, .36); jar(k, (-.95, 0, .95), 1.1, 0xa9683a)
def uniq_4(k):                                                          # Ratsfeuer: Versammlungskreis mit Windschirmen, Fahnen und Vorratsgestell
    yard(k, 4.45, 4.45, STEP); [k.cyl(mix(0xb59a62, SOIL, i * .4), (0, i * .03, .1), 1.62 - i * .42, .06, 18) for i in range(2)]; [k.cyl(mix(STONE, STONE2, k.R()), (math.sin(a) * .6, .06, .1 + math.cos(a) * .6), .13, .13, 6, .8, (0, a, 0)) for a in [i / 13 * TAU for i in range(13)]]
    k.cyl(0x2a211c, (0, .08, .1), .52, .03, 12); [k.rod(BARK, (math.sin(a) * .44, .1, .1 + math.cos(a) * .44), (-math.sin(a) * .07, .72, .1 - math.cos(a) * .07), .06, 6, .8) for a in [i / 7 * TAU for i in range(7)]]; [k.ball(EMBER, (k.R(-.2, .2), .16, .1 + k.R(-.2, .2)), k.R(.1, .16), 0, .2, m='g') for _ in range(6)]; k.mark('fire', (0, .3, .1)); k.mark('fire', (.16, .22, .22)); k.mark('smoke', (0, 1.0, .1))
    for a in (PI / 2 + .25, -PI / 2 - .25, PI * .78, -PI * .78, .85, -.85):   # Sitzbänke mit Decken
        with k.at((math.sin(a) * 1.28, 0, .1 + math.cos(a) * 1.28), a):
            k.cyl(mix(BARK, WOOD, .4), (-.4, .12, 0), .12, .8, 7, .95, (0, 0, -PI / 2)); k.box(CUT, (0, .19, 0), (.78, .045, .2), b=0); [k.box(DARK, (g * .28, 0, 0), (.1, .1, .24), b=0) for g in (1, -1)]; k.box(T, (-.12, .2, 0), (.34, .05, .25), b=0, m='t'); k.box(OCK, (-.12, .2, .127), (.34, .03, .012), b=0); k.box(RUST, (.2, .2, 0), (.2, .048, .24), b=0)
    R = 1.98; Q = [(math.sin(a) * R, .05 + math.cos(a) * R) for a in [PI * .5 + PI * i / 5 for i in range(6)]]; [screen(k, Q[i + 1], Q[i], .95, 2, .14) for i in (0, 1, 3, 4)]
    tp = [(math.sin(a) * 1.95, .05 + math.cos(a) * 1.95) for a in (PI * .9, -PI * .9)]; [(k.rod(WOOD, (x, 0, z), (x * .96, 2.9, z), .07, 6, .8), k.ball(OCK, (x * .96, 2.95, z), .09, 0), hangp(k, (x * .96, 2.7, z + .1), .62, 1.35, 0, 4, OCK)) for x, z in tp]; cache(k, (0, 0, -2.0), 0, .72, .85); [mast(k, (s * 1.9, 0, 1.55), 2.3, .7, .46, knob=OCK) for s in (1, -1)]
    for x, z in ((-1.0, 1.9), (-.62, 2.05)): k.cyl(HIDE2, (x, 0, z), .15, .24, 10, .9); k.cyl(T, (x, .08, z), .152, .08, 10, 1, m='t'); k.cyl(CRM, (x, .235, z), .142, .02, 10)      # Trommeln
    jar(k, (.75, 0, 1.95), 1.15, 0xa9683a); basket(k, (1.05, 0, 1.85), 1.1, 0xd9a23a); basket(k, (-2.0, 0, .75), 1.0, 0xc06a3a); pile(k, (2.0, 0, .75), 2, 3, .5, .06, PI / 2); k.mark('spots', (0, 0, 1.9), PI)
# ---------- 5 Grünstrom ----------
PALM, PALM2, PALM3, BAM, BAM2, TEAKW, JUNG = 0xa08a48, 0xc2a85e, 0x77723c, 0xcdb268, 0xa98a48, 0x7a5232, 0x74753c
BLOOM = [0xe84a5f, 0xf6b22c, 0xf7f0e0, 0xd65aa8, 0xff7a3a]
def lsurf(P, a=0., nS=4, nA=8):
    """Oberfläche eines Langdachs mit runden Enden (Grundriss: Strecke ±a entlang x, Profil P = [(Abstand, Höhe), …]); a = 0 ergibt ein Runddach. u zählt Stationen ab vorn links"""
    A = nS if a else 0; U = [(-a + 2 * a * i / A, 0.) for i in range(A)] + [(a, PI * i / nA) for i in range(nA)] + [(a - 2 * a * i / A, PI) for i in range(A)] + [(-a, PI + PI * i / nA) for i in range(nA)]; N = len(U); m = len(P) - 1
    def S(u, f, o=0.):
        x = min(m - 1e-6, max(0, f * m)) if f >= 0 else f * m; j = int(max(0, x)); t = x - j; (r0, y0), (r1, y1) = P[j], P[j + 1]; dr, dy = r1 - r0, y1 - y0; L = math.hypot(dr, dy); r = r0 + dr * t + o * dy / L; y = y0 + dy * t - o * dr / L; u %= N; i = int(u); g = u - i; pt = lambda c, b: (c + math.sin(b) * r, math.cos(b) * r); A_, B_ = pt(*U[i % N]), pt(*U[(i + 1) % N]); return (A_[0] + (B_[0] - A_[0]) * g, y, A_[1] + (B_[1] - A_[1]) * g)
    S.N, S.a, S.A, S.nA, S.P = N, a, A, nA, P; return S
def palmroof(k, P, a=0., rows=6, s=.3, nS=4, nA=8, ridge=True, c=PALM, c2=PALM2, c3=PALM3, p=(0, 0, 0), ry=0, tuft_=True):
    """Palmblattdach: Lagen überlappender, ausgefranster Blattbündel"""
    with k.at(p, ry):
        S = lsurf(P, a, nS, nA); m = len(P) - 1
        for i in range(S.N): [skin(k, S, [(i, j / m), (i + 1, j / m), (i + 1, (j + 1) / m), (i, (j + 1) / m)], mix(c, 0x2a2212, .55), 'v', 0, .03, True) for j in range(m)]
        for j in range(rows):
            f0, f1 = j / rows - .03, (j + 1.25) / rows; y = min(m - 1e-6, max(0, f0 * m)); i = int(y); r = P[i][0] + (P[i + 1][0] - P[i][0]) * (y - i)
            seg = ([(0, S.A, 2 * a)] if a else []) + [(S.A, S.A + nA, PI * r)] + ([(S.A + nA, 2 * S.A + nA, 2 * a)] if a else []) + [(2 * S.A + nA, 2 * S.A + 2 * nA, PI * r)]
            for u0, u1, L in seg:
                n = max(2, round(L / s)); w = (u1 - u0) / n
                for q in range(n):
                    u = u0 + (q + (.5 if j % 2 else 0)) * w; g = k.R(-.25, .25) / rows; V = [S(u + .02 * w, f0 + .1 / rows, .05), S(u + w * .28, f0 + g - .16 / rows, .085), S(u + w * .62, f0 + g * .4 - .02 / rows, .075), S(u + w * .98, f0 + g, .06), S(u + w, min(.999, f1), .02), S(u, min(.999, f1), .02)]; k.add(V, [(0, 1, 2, 3, 4, 5)] + ([(5, 4, 3, 2, 1, 0)] if j == 0 else []), mix(mix(c, c2, k.R()), c3, .55 * k.R() if j else .6), jit=.06)
        y = P[-1][1]; r = P[-1][0]
        if ridge and a:
            k.rod(c3, (-a - r - .12, y + .02, 0), (a + r + .12, y + .02, 0), .1 + r * .3, 7); [k.beam(TEAKW, (x, y - .1, g * .24), (x + .04, y + .3, -g * .08), .045, .045, 0) for x in [-a + 2 * a * i / max(1, round(a * 3.2)) for i in range(max(1, round(a * 3.2)) + 1)] for g in (1, -1)]
        elif ridge: k.cone(c3, (0, y - .1, 0), r + .2, .36, 8); k.cyl(ROPE, (0, y + .02, 0), r + .1, .05, 8)
        return S
def bud(k, c, p, r=.04, m='v'): x, y, z = p; k.add([(x, y + r, z), (x + r, y, z), (x, y, z + r), (x - r, y, z), (x, y, z - r), (x, y - r * .8, z)], [(0, 2, 1), (0, 3, 2), (0, 4, 3), (0, 1, 4), (5, 1, 2), (5, 2, 3)], c, m, jit=.04)
def herb(k, p, s=.14, c=0x5f9a3e, fl=None, n=5):
    """Staude: flach ausgebreitete Blätter, von oben gut sichtbar"""
    x, y, z = p; t = k.R(0, 2)
    for i in range(n): a = t + i / n * TAU; q = lambda r, h, b=0.: (x + math.sin(a + b) * r * s, y + h * s, z + math.cos(a + b) * r * s); V = [q(.08, .1), q(.62, .75, .32), q(1.15, .5), q(.62, .75, -.32)]; k.add(V, [(0, 3, 2, 1)], mix(c, 0x9cc458, k.R(0, .6)), jit=.08)
    if fl is not None: bud(k, fl, (x, y + s * .85, z), s * .3)
def banana(k, p, s=1., fruit=True):
    """Bananenstaude mit großen, überhängenden Blättern"""
    with k.at(p, k.R(0, 6), s):
        k.rod(0x8f8a48, (0, 0, 0), (.04, .95, .02), .085, 6, .62); n = 7
        for i in range(n):
            a = i / n * TAU + k.R(-.15, .15); L = k.R(.62, .82); q = lambda t, y, b: (.04 + math.sin(a) * t * L + math.cos(a) * b, .93 + y, .02 + math.cos(a) * t * L - math.sin(a) * b); c = mix(0x4f8f38, 0x8abf4a, k.R()); w = .14; hb = k.R(.2, .34); M = [q(.05, .02, 0), q(.45, hb, 0), q(.85, hb * .5, 0), q(1.1, -.12, 0)]; A = [q(.4, hb - .05, w), q(.85, hb * .5 - .06, w * .9)]; B = [q(.4, hb - .05, -w), q(.85, hb * .5 - .06, -w * .9)]
            V = M + A + B; F = [(0, 4, 1), (4, 5, 2, 1), (5, 3, 2), (0, 1, 6), (6, 1, 2, 7), (7, 2, 3)]; k.add(V, F, c, jit=.1); k.add(V, [tuple(reversed(f)) for f in F], tint(c, .7), jit=.05)
        if fruit: k.rod(0x6f7a3a, (.06, .92, .02), (.2, .72, .1), .02, 4); [bud(k, 0xf2cf3c, (.2 + math.sin(a) * .05, .62, .1 + math.cos(a) * .05), .055) for a in (0, 2.1, 4.2)]
def garland(k, a, b, sag=.2, n=9):
    """Blütengirlande zwischen zwei Punkten"""
    P = [tuple(a[j] + (b[j] - a[j]) * i / n - (sag * 4 * (i / n) * (1 - i / n) if j == 1 else 0) for j in range(3)) for i in range(n + 1)]; k.tube(0x5f8f3a, P, .018, 3)
    for i in range(n): m = tuple((P[i][j] + P[i + 1][j]) / 2 for j in range(3)); bud(k, BLOOM[i % 5], (m[0], m[1] - .02, m[2]), .062)
def parrot(k, p, ry=0, c=0xd8382e, c2=0x2f7fc0, s=1.):
    with k.at(p, ry, s): k.ball(c, (0, .13, 0), (.06, .1, .065), 0, 0, (.3, 0, 0)); k.ball(c, (0, .25, .04), .05, 0); k.cone(0x2a2622, (0, .245, .075), .025, .06, 4, (2.0, 0, 0)); [k.box(c2, (g * .06, .06, -.02), (.02, .13, .09), (.35, 0, 0), b=0) for g in (1, -1)]; k.box(c2, (0, -.14, -.1), (.05, .22, .02), (.35, 0, 0), b=0); k.box(0xf2c23c, (0, .13, -.052), (.1, .05, .02), b=0)
def perch(k, p, h=1.0, two=True):
    k.rod(TEAKW, p, (p[0], p[1] + h, p[2]), .035, 5); k.rod(TEAKW, (p[0] - .24, p[1] + h, p[2]), (p[0] + .24, p[1] + h, p[2]), .025, 5); parrot(k, (p[0] - .12, p[1] + h + .02, p[2]), .3); two and parrot(k, (p[0] + .14, p[1] + h + .02, p[2]), -.4, 0x3fa04a, 0xf2b22c)
def boat(k, p, L, W, H, ry=0, c=TEAKW, n=9, sheer=.5, flat=.35, t=.035, fill=1.8, inner=None):
    """Offenes Boot (Bug +x), innen hohl; L, W = halbe Länge und Breite, fill = Völligkeit"""
    with k.at(p, ry):
        w = lambda u: W * max(.03, 1 - abs(u) ** fill) ** .8; Q = []
        for i in range(n + 1): u = -1 + 2 * i / n; b = w(u); e = H + abs(u) ** 2.4 * H * sheer; g = abs(u) ** 4 * H * .7; Q.append((u * L * (1 + .04 * abs(u)), b, e, g))
        for i in range(n):
            (x0, b0, e0, g0), (x1, b1, e1, g1) = Q[i], Q[i + 1]
            for s in (1, -1):
                f = lambda x, b, e, g, d: [(x, g + d * .9, 0), (x, g + (e - g) * .38 + d * .5, s * max(.004, b * (.55 + flat) - d)), (x, e, s * max(.004, b - d))]; O = f(x0, b0, e0, g0, 0) + f(x1, b1, e1, g1, 0); I = f(x0, b0, e0, g0, t) + f(x1, b1, e1, g1, t); F = [(0, 3, 4, 1), (1, 4, 5, 2)]; G = [tuple(reversed(q)) for q in F]; R = [O[2], O[5], I[5], I[2]]
                if s < 0: F, G = G, F
                cc = mix(c, 0x4a2f1c, .25 * (i % 2)); s > 0 and i in (n // 3, n - n // 3 - 1) and n > 8 and k.box(CUT, (x0, e0 - .07, 0), (.13, .025, b0 * 1.9), b=0); k.add(O, F, cc, jit=.05); k.add(I, G[1:], inner or tint(c, .8), jit=.05); s > 0 and k.add([I[1], I[4], (I[4][0], I[4][1], -I[4][2]), (I[1][0], I[1][1], -I[1][2])], [(0, 1, 2, 3)], mix(inner or c, CUT, .35), jit=.08); k.add(R, [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)], tint(c, 1.35), jit=.02); k.add([(x, y - .035, z * 1.02 + s * .008) for x, y, z in (O[2], O[5])] + [(x, y - .09, z * 1.0 + s * .006) for x, y, z in (O[5], O[2])], [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)], tint(c, .62), jit=0)
def canoe(k, p, L=.95, ry=0, c=0x8a5a34, pad=True):
    """Einbaum mit Streifen in Spielerfarbe"""
    with k.at(p, ry):
        boat(k, (0, 0, 0), L, .2, .2, 0, c, 8, .55, .3, .03, 2.4)
        for e in (1, -1): [k.add([(e * L * x0, .2 + y0, g * z0), (e * L * x1, .2 + y1, g * z1), (e * L * x1, .06 + y1, g * z1 * .9), (e * L * x0, .06 + y0, g * z0 * .93)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0) for g in (1, -1) for x0, x1, y0, y1, z0, z1 in ((.6, .74, .03, .055, .168, .137),)]
        [k.box(BAM, (x * L, .16, 0), (.09, .02, .34), b=0) for x in (-.35, .2)]
        if pad: k.rod(BAM2, (-.2 * L, .2, .05), (.55 * L, .23, .02), .014, 4); k.add([(.5 * L, .235, -.06), (.78 * L, .24, -.05), (.82 * L, .24, .05), (.5 * L, .235, .07)], [(3, 2, 1, 0)], BAM)
def hammock(k, a, b, w=.42, sag=.22, n=6):
    """Hängematte in Spielerfarbe mit gewebten Streifen"""
    P = [tuple(a[j] + (b[j] - a[j]) * (.12 + .76 * i / n) - (sag * 4 * (i / n) * (1 - i / n) if j == 1 else 0) for j in range(3)) for i in range(n + 1)]; d = math.hypot(b[0] - a[0], b[2] - a[2]); nx, nz = -(b[2] - a[2]) / d, (b[0] - a[0]) / d; q = lambda i, s: (P[i][0] + nx * s * w / 2 * math.sin((i + .6) / (n + 1.2) * PI), P[i][1] + abs(s) * .07, P[i][2] + nz * s * w / 2 * math.sin((i + .6) / (n + 1.2) * PI)); k.rod(ROPE, a, P[0], .012, 3); k.rod(ROPE, P[-1], b, .012, 3)
    for i in range(n): t = i % 2 == 0; sheet2(k, [q(i, 1), q(i + 1, 1), q(i + 1, 0), q(i, 0)], T if t else 0xf2d27a, 't' if t else 'v', 0); sheet2(k, [q(i, 0), q(i + 1, 0), q(i + 1, -1), q(i, -1)], T if t else 0xf2d27a, 't' if t else 'v', 0)
def lily(k, p, r=.26, fl=None):
    """Riesenseerose: Blatt mit aufgebogenem Rand, evtl. mit Blüte"""
    n = 10; t = k.R(0, 6); c = mix(0x5f9f48, 0x86bc58, k.R()); A = [(p[0] + math.sin(t + i / n * TAU) * r, p[1], p[2] + math.cos(t + i / n * TAU) * r) for i in range(n)]; B = [(p[0] + (x - p[0]) * 1.08, p[1] + r * .2, p[2] + (z - p[2]) * 1.08) for x, _, z in A]; k.add(A, [tuple(range(n))], c); [k.add([A[i], A[(i + 1) % n], B[(i + 1) % n], B[i]], [(0, 1, 2, 3), (3, 2, 1, 0)], tint(0xa85a5a, 1.0) if i % 1 else mix(c, 0xb0605a, .5), jit=.03) for i in range(n)]
    for i in range(4): a = t + i * TAU / 4; k.add([p, (p[0] + math.sin(a - .03) * r * .95, p[1] + .004, p[2] + math.cos(a - .03) * r * .95), (p[0] + math.sin(a + .03) * r * .95, p[1] + .004, p[2] + math.cos(a + .03) * r * .95)], [(0, 1, 2)], tint(c, 1.35), jit=0)
    if fl is not None: bloom(k, (p[0] + r * .3, p[1] + .02, p[2]), r * .55, fl)
def bloom(k, p, r=.14, c=0xf7dfe8, c2=0xf6b22c, n=6, tilt=.55):
    for j in range(2):
        for i in range(n): a = (i + j * .5) / n * TAU; q = lambda d, h, b=0.: (p[0] + math.sin(a + b) * d * r, p[1] + h * r, p[2] + math.cos(a + b) * d * r); s = 1 - j * .35; sheet2(k, [q(.08, .05), q(.6 * s, (.35 + j * .3) * tilt * 1.6, .38), q(1.0 * s, (.75 + j * .5) * tilt * 1.4), q(.6 * s, (.35 + j * .3) * tilt * 1.6, -.38)], mix(c, WHITE_, .25 * j), 'v', .03)
    bud(k, c2, (p[0], p[1] + r * .35, p[2]), r * .25)
WHITE_ = 0xffffff
def cane(k, p, w, h, d, c=BAM, s=.13, sides=(0, 1, 2, 3)):
    """Wand aus Bambusrohr mit Querbändern"""
    with k.at(p):
        k.box(tint(BAM2, .5), (0, 0, 0), (w - .02, h, d - .02), b=0)
        for q in sides:
            W, D = (w, d) if q % 2 == 0 else (d, w)
            with k.at((0, 0, 0), q * PI / 2): courses(k, ((-W / 2, 0, D / 2), (W / 2, 0, D / 2), (W / 2, h, D / 2), (-W / 2, h, D / 2)), 1, s, c, BAM2, .012, .022); [k.box(0x8a5a32, (0, h * f, D / 2 + .01), (W + .02, .045, .03), b=0) for f in (.22, .78)]
def deck(k, p, w, d, h, c=TEAKW, post=True, nx=3, nz=2, under=True):
    """Plattform aus Bohlen auf Pfählen, Oberkante p.y + h"""
    with k.at(p):
        n = max(3, round(w / .2)); [k.box(mix(c, WOOD2, k.R(0, .8)), (-w / 2 + w * (i + .5) / n, h - .05, 0), (w / n * .93, .05, d * k.R(.97, 1.02)), b=0) for i in range(n)]; [k.rod(BARK, (-w / 2 - .06, h - .09, g * (d / 2 - .12)), (w / 2 + .06, h - .09, g * (d / 2 - .12)), .045, 5) for g in (1, -1)]
        if under: k.box(0x2e2416, (0, .01, 0), (w - .25, h - .09, d - .25), b=0)
        if post: [k.rod(mix(BARK, TEAKW, k.R()), (-w / 2 + .08 + (w - .16) * i / (nx - 1), 0, -d / 2 + .06 + (d - .12) * j / (nz - 1)), (-w / 2 + .08 + (w - .16) * i / (nx - 1), h + .02, -d / 2 + .06 + (d - .12) * j / (nz - 1)), .055, 5) for i in range(nx) for j in range(nz)]
def stilthut(k, p, w=1.2, d=.95, st=.45, wh=.55, rh=1.0, ry=0, over=.24, rows=4, rail_=True, cloth_=True, lad=True, s=.32):
    """Pfahlhaus mit Bambuswänden und Palmblattdach, Eingang nach +z"""
    with k.at(p, ry):
        deck(k, (0, 0, .12), w + .16, d + .5, st); cane(k, (0, st, 0), w, wh, d); k.box(0x241a10, (0, st, d / 2 + .0), (w * .34, wh * .88, .05), b=0); [k.box(TEAKW, (g * w * .2, st, d / 2 + .03), (.06, wh * .95, .05), b=0) for g in (1, -1)]; sheet2(k, [(-w * .17, st + wh * .9, d / 2 + .05), (w * .03, st + wh * .9, d / 2 + .05), (-w * .06, st + .06, d / 2 + .1), (-w * .17, st + .04, d / 2 + .07)], T)
        R = d / 2 + over; a = max(0, (w - d) / 2); S = palmroof(k, [(R, st + wh - .12), (R * .6, st + wh + rh * .46), (.05, st + wh + rh)], a, rows, s, 2, 6)
        if cloth_: A = S.A; [flowercloth(k, S, u, q, .16, .97, .12, 2) for u, q in (((A / 2, 1.), (A + 6 + A / 2, 1.), (A + 3, .5), (2 * A + 9, .5)) if A else ((0, .5), (3, .5), (6, .5), (9, .5)))]
        if rail_: [k.rod(BAM, (g * (w / 2 + .05), st, .12 + d / 2 + .2), (g * (w / 2 + .05), st + .3, .12 + d / 2 + .2), .025, 4) for g in (1, -1)]; [k.rod(BAM, (g * (w / 2 + .05), st + .27, .12 + d / 2 + .2), (g * w * .22, st + .27, .12 + d / 2 + .2), .02, 4) for g in (1, -1)]
        if lad: ladder(k, (0, 0, d / 2 + .62), (0, st + .04, d / 2 + .36), .28)
def urn(k, p, s=1., c=TERRA, n=6):
    """Bauchiger Krug mit Zierband (sparsamer als jar)"""
    with k.at(p, k.R(0, 6), s): rev(k, [(.055, 0), (.108, .09), (.1, .17), (.05, .23), (.066, .28)], c, n); rev(k, [(.11, .1), (.106, .145)], BONE, n, None); k.add([(math.sin(i / n * TAU) * .05, .27, math.cos(i / n * TAU) * .05) for i in range(n)], [tuple(range(n))], 0x2a1c14, jit=0)
def pots(k, p, n=3, s=1.1, r=.2):
    """Töpferware mit Bändern"""
    for i in range(n): a = i * 2.2; urn(k, (p[0] + math.cos(a) * r * (i > 0), p[1], p[2] + math.sin(a) * r * (i > 0)), s * k.R(.8, 1.15), [0xb5603a, 0xd08a4a, 0x8a4a34][i % 3])
def pond(k, p, rx, rz, pads=3, fl=True, edge=True):
    """Kleiner Teich mit Riesenseerosen"""
    n = 16; O = [(math.sin(i / n * TAU) * rx * k.R(.93, 1.05), math.cos(i / n * TAU) * rz * k.R(.93, 1.05)) for i in range(n)]; k.add([(p[0] + x, .062, p[2] + z) for x, z in O], [tuple(range(n))], 0x4aa3a8, jit=0); k.add([(p[0] + x * .75, .066, p[2] + z * .75) for x, z in O], [tuple(range(n))], 0x3b8f9c, jit=0)
    if edge: [k.rock(mix(STONE, 0x8a8a60, k.R()), (p[0] + x * 1.06, .0, p[2] + z * 1.06), k.R(.08, .13), 7) for i, (x, z) in enumerate(O) if i % 2 == 0]; [herb(k, (p[0] + x * 1.15, .02, p[2] + z * 1.15), .17, 0x4f8f3a) for i, (x, z) in enumerate(O) if i % 4 == 1]
    for i in range(pads): a = i / pads * TAU + .5; q = .5 if pads > 1 else 0; lily(k, (p[0] + math.sin(a) * rx * q, .075, p[2] + math.cos(a) * rz * q), min(rx, rz) * k.R(.28, .36), [0xf7dfe8, None, 0xf2a8c4][i % 3] if fl else None)
def flowercloth(k, S, u, w=.5, v0=.12, v1=.97, o=.11, nv=3):
    """Tuchbahn in Spielerfarbe auf dem Palmblattdach, mit Blattmuster"""
    cover(k, S, u - w, u + w, v0, v1, T, 't', max(1, round(w * 2)), nv, o); d = v1 - v0; cover(k, S, u - w, u + w, v0, v0 + d * .05, 0xf6e7a8, 'v', max(1, round(w * 2)), 1, o + .014); cover(k, S, u - w, u + w, v0 + d * .08, v0 + d * .13, 0xd8483c, 'v', max(1, round(w * 2)), 1, o + .014); [skin(k, S, [(u, v0 + d * (b - .09)), (u + w * .45, v0 + d * b), (u, v0 + d * (b + .09)), (u - w * .45, v0 + d * b)], c, 'v', o + .02) for b, c in ((.28, 0xf6e7a8), (.5, 0x3f9a5a))]
def h05(k):                                                             # Rundhaus am Fluss: hohes Palmblattdach auf offenen Pfosten
    yard(k, 5.8, 5.8, JUNG); c = (0, 0, -.45)
    with k.at(c):
        k.cyl(TEAKW, (0, 0, 0), 1.75, .13, 16); k.cyl(BAM2, (0, .12, 0), 1.68, .02, 16); n = 12
        for i in range(n):
            a = (i + .5) / n * TAU; x, z = math.sin(a) * 1.6, math.cos(a) * 1.6; k.rod(mix(TEAKW, BARK, k.R()), (x, .1, z), (x, 1.2, z), .065, 6); b = (i + 1.5) / n * TAU
            if i not in (n - 1,):
                with k.at((math.sin((a + b) / 2) * 1.55, .13, math.cos((a + b) / 2) * 1.55), (a + b) / 2): k.box(mix(BAM2, 0x6a4a2a, .4), (0, 0, -.02), (.76, .46, .04), b=0); courses(k, ((-.38, 0, .0), (.38, 0, .0), (.38, .46, .0), (-.38, .46, .0)), 1, .11, BAM, BAM2); k.box(T, (0, .34, .012), (.78, .1, .02), b=0, m='t')
        hammock(k, (-1.0, .95, .3), (.2, .95, -.9), .5); pots(k, (.7, .13, -.5), 4, 1.3); S = palmroof(k, [(2.2, .78), (1.62, 1.62), (.92, 2.55), (.07, 3.3)], 0, 7, .4, 0, 9); [flowercloth(k, S, u, .5) for u in (3, 15, 7.5, 10.5)]; k.mark('smoke', (0, 3.4, 0))
    with k.at((0, 0, 1.3)): [k.rod(TEAKW, (s * .62, 0, .35), (s * .62, 1.55, .35), .06, 6) for s in (1, -1)]; k.rod(TEAKW, (-.85, 1.5, .35), (.85, 1.5, .35), .05, 6); hangp(k, (0, 1.46, .42), .8, .5, 0, 5, BAM, 2); garland(k, (-.85, 1.5, .42), (.85, 1.5, .42), .16, 7); sheet2(k, [(-.75, 1.52, .33), (.75, 1.52, .33), (.6, 1.55, -.35), (-.6, 1.55, -.35)], PALM2, 'v')
    stilthut(k, (2.05, 0, 1.15), .95, .75, .5, .5, .85, -.35); canoe(k, (-1.75, 0, 2.25), .98, .25); banana(k, (-2.18, 0, -1.8), 1.1); banana(k, (2.2, 0, -1.9), 1.05); banana(k, (-2.45, 0, .55), .85); perch(k, (-1.35, 0, 1.45), 1.05); A0.rack(k, (-2.3, 0, 1.35), PI / 2 + .4, 'fish', .6); hearth(k, (.85, 0, 2.45), 1.0); pots(k, (1.3, 0, 2.1), 3, 1.0); [standard(k, (s * 1.1, 0, 2.55 - (s > 0) * .5), 1.7, .46, .95, TEAKW, BAM) for s in (-1,)]; [herb(k, (x, .02, z), .22, 0x4f8f3a, f) for x, z, f in ((-2.6, -.6, BLOOM[0]), (2.65, -.5, BLOOM[1]), (-1.2, -2.6, BLOOM[3]), (1.3, -2.6, None), (2.6, 2.4, BLOOM[0]), (-2.65, 1.9, None))]; k.mark('spots', (0, 0, 2.4), PI)
def h15(k):                                                             # Langhaus auf Pfählen: Dach fast bis zum Boden, Giebelvorbau, Teich
    yard(k, 5.85, 5.85, JUNG); deck(k, (0, 0, -.75), 4.9, 3.0, .42, TEAKW, True, 6, 2); deck(k, (0, 0, 1.15), 1.7, 1.0, .42, TEAKW, True, 2, 2); cane(k, (0, .42, -.75), 3.9, .75, 1.9)
    S = None
    with k.at((0, 0, -.75)): S = palmroof(k, [(1.62, .72), (1.2, 1.75), (.7, 2.75), (.07, 3.7)], 1.0, 8, .4, 4, 9); [flowercloth(k, S, u, .42, .08) for u in (.45, 3.55, 13.5, 15.5)]; [flowercloth(k, S, u, .5, .12, .9) for u in (8.5, 21.5)]
    with k.at((0, 0, .95)):                                             # Vorbau mit bemaltem Giebel
        [k.rod(TEAKW, (s * .72, 0, .55), (s * .72, 1.5, .55), .08, 6) for s in (1, -1)]; broof(k, 'thatch', (0, 1.35, -.15), 1.5, 1.45, 1.25, 1.7, .22, PI / 2); k.add([(-.78, 1.3, .57), (.78, 1.3, .57), (0, 2.52, .57)], [(0, 1, 2)], BAM2); [k.add([(-w, 1.3 + o, .58 + o * .1), (w, 1.3 + o, .58 + o * .1), (0, 1.3 + o + w * 1.56, .58 + o * .1)], [(0, 1, 2)], c, m, jit=0) for w, o, c, m in ((.68, .04, T, 't'), (.44, .1, 0xf6e7a8, 'v'), (.34, .13, 0x3f8a5a, 'v'), (.2, .17, 0xe84a5f, 'v'))]; k.rod(TEAKW, (-.95, 1.32, .58), (.95, 1.32, .58), .06, 6); [k.beam(TEAKW, (s * 1.05, 1.1, .66), (-s * .22, 2.95, .66), .1, .07, 0) for s in (1, -1)]; garland(k, (-.72, 1.28, .68), (.72, 1.28, .68), .18, 8)
        k.box(0x241a10, (0, .42, -.55), (.7, .85, .06), b=0); [sheet2(k, [(s * .36, 1.25, -.48), (s * .08, 1.25, -.48), (s * .24, .5, -.42), (s * .38, .46, -.44)], T) for s in (1, -1)]; [k.box(mix(TEAKW, WOOD2, k.R()), (0, .3 - i * .13, .82 + i * .2), (1.1, .07, .2), b=0) for i in range(3)]
    pond(k, (-1.85, 0, 1.75), .9, .95, 3); canoe(k, (-1.6, .07, 1.35), .75, .5, pad=False); deck(k, (-.8, 0, 1.55), .7, .42, .16, BAM2, False); stilthut(k, (2.1, 0, 1.45), .95, .75, .55, .5, .9, -.3); banana(k, (-2.35, 0, .35), .9); banana(k, (2.4, 0, .3), .85); perch(k, (1.1, 0, 2.35), 1.1); pots(k, (.78, .42, 1.35), 2, 1.0, .18); pots(k, (1.5, 0, 2.5), 3, 1.1)
    [standard(k, (s * .98, 0, 2.2 if s < 0 else 1.95), 1.95, .5, 1.1, TEAKW, BAM) for s in (-1,)]; mast(k, (0, 3.75, -.75), .9, .75, .46, knob=BAM); [herb(k, (x, .02, z), .24, 0x4f8f3a, f) for x, z, f in ((-2.7, -1.6, BLOOM[0]), (2.75, -1.5, BLOOM[1]), (-1.2, -2.65, BLOOM[3]), (1.3, -2.65, None), (2.65, 2.45, BLOOM[0]), (-.6, 2.7, BLOOM[4]))]; k.mark('smoke', (0, 3.9, -.2)); k.mark('spots', (0, 0, 2.5), PI)
def h25(k):                                                             # Großes Strombaumhaus: zweistufiges Runddach, Blütenkrone, Seerosenteiche
    yard(k, 5.9, 5.9, JUNG); z0 = -.35
    with k.at((0, 0, z0)):
        k.cyl(TEAKW, (0, 0, 0), 2.35, .34, 18); k.cyl(BAM2, (0, .33, 0), 2.3, .025, 18); n = 16; R = 2.12
        for i in range(n):
            a = (i + .5) / n * TAU; x, z = math.sin(a) * R, math.cos(a) * R; k.rod(mix(TEAKW, BARK, k.R()), (x, .3, z), (x * .97, 1.3, z * .97), .075, 6); b = (i + 1) / n * TAU
            if i != n - 1:
                with k.at((math.sin(b) * R * .96, .34, math.cos(b) * R * .96), b): w = R * .2; k.box(0x4a3420, (0, 0, -.03), (2 * w, .62, .04), b=0); courses(k, ((-w, 0, 0), (w, 0, 0), (w, .62, 0), (-w, .62, 0)), 1, .14, BAM, BAM2); k.box(T, (0, .4, .012), (2 * w, .13, .02), b=0, m='t'); k.box(0xd8483c, (0, .34, .012), (2 * w, .04, .02), b=0)
        S = palmroof(k, [(2.62, .88), (2.0, 1.75), (1.28, 2.55)], 0, 6, .36, 0, 10, False); [flowercloth(k, S, u, .55, .06, .98, .11, 2) for u in (2.6, 5, 7.4, 12.6, 15, 17.4)]
        k.cyl(0x3a2818, (0, 2.3, 0), 1.2, .62, 16); [k.rod(TEAKW, (math.sin(a) * 1.22, 2.3, math.cos(a) * 1.22), (math.sin(a) * 1.22, 2.95, math.cos(a) * 1.22), .06, 5) for a in [(i + .5) / 16 * TAU for i in range(16)]]; [k.box(GLOW, (math.sin(a) * 1.2, 2.6, math.cos(a) * 1.2), (.26, .2, .03), (0, a, 0), b=0, m='g') for a in [i / 16 * TAU for i in range(16) if i % 2 == 0]]
        U = palmroof(k, [(1.75, 2.72), (1.3, 3.5), (.72, 4.4), (.12, 5.15)], 0, 7, .34, 0, 9, False); [flowercloth(k, U, u, .5, .08, .97, .11, 3) for u in (1.5, 4.5, 7.5, 10.5, 13.5, 16.5)]
        k.cyl(TEAKW, (0, 5.0, 0), .2, .3, 8, 1.2); [sheet2(k, [(math.sin(a) * .12, 5.25, math.cos(a) * .12), (math.sin(a - .42) * .42, 5.5, math.cos(a - .42) * .42), (math.sin(a) * .62, 5.72, math.cos(a) * .62), (math.sin(a + .42) * .42, 5.5, math.cos(a + .42) * .42)], T) for a in [i / 6 * TAU for i in range(6)]]; [sheet2(k, [(math.sin(a) * .08, 5.28, math.cos(a) * .08), (math.sin(a - .4) * .24, 5.6, math.cos(a - .4) * .24), (math.sin(a) * .3, 5.9, math.cos(a) * .3), (math.sin(a + .4) * .24, 5.6, math.cos(a + .4) * .24)], 0xf6e7a8, 'v') for a in [(i + .5) / 6 * TAU for i in range(6)]]; k.ball(GOLD, (0, 5.5, 0), .15, 1); k.mark('smoke', (0, 4.4, -.6))
    with k.at((0, 0, 1.6)):                                             # Eingang: geschnitzte Pfosten, Blumengiebel
        deck(k, (0, 0, .15), 1.6, 1.0, .34, TEAKW, False); [k.rod(TEAKW, (s * .68, 0, .5), (s * .68, 1.75, .5), .095, 7) for s in (1, -1)]; [k.cyl(c, (s * .68, y, .5), .112, .07, 8, m=m) for s in (1, -1) for y, c, m in ((.6, T, 't'), (.75, 0xf6e7a8, 'v'), (1.0, 0xd8483c, 'v'), (1.15, T, 't'))]; broof(k, 'thatch', (0, 1.58, -.2), 1.5, 1.4, 1.2, 1.7, .22, PI / 2)
        k.add([(-.75, 1.55, .5), (.75, 1.55, .5), (0, 2.72, .5)], [(0, 1, 2)], T, 't', jit=0); k.add([(-.5, 1.62, .515), (.5, 1.62, .515), (0, 2.4, .515)], [(0, 1, 2)], 0xf6e7a8, jit=0); [k.add([(math.sin(a) * .04, 1.9 + math.cos(a) * .04, .53), (math.sin(a + .4) * .2, 1.9 + math.cos(a + .4) * .2, .53), (math.sin(a) * .28, 1.9 + math.cos(a) * .28, .53), (math.sin(a - .4) * .2, 1.9 + math.cos(a - .4) * .2, .53)], [(3, 2, 1, 0)], [0xe84a5f, 0x3f8a5a][i % 2], jit=0) for i, a in enumerate([i / 8 * TAU for i in range(8)])]; k.rod(TEAKW, (-.95, 1.55, .54), (.95, 1.55, .54), .06, 6); garland(k, (-.68, 1.5, .66), (.68, 1.5, .66), .2, 9); k.box(0x241a10, (0, .34, -.22), (.8, 1.1, .06), b=0); [sheet2(k, [(s * .4, 1.45, -.15), (s * .06, 1.45, -.15), (s * .26, .45, -.06), (s * .4, .4, -.1)], T) for s in (1, -1)]; [k.box(mix(TEAKW, WOOD2, k.R()), (0, .2 - i * .12, .75 + i * .2), (1.2, .08, .2), b=0) for i in range(2)]
    pond(k, (-2.05, 0, 2.1), .78, .72, 3); pond(k, (2.05, 0, 2.1), .78, .72, 2); canoe(k, (2.0, .07, 1.95), .66, -.5, pad=False); [standard(k, (s * 1.12, 0, 2.55), 2.15, .52, 1.2, TEAKW, GOLD) for s in (1, -1)]; [banana(k, (s * 2.15, 0, -2.2), 1.1) for s in (1, -1)]; perch(k, (-2.72, 0, 1.15), 1.0, False); [herb(k, (x, .02, z), .25, 0x4f8f3a, f) for x, z, f in ((-2.75, 0, BLOOM[0]), (2.78, .6, BLOOM[1]), (-1.5, -2.75, BLOOM[3]), (1.5, -2.75, BLOOM[4]), (2.8, -1.2, None), (-2.8, -1.3, BLOOM[1]))]; k.mark('spots', (0, 0, 2.7), PI)
def fhome_5_0(k):                                                       # Pfahlhütte mit Hängematte
    yard(k, 2.8, 2.8, JUNG, 13); stilthut(k, (-.12, 0, -.35), 1.35, .95, .42, .55, 1.05, 0); [k.rod(TEAKW, p, (p[0], .85, p[2]), .04, 5) for p in ((.5, 0, 1.2), (1.2, 0, .45))]; hammock(k, (.5, .78, 1.2), (1.2, .78, .45), .36, .16, 5); pots(k, (-.95, 0, .95), 2, 1.0); herb(k, (1.15, .02, -1.1), .24, 0x4f8f3a, BLOOM[0])
def fhome_5_1(k):                                                       # Flusshaus mit Veranda und Bananenstaude
    yard(k, 2.85, 2.85, JUNG, 13); stilthut(k, (-.1, 0, -.35), 1.75, 1.1, .5, .62, 1.25, 0, .26, 5, s=.4); banana(k, (.98, 0, .75), .8); pots(k, (-1.0, 0, 1.05), 2, 1.1); garland(k, (-.95, 1.02, .58), (.75, 1.02, .58), .12, 5); herb(k, (-1.2, .02, .35), .2, 0x4f8f3a, BLOOM[3])
def fhome_5_2(k):                                                       # Zweistöckiges Rundhaus mit Doppeldach
    yard(k, 2.9, 2.9, JUNG, 13); deck(k, (0, 0, .95), .9, .6, .3, TEAKW, False)
    with k.at((0, 0, -.2)):
        k.cyl(TEAKW, (0, 0, 0), 1.05, .3, 12); rev(k, [(.88, .3), (.88, .95)], BAM, 24, BAM2); k.cyl(T, (0, .62, 0), .9, .12, 12, m='t'); S = palmroof(k, [(1.26, .78), (.96, 1.2), (.58, 1.62)], 0, 4, .32, 0, 7, False); [flowercloth(k, S, u, .5, .05, .97, .14, 2) for u in (2, 5, 9, 12)]; k.cyl(0x3a2818, (0, 1.5, 0), .55, .36, 10); [k.box(GLOW, (math.sin(a) * .54, 1.64, math.cos(a) * .54), (.2, .14, .03), (0, a, 0), b=0, m='g') for a in (0, PI / 2, -PI / 2)]; U = palmroof(k, [(.85, 1.72), (.5, 2.2), (.06, 2.75)], 0, 4, .3, 0, 6); [flowercloth(k, U, u, .5, .06, .9, .1, 2) for u in (0, 3, 6, 9)]
        k.box(0x241a10, (0, .3, .87), (.44, .6, .06), b=0); sheet2(k, [(-.22, .88, .92), (.04, .88, .92), (-.08, .36, .98), (-.22, .34, .95)], T)
    garland(k, (-.5, .98, 1.12), (.5, .98, 1.12), .14, 5); k.box(TEAKW, (0, .1, 1.3), (.7, .05, .16), b=0); [herb(k, (s * 1.15, .02, 1.05), .24, 0x4f8f3a, BLOOM[s]) for s in (1, -1)]
def uniq_5(k):                                                          # Heilgarten: Kräuterbeete um ein Seerosenbecken, Schattendach, Trockenbündel
    yard(k, 4.45, 4.45, JUNG); n = 14; k.cyl(0x8f8a6a, (0, 0, .25), 1.02, .14, n); k.cyl(0x3b8f9c, (0, .13, .25), .88, .02, n); [k.box(mix(0xa8a184, 0x8a8468, k.R()), (math.sin(a) * .96, .1, .25 + math.cos(a) * .96), (.42, .1, .18), (0, a, 0), b=.02) for a in [(i + .5) / n * TAU for i in range(n)]]; lily(k, (-.32, .16, .5), .34, 0xf7dfe8); lily(k, (.4, .16, .05), .3); lily(k, (-.15, .16, -.2), .22); lily(k, (.38, .16, .62), .18, 0xf2a8c4)
    H = [(0x5f9a3e, 0xe84a5f), (0x7fae4a, 0xf6b22c), (0x4f8a5a, 0xd65aa8), (0x9ab84a, 0xf7f0e0)]
    for i, (x, z, r) in enumerate(((-1.45, 1.35, .5), (1.45, 1.35, -.5), (-1.72, .1, PI / 2), (1.72, .1, -PI / 2))):      # geflochtene Hochbeete
        with k.at((x, 0, z), r): k.box(0x8a6238, (0, 0, 0), (1.12, .2, .62), b=0); [k.rod(BAM2, (-.56, y, g * .31), (.56, y, g * .31), .03, 4) for y in (.06, .15) for g in (1, -1)]; k.box(MUD, (0, .17, 0), (1.04, .05, .54), b=0); [herb(k, (-.4 + a * .2, .21, -.14 + b * .28), .16, H[i][0], H[i][1]) for a in range(5) for b in range(2)]
    with k.at((0, 0, -1.42)):                                           # Schattendach der Heilkundigen
        deck(k, (0, 0, 0), 2.5, 1.15, .16, TEAKW, False); [k.rod(TEAKW, (x * 1.1, 0, z * .48), (x * 1.1, 1.35, z * .48), .06, 6) for x in (1, -1) for z in (1, -1)]; S = palmroof(k, [(.85, 1.15), (.5, 1.75), (.06, 2.3)], .65, 5, .38, 3, 7); [flowercloth(k, S, u, .42, .08, .95, .1, 2) for u in (.5, 2.5, 10.5, 12.5)]; garland(k, (-1.1, 1.2, .62), (1.1, 1.2, .62), .18, 10); table(k, (-.45, .16, .1), .85, .4, .34, 0, TEAKW); k.cyl(STONE2, (-.55, .5, .12), .075, .12, 8, 1.4); k.rod(BONE, (-.55, .56, .12), (-.46, .74, .16), .022, 5); [k.cyl(c, (-.32 + i * .13, .5, .06), .04, .08, 6, 1.2) for i, c in enumerate((0xb5603a, 0x3f8a5a, 0xd08a4a))]; hammock(k, (.25, .95, .4), (1.05, .95, -.3), .4, .15, 5); shelf_ = [k.box(WOOD2, (.2, .16 + y, -.42), (1.4, .03, .22), b=0) for y in (.2, .5)]; [urn(k, (-.35 + i * .24, .7, -.42), .75, [0xb5603a, 0xd08a4a, 0x3f8a7a][i % 3]) for i in range(5)]
    for x, z, r in ((-1.75, -1.0, .5), (1.8, -1.05, -.5)):              # Trockengestelle mit Kräuterbündeln
        with k.at((x, 0, z), r): [k.rod(TEAKW, (g * .42, 0, 0), (g * .42, 1.0, 0), .035, 5) for g in (1, -1)]; [k.rod(BAM, (-.5, y, 0), (.5, y, 0), .022, 4) for y in (.62, .96)]; [k.cone(mix(c, 0x8a8a4a, .3), (-.34 + i * .17, y - .03, 0), .06, -.24, 5) if 0 else k.cyl(c, (-.34 + i * .17, y - .26, 0), .075, .25, 5, .25) for y in (.62, .96) for i, c in enumerate((0x7fae4a, 0xd65aa8, 0x9ab84a, 0xf6b22c, 0x5f9a3e))]
    [k.cyl(mix(STONE2, STONE3, k.R(0, .6)), (k.R(-.1, .1) + x, 0, z), .15, .06, 7, .92) for x, z in ((0, 1.5), (-.08, 1.82), (.1, 2.1), (0, -.78))]; [standard(k, (s * .72, 0, 1.95), 1.75, .5, 1.0, TEAKW, BAM) for s in (1, -1)]; banana(k, (-1.68, 0, -1.65), .8); banana(k, (1.66, 0, -1.62), .82); pots(k, (1.35, 0, 2.05), 3, 1.05); basket(k, (-1.3, 0, 2.05), 1.1, 0x7fae4a); perch(k, (2.1, 0, 1.0), .85, False); k.mark('spots', (0, 0, 1.9), PI)
# ---------- 6 Jadehöh ----------
JS, JS2, JS3, JADE, JADE2, JOC, JRED, ICHU, ICHU2, ICHU3, AQUAJ = 0xc6bb9f, 0xdcd3ba, 0xaa9f83, 0x2f9f88, 0x68c9ae, 0xe2a338, 0xb5402c, 0xae9146, 0xd6bb6c, 0x86703a, 0x55bccc
def quadmap(P):
    """Punkt (u, v, Abstand) auf der Viereckfläche P (unten links, unten rechts, oben rechts, oben links)"""
    A, B, C, D = map(Vector, P); n = (B - A).cross(D - A).normalized(); return lambda u, v, o=0.: tuple((A * (1 - u) + B * u) * (1 - v) + (D * (1 - u) + C * u) * v + n * o)
def frieze(k, P, n=6, bg=JRED, c=JOC, c2=JADE, o=.024, m='v', edge=JS2):
    """Bemaltes Stufenband: abwechselnd stehende und hängende Treppengiebel"""
    q = quadmap(P); R = lambda u0, v0, u1, v1, c, o, m='v': k.add([q(u0, v0, o), q(u1, v0, o), q(u1, v1, o), q(u0, v1, o)], [(0, 1, 2, 3)], c, m, jit=.03); R(0, 0, 1, 1, bg, o, m)
    for i in range(n):
        a, w = i / n, 1 / n; up = i % 2 == 0; col = c if up else c2
        for j, e in enumerate((.06, .22, .38)): v0, v1 = j * .28 + .08, (j + 1) * .28 + .08; v0, v1 = (v0, v1) if up else (1 - v1, 1 - v0); R(a + w * e, v0, a + w * (1 - e), v1, col, o + .009 + j * .001)
    if edge: R(0, 0, 1, .07, edge, o + .015); R(0, .93, 1, 1, edge, o + .015)
def stair(k, z0, y0, run, rise, w, n, runner=.55, c=JS2, wings=.17, edge=JADE, x=0.):
    """Steile Treppe nach hinten (−z) mit Wangen; Läufer in Spielerfarbe"""
    with k.at((x, y0, z0)):
        for i in range(n):
            y, y1, z, z1 = rise * i / n, rise * (i + 1) / n, -run * i / n, -run * (i + 1) / n; cc = mix(c, JS, k.R(0, .7))
            for b, o, col, m in ((w / 2, 0, cc, 'v'),) + (((w * runner / 2 + .04, .008, JOC, 'v'), (w * runner / 2, .014, T, 't')) if runner else ()): k.add([(-b, y, z + o), (b, y, z + o), (b, y1 + o, z + o), (-b, y1 + o, z + o), (b, y1 + o, z1 + o), (-b, y1 + o, z1 + o)], [(0, 1, 2, 3), (3, 2, 4, 5)], col, m, jit=.02)
        if wings:
            for s in (1, -1): exx(k, JS, [(.1, 0), (.1, .2), (-run, rise + .16), (-run, 0)], s * w / 2, s * (w / 2 + wings)); L = math.hypot(run + .1, rise); e = s * (w / 2 + wings / 2); k.add([(e - wings * .3, .215, .1), (e + wings * .3, .215, .1), (e + wings * .3, rise + .175, -run), (e - wings * .3, rise + .175, -run)], [(0, 1, 2, 3)], edge, jit=.02); k.box(JS2, (e, 0, .16), (wings + .1, .3, .24), b=.02); k.box(JOC, (e, .08, .285), (wings * .7, .12, .012), b=0)
def jdisc(k, p, r=.25, ry=0, rx=0):
    """Goldscheibe mit Jadekern und Stufenkranz"""
    with k.at(p, ry, 1, rx): k.cyl(GOLD, (0, 0, -.02), r, .05, 14, 1, (PI / 2, 0, 0)); k.cyl(JADE, (0, 0, .025), r * .66, .02, 12, 1, (PI / 2, 0, 0)); k.cyl(0xffe6a0, (0, 0, .04), r * .36, .025, 10, .8, (PI / 2, 0, 0)); [k.box(0xf6d878, (math.sin(a) * r * .83, math.cos(a) * r * .83 - r * .07, .034), (r * .16, r * .16, .01), b=0) for a in [i / 8 * TAU for i in range(8)]]
def fanpole(k, p, h=1.9, r=.42, ry=0, n=7, knob=GOLD, pole=WOOD):
    """Standarte mit Fächer aus Stoffblättern in Spielerfarbe"""
    with k.at(p, ry):
        k.rod(pole, (0, 0, 0), (0, h, 0), .045, 6); k.box(JS3, (0, 0, 0), (.24, .12, .24), b=0)
        for i in range(n):
            a = (i + .5) / n * PI * 1.15 - PI * .575; b = PI * 1.15 / n * .52; q = lambda t, e, z=0.: (math.sin(a + e) * t * r, h + math.cos(a + e) * t * r, z); sheet2(k, [q(.2, -b), q(.86, -b), q(1.0, 0), q(.86, b), q(.2, b)], T if i % 2 == 0 else tint(T, .82)); [k.add([q(.62, -b * .9, z), q(.76, -b * .9, z), q(.84, 0, z), q(.76, b * .9, z), q(.62, b * .9, z), q(.7, 0, z)], [(0, 5, 2, 1), (5, 4, 3, 2)] if z < 0 else [(0, 1, 2, 5), (5, 2, 3, 4)], JADE if i % 2 else JOC, jit=0) for z in (.012, -.012)]
        k.cyl(knob, (0, h, -.04), r * .26, .08, 10, 1, (PI / 2, 0, 0)); k.ball(JADE, (0, h, .045), r * .12, 0); k.rod(knob, (-r * .5, h - .04, 0), (r * .5, h - .04, 0), .022, 5); hang(k, (0, h - .06, .03), r * .9, h * .4, 0, knob)
def maize(k, p, s=1.):
    x, y, z = p; h = .42 * s * k.R(.85, 1.15); k.rod(0x7a9a3c, p, (x, y + h, z), .016, 3); t = k.R(0, 6)
    for i in range(4): a = t + i * 1.7; f = .25 + i * .18; q = lambda r, g, b=0.: (x + math.sin(a + b) * r * s, y + h * g, z + math.cos(a + b) * r * s); sheet2(k, [q(0, f), q(.1, f + .22, .4), q(.2, f + .05), q(.1, f + .22, -.4)], mix(0x6a9a36, 0x9cc04c, k.R()), 'v')
    bud(k, 0xf2c640, (x, y + h, z), .045 * s)
def terrbed(k, p, w, d, kind='mix', ry=0, n=None):
    """Pflanzbeet auf der Terrasse"""
    with k.at(p, ry):
        k.box(MUD, (0, 0, 0), (w, .06, d), b=0); m = n or max(1, round(w / .24))
        for i in range(m): x = -w / 2 + w * (i + .5) / m; kk = kind if kind != 'mix' else ('maize', 'herb')[i % 2]; maize(k, (x, .05, k.R(-.1, .1) * d), 1.05) if kk == 'maize' else herb(k, (x, .05, k.R(-.1, .1) * d), .17, 0x5f9a4a, [0xe84a5f, 0xf6d23c, 0xf7f0e0, 0xb06ad0][i % 4])
def llama(k, p, ry=0, c=0xf0e6d2, s=1., pack=True):
    """Wolliges Lasttier mit Decke in Spielerfarbe"""
    with k.at(p, ry, s):
        [k.rod(tint(c, .8), (x, 0, z), (x, .26, z), .032, 5, 1.2) for x in (.07, -.07) for z in (.13, -.13)]; k.blob(c, (0, .37, 0), (.14, .14, .23), 1, .07); k.tube(c, [(0, .42, .16), (0, .66, .25), (0, .8, .27)], [.075, .055, .05], 6); k.blob(c, (0, .84, .33), (.052, .055, .1), 0, 0); [k.cone(c, (g * .03, .88, .27), .02, .09, 4) for g in (1, -1)]; k.blob(c, (0, .46, -.24), (.05, .07, .05), 0)
        if pack: k.cyl(T, (0, .375, -.09), .15, .18, 8, 1, (PI / 2, 0, 0), m='t'); [k.cyl(JOC, (0, .375, z), .152, .025, 8, 1, (PI / 2, 0, 0)) for z in (-.1, .085)]; [k.box(JRED, (g * .16, .27, 0), (.07, .14, .15), b=0) for g in (1, -1)]
def shingles(k, p, w, d, h, over=.2, rows=5, s=.2, c=ICHU, c2=ICHU2, t=.07, rag=.5, ry=0, under=None, edge=None, capc=None):
    """Satteldach (First entlang x) aus Lagen mit Vorderkante: Gras, Schiefer oder Ziegel je nach Farbe; sparsam an Dreiecken"""
    W, D = w + over * 2, d / 2 + over; y0 = -h * over / (d / 2); H = h - y0; L = math.hypot(H, D); ny, nz = D / L, H / L; under = under or mix(c, 0x241810, .55)
    with k.at(p, ry):
        for g in (1, -1):
            f = lambda x, v, o: (g * x, y0 + H * v + ny * o, g * (D * (1 - v) + nz * o)); k.add([f(-W / 2, 0, 0), f(W / 2, 0, 0), f(W / 2, 1, 0), f(-W / 2, 1, 0)], [(0, 1, 2, 3), (3, 2, 1, 0)], under); m = max(2, round(W / s))
            for j in range(rows):
                v0, v1 = j / rows, min(1.0, (j + 1.15) / rows)
                for i in range(m + j % 2):
                    x0 = -W / 2 + W * max(0, i - .5 * (j % 2)) / m; x1 = -W / 2 + W * min(m, i + 1 - .5 * (j % 2)) / m; v = v0 - (k.R(0, rag) - .1) / rows * (.6 if j else .3); a, b = f(x0 + .006, v, t), f(x1 - .006, v + k.R(-rag, rag) * .25 / rows, t); k.add([a, b, f(x1 - .006, v1, .012), f(x0 + .006, v1, .012), f(x0 + .006, v, 0), f(x1 - .006, v, 0)], [(0, 1, 2, 3), (4, 5, 1, 0)], mix(c, c2, k.R()), jit=.07)
            if edge is not None: [k.beam(edge, (g * x, y0 - .04, g * D), (g * x, y0 + H + .03, 0), .06, .1, 0) for x in (-W / 2, W / 2)]
        if capc is not False: k.rod(capc or mix(c, c2, .3), (-W / 2 - .02, y0 + H + .03, 0), (W / 2 + .02, y0 + H + .03, 0), .07, 6)
def ridgeruns(k, p, w, d, h, n=3, q=.3, over=.2, t=.72, ry=0, o=.1, kind=6, step=True):
    """Tuchbahnen in Spielerfarbe über den First (First entlang x), mit Saum in den Farben des Volks"""
    D = d / 2 + over; y0 = -h * over / (d / 2); H = h - y0; L = math.hypot(H, D); ny, nz = D / L, H / L; C, E = {4: (CRM, RUST), 5: (0xf6e7a8, 0xd8483c), 6: (JOC, JADE), 7: (0xf4efe0, 0xd9b04a)}[kind]
    with k.at(p, ry):
        for i in range(n):
            x = 0 if n == 1 else -w / 2 + w * (i + .5) / n
            for g in (1, -1):
                f = lambda a, v, u=0.: (x + g * a, y0 + H * v + ny * (o + u), g * (D * (1 - v) + nz * (o + u))); e = 1 - t; R = lambda a0, v0, a1, v1, c, m, u: k.add([f(a0, v0, u), f(a1, v0, u), f(a1, v1, u), f(a0, v1, u)], [(0, 1, 2, 3)], c, m, jit=.01); R(-q, (1 + e) / 2, q, 1.0, T, 't', 0); R(-q, e, q, (1 + e) / 2, T, 't', 0); R(-q, e, q, e + t * .06, C, 'v', .01); R(-q, e + t * .1, q, e + t * .15, E, 'v', .01)
                if step: [R(-q * r, e + t * (.22 + j * .06), q * r, e + t * (.28 + j * .06), C if j % 2 == 0 else E, 'v', .012) for j, r in enumerate((.75, .48, .22))]
def shrine(k, p, w, d, h, doors=1, comb=.8, cloth_=True, lit=True, ry=0, corn=.26):
    """Tempelhaus: Quaderwände, bemaltes Gesims, flaches Dach mit Tuch, gestufter Dachkamm"""
    with k.at(p, ry):
        tier(k, (0, 0, 0), w, d, h, .05, JS, JS2, 3, .34, False); y = h
        for i in range(doors):
            x = (i - (doors - 1) / 2) * w / doors * .92; dw = min(.5, w / doors * .46); k.box(JADE, (x, 0, d / 2 - .03), (dw + .2, h * .86, .1), b=0); k.box(0x1f1a18, (x, 0, d / 2 + .0), (dw, h * .74, .06), b=0); lit and k.box(GLOW, (x, h * .06, d / 2 + .032), (dw * .4, h * .34, .01), b=0, m='g'); k.box(JOC, (x, h * .76, d / 2 + .01), (dw + .24, .07, .12), b=0); k.box(T, (x + dw * .32, .02, d / 2 + .04), (dw * .34, h * .7, .025), b=0, m='t')
        a, b = w / 2, d / 2; k.add([(-a + .02, y, -b + .02), (a - .02, y, -b + .02), (a - .02, y, b - .02), (-a + .02, y, b - .02), (-a - .1, y + corn, -b - .1), (a + .1, y + corn, -b - .1), (a + .1, y + corn, b + .1), (-a - .1, y + corn, b + .1)], [(4, 7, 6, 5), (3, 2, 6, 7), (1, 0, 4, 5), (2, 1, 5, 6), (0, 3, 7, 4)], JRED)
        for q in range(4):
            W, D = (a, b) if q % 2 == 0 else (b, a)
            with k.at((0, y, 0), q * PI / 2): frieze(k, ((-W + .02, 0, D - .02), (W - .02, 0, D - .02), (W + .1, corn, D + .1), (-W - .1, corn, D + .1)), max(3, round(W * 2 / .34)) | 1, JRED, JOC, JADE, .01)
        y += corn; k.box(JS2, (0, y, 0), (w + .28, .07, d + .28), b=0)
        if cloth_:                                                      # Tuch über dem Dach, hängt vorn und hinten über
            q = w * .34; e = b + .16; [k.add([(-q, y + .085, 0), (q, y + .085, 0), (q, y + .085, g * e), (-q, y + .085, g * e), (q, y - .22, g * (e + .03)), (-q, y - .22, g * (e + .03)), (0, y - .32, g * (e + .03))], [(0, 3, 2, 1), (3, 5, 6, 4, 2)] if g > 0 else [(0, 1, 2, 3), (2, 4, 6, 5, 3)], T, 't', jit=.01) for g in (1, -1)]; [k.box(JOC, (g * q * .82, y + .07, 0), (.05, .024, 2 * e - .02), b=0) for g in (1, -1)]
        if comb:
            z = -b * .35; y += .07; H = comb
            for j, (f, g_, c, m) in enumerate(((.8, .34, JS, 'v'), (.58, .3, JADE, 'v'), (.34, .24, JS2, 'v'))): k.box(c, (0, y, z), (w * f, H * g_, .2), b=.015); k.box(JOC, (0, y + H * g_ - .05, z), (w * f + .05, .05, .25), b=0); [k.box(0x2a2622, (x * w * f * .36, y + H * g_ * .25, z), (.1, H * g_ * .42, .21), b=0) for x in (1, -1)] if j < 2 else None; y += H * g_
            jdisc(k, (0, y - H * .42, z + .13), H * .28); [k.box(JRED, (x * w * .17, y, z), (.08, .12, .14), b=0) for x in (1, 0, -1)]
def brazier(k, p, s=1.):
    with k.at(p, 0, s): k.box(JS, (0, 0, 0), (.3, .3, .3), b=.02); k.box(JADE, (0, .16, 0), (.32, .07, .32), b=0); k.cyl(BRONZE, (0, .3, 0), .1, .13, 8, 1.7); k.ball(EMBER, (0, .46, 0), .13, 0, .15, m='g'); k.mark('fire', (0, .46, 0))
def spring(k, p, steps_, w=.26, d=.3, ry=0):
    """Wasserrinne über Terrassen: steps_ = [(z, y), …] von oben nach unten, jeweils Vorderkante und Höhe der Stufe"""
    with k.at(p, ry):
        for i, (z, y) in enumerate(steps_):
            z1 = z - d if i == 0 else steps_[i - 1][0] + .02; y1 = steps_[i + 1][1] if i + 1 < len(steps_) else 0.; k.box(JS2, (0, y - .02, (z + z1) / 2), (w + .16, .05, abs(z - z1) + .04), b=0); k.add([(-w / 2, y + .05, z1), (w / 2, y + .05, z1), (w / 2, y + .05, z + .05), (-w / 2, y + .05, z + .05), (-w / 2, y1 + .03, z + .1), (w / 2, y1 + .03, z + .1)], [(0, 3, 2, 1), (3, 4, 5, 2)], AQUAJ, jit=.02); k.add([(-w * .3, y + .0, z + .085), (-w * .1, y + .0, z + .085), (-w * .1, y1 + .04, z + .108), (-w * .3, y1 + .04, z + .108)], [(3, 2, 1, 0)], 0xd8f4f6, jit=0)
def pool(k, p, w, d):
    with k.at(p): k.box(JS2, (0, 0, 0), (w + .2, .14, d + .2), b=.02); k.box(JADE, (0, .05, 0), (w + .22, .045, d + .22), b=0); k.box(AQUAJ, (0, .12, 0), (w, .035, d), b=0)
def grasshouse(k, p, w, d, h, rh, ry=0, over=.2, rows=5, door_=True, runs=2, q=.2, c=JS, band=True, s=.19):
    """Steinhaus mit steilem Grasdach, Giebel seitlich"""
    with k.at(p, ry):
        tier(k, (0, 0, 0), w, d, h, .05, c, JS2, 3, .3, False); e = w / 2 - .06
        for g in (1, -1):
            with k.at((g * (e - .04), h, 0), PI / 2): k.gablewall(JS3, (0, 0, 0), d - .1, rh * .94, .1)
            with k.at((0, 0, 0), g * PI / 2): k.box(0x2a2420, (0, h + rh * .25, e + .015), (.16, .22, .03), b=0)
        if band: [k.box(c_, (0, h - .2 + o, 0), (w + .0 + o * .0, .09, d + .0), b=0) for c_, o in ((JRED, 0), (JOC, .085))]
        shingles(k, (0, h, 0), w, d, rh, over, rows, s, ICHU, ICHU2, .085, 1.1, 0, None, None, ICHU3); [k.beam(WOOD, (x, h + rh - .16, g * .2), (x + .03, h + rh + .2, -g * .07), .04, .04, 0) for x in [(-.5 + i / max(2, round(w / .6))) * w for i in range(max(2, round(w / .6)) + 1)] for g in (1, -1)]; runs and ridgeruns(k, (0, h, 0), w, d, rh, runs, q, over, .7)
        if door_: k.box(JADE, (0, 0, d / 2 - .02), (.58, h * .88, .1), b=0); k.box(0x1f1a18, (0, 0, d / 2 + .01), (.4, h * .76, .06), b=0); k.box(T, (.12, .02, d / 2 + .045), (.15, h * .72, .02), b=0, m='t'); k.box(JOC, (0, h * .78, d / 2 + .02), (.66, .07, .12), b=0)
def h06(k):                                                             # Sippenhaus auf zwei Steinstufen, Maisbeete, Quellrinne
    yard(k, 5.8, 5.8, 0xa59b6e); tier(k, (0, 0, -.55), 4.8, 3.9, .46, .07, JS, JS2, 2, .42); tier(k, (0, .46, -.8), 3.4, 2.5, .44, .06, JS, JS2, 2, .4)
    frieze(k, ((-1.62, .52, .435), (-.62, .52, .435), (-.62, .84, .405), (-1.62, .84, .405)), 3, JADE, JOC, JRED); frieze(k, ((.62, .52, .435), (1.62, .52, .435), (1.62, .84, .405), (.62, .84, .405)), 3, JADE, JOC, JRED)
    grasshouse(k, (0, .9, -.85), 2.6, 1.45, .85, 1.5, 0, .24, 6, True, 2, .28, s=.21); jdisc(k, (0, 3.42, -.85), .24); k.box(WOOD, (0, 3.1, -.85), (.08, .2, .06), b=0); awn(k, (0, 1.82, -.14), 1.05, .6, .2, 5, T, 0xf0dfae); [k.rod(WOOD, (s * .46, .9, .42), (s * .46, 1.62, .42), .03, 5) for s in (1, -1)]; stair(k, 2.0, .04, 1.62, .86, .95, 6); [terrbed(k, (s * 1.45, .46, .92), 1.35, .5, 'mix') for s in (1, -1)]; [terrbed(k, (s * 2.05, .46, -.85), 1.9, .3, 'maize', PI / 2) for s in (1, -1)]
    spring(k, (1.5, 0, 0), [(.42, .9), (1.36, .46)], .22, .5); pool(k, (1.5, 0, 1.85), .62, .55); [fanpole(k, (s * .95, 0, 2.3), 2.0, .46) for s in (1, -1)]; llama(k, (-1.75, 0, 2.05), .7); llama(k, (-2.4, 0, 1.65), -.4, 0xb98a5a, .92); pots(k, (2.45, 0, 2.2), 3, 1.15); [k.box(mix(JS, JS3, k.R()), (-2.5 + (i % 2) * .34, (i // 2) * .19, 2.45), (.31, .18, .22), b=.02) for i in range(3)]; basket(k, (-1.25, 0, 2.6), 1.1, 0xf2c640); k.mark('smoke', (.8, 3.1, -.9)); k.mark('spots', (0, 0, 2.5), PI)
def h16(k):                                                             # Terrassenpyramide: drei Stufen, steile Treppe, Tempelhaus
    yard(k, 5.85, 5.85, 0xaba074); z = -.5; D = [(5.3, 4.7, .68), (4.2, 3.5, .64), (3.1, 2.35, .6)]; y = 0
    for i, (w, d, h) in enumerate(D):
        tier(k, (0, y, z - i * .06), w, d, h, .09, JS, JS2, 2, .5); zf = z - i * .06 + d / 2; e = w / 2 - .12
        if i: [frieze(k, ((s * e - (e - .66 if s > 0 else 0), y + .12, zf + .0 - .012), (s * e + (e - .66 if s < 0 else 0), y + .12, zf - .012), (s * e + (e - .66 if s < 0 else 0), y + h - .12, zf - .075), (s * e - (e - .66 if s > 0 else 0), y + h - .12, zf - .075)), 5 - i * 2, [0, JADE, JRED][i], JOC, [0, JRED, JADE][i]) for s in (1, -1)]
        y += h
    shrine(k, (0, y, z - .2), 2.1, 1.25, .9, 3, .95); stair(k, 2.55, .04, 1.9, y - .04, 1.05, 11); [(hangp(k, (s * 1.35, .62, z + 2.385), .52, .56, 0, 6, GOLD, 2)) for s in (1, -1)]
    for s in (1, -1): terrbed(k, (s * 1.6, .68, 1.45), 1.45, .36, 'mix'); terrbed(k, (s * 1.25, 1.32, .83), .9, .32, 'herb'); terrbed(k, (s * 2.36, .68, -.6), 2.6, .3, 'maize', PI / 2); fanpole(k, (s * 1.05, 0, 2.62), 2.15, .48); brazier(k, (s * .86, y, .42), .8); pool(k, (s * 2.1, 0, 2.3), .6, .5); spring(k, (s * 2.12, 0, 0), [(1.86, .68)], .22, .5)
    mast(k, (0, y + 2.1, z - .4), .8, .7, .44); llama(k, (-1.55, 0, 2.55), 1.3, 0xf0e6d2, .85); pots(k, (1.6, 0, 2.7), 2, 1.1); k.mark('smoke', (0, y + 1.5, -.9)); k.mark('spots', (0, 0, 2.75), PI)
def h26(k):                                                             # Große Stufenpyramide mit Himmelstempel, Kaskaden und Ecktempeln
    yard(k, 5.9, 5.9, 0xb3a87e); z = -.42; D = [(5.7, 5.0, .74, .1), (4.65, 3.95, .7, .1), (3.7, 3.0, .68, .1), (2.8, 2.1, .62, .09)]; y = 0; Y = []
    for i, (w, d, h, t) in enumerate(D):
        tier(k, (0, y, z - i * .08), w, d, h, t, JS, JS2, 2, .52); zf = z - i * .08 + d / 2; e = w / 2 - .13; b = .74; o = t * .16
        [frieze(k, ((s * e - (e - b if s > 0 else 0), y + .13, zf - t * .18), (s * e + (e - b if s < 0 else 0), y + .13, zf - t * .18), (s * e + (e - b if s < 0 else 0), y + h - .12, zf - t * .83), (s * e - (e - b if s > 0 else 0), y + h - .12, zf - t * .83)), [7, 5, 3, 3][i], [JRED, JADE, JRED, JADE][i], JOC, [JADE, JRED, JADE, JRED][i]) for s in (1, -1)]; y += h; Y.append((zf, y))
    shrine(k, (0, y, z - .32), 2.1, 1.2, 1.05, 3, 1.35, corn=.34); stair(k, 2.72, .04, 2.1, y - .04, 1.15, 15, .6)
    for s in (1, -1):
        tier(k, (s * 2.36, .74, 1.6), .78, .72, .5, .05, JS, JS2, 2, .3, True, .68, (0, 1, 3)); k.box(0x1f1a18, (s * 2.36, .76, 1.955), (.26, .36, .03), b=0); k.box(JRED, (s * 2.36, 1.24, 1.6), (.84, .14, .78), b=0); k.box(T, (s * 2.36, 1.38, 1.6), (.9, .05, .84), b=0, m='t'); brazier(k, (s * 2.36, 1.43, 1.6), .85)
        spring(k, (s * 1.28, 0, 0), [(Y[2][0] - .02, Y[2][1]), (Y[1][0] - .02, Y[1][1]), (Y[0][0] - .02, Y[0][1])], .24, .3); pool(k, (s * 1.45, 0, 2.5), .72, .5); terrbed(k, (s * 2.55, .74, -.75), 2.9, .3, 'mix', PI / 2); terrbed(k, (s * 2.05, 1.44, -.6), 2.3, .28, 'herb', PI / 2); terrbed(k, (s * 1.85, 1.44, 1.2), .72, .28, 'maize'); fanpole(k, (s * 2.6, 0, 2.62), 2.3, .46); hangp(k, (s * .84, y + .0, z + .63), .34, .62, 0, 6, GOLD, 2); brazier(k, (s * .98, y, z + .52), .8)
    jdisc(k, (0, y + 2.45, z - .5), .34); k.mark('smoke', (0, y + 1.8, -.9)); llama(k, (.95, 0, 2.75), -1.2, 0xf0e6d2, .0001) if 0 else None; mast(k, (0, y + 2.7, z - .52), .85, .8, .5); k.mark('spots', (0, 0, 2.85), PI)
def fhome_6_0(k):                                                       # Steinhaus mit Grasdach
    yard(k, 2.8, 2.8, 0xa59b6e, 13); tier(k, (0, 0, -.2), 2.2, 1.7, .16, .03, JS, JS2, 1, .4); grasshouse(k, (0, .16, -.3), 1.7, 1.15, .68, 1.15, 0, .18, 5, True, 1, .24); terrbed(k, (.95, 0, 1.05), .8, .34, 'maize'); pots(k, (-.95, 0, 1.0), 2, 1.1); k.box(JS2, (0, 0, .85), (.6, .1, .24), b=0)
def fhome_6_1(k):                                                       # Haus auf Terrasse mit Fries und Beeten
    yard(k, 2.85, 2.85, 0xa59b6e, 13); tier(k, (0, 0, -.12), 2.6, 2.2, .36, .05, JS, JS2, 2, .4); grasshouse(k, (0, .36, -.35), 1.9, 1.2, .78, 1.3, 0, .18, 5, True, 2, .22); stair(k, 1.32, .02, .42, .34, .6, 3, .55, JS2, .11); [terrbed(k, (s * .85, .36, .68), .75, .34, 'mix', 0, 3) for s in (1, -1)]; [frieze(k, ((s * .8 - .38, .04, .99), (s * .8 + .38, .04, .99), (s * .8 + .38, .32, .955), (s * .8 - .38, .32, .955)), 3, JADE, JOC, JRED) for s in (1, -1)]; pots(k, (1.15, 0, 1.2), 2, 1.0)
def fhome_6_2(k):                                                       # Zweistufiges Stadthaus mit Dachterrasse, Fries und Goldscheibe
    yard(k, 2.9, 2.9, 0xb3a87e, 13); tier(k, (0, 0, -.2), 2.5, 2.0, .95, .08, JS, JS2, 3, .44); tier(k, (-.1, .95, -.45), 1.6, 1.2, .7, .05, JS, JS2, 2, .4); frieze(k, ((-.86, 1.36, .145), (.66, 1.36, .145), (.65, 1.6, .112), (-.85, 1.6, .112)), 5, JRED, JOC, JADE); k.box(JS2, (-.1, 1.65, -.45), (1.7, .08, 1.3), b=0); k.box(T, (-.1, 1.73, -.45), (.95, .02, 1.34), b=0, m='t'); [k.box(JOC, (-.1 + s * .4, 1.735, -.45), (.06, .022, 1.35), b=0) for s in (1, -1)]; [k.box(c, (-.1, 1.72 + y, -.75), (w, .17, .16), b=0) for c, w, y in ((JADE, .9, 0), (JS2, .55, .17))]; jdisc(k, (-.1, 1.95, -.64), .17)
    k.box(JADE, (0, 0, .76), (.62, .78, .1), b=0); k.box(0x1f1a18, (0, 0, .8), (.42, .66, .06), b=0); k.box(T, (.12, .02, .835), (.16, .6, .02), b=0, m='t'); k.box(0x1f1a18, (-.1, .97, .13), (.3, .42, .04), b=0); awn(k, (.62, 1.5, .1), .8, .62, .22, 4, T, 0xf0dfae); [k.rod(WOOD, (.62 + s * .36, .95, .68), (.62 + s * .36, 1.24, .68), .02, 4) for s in (1, -1)]; [frieze(k, ((s * .78 - .36, .56, .768), (s * .78 + .36, .56, .768), (s * .78 + .36, .84, .742), (s * .78 - .36, .84, .742)), 3, JADE, JOC, JRED) for s in (1, -1)]; terrbed(k, (-.85, .95, .42), .62, .4, 'mix', 0, 3); pool(k, (.95, 0, 1.15), .45, .32); terrbed(k, (-.9, 0, 1.15), .75, .32, 'herb', 0, 3); [k.box(JS2, (0, 0, .92 + i * .13), (.66, .12 - i * .06, .14), b=0) for i in range(2)]
def ptier(k, p, r, h, tap, n, c, c2, rows=3, s=.4, top=True, ph=0., joint=.68, o=.013, gap=.016):
    """Vieleckige Stufe oder Turmschaft aus Quadern (Facette 0 vorn)"""
    with k.at(p, ph):
        a = [((i - .5) / n * TAU) for i in range(n)]; B = [(math.sin(t) * r, 0, math.cos(t) * r) for t in a]; U = [(math.sin(t) * (r - tap), h, math.cos(t) * (r - tap)) for t in a]; k.add(B + U, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n))], tint(c, joint), jit=.02)
        for i in range(n): j = (i + 1) % n; courses(k, (B[i], B[j], U[j], U[i]), rows, s, c, c2, o, gap)
        if top:
            e = (r - tap) * 1.04; V = lambda f, y: [(math.sin(t) * e * f, y, math.cos(t) * e * f) for t in a]; k.add(V(1, h - .03) + V(1, h + .04), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n))], mix(c, c2, .55), jit=.03); g = max(.3, 1 - .42 / e); O, I = V(1, h + .04), V(g, h + .04)
            for i in range(n): courses(k, (O[i], O[(i + 1) % n], I[(i + 1) % n], I[i]), 1, .45, c, c2, .006, .025, .05, False)
def uniq_6(k):                                                          # Stufentempel: achteckige Steilpyramide mit vier Treppen
    yard(k, 4.45, 4.45, 0xb3a87e); y = 0; z = -.12; R = [1.95, 1.66, 1.38, 1.12, .9]; H = [.56, .54, .52, .5, .46]
    for i in range(5):
        ptier(k, (0, y, z), R[i] * 1.06, H[i], .08, 8, JS, JS2, 2, .42); ry_ = R[i] * 1.06 * math.cos(PI / 8)
        for j in (1, 3, 5, 7):
            with k.at((0, y, z), j * PI / 4): e = R[i] * 1.06 * math.sin(PI / 8) * .8; frieze(k, ((-e, .1, ry_ - .012), (e, .1, ry_ - .012), (e * .96, H[i] - .1, ry_ - .062), (-e * .96, H[i] - .1, ry_ - .062)), 3, [JADE, JRED][i % 2], JOC, [JRED, JADE][i % 2])
        y += H[i]
    k.box(JS2, (0, y, z), (1.5, .06, 1.35), b=0); shrine(k, (0, y + .05, z - .05), 1.2, .95, .72, 1, .75, corn=.24)
    with k.at((0, 0, z)): stair(k, 2.2, .02, 1.35, y - .02, .72, 14, .6, JS2, .12)
    for q in (1, 2, 3):
        with k.at((0, 0, z), q * PI / 2): stair(k, 2.02, .02, 1.17, y - .02, .5, 9, .0 if q == 2 else .55, JS2, .1)
    [(brazier(k, (s * .52, y + .05, z + .62), .62), fanpole(k, (s * 1.25, 0, 1.92), 1.8, .4)) for s in (1, -1)]; [terrbed(k, (s * 1.85, 0, 1.45), .55, .55, 'herb', 0, 2) for s in (1, -1)]; [pots(k, (s * 1.95, 0, -1.8), 2, 1.1) for s in (1, -1)]; mast(k, (0, y + 1.75, z - .22), .55, .6, .38); k.mark('smoke', (0, y + 1.2, -.5)); k.mark('spots', (0, 0, 2.1), PI)
# ---------- 7 Sturmküste ----------
BRK, BRK2, BRK3, PLS, TMB, SLT, SLT2, CNV, QST, QST2, TAR, TILE7, TILE8 = 0xa8563c, 0xbf6e4e, 0x8a4430, 0xeee3cc, 0x463629, 0x4f5f70, 0x6f8092, 0xe9dec4, 0x8f979a, 0xb2b7b4, 0x2f2a28, 0xb5532f, 0xcf6f42
def bricks(k, p, w, h, d, c=BRK, n=34, quoin=True, sides=(0, 1, 2, 3), base=True, s=1.):
    """Backsteinbau: einzelne hellere und dunklere Steine, Eckquader, Sockel"""
    with k.at(p):
        k.box(c, (0, 0, 0), (w, h, d), b=0, jit=.03)
        for q in sides:
            W, D = (w, d) if q % 2 == 0 else (d, w)
            with k.at((0, 0, 0), q * PI / 2):
                for _ in range(max(3, round(n * W * h / (2 * (w + d) * h)))): x = round(k.R(-.44, .44) * W / .1) * .1; y = round(k.R(.06, h - .1) / .075) * .075; b = k.R(.08, .13) * s; k.add([(x - b, y, D / 2 + .009), (x + b, y, D / 2 + .009), (x + b, y + .06 * s, D / 2 + .009), (x - b, y + .06 * s, D / 2 + .009)], [(0, 1, 2, 3)], k.pick([BRK2, BRK3, mix(c, 0xd89070, .5)]), jit=.04)
                if quoin:
                    m = max(2, round(h / .2)); [k.add([(g * W / 2 * 1.004, i * h / m + .01, D / 2 + .014), (g * (W / 2 - (.2 if (i + (g > 0) + q) % 2 else .11)), i * h / m + .01, D / 2 + .014), (g * (W / 2 - (.2 if (i + (g > 0) + q) % 2 else .11)), (i + 1) * h / m - .01, D / 2 + .014), (g * W / 2 * 1.004, (i + 1) * h / m - .01, D / 2 + .014)], [(0, 1, 2, 3) if g < 0 else (3, 2, 1, 0)], mix(QST2, 0xd8d2c2, k.R()), jit=.03) for i in range(m) for g in (1, -1)]
        if base: k.box(QST, (0, 0, 0), (w + .1, .13, d + .1), b=0)
def fach(k, p, w, h, d, n=5, inf=PLS, wood=TMB, sides=(0, 1, 2, 3), br=True):
    """Fachwerkgeschoss mit Streben und Balkenköpfen"""
    with k.at(p):
        k.box(inf, (0, 0, 0), (w, h, d), b=0, jit=.02)
        for q in sides:
            W, D = (w, d) if q % 2 == 0 else (d, w); m = max(2, round(n * W / w)); u = W / m
            with k.at((0, 0, 0), q * PI / 2):
                [k.box(wood, (0, y, D / 2), (W + .06, .09, .07), b=0) for y in (0, h - .09)]; [k.box(wood, (-W / 2 + u * i, .05, D / 2), (.08, h - .1, .06), b=0) for i in range(m + 1)]
                if br and q != 2: [k.beam(wood, (g * (W / 2 - .05), .08, D / 2), (g * (W / 2 - u + .05), h - .12, D / 2), .06, .05, 0) for g in (1, -1)]; [k.box(wood, (-W / 2 + u * (i + .5), h * .5, D / 2), (u, .06, .05), b=0) for i in range(m)]
def sgable(k, p, w, h, n=4, t=.2, c=BRK, ry=0, win=True):
    """Treppengiebel aus Backstein mit Decksteinen"""
    with k.at(p, ry):
        for i in range(n): W = w * (1 - i / (n + .35)); y = h * i / n; k.box(mix(c, k.pick([BRK2, BRK3]), k.R(0, .3)), (0, y, 0), (W, h / n + .01, t), b=0, jit=.02); W2 = w * (1 - (i + 1) / (n + .35)) if i < n - 1 else 0; [k.box(QST2, (g * (W + W2) / 4, y + h / n, 0), ((W - W2) / 2 + .05, .055, t + .07), b=0) for g in ((1, -1) if W2 else (0,))]
        if win: k.cyl(0x2a2422, (0, h * .5, t / 2 + .005), .12, .02, 10, 1, (PI / 2, 0, 0)); [k.box(QST2, (math.sin(a) * .15, h * .5 + math.cos(a) * .15 - .03, t / 2 + .01), (.06, .06, .03), b=0) for a in [i / 8 * TAU for i in range(8)]]
def barrelz(k, r=.12, z0=-.36, z1=.85, y=.3, c=0x4b4a4f, band=BRONZE, n=8):
    """Kanonenrohr entlang +z: Bodenstück, Ringe, Mündungswulst, Seele"""
    L = z1 - z0; k.cyl(c, (0, y, z0), r, L * .4, n, .9, (PI / 2, 0, 0)); k.cyl(c, (0, y, z0 + L * .4), r * .86, L * .52, n, .8, (PI / 2, 0, 0)); k.cyl(c, (0, y, z1 - L * .09), r * .74, L * .09, n, 1.22, (PI / 2, 0, 0)); k.cyl(0x100e0e, (0, y, z1), r * .52, .006, n, 1, (PI / 2, 0, 0)); [k.cyl(band, (0, y, z0 + L * f), r * q, .035, n, 1, (PI / 2, 0, 0)) for f, q in ((0, 1.08), (.2, 1.02), (.4, .98), (.66, .84))]; k.ball(c, (0, y, z0 - .05), r * .42, 0); [k.cyl(c, (g * r * .7 - .02 * (g < 0) * 0, y - .01, z0 + L * .42), r * .3, .1, 6, 1, (0, 0, -g * PI / 2)) for g in (1, -1)]
def gunparts(k, s=1., c=0x4b4a4f, wood=0x6a4630):
    """Schiffsgeschütz auf Rollenlafette, Drehpunkt unten in der Lafettenmitte, Rohr nach +z (Länge 1,21 · s, Mündung bei z = .85 · s, y = .33 · s)"""
    with k.at((0, 0, 0), 0, s):
        for g in (1, -1): x0, x1 = (g * .1, g * .17); exx(k, T, [(-.4, .07), (-.4, .17), (-.26, .17), (-.26, .24), (-.1, .24), (-.1, .31), (.26, .31), (.3, .07)], min(x0, x1), max(x0, x1), 't', .02); k.box(wood, (g * .135, .05, -.05), (.1, .05, .78), b=0); [k.cyl(TAR, (g * .2 - .035, .075, z), .078, .07, 8, 1, (0, 0, -PI / 2)) for z in (-.28, .2)]; k.box(GOLD, (g * .172, .19, .04), (.012, .06, .3), b=0)
        k.box(wood, (0, .09, -.05), (.22, .06, .62), b=0); k.box(CUT, (0, .16, -.26), (.12, .06, .16), b=0); barrelz(k, .125, -.36, .85, .33, c)
def cannon(k, p, ry=0, s=.8): 
    with k.at(p, ry): gunparts(k, s)
def gun2(k, p, ry=0, s=.7):
    """Geschütz auf Lafette (sparsam)"""
    with k.at(p, ry, s):
        for g in (1, -1): k.box(T, (g * .14, .07, -.05), (.07, .2, .72), b=0, m='t'); [k.cyl(TAR, (g * .2 - .035, .085, z), .085, .07, 6, 1, (0, 0, -PI / 2)) for z in (-.28, .2)]
        k.box(0x6a4630, (0, .09, -.05), (.22, .07, .7), b=0); k.cyl(0x4b4a4f, (0, .33, -.36), .125, 1.1, 8, .74, (PI / 2, 0, 0)); k.cyl(0x4b4a4f, (0, .33, .72), .088, .12, 8, 1.2, (PI / 2, 0, 0)); k.cyl(0x100e0e, (0, .33, .841), .065, .006, 6, 1, (PI / 2, 0, 0)); [k.cyl(BRONZE, (0, .33, z), r, .04, 8, 1, (PI / 2, 0, 0)) for z, r in ((-.36, .135), (.1, .12))]
def shot(k, p, n=3, r=.075, c=0x3a393d):
    """Kugelpyramide"""
    for j in range(n):
        for a in range(n - j):
            for b in range(n - j): k.ball(c, (p[0] + (a - (n - j - 1) / 2) * r * 2, p[1] + r + j * r * 1.45, p[2] + (b - (n - j - 1) / 2) * r * 2), r, 0)
def win7(k, p, w=.26, h=.34, ry=0, arch=False, box=False, sh=None, fr=QST2):
    """Fenster mit hellem Steinrahmen (sparsam)"""
    with k.at(p, ry):
        F = lambda x0, y0, x1, y1, z, c, m='v': k.add([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)], c, m, jit=.02); k.box(fr, (0, -.05, 0), (w + .12, h + .1, .06), b=0); arch and k.add([(math.cos(i / 5 * PI) * (w / 2 + .06), h + .04 + math.sin(i / 5 * PI) * .12, z) for z in (-.03, .03) for i in range(6)], [tuple(range(6, 12))] + [(i, i + 1, 7 + i, 6 + i)[::-1] for i in range(5)], fr); F(-w / 2, 0, w / 2, h, .034, GLOW, 'g'); F(-.014, 0, .014, h, .04, TMB); F(-w / 2, h * .5 - .013, w / 2, h * .5 + .013, .04, TMB); k.box(tint(fr, 1.1), (0, -.08, .04), (w + .18, .045, .12), b=0)
        if sh is not None: [k.box(sh, (g * (w / 2 + .12), -.02, .03), (.14, h + .05, .03), (0, -g * .25, 0), b=0) for g in (1, -1)]
        if box: k.box(WOOD, (0, -.13, .12), (w + .1, .08, .1), b=0); [bud(k, k.pick(FLOWERS), (-w / 2 + w * (i + .5) / 4, -.02, .12), .045) for i in range(4)]
def flue(k, p, h=.9, w=.24, c=BRICK):
    with k.at(p): k.box(c, (0, 0, 0), (w, h, w), b=0); [k.box(mix(c, BRK2, k.R()), (g * w * .3, h * f, w / 2), (w * .4, .06, .03), b=0) for g, f in ((1, .3), (-1, .5), (1, .72))]; k.box(QST2, (0, h, 0), (w + .08, .06, w + .08), b=0); k.cyl(TERRA2, (0, h + .05, 0), w * .28, .14, 6, .85); k.mark('smoke', (0, h + .25, 0))
def stubz(k, r=.1, z1=.42, y=.2, c=0x4b4a4f): k.cyl(c, (0, y, -.08), r, z1 + .02, 8, .82, (PI / 2, 0, 0)); k.cyl(BRONZE, (0, y, z1 * .45), r * 1.0, .035, 8, 1, (PI / 2, 0, 0)); k.cyl(c, (0, y, z1 - .07), r * .86, .08, 8, 1.15, (PI / 2, 0, 0)); k.add([(math.cos(i / 8 * TAU) * r * .62, y + math.sin(i / 8 * TAU) * r * .62, z1 + .013) for i in range(8)], [tuple(range(8))], 0x0c0b0b, jit=0)
def anchor(k, p, s=1., ry=0, rx=-.35, c=0x43474e):
    with k.at(p, ry, s, rx):
        k.rod(c, (0, .06, 0), (0, .78, 0), .035, 6); k.rod(WOOD, (0, .68, -.27), (0, .68, .27), .035, 5); A = [(math.sin(a) * .36, .42 - math.cos(a) * .36, 0) for a in [-1.25 + 2.5 * i / 6 for i in range(7)]]; k.tube(c, A, .036, 5); [k.add([(g * .42, .42, .0), (g * .27, .38, .07), (g * .3, .24, 0), (g * .27, .38, -.07)], [(0, 1, 2, 3), (3, 2, 1, 0)], c) for g in (1, -1)]; k.tube(c, [(math.sin(a) * .075, .85 + math.cos(a) * .075, 0) for a in [i / 6 * TAU for i in range(7)]], .018, 4)
def coil(k, p, r=.16, n=3, c=ROPE):
    for i in range(n): k.cyl(mix(c, 0xb09a6a, (i % 2) * .6), (p[0] + k.R(-.01, .01), p[1] + i * .052, p[2]), r * (1 - .04 * i), .05, 9, .97)
    k.cyl(0x6a5a3c, (p[0], p[1] + n * .052, p[2]), r * .45, .006, 8)
def bollard(k, p, c=TAR, h=.26): k.cyl(c, p, .075, h, 7, .85); k.cyl(c, (p[0], p[1] + h - .02, p[2]), .1, .07, 7); k.cyl(ROPE, (p[0], p[1] + h * .35, p[2]), .085, .06, 7)
def netrack(k, p, ry=0, w=.9, h=.75):
    """Trockengestell mit Fischernetz und Korkschwimmern"""
    with k.at(p, ry):
        [k.rod(WOOD, (g * w / 2, 0, 0), (g * w / 2, h, 0), .03, 5) for g in (1, -1)]; k.rod(WOOD2, (-w / 2 - .06, h, 0), (w / 2 + .06, h, 0), .026, 5); n = 4; f = lambda i, t: ((-.5 + i / n) * w * (1 + .08 * t), h - t * h * .86, .03 + .2 * t * t)
        [k.tube(0x9fb0a0, [f(i, t) for t in (0, .5, 1)], .01, 3) for i in range(n + 1)]; [k.tube(0x9fb0a0, [f(i, t) for i in range(n + 1)], .009, 3) for t in (.35, .68, .97)]; [bud(k, [0xd8483c, 0xf4efe0][i % 2], f(i, .97), .04) for i in range(n + 1)]
def seabarrel(k, p, s=1., n=8):
    with k.at(p, k.R(0, 3), s): rev(k, [(.105, 0), (.138, .17), (.108, .34)], WOOD, n, WOOD2); [k.cyl(IRON, (0, y, 0), q, .025, n) for y, q in ((.06, .128), (.25, .133))]; k.add([(math.sin(i / n * TAU) * .1, .33, math.cos(i / n * TAU) * .1) for i in range(n)], [tuple(range(n))], DARK)
def chest7(k, p, s=.3, ry=0, c=WOOD2, lid=None):
    with k.at(p, ry): k.box(c, (0, 0, 0), (s, s * .78, s), b=0); [k.box(DARK, (0, y, 0), (s * 1.05, .035, s * 1.05), b=0) for y in (.01, s * .66)]; k.box(lid or CUT, (0, s * .78, 0), (s * .9, .012, s * .9), b=0)
def figurehead(k, p, s=1., ry=0):
    """Galionsfigur: geschnitzte Windfrau mit wehendem Haar und Gewand in Spielerfarbe"""
    with k.at(p, ry, s): k.tube(0x6a4630, [(0, -.1, -.1), (0, .06, .06)], [.13, .12], 7); k.tube(T, [(0, 0, .02), (0, .26, .14), (0, .42, .17)], [.14, .09, .1], 8, 't'); k.tube(0xe8c49a, [(0, .4, .17), (0, .52, .19)], [.06, .04], 6); k.ball(0xe8c49a, (0, .6, .21), .075, 1); k.tube(GOLD, [(0, .64, .17), (0, .55, .05), (0, .36, -.04)], [.085, .08, .03], 6); k.cyl(GOLD, (0, .655, .2), .07, .035, 7, 1.15); [k.tube(0xe8c49a, [(g * .09, .42, .16), (g * .17, .28, .12), (g * .1, .14, .2)], [.032, .028, .022], 5) for g in (1, -1)]; k.box(GOLD, (0, .16, .2), (.16, .04, .06), (.4, 0, 0), b=0)
def lightcol(k, p, r=.6, h=3., bands=5, n=12, base=.5, c=0xf2ece0, lampr=.8):
    """Leuchtturm mit Ringen in Spielerfarbe, Galerie und Laterne; gibt die Höhe der Spitze zurück"""
    with k.at(p):
        ptier(k, (0, 0, 0), r * 1.22, base, .04, n, QST, QST2, 2, .34); q = lambda y: r * (1 - .26 * (y - base) / (h - base)); dy = (h - base) / bands; s = TAU / n
        for i in range(bands): y = base + i * dy; rev(k, [(q(y), y), (q(y + dy), y + dy)], T if i % 2 == 0 else c, n, tint(T, .93) if i % 2 == 0 else tint(c, .94), 't' if i % 2 == 0 else 'v', s / 2, jit=.02)
        [k.box(0x2a2422, (math.sin(a) * (q(y) * .985), y, math.cos(a) * q(y) * .985), (.12, .24, .05), (0, a, 0), b=0) for a, y in ((.0, base + dy * 1.35), (PI * .6, base + dy * 2.3), (-PI * .5, base + dy * 1.6), (0, base + dy * 3.3))]
        R = q(h); k.cyl(QST2, (0, h, 0), R * 1.0, .1, n, 1.42); k.cyl(TMB, (0, h + .1, 0), R * 1.45, .05, n); m = 10; [k.rod(TAR, (math.sin(a) * R * 1.36, h + .14, math.cos(a) * R * 1.36), (math.sin(a) * R * 1.36, h + .36, math.cos(a) * R * 1.36), .014, 4) for a in [i / m * TAU for i in range(m)]]; k.tube(TAR, [(math.sin(i / m * TAU) * R * 1.36, h + .36, math.cos(i / m * TAU) * R * 1.36) for i in range(m + 1)], .016, 4)
        a = R * lampr; k.cyl(QST2, (0, h + .14, 0), a * 1.05, .1, 8); k.cyl(0xffe08a, (0, h + .24, 0), a * .9, .42, 8, m='g', ph=PI / 8); [k.rod(TAR, (math.cos(t) * a * .93, h + .22, math.sin(t) * a * .93), (math.cos(t) * a * .93, h + .68, math.sin(t) * a * .93), .02, 4) for t in [(i + .5) / 8 * TAU for i in range(8)]]; k.cyl(TAR, (0, h + .65, 0), a * 1.2, .05, 8); rev(k, [(a * 1.18, h + .69), (a * .95, h + .9), (a * .5, h + 1.08), (0, h + 1.16)], VERDI, 10, 0x74ad98); k.ball(GOLD, (0, h + 1.2, 0), .07, 0); k.rod(GOLD, (0, h + 1.15, 0), (0, h + 1.45, 0), .016, 4)
    return p[1] + h + 1.45
def craneg(k, p, ry=0, L=.75, load='crate', drop=.6):
    """Kranbalken am Giebel mit Seilrolle und Last"""
    with k.at(p, ry):
        k.beam(TMB, (0, 0, -.2), (0, .04, L), .1, .1, 0); k.beam(TMB, (0, -.36, 0), (0, 0, L * .62), .065, .065, 0); k.cyl(IRON, (-.025, -.06, L * .88), .06, .05, 8, 1, (0, 0, -PI / 2)); k.rod(ROPE, (0, -.06, L * .93), (0, -drop, L * .93), .012, 3)
        if load == 'crate': chest7(k, (0, -drop - .26, L * .93), .27, .3)
        elif load == 'sack': sack(k, (0, -drop - .3, L * .93), 0xd8c49a, 1.0)
def sailmast(k, p, h=2.8, w=1.0, l=.95, ry=0, furl=False, pen=True, r=.05):
    """Mast mit Rah und Segel in Spielerfarbe"""
    with k.at(p, ry):
        k.rod(WOOD, (0, 0, 0), (0, h, 0), r, 7, .6); y = h * .86; k.rod(WOOD2, (-w / 2 - .12, y, .05), (w / 2 + .12, y, .05), .032, 6)
        if furl: [k.ball(T, (-w / 2 + w * (i + .5) / 5, y - .05, .06), (w / 9, .075, .08), 0, 0, (0, 0, 0), m='t') for i in range(5)]; [k.box(ROPE, (-w / 2 + w * i / 4, y - .12, .06), (.025, .16, .17), b=0) for i in range(1, 4)]
        else:
            n = 4; f = lambda i, j: (-w / 2 + w * i / n, y - .03 - l * j / 3, .07 + .2 * math.sin(j / 3 * PI * .8) * (1 - .35 * abs(i / n * 2 - 1))); [sheet2(k, [f(i, j), f(i + 1, j), f(i + 1, j + 1), f(i, j + 1)], T if j != 1 else 0xf4efe0, 't' if j != 1 else 'v', .02) for i in range(n) for j in range(3)]; [k.rod(ROPE, f(i, 3), (f(i, 3)[0] * .6, .1, .1), .009, 3) for i in (0, n)]
        if pen: flag(k, (0, h - .12, 0), .62, .2, 'pennant'); k.ball(GOLD, (0, h + .02, 0), r * 1.2, 0)
        [k.rod(ROPE, (0, h * .84, 0), (g * .5, 0, -.35), .009, 3) for g in (1, -1)]
def hullhouse(k, p, W, L, H, ry=0, c=0x7a5436, m=7, n=10, wall_=.5, y0=0):
    """Halbes, kieloben gelegtes Schiff als Dach: Bug hinten, Schott aus Planken vorn (+z)"""
    with k.at(p, ry):
        w = lambda s: W * max(.05, 1 - s ** 2.7) ** .85; h = lambda s: H * (1 + .05 * s) * (1 - .34 * max(0, s - .72) / .28 * max(0, s - .72) / .28); pt = lambda s, t, o=0.: ((w(s) + o) * math.cos(t * PI / 2) ** .85, wall_ + (h(s) + o) * math.sin(t * PI / 2) ** .95, -L * s)
        for g in (1, -1):
            for j in range(m):
                team = j == 1
                for i in range(n):
                    s0, s1, t0, t1 = i / n, (i + 1) / n, j / m, min(1, (j + 1.12) / m); A = [pt(s0, t0, .055), pt(s1, t0, .055), pt(s1, t1, .012), pt(s0, t1, .012)]; V = [(g * x, y, z) for x, y, z in A] + [(g * x, y, z) for x, y, z in (pt(s0, t0), pt(s1, t0))]; F = [(0, 1, 2, 3), (4, 5, 1, 0)]; k.add(V, F if g > 0 else [tuple(reversed(f)) for f in F], T if team else mix(c, [0x9a7048, 0x5f4029][(i // 2 + j) % 2], k.R(0, .6)), 't' if team else 'v', jit=.05)
                [k.ball(TAR, (g * pt(i / 5 + .06, (j + .25) / m, .06)[0], pt(i / 5 + .06, (j + .25) / m, .06)[1], pt(i / 5 + .06, 0)[2]), .018, 0) for i in range(0)]
        for g in (1, -1):                                              # Segeltuchbahnen in Spielerfarbe über dem Kiel
            for a_, b_ in ((.1, .3), (.46, .66)):
                for j in range(5):
                    t0, t1 = .3 + .14 * j, .3 + .14 * (j + 1); V = [(g * x, y, z) for x, y, z in (pt(a_, t0, .085), pt(b_, t0, .085), pt(b_, t1, .085), pt(a_, t1, .085))]; F = (0, 1, 2, 3) if g > 0 else (3, 2, 1, 0); k.add(V, [F], T if j else 0xf4efe0, 't' if j else 'v', jit=.01)
        k.tube(TMB, [(0, pt(i / 8, 1)[1] + .06, -L * i / 8) for i in range(9)], .085, 6); k.box(TMB, (0, pt(0, 1)[1] - .04, .05), (.2, .2, .14), b=0)
        b = 14; P = lambda x: wall_ + h(0) * max(0, 1 - (min(.999, abs(x) / W)) ** (2 / .85)) ** (.95 / 2) * .97      # Schott
        for i in range(b): x0, x1 = -W * .97 + 1.94 * W * i / b, -W * .97 + 1.94 * W * (i + 1) / b; k.add([(x0 + .008, y0, .0), (x1 - .008, y0, .0), (x1 - .008, P(x1), .0), (x0 + .008, P(x0), .0)], [(0, 1, 2, 3)], mix(0x8f6a45, 0x5f4631, k.R()), jit=.05)
        k.add([(x, P(x) - .02, -.02) for x in [-W * .98 + 1.96 * W * i / 14 for i in range(15)]] + [(W * .98, y0, -.02), (-W * .98, y0, -.02)], [tuple(range(16, -1, -1))], 0x2f2219); A = [(g_ * 0 + x, P(x) + .02, .04) for x in [-W * .97 + 1.94 * W * i / 12 for i in range(13)] for g_ in (0,)]; k.tube(TMB, A, .06, 5)
def pier_(k, p, w, d, h, c=QST, c2=QST2, rows=2):
    tier(k, p, w, d, h, .02, c, c2, rows, .46)
def h07(k):                                                             # Kielhaus: halbes Schiff als Dach, Segelmast, Anker, kleines Geschütz
    yard(k, 5.8, 5.8, 0xa59878); tier(k, (-.25, 0, -.85), 3.5, 3.5, .2, .03, QST, QST2, 1, .42); [k.box(mix(QST, QST2, k.R()), (-.25 + g * 1.5, .18, -2.35 + i * .42), (.26, .42, .4), b=.02) for g in (1, -1) for i in range(8)]; hullhouse(k, (-.25, .2, .85), 1.72, 3.55, 2.35, 0, 0x7a5436, 8, 9, .36)
    tdoor(k, (-.25, .2, .9), .7, 1.0, 0, False, 0x3f6f78); [win7(k, (-.25 + g * .95, .8, .88), .3, .32, 0, False, False) for g in (1, -1)]; win7(k, (-.25, 1.75, .88), .34, .34, 0, False, False); figurehead(k, (-.25, 2.5, 1.02), 1.15); k.box(QST2, (-.25, .0, 1.25), (1.1, .12, .5), b=0); flue(k, (.75, 1.7, -1.9), 1.1, .26)
    sailmast(k, (2.15, 0, -1.2), 3.6, 1.15, 1.2); k.rod(WOOD, (2.35, 0, .55), (2.35, 1.35, .55), .06, 6); k.cyl(IRON, (2.35, 1.3, .55), .12, .2, 8, 1.6); k.ball(EMBER, (2.35, 1.56, .55), .17, 0, .15, m='g'); k.mark('fire', (2.35, 1.55, .55))
    cannon(k, (1.55, 0, 2.1), .35, .92); shot(k, (2.2, 0, 1.75), 2, .085); anchor(k, (-2.35, .02, 1.6), .95, .5); coil(k, (-1.75, 0, 2.25), .19, 3); [seabarrel(k, (x, y, z), 1.15) for x, y, z in ((-2.5, 0, .55), (-2.5, 0, .15), (-2.48, .4, .35))]; chest7(k, (-1.2, 0, 1.6), .34, .2); netrack(k, (-.95, 0, 2.6), PI + .12, .95, .62); [mast(k, (x, 0, z), 2.0, .72, .46) for x, z in ((.75, 2.3),)]; hangp(k, (-.25 - 1.2, 1.62, .95), .42, .62, 0, 7, GOLD, 2); hangp(k, (-.25 + 1.2, 1.62, .95), .42, .62, 0, 7, GOLD, 2); k.mark('spots', (.2, 0, 2.3), PI)
def slateroof(k, p, w, d, h, over=.16, ry=0, rows=6, s=.26, c=SLT, c2=SLT2, edge=TMB): shingles(k, p, w, d, h, over, rows, s, c, c2, .045, .12, ry, None, edge, tint(c, .8))
def gabf(k, p, w, h, c=PLS, ry=0, t=.08, timber=True, win=True):
    """Giebelfeld mit Fachwerk, Fläche nach +z"""
    with k.at(p, ry):
        k.gablewall(c, (0, 0, 0), w, h, t)
        if timber: k.box(TMB, (0, 0, t / 2), (.08, h * .92, .05), b=0); k.box(TMB, (0, h * .42, t / 2), (w * .56, .07, .05), b=0); [k.beam(TMB, (g * w * .3, .03, t / 2), (g * w * .06, h * .42, t / 2), .06, .045, 0) for g in (1, -1)]
        if win: k.box(TMB, (0, h * .12, t / 2 + .02), (.3, .34, .04), b=0); k.box(GLOW, (0, h * .12 + .04, t / 2 + .04), (.22, .25, .02), b=0, m='g')
def h17(k):                                                             # Hafenkontor: Backstein und Fachwerk, Kranbalken, Leuchtturm
    yard(k, 5.85, 5.85, 0xa39a82); tier(k, (0, 0, -.5), 5.3, 4.1, .26, .03, QST, QST2, 1, .46); y = .26; bricks(k, (.55, y, -1.0), 3.5, 1.1, 2.3, BRK, 60); fach(k, (.55, y + 1.08, -1.0), 3.7, .95, 2.5, 7); slateroof(k, (.55, y + 2.03, -1.0), 3.7, 2.5, 1.35, .14, 0, 7, .28); [gabf(k, (.55 + g * 1.8, y + 2.03, -1.0), 2.45, 1.3, PLS, g * PI / 2) for g in (1, -1)]
    with k.at((1.35, 0, .25)):                                          # Giebelrisalit mit Speicherluke und Kran
        bricks(k, (0, y, 0), 1.35, 1.1, .5, BRK, 12); fach(k, (0, y + 1.08, .06), 1.45, 1.0, .62, 3); slateroof(k, (0, y + 2.08, -.35), 1.35, 1.45, 1.1, .12, PI / 2, 5, .28); gabf(k, (0, y + 2.08, .34), 1.42, 1.02, PLS, 0, .08, False, False); k.box(0x2a1f18, (0, y + 1.22, .385), (.5, .7, .05), b=0); [k.box(T, (g * .36, y + 1.2, .42), (.22, .74, .04), (0, -g * .3, 0), b=0, m='t') for g in (1, -1)]; craneg(k, (0, y + 2.75, .34), 0, .75, 'crate', .95); tdoor(k, (0, y, .27), .55, 0.62, 0, True, 0x3f6f78)
    [win7(k, (x, y + .42, .17), .28, .36, 0, True, False) for x in (-.75, .1)]; [win7(k, (x, y + 1.42, .27), .26, .34, 0, False, True) for x in (-.95, -.35, .3)]; awn(k, (-.35, y + 1.12, .16), 1.75, .62, .22, 7, T, 0xf0e6cc); [k.rod(TMB, (-.35 + g * .82, y, .74), (-.35 + g * .82, y + .84, .74), .03, 5) for g in (1, -1)]; ridgeruns(k, (-.1, y + 2.03, -1.0), 1.6, 2.5, 1.35, 1, .42, .14, .8, 0, .09, 7, False)
    lightcol(k, (-2.05, 0, -.55), .62, 3.55, 5); flue(k, (1.9, y + 2.6, -1.5), .95, .28); figurehead(k, (-2.05, .85, .2), 1.0); stair(k, 2.0, .02, .45, .24, 1.3, 2, 0, QST2, 0)
    cannon(k, (-1.0, y, 1.1), 0, .8) if 0 else None; [cannon(k, (x, 0, 2.15), a, .85) for x, a in ((-1.55, -.12), (-.6, .05))]; shot(k, (-1.08, 0, 2.6), 2, .08); anchor(k, (2.4, .02, 1.95), .95, -.4); [seabarrel(k, (x, yy, z), 1.1) for x, yy, z in ((2.35, .26, .8), (2.35, .26, .42), (2.35, .64, .6))]; chest7(k, (1.9, .26, 1.1), .34, .2); chest7(k, (1.65, 0, 2.3), .32, -.2); coil(k, (1.2, 0, 2.5), .17); sailmast(k, (-2.45, 0, 1.5), 2.6, .8, .75, .0, False); mast(k, (.75, 0, 2.45), 1.9, .72, .46); k.mark('spots', (.35, 0, 2.5), PI)
def port(k, p, ry=0, s=.8):
    """Geschützscharte, aus der das Rohr schaut"""
    with k.at(p, ry): k.box(QST2, (0, -.03, 0), (.56, .5, .08), b=0); k.box(0x1c1816, (0, .02, .02), (.4, .38, .07), b=0); k.box(T, (0, .46, .1), (.46, .3, .04), (-1.1, 0, 0), b=0, m='t')
    with k.at(p, ry, s): stubz(k, .13, .5, .24)
def crenq(k, a, b, y, c=QST2, n=None, t=.16, h=.24, w=.3):
    """Zinnen entlang einer Strecke a → b"""
    L = math.dist(a, b); n = n or max(2, round(L / .58)); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    for i in range(n): f = (i + .5) / n; k.box(mix(c, QST, k.R(0, .6)), (a[0] + (b[0] - a[0]) * f, y, a[1] + (b[1] - a[1]) * f), (w, h, t), (0, ry, 0), b=.02)
def h27(k):                                                             # Küstenfestung: Bastion mit Scharten, Treppengiebelhalle, hoher Leuchtturm
    yard(k, 5.9, 5.9, 0x98938a); H = 1.25; tier(k, (0, 0, -.35), 5.3, 4.7, H, .16, QST, QST2, 4, .5); zf = 1.99; [ptier(k, (g * 2.1, 0, 1.7), .78, H + .12, .1, 10, QST, QST2, 4, .46) for g in (1, -1)]; k.box(T, (0, H - .2, 1.86), (3.2, .13, .03), (-.11, 0, 0), b=0, m='t')
    for g in (1, -1):
        for a in (0, g * TAU / 5): port(k, (g * 2.1 + math.sin(a) * .69, .5, 1.7 + math.cos(a) * .69), a, .55)
        port(k, (g * 1.05, .5, zf - .07), 0); [k.box(mix(QST2, QST, k.R(0, .6)), (g * 2.1 + math.sin(a) * .64, H + .14, 1.7 + math.cos(a) * .64), (.28, .22, .15), (0, a, 0), b=.02) for a in [i / 8 * TAU for i in range(8)]]; k.cyl(T, (g * 2.1, H + .15, 1.7), .5, .02, 10, m='t', ph=PI / 10); mast(k, (g * 2.1, H + .15, 1.7), 1.5, .78, .5); crenq(k, (g * 2.48, 1.0), (g * 2.48, -2.4), H + .04); port(k, (g * 2.56, .5, -.2), g * PI / 2, .6)
    crenq(k, (-1.4, zf - .22), (-.55, zf - .22), H + .04); crenq(k, (.55, zf - .22), (1.4, zf - .22), H + .04); k.box(QST, (0, 0, 2.0), (1.15, H + .25, .4), b=.02); k.box(QST2, (0, H + .25, 2.0), (1.3, .1, .52), b=.02); [k.box(QST2, (x, H + .34, 2.1), (.24, .2, .24), b=.02) for x in (-.48, 0, .48)]; tdoor(k, (0, .02, 2.2), .66, 0.76, 0, True, 0x3f6f78); hangp(k, (0, H + .22, 2.23), .5, .34, 0, 7, GOLD, 2) if 0 else figurehead(k, (0, H - .05, 2.28), .95); stair(k, 2.75, .02, .4, .1, 1.1, 1, 0, QST2, 0)
    bricks(k, (.45, H, -1.0), 3.0, 1.35, 1.9, BRK, 60); slateroof(k, (.45, H + 1.35, -1.0), 2.8, 1.9, 1.45, .06, 0, 7, .27); [sgable(k, (.45 + g * 1.5, H + 1.33, -1.0), 2.1, 1.75, 5, .18, BRK, g * PI / 2) for g in (1, -1)]; ridgeruns(k, (.45, H + 1.35, -1.0), 2.5, 1.9, 1.45, 2, .28, .06, .78, 0, .09, 7, False)
    with k.at((.45, H, .0)): bricks(k, (0, 0, 0), 1.25, 1.45, .42, BRK, 12); sgable(k, (0, 1.44, .1), 1.35, 1.25, 4, .22); slateroof(k, (0, 1.4, -.35), 1.1, 1.15, 1.0, .03, PI / 2, 4, .28); tdoor(k, (0, .02, .22), .46, 0.54, 0, True, 0x3f6f78); win7(k, (0, 1.0, .22), .3, .36, 0, True, False); craneg(k, (0, 2.5, .2), 0, .55, 'sack', .7)
    [win7(k, (x, H + .62, -.04), .26, .42, 0, True, False) for x in (-.6, 1.5)]; [hangp(k, (x, H + 1.28, -.0), .34, .8, 0, 7) for x in (-.28, 1.18)]; flue(k, (1.5, H + 2.0, -1.6), 1.1, .28)
    lightcol(k, (-1.75, H - .05, -1.35), .66, 3.95, 5, base=.45); sailmast(k, (1.75, H, .95), 2.5, .85, .8, 0, False); shot(k, (-1.25, H + .05, .95), 2, .1); cannon(k, (-.95, H + .04, .35), -.2, .8) if 0 else None; seabarrel(k, (-1.75, H + .05, .5), 1.1); anchor(k, (1.75, .02, 2.62), .7, .3); coil(k, (-1.2, 0, 2.7), .15); chest7(k, (-1.62, 0, 2.72), .28, .2); k.mark('spots', (0, 0, 2.8), PI)
def fhome_7_0(k):                                                       # Fischerkate mit Bootsdach-Anbau
    yard(k, 2.8, 2.8, 0xa59878, 13); w, d = 1.75, 1.35
    with k.at((-.12, 0, -.35)): k.box(QST, (0, 0, 0), (w + .1, .16, d + .1), b=0); k.box(0x8a6a4a, (0, .14, 0), (w, .72, d), b=0); [courses(k, P, 5, .7, 0x9a7852, 0x7a5c40, .014, .02) for P in (((-w / 2, .14, d / 2), (w / 2, .14, d / 2), (w / 2, .86, d / 2), (-w / 2, .86, d / 2)), ((w / 2, .14, d / 2), (w / 2, .14, -d / 2), (w / 2, .86, -d / 2), (w / 2, .86, d / 2)), ((-w / 2, .14, -d / 2), (-w / 2, .14, d / 2), (-w / 2, .86, d / 2), (-w / 2, .86, -d / 2)))]; shingles(k, (0, .86, 0), w, d, 1.0, .18, 5, .28, 0x8a7a62, 0xa8987a, .05, .5, 0, None, TMB, TMB); [gabf(k, (g * (w / 2 - .05), .86, 0), d, .95, 0x8a6a4a, g * PI / 2, .08, False, False) for g in (1, -1)]; ridgeruns(k, (0, .86, 0), w, d, 1.0, 1, .36, .18, .8, 0, .08, 7, False); tdoor(k, (-.3, .06, d / 2 + .01), .42, .64, 0, False, 0x3f6f78); win7(k, (.45, .42, d / 2 + .02), .24, .26, 0, False, False); flue(k, (.55, 1.3, -.3), .65, .2)
    boat(k, (.78, .02, .98), .62, .24, .2, .25, 0x6f90a0, 8, .5); netrack(k, (-.85, 0, 1.1), .25, .7, .55); seabarrel(k, (1.15, 0, -.1), 1.0); anchor(k, (1.2, .02, -.75), .55, .5)
def fhome_7_1(k):                                                       # Fachwerkhaus mit Kranbalken
    yard(k, 2.85, 2.85, 0xa39a82, 13); w, d = 1.75, 1.6
    with k.at((-.1, 0, -.3)): bricks(k, (0, 0, 0), w - .12, .78, d - .12, BRK, 20, False); fach(k, (0, .78, 0), w, .68, d, 3, br=True, sides=(0, 1, 3)); slateroof(k, (0, 1.46, 0), d, w, 1.15, .12, PI / 2, 5, .3, TILE7, TILE8); gabf(k, (0, 1.46, d / 2 - .04), w, 1.1); craneg(k, (0, 2.3, d / 2), 0, .55, 'sack', .55); tdoor(k, (-.35, .04, d / 2 - .05), .42, .62, 0, False, 0x3f6f78); awn(k, (.32, .92, d / 2 + .02), .85, .42, .16, 4, T, 0xf0e6cc); ridgeruns(k, (0, 1.46, 0), d - .3, w, 1.15, 1, .34, .12, .75, PI / 2, .08, 7, False); [win7(k, (g * .42, .98, d / 2 + .03), .22, .28, 0, False, False) for g in (1, -1)]
    seabarrel(k, (1.15, 0, .6), 1.1); seabarrel(k, (1.18, 0, .25), 1.0); chest7(k, (.35, 0, 1.2), .28, .2); coil(k, (-1.05, 0, 1.1), .15)
def fhome_7_2(k):                                                       # Kapitänshaus mit Treppengiebel und Laterne
    yard(k, 2.9, 2.9, 0x9c958a, 13); w, d = 1.85, 1.65
    with k.at((-.08, 0, -.35)): bricks(k, (0, 0, 0), w, 1.62, d, BRK, 36, True, (0, 1, 3)); slateroof(k, (0, 1.6, -.05), d - .15, w - .04, 1.25, .04, PI / 2, 5, .3); sgable(k, (0, 1.6, d / 2 - .1), w + .06, 1.55, 4, .2, BRK, 0, True); ridgeruns(k, (0, 1.6, -.15), d - .4, w - .04, 1.25, 1, .38, .04, .85, PI / 2, .08, 7, False); tdoor(k, (0, .04, d / 2 + .01), .44, 0.58, 0, True, 0x3f6f78); [win7(k, (g * .6, .38, d / 2 + .02), .24, .36, 0, True, False) for g in (1, -1)]; [win7(k, (x, 1.1, d / 2 + .02), .22, .32, 0, True, False) for x in (-.55, 0, .55)]; awn(k, (0, .98, d / 2 + .02), .9, .45, .15, 5, T, 0xf0e6cc); [hangp(k, (g * .84, 1.6, d / 2 + .06), .22, .55, 0, 7, GOLD, 2) for g in (1, -1)]
    k.rod(TAR, (1.15, 0, 1.0), (1.15, 1.05, 1.0), .028, 5); lantern(k, (1.15, 1.05, 1.0), 1.5); shot(k, (-.95, 0, 1.12), 2, .08); chest7(k, (.72, 0, 1.15), .26, .2)
def uniq_7(k):                                                          # Geschützbastei: Küstenbatterie mit zwei drehbaren Kanonen
    yard(k, 4.45, 4.45, 0x98938a); H = 1.3; n = 12; z = -.05; ptier(k, (0, 0, z), 2.12, H, .16, n, QST, QST2, 5, .44); ptier(k, (0, H - .04, z), 2.04, .08, 0, n, QST, QST2, 1, .6); Y = H + .08; [k.cyl(0xa8a294, (g * .95, Y - .005, z + .42), .84, .03, 12) for g in (1, -1)]; [k.cyl(T, (g * .95, Y + .02, z + .42), .8, .012, 12, m='t') for g in (1, -1)]; [k.cyl(0x6a4630, (g * .95, Y + .026, z + .42), .66, .02, 12) for g in (1, -1)]
    for i in range(n):                                                  # Brustwehr mit Lücken vor den Geschützen
        a = i / n * TAU; R = 1.86
        if abs((a + PI) % TAU - PI) > PI - .3: continue
        k.box(mix(QST2, QST, k.R(0, .5)), (math.sin(a + .0) * R, Y - .02, z + math.cos(a) * R), (.5, .2, .24), (0, a, 0), b=.02)
    for a in (0, PI / 3, -PI / 3, PI / 1.5, -PI / 1.5): port(k, (math.sin(a) * 1.92, .5, z + math.cos(a) * 1.92), a, .62)
    ringy = [k.box(T, (math.sin(a) * 1.965, H - .24, z + math.cos(a) * 1.965), (.98, .15, .03), (0, a, 0), b=0, m='t') for a in [i / n * TAU for i in range(n)]]; [hangp(k, (math.sin(a) * 2.0, H - .1, z + math.cos(a) * 2.0), .46, .8, a, 7, GOLD) for a in (PI / 6, -PI / 6)]
    with k.at((0, Y, z - 1.18)): bricks(k, (0, 0, 0), 1.25, .62, .78, BRK, 14); awn(k, (0, .98, -.5), 1.5, 1.05, .28, 6, T, 0xf0e6cc); sheet2(k, [(-.75, .98, -.5), (.75, .98, -.5), (.75, .6, -.5), (-.75, .6, -.5)], T); k.box(0x2a1f18, (0, .02, .4), (.4, .5, .04), b=0)      # Pulverkammer unter Segeltuch
    mast(k, (0, Y, z - 1.72), 2.1, .95, .6); shot(k, (0, Y, z + .75), 2, .085); seabarrel(k, (.0, Y, z - .35), .95); [k.box(QST2, (0, 0, z - 2.02 - i * 0), (.1, .1, .05), b=0) for i in range(0)]; coil(k, (-1.55, Y, z - .65), .16); bucket = seabarrel(k, (1.55, Y, z - .65), .8)
    anchor(k, (-1.85, .02, 1.85), .7, .6); chest7(k, (1.75, 0, 1.85), .3, .3); chest7(k, (1.95, 0, 1.5), .26, -.1); tdoor(k, (math.sin(PI) * 0 + 0, .0, z - 2.02), .46, 0.56, PI, True, 0x3f6f78)
    for i, x in enumerate((-.95, .95)):
        with k.part(f'gun{i}', (x, Y + .045, z + .42)): gunparts(k, 1.3)
    k.mark('spots', (0, Y, z - .4), 0)
# ---------- Für alle Völker: Häfen und Geschützturm ----------
def plankway(k, x0, x1, z0, z1, y=.22, c=WOOD2, along_z=True, t=.07):
    """Bohlenbelag zwischen x0…x1 und z0…z1, Oberkante y"""
    n = max(2, round((z1 - z0 if along_z else x1 - x0) / .2))
    for i in range(n):
        if along_z: k.box(mix(c, 0x8a7050, k.R()), ((x0 + x1) / 2 + k.R(-.015, .015), y - t, z0 + (z1 - z0) * (i + .5) / n), (x1 - x0, t, (z1 - z0) / n * .92), b=0)
        else: k.box(mix(c, 0x8a7050, k.R()), (x0 + (x1 - x0) * (i + .5) / n, y - t, (z0 + z1) / 2 + k.R(-.015, .015)), ((x1 - x0) / n * .92, t, z1 - z0), b=0)
def jetty(k, x0, x1, z0, z1, a=0, y=.22, poles=3):
    """Steg auf Pfählen bis in den Grund, mit Querbalken und Pollern; a = Stufe"""
    c = [0x9a7448, 0x8f6c46, 0x7a6248][a]; plankway(k, x0, x1, z0, z1, y, c); [k.box(DARK, (x, y - .17, (z0 + z1) / 2), (.1, .1, z1 - z0), b=0) for x in (x0 + .08, x1 - .08)]
    for i in range(poles):
        z = z0 + .15 + (z1 - z0 - .3) * i / (poles - 1)
        for x in (x0 + .06, x1 - .06): last = i == poles - 1; k.rod(mix(BARK, 0x5a4a3a, k.R()), (x, -1.4, z), (x, y + (.34 if last else .02), z), .075, 6); last and (k.cyl(ROPE, (x, y + .1, z), .09, .07, 7), k.cyl(TAR if a else CUT, (x, y + .33, z), .085, .03, 6))
        k.rod(DARK, (x0 + .06, -.26, z), (x1 - .06, y - .12, z), .03, 4)
def quay(k, x0, x1, z0, z1, y=.22, c=QST, c2=QST2):
    """Kaimauer aus Quadern bis unter Wasser"""
    w, d = x1 - x0, z1 - z0
    with k.at(((x0 + x1) / 2, 0, (z0 + z1) / 2)):
        k.box(tint(c, .7), (0, -1.4, 0), (w - .03, 1.4 + y - .02, d - .03), b=0)
        for q in range(4):
            W, D = (w / 2, d / 2) if q % 2 == 0 else (d / 2, w / 2)
            with k.at((0, 0, 0), q * PI / 2): courses(k, ((-W, -1.0, D), (W, -1.0, D), (W, y, D), (-W, y, D)), 4, .46, c, c2, .0); courses(k, ((-W, y, D), (W - min(.45, D), y, D), (W - min(.45, D), y, D - min(.45, D)), (-W, y, D - min(.45, D))), 1, .45, c2, c, .006, .02, .05, False)
        k.box(mix(c, c2, .6), (0, y - .06, 0), (w - .02, .06, d - .02), b=0)
def hullframe(k, p, L=1.1, W=.42, H=.5, ry=0, done=.45, c=CUT, ribs=7):
    """Halb fertiges Boot: Kiel, Steven, Spanten, Planken bis zur Höhe done (Bug +x)"""
    with k.at(p, ry):
        w = lambda u: W * max(.05, 1 - abs(u) ** 2.2) ** .8; f = lambda u, t: (u * L, H * (.04 + t ** 1.6 * (1 + .22 * u * u)) + abs(u) ** 4 * H * .25 * (1 - t), w(u) * math.sin(t * PI / 2) ** .75 if t else 0); k.beam(WOOD, (-L * .96, 0, 0), (L * .96, 0, 0), .09, .09, 0); k.tube(WOOD, [(L * .94, 0, 0), (L * 1.04, H * .5, 0), (L * 1.1, H * 1.32, 0)], .045, 5); k.tube(WOOD, [(-L * .94, 0, 0), (-L * 1.0, H * .5, 0), (-L * 1.03, H * 1.22, 0)], .045, 5)
        for i in range(ribs):
            u = -.8 + 1.6 * i / (ribs - 1); [k.tube(WOOD2, [(x, y, g * z) for x, y, z in (f(u, t) for t in (0, .28, .62, 1))], .03, 3) for g in (1, -1)]
        m = 4; n = 8
        for g in (1, -1):
            for j in range(m):
                t0, t1 = j / m * done, (j + 1) / m * done - .015; a0, a1 = (0, n) if j < m - 1 else (0, n - 3)
                for i in range(a0, a1): u0, u1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; q = lambda u, t: (lambda P: (P[0], P[1], g * (P[2] + .03)))(f(u, t)); sheet2(k, [q(u0, t0), q(u1, t0), q(u1, t1), q(u0, t1)], mix(c, WOOD2, k.R()), 'v', .05)
def slipway(k, x, z0=-2.55, z1=.75, w=1.05, boat_=True, a=0, yb=.24):
    """Helling: zwei Gleitbalken mit Schwellen, die ins Wasser führen; darauf ein halb fertiges Boot"""
    f = lambda z: (.16 if z < -.5 else .16 - (z + .5) * .5); P = [z0, -.5, z1]
    for g in (1, -1): [k.beam(0x6a4e34, (x + g * w * .28, f(a_) + .03, a_), (x + g * w * .28, f(b_) + .03, b_), .1, .1, 0) for a_, b_ in zip(P, P[1:])]
    n = 8; [k.box(mix(WOOD, 0x6a4e34, k.R()), (x, f(z) - .04, z), (w, .07, .12), b=0) for z in [z0 + .12 + (z1 - z0 - .24) * i / (n - 1) for i in range(n)]]
    if boat_: hullframe(k, (x, f(-1) + .15, (z0 - .5) / 2 + .05), .95 + .05 * a, .4 + .03 * a, .5, -PI / 2, .55); [k.rod(WOOD, (x + g * (w * .5 + .12), .02, z), (x + g * .3, .62, z), .028, 4) for g in (1, -1) for z in (-1.1, -1.95)]
def fish8(k, p, L=.12, r=.035, up=False):
    """Fisch aus wenigen Flächen, entlang z (up: hängend)"""
    x, y, z = p; q = (lambda a, b, c: (x + a, y - c, z + b)) if up else (lambda a, b, c: (x + a, y + b, z + c)); k.add([q(0, 0, L), q(r, 0, L * .2), q(0, r * .9, L * .2), q(-r, 0, L * .2), q(0, -r * .9, L * .2), q(0, 0, -L * .7), q(r * .8, 0, -L * 1.1), q(-r * .8, 0, -L * 1.1)], [f[::-1] if up else f for f in ((0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4), (5, 6, 7), (7, 6, 5))], mix(0x9fb8c0, 0xd8e4e8, k.R()), jit=.04)
def fishbox(k, p, ry=0, s=.34):
    with k.at(p, ry): k.box(WOOD2, (0, 0, 0), (s * 1.25, .14, s), b=0); k.box(0x5a4632, (0, .13, 0), (s * 1.12, .012, s * .86), b=0); [fish8(k, (-s * .4 + i * s * .2, .16, k.R(-.03, .03)), s * .36, .035) for i in range(5)]
def towercrane(k, p, h=1.5, L=1.1, ry=0, a=0, load='crate'):
    """Drehkran mit Ausleger"""
    with k.at(p, ry):
        k.box([WOOD, QST, QST][a], (0, 0, 0), (.5, .2, .5), b=0); k.rod(WOOD, (0, .1, 0), (0, h, 0), .085, 7, .8); k.beam(WOOD, (0, h * .5, 0), (0, h * 1.12, L), .085, .085, 0); k.beam(WOOD2, (0, h * .98, 0), (0, h * 1.1, L * .92), .05, .05, 0); k.beam(WOOD2, (0, h * .98, 0), (0, h * .55, -.3), .05, .05, 0); k.cyl(IRON, (-.03, h * 1.06, L * .97), .07, .06, 8, 1, (0, 0, -PI / 2)); k.rod(ROPE, (0, h * 1.06, L * 1.02), (0, h * .62, L * 1.02), .012, 3); k.cyl(WOOD2, (-.16, h * .34, -.14), .09, .32, 7, 1, (0, 0, -PI / 2)); [k.rod(WOOD, (g * .17, h * .34 + g * .0, -.26), (g * .17, h * .34, -.02), .016, 3) for g in (1, -1)]
        chest7(k, (0, h * .62 - .26, L * 1.02), .28, .3) if load == 'crate' else sack(k, (0, h * .62 - .28, L * 1.02))
def dockset(k, a, y=.22):
    """Ausrüstung auf Plattform und Stegen, für alle Stufen gleich angeordnet"""
    fishbox(k, (-1.9, y, .3), .15); fishbox(k, (-1.42, y, .32), -.1); fishbox(k, (-1.88, y + .14, .31), .05, .32) if a else None; coil(k, (1.95, y, .75), .15); seabarrel(k, (2.0, y, .1), 1.05); seabarrel(k, (1.72, y, -.05), .95); netrack(k, (-1.98, y, 1.45), PI / 2, .95, .66)
    for x, z in ((-1.5, 2.85), (1.62, 2.85)): k.rod([WOOD, TAR, TAR][a], (x, y, z), (x, y + .95, z), .03, 5); lantern(k, (x, y + .95, z), 1.5)
def harbor_0(k):                                                        # Fischerhafen: Holzhütte, Drehkran, Helling
    k.cull = False; k.ao = .9; k.aos = .62
    with k.at((0, 0, -1.5)): yard(k, 4.4, 2.95, 0xa08c62, 17)
    plankway(k, -2.2, .42, -.42, .62, .22, 0x9a7448, False); plankway(k, 1.5, 2.2, -.42, .62, .22, 0x9a7448, False); [k.rod(BARK, (x, -1.4, z), (x, .2, z), .08, 6) for x in (-2.1, -1.2, -.4, .35, 1.56, 2.12) for z in (.5,)]; [k.box(DARK, (x, .05, .54), (w, .1, .08), b=0) for x, w in ((-.9, 2.6), (1.85, .7))]; jetty(k, -2.2, -1.42, .62, 3.0, 0); jetty(k, 1.54, 2.2, .62, 3.0, 0)
    with k.at((-1.0, 0, -1.85)):                                        # Werfthütte, vorn offen
        [k.rod(BARK, (x, 0, z), (x, 1.05, z), .07, 6) for x in (-1.0, 0, 1.0) for z in (-.65, .65)]; k.box(0x7a5a3c, (0, 0, -.68), (2.05, 1.0, .07), b=0); [k.box(0x8a6644, (g * 1.02, 0, -.1), (.07, 1.0, 1.15), b=0) for g in (1, -1)]; [courses(k, P, 5, 1.0, 0x9a7448, 0x7a5c40, .014, .022) for P in (((1.055, 0, .47), (1.055, 0, -.67), (1.055, 1.0, -.67), (1.055, 1.0, .47)), ((-1.055, 0, -.67), (-1.055, 0, .47), (-1.055, 1.0, .47), (-1.055, 1.0, -.67)))]; shingles(k, (0, 1.03, 0), 2.05, 1.45, .85, .2, 5, .26, 0x8a7046, 0xa88a54, .06, .7, 0, None, WOOD, DARK); [gabf(k, (g * 1.0, 1.03, 0), 1.4, .8, 0x7a5a3c, g * PI / 2, .07, False, False) for g in (1, -1)]; ridgeruns(k, (0, 1.03, 0), 2.0, 1.45, .85, 2, .28, .2, .78, 0, .08, 7, False); table(k, (-.45, 0, .15), .7, .36, .36); planks(k, (.5, 0, 0), 2, .5, .85); hang(k, (0, 1.0, .74), .6, .42, 0, ROPE, 2)
    slipway(k, 1.05, -2.6, .95, .95); towercrane(k, (-.35, .2, .15), 1.3, .95, .0, 0); dockset(k, 0); pile(k, (1.95, 0, -2.2), 3, 3, .9, .085, PI / 2); mast(k, (2.05, 0, -.75), 1.9, .7, .44); mast(k, (-2.12, 0, -.75), 1.9, .7, .44); boat(k, (-1.0, -.4, 1.75), .62, .24, .24, PI / 2 + .08, 0x8a6a44, 9, .5); k.mark('spots', (-.3, .22, -.2), 0)
def harbor_1(k):                                                        # Werft aus Stein und Holz mit Lagerhaus
    k.cull = False; k.ao = .9; k.aos = .62
    with k.at((0, 0, -1.5)): yard(k, 4.42, 2.97, 0xa39a82, 17)
    quay(k, -2.22, .45, -.55, .62, .22, 0x9a9484, 0xbab29e); quay(k, 1.5, 2.22, -.55, .62, .22, 0x9a9484, 0xbab29e); jetty(k, -2.2, -1.42, .62, 3.0, 1); jetty(k, 1.54, 2.2, .62, 3.0, 1)
    with k.at((-1.0, 0, -1.82)):
        masonry(k, (0, 0, 0), 2.2, .85, 1.5, 0xa8a092, 22); fach(k, (0, .84, 0), 2.32, .7, 1.62, 4, 0xe9dcc0, DARK, (0, 1, 3)); shingles(k, (0, 1.54, 0), 2.32, 1.62, 1.0, .16, 5, .26, TILE7, TILE8, .05, .2, 0, None, DARK, TILE7); [gabf(k, (g * 1.12, 1.54, 0), 1.58, .95, 0xe9dcc0, g * PI / 2) for g in (1, -1)]; ridgeruns(k, (0, 1.54, 0), 2.2, 1.62, 1.0, 2, .3, .16, .8, 0, .08, 7, False); k.box(0x241a12, (-.35, 0, .76), (.85, .75, .05), b=0); [k.box(WOOD2, (-.35 + g * .6, 0, .84), (.42, .74, .05), (0, -g * .5, 0), b=0) for g in (1, -1)]; win7(k, (.65, .36, .78), .26, .3, 0, False, False); [win7(k, (x, 1.02, .84), .24, .28, 0, False, False) for x in (-.75, .0, .75)]; awn(k, (.65, .86, .82), .85, .42, .16, 4, T, 0xf0e6cc)
    slipway(k, 1.05, -2.6, .95, 1.0, True, 1); towercrane(k, (-.3, .2, .1), 1.6, 1.05, 0, 1); dockset(k, 1); planks(k, (2.0, 0, -2.1), 5, .34, .95, PI / 2); [bollard(k, (x, .2, .5), TAR) for x in (-1.05, .3)]; [mast(k, (x, 0 if x < 0 else .2, z), 2.1, .74, .48) for x, z in ((-2.1, -.78), (2.08, -.4))]; chest7(k, (-.95, .2, .1), .32, .2); chest7(k, (-.98, .45, .1), .26, -.1); boat(k, (-1.0, -.4, 1.75), .68, .26, .26, PI / 2 + .06, 0x5f7f88, 9, .5); k.mark('spots', (-.6, .22, -.3), 0)
def harbor_2(k):                                                        # Große Steinwerft mit Dock, Lagerhalle und Signalmast
    k.cull = False; k.ao = .9; k.aos = .62
    with k.at((0, 0, -1.5)): yard(k, 4.44, 2.98, 0x9c958a, 17)
    quay(k, -2.24, .45, -.75, .62, .22); quay(k, 1.5, 2.24, -.75, .62, .22); quay(k, -2.24, -1.45, .62, 2.98, .22); quay(k, 1.5, 2.24, .62, 2.98, .22)
    with k.at((-1.02, 0, -1.88)):                                       # Lagerhalle mit Treppengiebeln
        masonry(k, (0, 0, 0), 2.1, 1.65, 1.6, 0xa8a59a, 24); slateroof(k, (0, 1.63, 0), 2.0, 1.6, 1.15, .06, 0, 6, .27); [sgable(k, (g * 1.02, 1.6, 0), 1.75, 1.42, 4, .18, 0xa8a59a, g * PI / 2) for g in (1, -1)]; ridgeruns(k, (0, 1.63, 0), 1.9, 1.6, 1.15, 2, .28, .06, .8, 0, .08, 7, False); tdoor(k, (-.45, .02, .82), .72, 0.76, 0, True, 0x5a4632); win7(k, (.5, .45, .83), .28, .4, 0, True, False); [win7(k, (x, 1.2, .83), .22, .3, 0, True, False) for x in (-.75, .05, .7)]; hang(k, (-.12, 1.5, .88), .36, .75)
    with k.at((2.0, 0, -2.5)):                                          # Signalmast mit Plattform und Flaggen
        masonry(k, (-.05, 0, .0), .42, .6, .42, QST, 4); k.rod(WOOD, (-.05, .5, 0), (-.05, 4.3, 0), .075, 7, .6); k.box(WOOD2, (-.05, 2.6, 0), (.5, .06, .5), b=0); k.rod(WOOD2, (-.7, 3.45, 0), (.2, 3.45, 0), .03, 5); flag(k, (-.05, 4.12, 0), .75, .42, 'swallow', PI); [k.add([(x - .11, 3.4 - j * .34, .02), (x + .11, 3.4 - j * .34, .02), (x + .11, 3.14 - j * .34, .02), (x - .11, 3.14 - j * .34, .02)], [(0, 3, 2, 1), (1, 2, 3, 0)], c, m, jit=0) for x in (-.55,) for j, (c, m) in enumerate(((T, 't'), (0xf2c23c, 'v'), (T, 't')))]; k.rod(ROPE, (-.55, 3.45, 0), (-.3, .6, .1), .009, 3); ladder(k, (-.05, .6, .16), (-.05, 2.6, .12), .2)
    slipway(k, 1.05, -2.6, .95, 1.05, True, 2); towercrane(k, (-.28, .2, .05), 1.85, 1.15, 0, 2); dockset(k, 2); [bollard(k, (x, .2, z), TAR, .28) for x, z in ((-1.58, 1.3), (1.62, 1.3), (.2, .5))]; mast(k, (-2.08, .2, -.5), 2.2, .78, .5); mast(k, (-2.1, .2, 2.75), 1.5, .62, .4); mast(k, (2.12, .2, 2.75), 1.5, .62, .4); gun2(k, (-1.0, .2, .12), .1, .62); chest7(k, (-.98, .2, -.5), .34, .2); chest7(k, (-.62, .2, -.5), .3, -.1); chest7(k, (-.85, .46, -.5), .28, .4); boat(k, (-1.02, -.4, 1.75), .72, .27, .28, PI / 2 + .06, 0x7a4a3a, 9, .5); k.mark('spots', (-.6, .22, -.3), 0)
def gtower(k):                                                          # Geschützturm: gedrungener Rundturm, offene Plattform, eine drehbare Kanone
    yard(k, 2.85, 2.85, 0x98938a, 13); n = 12; c, c2 = 0x9d978a, 0xbfb8a8; ptier(k, (0, 0, 0), 1.36, .42, .08, n, c, c2, 2, .4); ptier(k, (0, .42, 0), 1.2, 1.72, .12, n, c, c2, 7, .34, False); rev(k, [(1.09, 2.08), (1.3, 2.34), (1.34, 2.44)], c2, n, c, ph=PI / n); k.cyl(mix(c, c2, .5), (0, 2.4, 0), 1.33, .1, n, ph=PI / n); Y = 2.5
    [k.box(mix(c2, c, k.R(0, .6)), (math.sin(a) * 1.22, Y - .02, math.cos(a) * 1.22), (.36, .3, .2), (0, a, 0), b=.02) for a in [(i + .5) / 10 * TAU for i in range(10)]]; k.cyl(T, (0, Y - .004, 0), 1.08, .012, n, m='t', ph=PI / n); k.cyl(0xa8a294, (0, Y + .004, 0), .9, .012, n, ph=PI / n); k.cyl(0x6a4630, (0, Y, 0), .56, .05, 12)
    s = TAU / n; S = rsurf([(1.2, .42), (1.08, 2.14)], n); ringband(k, S, n, .8, .93, o=.03); ringband(k, S, n, .775, .8, GOLD, 'v', o=.034); [hangp(k, S(a, .97, .1), .5, 1.0, a, 7) for a in (TAU / 12 * 2, -TAU / 12 * 2, PI)]; [slit(k, S(a, .5, .02), a, .34) for a in (s, -s, PI / 2, -PI / 2)]; tdoor(k, (0, .02, 1.3), .5, 0.62, 0, True, 0x6b4a2a); k.box(c2, (0, 0, 1.36), (.8, .12, .22), b=0); hang(k, (0, 1.55, 1.14), .4, .42, tail=2)
    shot(k, (-.98, 0, 1.15), 2, .085); seabarrel(k, (1.1, 0, 1.0), 1.0); chest7(k, (1.15, 0, .55), .28, .2); k.rod(WOOD, (0, 2.2, -1.3), (0, 3.75, -1.3), .035, 6); k.ball(GOLD, (0, 3.78, -1.3), .06, 0); flag(k, (0, 3.55, -1.3), .62, .4)
    with k.part('gun', (0, Y + .05, 0)): gunparts(k, 1.0)
    k.mark('spots', (0, Y, -.6), 0)

ALL = {n: f for n, f in list(globals().items()) if callable(f) and n.split('_')[0] in ('fhome', 'uniq', 'harbor', 'gtower') and n != 'gtower_'} | {f'hall_{a}_{f}': globals()[f'h{a}{f}'] for a in range(3) for f in (4, 5, 6, 7) if f'h{a}{f}' in globals()}
