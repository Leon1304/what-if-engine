# Volk 53 Zwerge, frei erfunden: Hallen im Berg. Grauer behauener Granit mit Anzug (unten breiter als oben), Runenbänder aus Eisen und mattem Gold, niedrige breite Tore mit Eisenbeschlag, flache Dächer aus Steinplatten mit
# Grassoden, eckige Schlote, Zwergenstatuen, Loren auf Schienen, Grubenlaternen. Kein Basalt, keine roten Schuppendächer (Volk 50), keine Langschiffdächer und Drachenköpfe (Nordvölker).
# Die Spielerfarbe liegt als bemalte Plattenreihe in den Dächern, auf Toren, Fensterläden, Bannern und Fahnen.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen: fhome_53_<stufe>, …_b, …_c), Volksbau Runenschmiede, alle Bauten, Mauern, Tor.
from imm import *
from nations import qz
from contextlib import contextmanager
from schlank import kiste, stange, schlauch, rohr, perle
from units import two
import volk_zwerge as VZ
from volk_zwerge import rune, zeichen53, L3, RUN, GLD, EIS, EIS2, STA, HT, HT2, ROS, BLO, SCH, BRN, WEI, KUP, KAS, LED, LED2_, FEL
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
GR, GR2, GR3, GR4, GR5 = 0x8d9095, 0x74787e, 0xa9acaf, 0x5b5f66, 0xbfc0bf      # Granit
PL, PL2, PLD = 0x7b8088, 0x676c74, 0x474b51                             # Dachplatten
SO, SO2, SO3 = 0x739b45, 0x86ac52, 0x5e8439                             # Grassoden
HO, HO2, HOD, HOH = 0x84603f, 0x65472e, 0x432f20, 0xa98058              # Holz
DU, GND, WEG, WEG2, FEN = 0x1b1816, 0x84896a, 0x94938e, 0x7f7f7c, 0xffc860
GRA9 = 0x9d9b98
def fl(k, P, c, m=None, jit=.02): k.add(P, [tuple(range(len(P)))], c, m or mt(c), jit=jit)
# ====================================================================== Berg und Fels
def berg(k, x, z, w, h, d, gras=True, n=8, spitz=.5, schnee=False):
    """Kantiger Granitstock mit grüner Kuppe; bleibt auf dem Bauplatz"""
    A = [k.R(-.2, .2) for _ in range(n)]; V = []; sx, sz = k.R(-.1, .1), k.R(-.04, .08); S = ((-.03, 1.04), (.42, .98), (.8, .82), (1, spitz))
    for t, q in S:
        for i in range(n): a = (i + A[i] * .8) / n * TAU; o = 1 + A[(i * 3 + round(t * 5)) % n] * .45; V.append((x + math.sin(a) * w * q * o + sx * t * w, h * t * (1 + (A[i] * .5 if t > .3 else 0)), z + math.cos(a) * d * q * min(1.02, o) + sz * t * d))
    for j in range(3):
        for i in range(n): f = [V[j * n + i], V[j * n + (i + 1) % n], V[(j + 1) * n + (i + 1) % n], V[(j + 1) * n + i]]; g = gras and j == 2; k.add(f, [(0, 1, 2), (0, 2, 3)], mix(SO, SO3, k.R()) if g else mix(GR, GR2, k.R()), jit=.08)
    k.add(V[-n:] + [(x + sx * w, h * 1.05, z + sz * d)], [(i, (i + 1) % n, n) for i in range(n)], 0xeef2f4 if schnee else SO2 if gras else GR3, jit=.05)
def berge(k, P):
    for q in P:
        x, z, w, h, d = q[:5]; L = 2.9 if max(abs(x), abs(z)) > 1.5 else 1.4; x = max(-L + w * 1.08, min(L - w * 1.08, x)); z = max(-L + d * 1.08, min(L - d * 1.08, z)); berg(k, x, z, w, h, d, *q[5:])
def steine(k, P): [k.rock(mix(GR3, GR, k.R()), (x, 0, z), (r, r * .75, r), 8) for x, z, r in P]
def soden(k, P):
    """Grasbüschel"""
    for x, y, z, s in P: [k.cone(k.pick([SO, SO2, SO3]), (x + math.sin(a) * .05 * s, y, z + math.cos(a) * .05 * s), .03 * s, .13 * s, 3, (math.cos(a) * .35, 0, -math.sin(a) * .35)) for a in (0, 2.1, 4.2)]
def tanne(k, p, s=1.):
    with k.at(p, k.R(0, 6), s): k.rod(0x5f4634, (0, 0, 0), (0, .4, 0), .06, 5); [k.cone(mix(0x3f6640, 0x55804a, k.R()), (0, y, 0), r, h, 7) for y, r, h in ((.25, .34, .5), (.55, .26, .45), (.85, .17, .42))]
def erker(k, p, w=1.2, h=1.1, n=2, y=.36, d=.7):
    """Granitvorbau auf der Rückseite im Fels, Fenster mit Läden, Blick −z; p = Mitte der Rückwand"""
    quader(k, (p[0], 0, p[2] + d / 2), w, h, d, .06, n=5); [fenster(k, (p[0] - w / 2 + w * (i + .5) / n, y, p[2] + .06 * y / h - .005), .22, .3, PI, T) for i in range(n)]
# ====================================================================== Mauerwerk: Körper mit Anzug
def quader(k, p, w, h, d, a=.06, ry=0, c=GR, n=None, sockel=True, kranz=True, oben=False):
    """Granitkörper, unten breiter als oben: Wandblöcke, dunkler Sockel, helles Gesims. a = Einzug je Seite"""
    with k.at(p, ry):
        W, D, w1, d1 = w / 2, d / 2, w / 2 - a, d / 2 - a; V = [(-W, 0, D), (W, 0, D), (W, 0, -D), (-W, 0, -D), (-w1, h, d1), (w1, h, d1), (w1, h, -d1), (-w1, h, -d1)]; k.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)] + ([(4, 5, 6, 7)] if oben else []), c, jit=.04)
        eb = ((w * 7.3 + d * 3.1 + p[0] * 1.7 + p[2] * 2.3 + h) % 1) * .03      # eigene Höhe je Körper, sonst flimmern überlappende Sockel
        for i in range(n if n is not None else max(6, round((w + d) * h * 5.5))):
            q, r, u = k.R(.18, .36), k.R(.1, .17), k.R(-.45, .45); col = k.pick([GR2, GR3, GR3, GR5, GR2, tint(c, 1.1)]); y = k.R(.14, max(.15, h - r - .12)); e = a * (y + r / 2) / h; s = k.pick([-1, 1, 1])
            if k.r.random() < w / (w + d): bx(k, col, (u * (w - 2 * a - q), y, s * (D - e + .004)), (q, r, .03 + i * 7 % 29 * .0014), ohne=(3 if s > 0 else 2,))
            else: bx(k, col, (s * (W - e + .004), y, u * (d - 2 * a - q)), (.03 + i * 7 % 29 * .0014, r, q), ohne=(5 if s > 0 else 4,))
        if sockel: bx(k, GR4, (0, 0, 0), (w + .084, .1 + eb, d + .084))
        if kranz: bx(k, GR3, (0, h - .07, 0), (w - 2 * a + .13, .09 + eb * .6, d - 2 * a + .13), ohne=())
def runenband(k, p, w, h=.15, ry=0, n=None, c=EIS2):
    """Eisenband mit goldenen Kanten und matt glühenden Runen, Blick +z"""
    n = n or max(2, round(w / .2))
    with k.at(p, ry):
        bx(k, c, (0, -h / 2, 0), (w, h, .05), ohne=(3,)); [qd(k, GLD, (0, y, .028), (w, h * .12)) for y in (-h / 2 + .004, h / 2 - .004 - h * .12)]
        for i in range(n): k.st.append(k.st[-1] @ Matrix.Translation((-w / 2 + w * (i + .5) / n, 0, .03))); rune(k, i * 2 + round(w * 7), h * .6); k.st.pop()
from mathutils import Matrix
def tor(k, p, w=.42, h=.56, ry=0, c=HO, runen=True, stufe=True, zwei=None):
    """Niedriges breites Tor: Trapezrahmen aus Granit mit Runen, Türflügel mit Eisenbändern und Nieten, goldener Schlussstein"""
    zwei = w > .5 if zwei is None else zwei; T_ = lambda q, r, z, u=.84: [(-w * q / 2, 0, z), (w * q / 2, 0, z), (w * q * u / 2, h * r, z), (-w * q * u / 2, h * r, z)]
    with k.at(p, ry):
        A, B = T_(1.55, 1.27, .07), T_(1.62, 1.29, -.03); k.add(A + B, [(0, 1, 2, 3), (1, 0, 4, 5), (2, 1, 5, 6), (3, 2, 6, 7), (0, 3, 7, 4)], GR3, jit=.03); fl(k, T_(1.12, 1.05, .073), DU, jit=0); fl(k, T_(1, 1, .078), c); zwei and qd(k, DU, (0, 0, .081), (.014, h))
        for y in (h * .2, h * .66): e = w * (1 - .16 * y / h) * .96; bx(k, EIS2, (0, y, .078), (e, h * .085, .018), ohne=(0, 3)); [perle(k, GLD, (x * e, y + h * .042, .098), .012) for x in (-.4, -.14, .14, .4)]
        for s in (1, -1) if zwei else (1,): lat(k, [(.032, -.004), (.032, .01)], GLD, 6, (s * w * .11 if zwei else w * .3, h * .46, .09), rx=PI / 2, cap=EIS2)
        k.add([(-w * .11, h * 1.02, .075), (w * .11, h * 1.02, .075), (w * .16, h * 1.33, .075), (-w * .16, h * 1.33, .075), (0, h * 1.18, .13)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], GLD)
        if runen:
            for s in (1, -1): [(k.st.append(k.st[-1] @ Matrix.Translation((s * w * (.655 - .1 * y), h * y, .074))), rune(k, i + (s > 0), h * .22), k.st.pop()) for i, y in enumerate((.25, .57, .89))]
        stufe and bx(k, GR3, (0, 0, .13), (w * 1.5, .05, .18))
def fenster(k, p, w=.2, h=.24, ry=0, laden=None, licht=True):
    """Achteckiges Fenster mit dickem Granitrahmen und Eisenkreuz, dahinter warmes Licht"""
    O = lambda q: [(x * w * q, h / 2 + y * h * q) for x, y in ((-.28, -.5), (.28, -.5), (.5, -.22), (.5, .22), (.28, .5), (-.28, .5), (-.5, .22), (-.5, -.22))]; A, B = O(1.48), O(1.)
    with k.at(p, ry):
        k.add([(x, y, .035) for x, y in A] + [(x, y, -.03) for x, y in A], [tuple(range(8))] + [(i, 8 + i, 8 + (i + 1) % 8, (i + 1) % 8) for i in range(8)], GR3, jit=.03); fl(k, [(x, y, .039) for x, y in B], FEN if licht else DU, 'g' if licht else 'v', 0); qd(k, EIS2, (0, 0, .043), (.02, h)); qd(k, EIS2, (0, h / 2 - .01, .044), (w, .02))
        if laden is not None: [bx(k, laden, (s * w * 1.02, h * .04, .03), (w * .46, h * .92, .025), ohne=(3,)) for s in (1, -1)]
# ====================================================================== Dächer
def dach(k, p, w, d, h, ry=0, over=.16, rows=5, band=(1,), gras=(2, 3), cols=None, giebel=GR, zier=True, first=True):
    """Flaches Satteldach, First längs x: unten dicke Steinplatten, eine Reihe in Spielerfarbe (band), oben Grassoden (gras). p = Mitte auf Wandhöhe"""
    W, D = w / 2 + over, d / 2 + over; f = lambda t: (D * (1 - t), h * t - over * h / (d / 2) * (1 - t)); n = cols or max(3, round(2 * W / .34)); L = math.hypot(D, f(1)[1] - f(0)[1]); ny, nz = D / L, (f(1)[1] - f(0)[1]) / L
    with k.at(p, ry):
        for q in (1, -1):
            for j in range(rows):
                (z0, y0), (z1, y1) = f(j / rows), f((j + 1) / rows); G = j in gras; o = .075 if G else .045; b = 2 * W / n; X = [-W + i * b for i in range(n + 1)]; c0 = T if j in band else None; ov = .22 if not G else .12; za, ya = z0 - (z1 - z0) * ov, y0 - (y1 - y0) * ov
                for x0, x1 in zip(X, X[1:]):
                    c = c0 or (mix(SO, SO2, k.R()) if G else mix(PL, PL2, k.R())); u = k.R(-.012, .012) if not G else k.R(-.01, .025); e = .008 if not G else 0; oo = o + u; m = mt(c); A, B = (za + nz * oo, ya + ny * oo), (z1 + nz * (oo * .55), y1 + ny * (oo * .55)); k.add([(x0 + e, A[1], q * A[0]), (x1 - e, A[1], q * A[0]), (x1 - e, B[1], q * B[0]), (x0 + e, B[1], q * B[0]), (x0 + e, ya, q * za), (x1 - e, ya, q * za)], [(0, 1, 2, 3)[::q], (4, 5, 1, 0)[::q]], c, m, jit=.05)
                if G: [k.cone(k.pick([SO, SO2, SO3]), (k.R(-W, W) * .94, (y0 + y1) / 2 + o * .6, q * (z0 + z1) / 2 + k.R(-.04, .04)), .028, .11, 3, (k.R(-.4, .4), 0, k.R(-.4, .4))) for _ in range(max(1, n // 2))]
            (z0, y0), (z1, y1) = f(0), f(1); k.add([(-W, y0 - .012, q * z0), (W, y0 - .012, q * z0), (W, y1 - .012, 0), (-W, y1 - .012, 0)], [(3, 2, 1, 0)[::q]], PLD, jit=.03)
        for e in (1, -1):
            if giebel is not None: k.add([(e * w / 2, -.01, d / 2), (e * w / 2, -.01, -d / 2), (e * w / 2, h - .015, 0)], [(0, 1, 2)[::e]], giebel, jit=.03); [bx(k, k.pick([GR2, GR3]), (e * (w / 2 + .006), h * yy, d * zz), (.03, h * .17, d * .2), ohne=()) for yy, zz in ((.06, -.22), (.1, .2), (.42, .02))]
            for q in (1, -1): (z0, y0), (z1, y1) = f(0), f(1); k.beam(GR2, (e * (W - .02), y0 + .0, q * z0), (e * (W - .02), y1 + .0, 0), .1, .12, 0)
            if zier and giebel is not None: schild(k, (e * (w / 2 + .03), h * .36, 0), min(.17, h * .26), e * PI / 2)
        if first: m = max(3, round(2 * W / .5)); [bx(k, GR3 if i % 2 else GR, (-W + 2 * W * (i + .5) / m, h - .02, 0), (2 * W / m - .02, .13, .2)) for i in range(m)]
def schild(k, p, s=.17, ry=0, c=T):
    """Eckiger Schild mit goldenem Zeichen, Blick +z"""
    with k.at(p, ry):
        O = [(-.6, 1), (-1, .55), (-1, -.55), (-.6, -1), (.6, -1), (1, -.55), (1, .55), (.6, 1)]; k.add([(x * s, y * s * 1.1, .02) for x, y in O] + [(x * s * 1.2, y * s * 1.3, -.02) for x, y in O], [(i, 8 + i, 8 + (i + 1) % 8, (i + 1) % 8)[::-1] for i in range(8)], EIS, jit=.03); fl(k, [(x * s, y * s * 1.1, .02) for x, y in O], c)
        with k.at((0, -s * .05, .02)): zeichen53(k, s * 5.4)
def stumpfdach(k, p, w, d, h, over=.14, kopf=True, ry=0, gras=True):
    """Vierseitiges Stufendach: Platten, Reihe in Spielerfarbe, Grassoden, oben ein Steinblock"""
    with k.at(p, ry):
        S = [(1, -.05, PLD), (1.02, .05, PL), (.8, .3, T), (.62, .52, SO if gras else PL2), (.34, .86, SO2 if gras else PL), (.16, 1., GR3)]; q = lambda r, y: [(sx * (w / 2 + over) * r, h * y if y > 0 else y, sz * (d / 2 + over) * r) for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
        for (r0, y0, _), (r1, y1, c) in zip(S, S[1:]): A, B = q(r0, y0), q(r1, y1); [fl(k, [A[i], A[(i + 1) % 4], B[(i + 1) % 4], B[i]], c, jit=.05) for i in range(4)]
        fl(k, q(1, -.05)[::-1], PLD); kopf and (bx(k, GR3, (0, h * .97, 0), (.24, .12, .24)), k.add([(-.1, h * .97 + .12, .1), (.1, h * .97 + .12, .1), (.1, h * .97 + .12, -.1), (-.1, h * .97 + .12, -.1), (0, h * .97 + .3, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], GLD))
def schlot(k, p, h, r=.15, rauch=True, glut=True):
    """Eckiger Schlot aus Granit mit Eisenbändern und Kragen"""
    with k.at(p): stumpf(k, GR2, (0, 0, 0), r * 2.3, r * 2.3, r * 1.8, r * 1.8, h); [bx(k, EIS2, (0, h * y, 0), (r * (2.38 - .5 * y), .05, r * (2.38 - .5 * y)), ohne=()) for y in (.35, .72)]; bx(k, GR3, (0, h - .02, 0), (r * 2.5, .1, r * 2.5), ohne=()); bx(k, GR2, (0, h + .08, 0), (r * 1.9, .09, r * 1.9)); qz(k, EMBER if glut else DU, (0, h + .172, 0), (r * 1.3, r * 1.3), 'g' if glut else None); rauch and k.mark('smoke', (0, h + .25, 0))
# ====================================================================== Haus und Turm
def haus(k, p, w, h, d, ry=0, dh=.5, tueren=(0,), fen=(), hint=(), seit=(), over=.16, rows=5, band=(1,), gras=(2, 3), front='trauf', tc=HO, rauch=None, laden=T, a=.05, n=None, tw=.4, th=.5, cols=None, runen=True, zier=True):
    """Granithaus unter Platten- und Sodendach. front: 'giebel' = Giebel schaut nach +z, 'trauf' = Traufe vorn; seit = Fenster an beiden Seiten (Lage z), rauch = (x, z) des Schlots"""
    with k.at(p, ry):
        quader(k, (0, 0, 0), w, h, d, a, n=n, kranz=False); e = lambda y: a * y / h
        for x in tueren: tor(k, (x, 0, d / 2 - .01), tw, min(th, h * .74), 0, tc, runen)
        y = h * .36; fh = min(.26, h * .36)
        for x in fen: fenster(k, (x, y, d / 2 - e(y) + .005), .19, fh, 0, laden)
        for x in hint: fenster(k, (x, y, -d / 2 + e(y) - .005), .19, fh, PI, laden)
        for z in seit: [fenster(k, (s * (w / 2 - e(y) + .005), y, z), .19, fh, s * PI / 2, laden) for s in (1, -1)]
        if front == 'giebel': dach(k, (0, h, 0), d - 2 * a, w - 2 * a, dh, -PI / 2, over, rows, band, gras, cols, zier=zier)
        else: dach(k, (0, h, 0), w - 2 * a, d - 2 * a, dh, 0, over, rows, band, gras, cols, zier=zier)
        if rauch is not None: x, z = rauch; schlot(k, (x, h * .8, z), dh + h * .2 + .35, .11)
def zinnen(k, w, d, y, s=.2, h=.2, seiten=(0, 1, 2, 3), t=.12):
    """Eckige Zinnen rundum, jede mit schräger Krone"""
    for q in seiten:
        L, D = (w, d) if q % 2 == 0 else (d, w); m = max(2, round(L / (s * 1.75)))
        with k.at((0, y, 0), q * PI / 2):
            for i in range(m) if q % 2 == 0 or len(seiten) < 4 else range(1, m - 1): x = -L / 2 + s / 2 + (L - s) * i / (m - 1); z = D / 2; k.add([(x - s / 2, 0, z), (x + s / 2, 0, z), (x + s / 2, 0, z - t), (x - s / 2, 0, z - t), (x - s / 2 + .02, h, z - .02), (x + s / 2 - .02, h, z - .02), (x + s / 2 - .02, h * .84, z - t), (x - s / 2 + .02, h * .84, z - t)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], GR3 if i % 2 else GR, jit=.05)
def turm(k, p, w=.95, h=1.8, a=.1, ry=0, dh=0., tuch_=True, fen=True, tuer=False, krone=.16, n=None, band=True):
    """Gedrungener Vierkantturm: Anzug, Runenband, vorkragende Krone mit Zinnen oder Stufendach (dh)"""
    with k.at(p, ry):
        quader(k, (0, 0, 0), w, h, w, a, n=n, kranz=False); t = w - 2 * a; K = t + krone * 2
        stumpf(k, GR2, (0, h - .14, 0), t + .02, t + .02, K, K, .16); bx(k, GR3, (0, h + .02, 0), (K, .12, K), ohne=(0,))
        if dh: [bx(k, GR2, (s * (K / 2 - .1), h + .14, z * (K / 2 - .1)), (.15, .42, .15)) for s in (1, -1) for z in (1, -1)]; stumpfdach(k, (0, h + .56, 0), K, K, dh, .1); [bx(k, GR, (0, h + .14, 0), (K - .2, .17, K - .2), ohne=(0, 1))]
        else: zinnen(k, K, K, h + .14)
        y = h * .7; z = w / 2 - a * y / h
        if band: [runenband(k, (math.sin(q * PI / 2) * (z + .012), h * .84, math.cos(q * PI / 2) * (z + .012)), t * 1.02, .14, q * PI / 2) for q in range(4)]
        if tuch_: behang(k, (0, h * .75, z + .03), t * .56, h * .42)
        if fen: [fenster(k, (math.sin(q) * (z + .01), h * .45, math.cos(q) * (z + .035)) if q == 0 else (math.sin(q) * (z + .03), h * .45, math.cos(q) * (z + .03)), .15, .24, q) for q in ((PI / 2, -PI / 2, PI) if tuch_ else (0, PI / 2, -PI / 2, PI))]
        if tuer: tor(k, (0, 0, w / 2 - .01), w * .42, min(.52, h * .4))
# ====================================================================== Schmuck und Gerät
def behang(k, p, w=.34, h=.8, ry=0, c=T):
    """Banner an Eisenstange, unten in Zinnen geschnitten, goldenes Zeichen; p = Mitte oben, Blick +z"""
    with k.at(p, ry):
        k.rod(EIS2, (-w / 2 - .05, 0, .03), (w / 2 + .05, 0, .03), .02, 5); z = .035; two(k, [(-w / 2, 0, z), (w / 2, 0, z), (w / 2, -h, z + .02), (w / 6, -h, z + .02), (w / 6, -h * .87, z + .018), (-w / 6, -h * .87, z + .018), (-w / 6, -h, z + .02), (-w / 2, -h, z + .02)], [(0, 7, 6, 5, 4, 3, 2, 1)[::-1][::-1]], c, mt(c)); qd(k, GLD, (0, -.09, z + .006), (w, .035))
        with k.at((0, -h * .47, z + .012)): zeichen53(k, w * 2.9)
def fahne(k, p, h=1.6, s=1., ry=0, c=T):
    """Eisenmast mit Querstange, eckiges Banner, oben ein goldener Amboss"""
    with k.at(p, ry):
        k.rod(EIS2, (0, 0, 0), (0, h, 0), .03, 6, .85); bx(k, GR2, (0, 0, 0), (.2, .1, .2)); bx(k, GLD, (0, h - .01, 0), (.09, .05, .07), ohne=()); bx(k, GLD, (0, h + .04, 0), (.19, .055, .08), ohne=()); k.rod(EIS, (-.27 * s, h - .1, .035), (.27 * s, h - .1, .035), .017, 5); w, H, z = .46 * s, .72 * s, .045; two(k, [(-w / 2, h - .11, z), (w / 2, h - .11, z), (w / 2, h - .11 - H, z + .03), (w / 6, h - .11 - H, z + .03), (w / 6, h - .11 - H * .86, z + .025), (-w / 6, h - .11 - H * .86, z + .025), (-w / 6, h - .11 - H, z + .03), (-w / 2, h - .11 - H, z + .03)], [(0, 1, 2, 3, 4, 5, 6, 7)], c, mt(c))
        for e in (1, -1):
            with k.at((0, h - .11 - H * .46, z + .02 + e * .016), 0 if e > 0 else PI): zeichen53(k, 1.35 * s)
def laterne(k, p, h=.85, ry=0, arm=True):
    """Grubenlaterne am Eisenpfahl"""
    with k.at(p, ry):
        k.rod(EIS2, (0, 0, 0), (0, h, 0), .025, 5); bx(k, GR2, (0, 0, 0), (.15, .08, .15)); x = .15 if arm else 0; y = h - .2 if arm else h; arm and (k.beam(EIS2, (-.03, h - .01, 0), (x + .03, h - .01, 0), .03, .03, 0), k.rod(EIS2, (x, h, 0), (x, h - .08, 0), .007, 3))
        bx(k, EIS2, (x, y - .02, 0), (.12, .025, .12), ohne=()); bx(k, FEN, (x, y, 0), (.08, .1, .08), m='g'); k.add([(x + sx * .07, y + .1, sz * .07) for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))] + [(x, y + .16, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)], GLD)
def becken(k, p, s=1., fire=False):
    """Feuerbecken aus Granit mit Eisenrand"""
    with k.at(p, 0, s): stumpf(k, GR2, (0, 0, 0), .34, .34, .2, .2, .24); stumpf(k, GR, (0, .24, 0), .2, .2, .42, .42, .16); bx(k, EIS2, (0, .38, 0), (.45, .05, .45), ohne=()); qz(k, EMBER, (0, .435, 0), (.36, .36), 'g'); [k.cone(c, (x, .42, z), r, l, 4, (z * 1.5, 0, -x * 1.5), m='g') for c, x, z, r, l in ((EMBER, .05, .02, .09, .22), (0xffb04a, -.03, .04, .08, .29), (0xff8a30, .0, -.06, .08, .19))]; fire and k.mark('fire', (0, .5, 0))
def runenstein(k, p, h=.7, ry=0, i=0):
    """Stehender Stein mit Rune"""
    with k.at(p, ry): w = h * .24; k.add([(-w, 0, .09), (w, 0, .09), (w * .92, h * .8, .07), (w * .2, h, .05), (-w * .8, h * .88, .07), (-w, 0, -.09), (w, 0, -.09), (w * .92, h * .8, -.07), (w * .2, h, -.05), (-w * .8, h * .88, -.07)], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], GR, jit=.06); k.st.append(k.st[-1] @ Matrix.Translation((0, h * .48, .088)) @ Matrix.Rotation(-.03, 4, 'X')); rune(k, i, h * .5); k.st.pop(); soden(k, ((w, 0, .1, .8),))
def amboss(k, p, s=1., ry=0, glut=False, block=True):
    with k.at(p, ry, s):
        y = 0
        if block: lat(k, [(.13, 0), (.12, .2)], HO2, 8, cap=HOH); y = .2
        stumpf(k, EIS2, (0, y, 0), .22, .16, .1, .1, .07); stumpf(k, EIS2, (0, y + .07, 0), .1, .1, .22, .14, .06); bx(k, EIS, (0, y + .13, 0), (.26, .06, .15), ohne=()); stange(k, EIS, (.12, y + .16, 0), (.27, y + .17, 0), .035, 5, .2); glut and bx(k, 0xffa040, (-.02, y + .19, 0), (.13, .02, .04), m='g')
def lore(k, p, ry=0, fuell='erz', s=1., band=True):
    """Grubenwagen: Eisenkasten auf vier Rädern, voll Erz, Gold oder Kohle"""
    with k.at(p, ry, s):
        V = [(x * a, y, z * b) for y, a, b in ((.12, .17, .13), (.36, .24, .19)) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; k.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (3, 2, 1, 0)], EIS, jit=.03); [k.beam(EIS2, V[4 + i], V[4 + (i + 1) % 4], .035, .035, 0) for i in range(4)]; band and [k.add([(-.215, .24, e * .167), (.215, .24, e * .167), (.226, .3, e * .181), (-.226, .3, e * .181)], [(0, 1, 2, 3)[::e]], T, 't') for e in (1, -1)]
        for x in (-.11, .11):
            for e in (1, -1): lat(k, [(.075, -.02), (.075, .02)], EIS2, 8, (x, .078, e * .14), rx=PI / 2 * e, cap=STA)
        c = {'erz': (GR2, GR4, GLD), 'gold': (GLD, 0xe0b050, GLD), 'kohle': (0x2c2a2b, 0x3a3738, 0x242223), 'stein': (GR3, GR, GR2)}[fuell]; [k.ball(c[i % 3], (x, .35, z), (r, r * .8, r), 0, .2) for i, (x, z, r) in enumerate(((-.1, .05, .11), (.1, -.03, .12), (0, -.08, .09), (.02, .09, .09), (0, 0, .13)))]
def gleis(k, a, b, bock=False):
    """Schienen mit Schwellen von a nach b (x, z)"""
    L = math.dist(a, b); n = max(2, round(L / .24)); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry): [bx(k, HO2, (-L / 2 + L * (i + .5) / n, .0, 0), (.09, .055, .42)) for i in range(n)]; [bx(k, EIS, (0, .05, e * .14), (L, .035, .035)) for e in (1, -1)]; bock and (bx(k, HO, (L / 2, .0, 0), (.09, .22, .4)), bx(k, T, (L / 2 - .05, .12, 0), (.02, .08, .4), ohne=(4,)))
def erz(k, p, s=1., gold=True):
    """Haufen aus Brocken mit goldenen Adern"""
    with k.at(p, k.R(0, 6), s): [k.rock(mix(GR2, GR4, k.R()), (x, y, z), (r, r * .8, r), 7) for x, y, z, r in ((-.13, 0, .05, .14), (.12, 0, .08, .15), (0, 0, -.12, .15), (.02, .1, .02, .13))]; gold and [perle(k, GLD, (x, y, z), r) for x, y, z, r in ((-.1, .1, .14, .045), (.13, .12, .17, .04), (.03, .21, .07, .05), (-.04, .13, -.17, .04), (.22, .06, .0, .04), (-.24, .05, .08, .035))]
def barren(k, p, ry=0, n=3, c=GLD):
    """Stapel gegossener Barren"""
    with k.at(p, ry): [stumpf(k, c, ((i - (n - j - 1) / 2) * .13, j * .06, z), .12, .2, .085, .16, .058) for j in range(n) for i in range(n - j) for z in (0,)]
def zaun(k, a, b, h=.34, ab=0):
    """Granitpfosten mit Eisenkette und Stangen"""
    L = math.dist(a, b); n = max(1, round(L / .75))
    for i in range(ab, n + 1): f = i / n; x, z = a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f; stumpf(k, GR, (x, 0, z), .13, .13, .09, .09, h); bx(k, GR3, (x, h, z), (.12, .05, .12))
    [k.rod(EIS2, (a[0], y, a[1]), (b[0], y, b[1]), .018, 4) for y in (h * .4, h * .8)]
def mauer(k, a, b, h=.36, w=.2):
    """Niedrige Granitmauer mit Decksteinen und Grasbüscheln"""
    L = math.dist(a, b); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0]); n = max(1, round(L / .34))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry): bx(k, GR2, (0, 0, 0), (L, h * .82, w)); [bx(k, GR3 if i % 2 else GR, (-L / 2 + L * (i + .5) / n, h * .78, 0), (L / n - .02, h * .22 + .03 * (i % 3), w + .06)) for i in range(n)]; [bx(k, k.pick([GR, GR3]), (k.R(-.42, .42) * L, k.R(.04, h * .5), e * (w / 2 + .004)), (.2, .1, .02 + .004 * j), ohne=(3 if e > 0 else 2,)) for e in (1, -1) for j in range(n // 2)]
def tisch(k, p, ry=0, l=.7):
    """Schwerer Tisch mit Krügen und Bank"""
    with k.at(p, ry): bx(k, HO, (0, .24, 0), (l, .05, .32), ohne=()); [bx(k, HO2, (e * l * .36, 0, 0), (.09, .24, .24)) for e in (1, -1)]; bx(k, HO2, (0, 0, .32), (l * .9, .14, .13)); [lat(k, [(.035, 0), (.04, .07)], 0x9a6a3c, 6, (x, .29, z), cap=0xf2e6c0) for x, z in ((-l * .3, .06), (l * .05, -.06), (l * .32, .05))]
def zwerg(k, p, ry=0, c=T, art='wache', bart=None, s=1.):
    """Zierfigur: wache = Helm, Speer und Schild · schmied = Schürze und Hammer · frau = Zöpfe und Kopftuch · knappe = Grubenhelm · alter = Kapuze und Stock"""
    b = bart or k.pick([ROS, BLO, SCH, BRN, KUP, WEI, KAS, 0x9d9b98]); H = HT
    with k.at(p, ry, s):
        lat(k, [(.12, .05), (.115, .16), (.12, .25), (.055, .33)], [c, c if art != 'schmied' else HT2, c if art != 'schmied' else HT2], 6, ph=PI / 6, s=(1, 1, .86), cap=False, m=None); [bx(k, LED2_, (e * .05, 0, .015), (.07, .08, .11)) for e in (1, -1)]; k.ball(H, (0, .365, .008), (.068, .07, .066), 0); lat(k, [(.121, .14), (.12, .17)], LED2_, 6, ph=PI / 6, s=(1, 1, .87), cap=False)
        [stange(k, c if art != 'schmied' else HT2, (e * .105, .29, 0), (e * .135, .17, .05), .036, 4, .85, m=mt(c) if art != 'schmied' else 'v') for e in (1, -1)]
        if art != 'frau': k.add([(-.06, .355, .06), (-.03, .3, .115), (.03, .3, .115), (.06, .355, .06), (0, .19, .125), (0, .35, .09)], [(0, 1, 5), (1, 2, 5), (2, 3, 5), (1, 4, 2), (0, 4, 1), (3, 2, 4)], b); perle(k, 0xd98a70, (0, .368, .078), .016)
        else: [schlauch(k, b, [(e * .062, .36, .02), (e * .078, .3, .08), (e * .06, .18, .11)], [.026, .03, .0], 4) for e in (1, -1)]
        if art == 'wache': lat(k, [(.078, .385), (.077, .42), (.045, .465), (0, .475)], [GLD, EIS, EIS], 6, (0, 0, .0), cap=False); k.rod(HOD, (.15, 0, .07), (.15, .66, .07), .012, 4); k.add([(.12, .64, .07), (.18, .64, .07), (.15, .8, .07), (.15, .66, .09), (.15, .66, .05)], [(0, 3, 2), (3, 1, 2), (1, 4, 2), (4, 0, 2)], STA); schild(k, (-.12, .17, .1), .075, -.3)
        elif art == 'schmied': bx(k, LED2_, (0, .05, .098), (.12, .2, .014), ohne=()); lat(k, [(.074, .39), (.05, .435), (0, .445)], b, 6, (0, 0, -.01), cap=False); k.rod(HOD, (.135, .13, .06), (.15, .31, .14), .011, 4); bx(k, EIS2, (.15, .29, .15), (.05, .05, .11), ohne=())
        elif art == 'frau': lat(k, [(.077, .38), (.068, .43), (0, .455)], T if c != T else WEI, 6, (0, 0, -.004), cap=False); bx(k, WEI if c != WEI else LED, (0, .05, .1), (.1, .13, .012), ohne=())
        elif art == 'knappe': lat(k, [(.095, .4), (.068, .41), (.05, .455), (0, .465)], LED, 7, cap=False); bx(k, FEN, (0, .415, .066), (.034, .034, .02), m='g', ohne=())
        else: lat(k, [(.105, .3), (.08, .4), (.045, .455), (0, .5)], T if c != T else 0x5a5650, 6, (0, 0, -.014), cap=False, m=None); k.rod(HO, (.15, 0, .07), (.15, .5, .07), .013, 4); perle(k, RUN, (.15, .52, .07), .028, 'g')
def statue(k, p, h=1.6, ry=0, waffe='axt', c=GR3, sockel=True):
    """Zwergenstatue aus Granit: Helm, langer geflochtener Bart mit Goldreifen, beide Hände auf der Waffe"""
    with k.at(p, ry, h):
        c2, c3 = tint(c, .86), tint(c, .7); sockel and (bx(k, GR2, (0, 0, 0), (.56, .09, .44)), bx(k, GR3, (0, .09, 0), (.5, .03, .38))); y = .12 if sockel else 0
        with k.at((0, y, 0), 0, 1 if not sockel else .88):
            [bx(k, c3, (e * .1, 0, .03), (.15, .12, .24)) for e in (1, -1)]; stumpf(k, c, (0, .09, 0), .42, .28, .38, .26, .3); stumpf(k, c2, (0, .39, 0), .4, .28, .5, .3, .28); bx(k, GLD, (0, .36, 0), (.42, .045, .3), ohne=()); stumpf(k, c, (0, .67, 0), .5, .3, .28, .2, .07)
            for e in (1, -1): bx(k, c, (e * .26, .52, 0), (.15, .17, .22), (0, 0, -e * .12)); k.beam(c2, (e * .265, .56, .04), (e * .225, .43, .11), .11, .11, 0); k.beam(c2, (e * .23, .42, .1), (e * .05, .43, .22), .1, .1, 0)
            stumpf(k, c, (0, .7, .02), .18, .19, .19, .19, .14); [qd(k, DU, (e * .045, .775, .1215), (.035, .022)) for e in (1, -1)]; stumpf(k, tint(c, 1.1), (0, .735, .11), .05, .05, .025, .03, .05)
            lat(k, [(.155, .82), (.15, .88), (.1, .96), (0, 1.)], [GLD, c2, c2], 8, (0, 0, .01), PI / 8, cap=False); plate53(k, [(-.13, .86), (-.1, .98), (0, 1.03), (.1, .98), (.14, .86)], .035, c)
            k.add([(-.1, .76, .1), (.1, .76, .1), (.12, .66, .16), (-.12, .66, .16), (.075, .5, .2), (-.075, .5, .2), (0, .33, .19), (-.13, .7, .04), (.13, .7, .04)], [(3, 2, 1, 0), (5, 4, 2, 3), (6, 4, 5), (7, 3, 0), (8, 1, 2), (7, 5, 3), (8, 2, 4), (7, 6, 5), (8, 4, 6)], tint(c, 1.12), jit=.05); bx(k, GLD, (0, .47, .19), (.1, .03, .05), ohne=())
            bx(k, HOD if False else c3, (0, .02, .25), (.045, .44, .045)); bx(k, GLD, (0, .445, .25), (.075, .05, .075), ohne=())
            if waffe == 'axt': [k.add([(e * .02, .07, .27), (e * .15, .02, .27), (e * .19, .13, .27), (e * .15, .24, .27), (e * .02, .19, .27), (e * .02, .07, .23), (e * .15, .02, .23), (e * .19, .13, .23), (e * .15, .24, .23), (e * .02, .19, .23)], [(0, 1, 2, 3, 4)[::e], (9, 8, 7, 6, 5)[::e], (0, 5, 6, 1)[::e], (1, 6, 7, 2)[::e], (2, 7, 8, 3)[::e], (3, 8, 9, 4)[::e]], c2) for e in (1, -1)]
            else: bx(k, c2, (0, .03, .25), (.3, .15, .14)); [bx(k, GLD, (e * .1, .02, .25), (.03, .17, .16), ohne=()) for e in (1, -1)]
def plate53(k, P, w, c): VZ.plate(k, P, w, c, mt(c))
@contextmanager
def ohne_teile(k):
    """Reittiere als Zier: bewegliche Teile werden Teil des Bauwerks"""
    k.part = lambda name, p, spin=None, **kw: k.at(p)
    try: yield
    finally: del k.part
def tier(k, p, ry=0, art='widder', c=None, s=.9, decke_=T):
    with k.at(p, ry, s), ohne_teile(k): VZ.widder(k, c or 0xd9cfbc, leicht=True, decke_=decke_) if art == 'widder' else VZ.keiler(k, c or 0x5a4336, decke_=decke_)
def reihe(k, x0, z0, nx, nz, dx=.36, dz=.38, art='wache', ry=0): [zwerg(k, (x0 + i * dx, 0, z0 - j * dz), ry, T, art) for j in range(nz) for i in range(nx)]
def boden(k, w, d): bod(k, w, d, GND)
def weg(k, p, w, d, s=.4): pfl(k, p, w, d, WEG, WEG2, s)
def bergtor(k, p, w, h, d, tw, th, tc=T, ry=0, stufen=2, tuecher=True, a=.14, n=None):
    """Torfront: abgestufter Granitkörper mit großem Tor, Runenband darüber, Pfeilern und Bannern"""
    with k.at(p, ry):
        quader(k, (0, 0, 0), w, h, d, a, n=n); y = h
        for i in range(stufen): q = 1 - .26 * (i + 1); hh = h * .17; quader(k, (0, y, -.04 * i), (w - 2 * a) * q, hh, d - .3 - .08 * i, .04, n=0, sockel=False); y += hh
        z = lambda yy: d / 2 - a * yy / h; tor(k, (0, 0, d / 2 - .0), tw, th, 0, tc); yb = min(h - .22, th * 1.27 + .2); runenband(k, (0, yb, z(yb) + .02), w * .72, .19)
        for e in (1, -1): x = e * (w / 2 - .06); stumpf(k, GR2, (x, 0, d / 2 - .06), .32, .34, .2, .2, h * .93); bx(k, GLD, (x, h * .93, d / 2 - .06), (.24, .06, .24), ohne=()); stumpf(k, GR3, (x, h * .93 + .06, d / 2 - .06), .2, .2, .03, .03, .2)
        if tuecher: x = (tw * .81 + w / 2 - .24) / 2; ww = min(.42, (w / 2 - .24 - tw * .81) * .95); ww > .14 and [behang(k, (e * x, yb - .15, z(yb * .6) + .04), ww, yb * .62) for e in (1, -1)]
        return y
# ====================================================================== Haupthallen
def hall_0_53(k):                                                       # Lager: Torfront vor einem grünen Hügel, Lore am Stollen, Feuerbecken, Runensteine
    boden(k, 5.85, 5.85); weg(k, (0, 0, 1.15), 1.5, 2.9)
    berge(k, ((-1.35, -1.85, 1.35, 1.35, 1.0), (1.35, -1.8, 1.35, 1.2, 1.05), (0, -1.6, 1.45, 1.75, .95), (-2.4, -.65, .5, .65, .6), (2.45, -.8, .45, .6, .6)))
    erker(k, (0, 0, -2.86), 1.25, .95, 2, .3); bergtor(k, (0, 0, -.55), 2.4, 1.2, 1.1, .74, .72)
    for q in (1, -1): becken(k, (q * .72, 0, .55), 1.05, q > 0); fahne(k, (q * 1.05, 0, 2.5), 1.7, 1.)
    haus(k, (-1.95, 0, .75), 1.15, .55, 1.0, .35, .38, (0,), (), (0,), (), .13, 4, (1,), (2,), zier=False); quader(k, (1.75, 0, -.85), .98, .92, .75, .04, n=0); gleis(k, (1.75, -.4), (1.75, 2.2), True); tor(k, (1.75, 0, -.48), .5, .6, 0, DU, False, False); lore(k, (1.75, .08, .75), PI / 2, 'erz'); erz(k, (2.35, 0, .5), 1.1); schlot(k, (-.75, 1.1, -1.5), 1.15, .15)
    runenstein(k, (-1.05, 0, 1.75), .8, .3, 1); runenstein(k, (.95, 0, 1.5), .62, -.4, 2); mauer(k, (-2.7, 2.65), (-1.35, 2.7)); mauer(k, (1.35, 2.7), (2.7, 2.65)); mauer(k, (-2.72, 2.4), (-2.72, 1.6)); laterne(k, (2.3, 0, 1.75), .8); steine(k, ((-2.45, 2.2, .13), (2.4, -.1, .15)))
    zwerg(k, (-.45, 0, 1.25), 1.); zwerg(k, (.42, 0, 1.55), -1.2, KAS, 'schmied'); zwerg(k, (-1.4, 0, 1.55), .8, T, 'frau'); zwerg(k, (1.35, 0, .55), .4, T, 'knappe'); zwerg(k, (.55, 0, .3), 0) if False else None; soden(k, ((-1.0, 0, 2.1, 1.2), (2.5, 0, 1.2, 1.), (.7, 0, 2.6, 1.))); k.mark('spots', (0, 0, 2.2), PI)
def hall_1_53(k):                                                       # Dorf: breite Torhalle mit zwei Vierkanttürmen, Statue, Schmelze mit Schlot, Plattenhof
    boden(k, 5.85, 5.85); weg(k, (0, 0, 1.45), 2.5, 2.4, .42)
    berge(k, ((-1.6, -2.15, 1.15, 1.9, .72), (1.6, -2.15, 1.15, 1.65, .72), (0, -1.95, 1.3, 2.5, .72))); erker(k, (0, 0, -2.88), 1.5, 1.3, 2, .5, .8)
    haus(k, (0, 0, -1.05), 3.9, 1.0, 1.35, 0, .6, (), (-1.35, 1.35), (-1.2, 0, 1.2), (0,), .16, 5, (1,), (2, 3), th=.6); bergtor(k, (0, 0, -.62), 2.0, 1.6, 1.25, .8, .8, T, 0, 2)
    for q in (1, -1): turm(k, (q * 1.95, 0, -.1), 1.0, 1.85, .11, 0, .55 if q < 0 else 0); becken(k, (q * .85, 0, .45), 1.05, q > 0); mauer(k, (q * 2.75, 2.7), (q * 1.0, 2.72), .42); mauer(k, (q * 2.75, 2.55), (q * 2.75, 1.35), .42); fahne(k, (q * .95, 0, 2.6), 1.85, 1.05)
    statue(k, (0, 0, 1.55), 1.15, 0, 'axt'); schlot(k, (1.0, .9, -1.45), 1.75, .17); schlot(k, (-1.0, .9, -1.45), 1.45, .15)
    quader(k, (-2.1, 0, 1.45), 1.0, .5, .75, .05, n=5); qz(k, PL, (-2.1, .505, 1.45), (.9, .65)); bx(k, EMBER, (-2.1, .14, 1.77), (.34, .22, .08), m='g', ohne=(3,)); schlot(k, (-2.35, .45, 1.35), .8, .12); amboss(k, (-1.5, 0, 1.95), 1.1, .5, True); zwerg(k, (-1.5, 0, 2.3), PI, KAS, 'schmied')
    gleis(k, (2.2, .75), (2.2, 2.3), True); lore(k, (2.2, .08, 1.35), PI / 2, 'gold'); erz(k, (1.75, 0, 2.2), 1.); [zwerg(k, p, r, c, a) for p, r, c, a in (((.5, 0, .6), 0, T, 'wache'), ((-.5, 0, .6), 0, T, 'wache'), ((.7, 0, 1.7), -.9, T, 'frau'), ((-.65, 0, 2.0), .9, T, 'knappe'), ((1.45, 0, 1.3), .6, T, 'alter'))]; bar(k, (1.35, 0, .55), 1., HO); laterne(k, (1.45, 0, 2.4), .9, PI); k.mark('spots', (0, 0, 2.3), PI)
def hall_2_53(k):                                                       # Stadt: Königshalle im Berg: gewaltige Torfront zwischen zwei Statuen, Türme, Schlote, Gipfel mit Schnee
    boden(k, 5.9, 5.9); weg(k, (0, 0, 1.75), 3.2, 2.1, .42)
    berge(k, ((-1.95, -2.15, .92, 2.6, .72), (1.95, -2.15, .92, 2.3, .72), (-.8, -2.25, 1.05, 3.7, .62), (.85, -2.25, 1.0, 3.3, .62))); berg(k, 0, -1.95, 1.3, 4.7, .74, False, 8, .26, True); erker(k, (0, 0, -2.92), 1.7, 1.5, 3, .35, .8); [fenster(k, (x, .95, -2.885), .22, .3, PI, T) for x in (-.4, .4)]
    bx(k, GR2, (0, 0, -.7), (4.3, .2, 3.0)); stu(k, (0, 0, .8), 1.7, 2, .18, .1, GR3)
    with k.at((0, .2, 0)):
        haus(k, (0, 0, -1.2), 4.2, 1.25, 1.35, 0, .65, (), (-1.62, 1.62), (), (0,), .15, 5, (1,), (2, 3)); y = bergtor(k, (0, 0, -.55), 2.5, 2.35, 1.5, 1.0, 1.05, T, 0, 3, True, .2, 26); schild(k, (0, 1.98, .06), .24)
        runenband(k, (0, 2.42, -.02), 1.45, .2)
        with k.at((0, y, -.6)): stumpf(k, GLD, (0, 0, 0), .5, .5, .3, .3, .12); stumpf(k, GLD, (0, .12, 0), .22, .22, .44, .3, .12); bx(k, GLD, (0, .24, 0), (.62, .15, .34), ohne=()); stange(k, GLD, (.3, .32, 0), (.6, .34, 0), .07, 6, .2)
        [statue(k, (q * 1.35, 0, .62), 1.75, 0, 'axt' if q < 0 else 'hammer') for q in (1, -1)]; [schlot(k, (q * 1.55, 1.2, -1.35), 1.65 - .25 * q, .19) for q in (1, -1)]
    for q in (1, -1): turm(k, (q * 2.35, 0, -.1), .98, 2.35, .12, 0, .62); becken(k, (q * 1.15, 0, 1.4), 1.2, q > 0); mauer(k, (q * 2.8, 2.74), (q * 1.22, 2.75), .46, .24); mauer(k, (q * 2.8, 2.55), (q * 2.8, 1.0), .46); fahne(k, (q * 1.0, 0, 2.66), 2.05, 1.1)
    gleis(k, (2.25, .75), (2.25, 2.3), True); lore(k, (2.25, .08, 1.2), PI / 2, 'gold'); lore(k, (2.25, .08, 1.85), PI / 2, 'erz'); barren(k, (1.65, 0, 2.25), .3, 3); tisch(k, (-2.1, 0, 1.55), .2, .8); bar(k, (-2.45, 0, 2.2), 1.1, HO); bar(k, (-2.12, 0, 2.3), 1., HO); laterne(k, (-1.5, 0, 2.35), .95)
    [zwerg(k, p, r, c, a) for p, r, c, a in (((.75, .2, .85), 0, T, 'wache'), ((-.75, .2, .85), 0, T, 'wache'), ((.45, 0, 1.75), -.6, T, 'alter'), ((-.4, 0, 1.95), .8, T, 'frau'), ((-1.65, 0, 1.75), -1.2, KAS, 'schmied'), ((1.7, 0, 1.5), .9, T, 'knappe'))]; k.mark('spots', (.0, 0, 2.75), PI)
# ====================================================================== Wohnhäuser
def huegel(k, p, w, h, d, n=10):
    """Runder Wohnhügel aus Grassoden auf einem Steinkranz"""
    with k.at(p, 0, (1, 1, d / w)): lat(k, [(w * 1.02, 0), (w * 1.0, h * .24), (w * .96, h * .26), (w * .84, h * .6), (w * .55, h * .88), (.0, h)], [GR, GR3, SO3, SO, SO2], n, ph=PI / n, cap=False, jit=.1); [k.cone(k.pick([SO, SO2, SO3]), (math.sin(a) * w * r, h * y, math.cos(a) * w * r), .03, .13, 3, (k.R(-.4, .4), 0, k.R(-.4, .4))) for a, r, y in [(i * 2.4, .85 - .06 * i, .56 + .045 * i) for i in range(9)]]
def fhome_53_0(k):                                                      # a: Wohnhügel mit Granitfront
    boden(k, 2.85, 2.85); huegel(k, (-.1, 0, -.4), 1.05, .95, .88); quader(k, (-.1, 0, .28), 1.25, .78, .42, .07, n=7); tor(k, (-.1, 0, .48), .4, .5, 0, T); [fenster(k, (-.1 + q * .43, .3, .475), .15, .2) for q in (1, -1)]; bx(k, GR3, (-.1, .78, .26), (1.05, .09, .3)); quader(k, (-.1, 0, -1.02), .75, .6, .5, .05, n=3); fenster(k, (-.1, .22, -1.255), .19, .22, PI, T); schlot(k, (.4, .55, -.55), .72, .1)
    runenstein(k, (1.05, 0, .55), .55, -.3, 1); zwerg(k, (.45, 0, .95), .3, T, 'frau'); fahne(k, (-1.18, 0, .8), 1.15, .72); mauer(k, (.45, 1.25), (1.3, 1.25), .26, .14); bar(k, (.75, 0, .35), .7, HO); soden(k, ((-.75, 0, 1.15, 1.), (1.2, 0, .9, .9)))
def fhome_53_0_b(k):                                                    # b: Stollenhaus: ein Fels, davor ein Vorbau mit Sodendach
    boden(k, 2.85, 2.85); berge(k, ((-.35, -.75, .95, 1.15, .6), (.75, -.8, .6, .75, .5))); haus(k, (-.3, 0, -.02), 1.2, .55, .95, 0, .36, (0,), (), (), (.05,), .13, 4, (1,), (2, 3), 'giebel', T, tw=.38, th=.46); schlot(k, (-.65, .9, -.85), .6, .1); gleis(k, (.75, -.35), (.75, 1.2)); lore(k, (.75, .08, .35), PI / 2, 'kohle', .85); zwerg(k, (.25, 0, .95), .4, T, 'knappe'); fahne(k, (-1.18, 0, .85), 1.15, .72); erz(k, (1.2, 0, -.05), .7, False); fenster(k, (-.35, .25, -1.36), .18, .22, PI, T)
def fhome_53_0_c(k):                                                    # c: Rundhütte des Pilzgärtners: achteckiger Steinbau, Sodenkuppel, Pilzbeet
    boden(k, 2.85, 2.85); q = .92; lat(k, [(.98, 0), (.95, .1), (.86, .55), (.94, .56), (.94, .63)], [GR4, GR, GR3, GR3], 8, (-.3, 0, -.3), PI / 8, cap=False, jit=.06); lat(k, [(1.04, .6), (.98, .68), (.76, .82), (.42, .98), (0, 1.04)], [PL, T, SO, SO2], 8, (-.3, 0, -.3), PI / 8, cap=False, jit=.06); k.add([(-.3 + math.sin(i / 8 * TAU + PI / 8) * 1.04, .6, -.3 + math.cos(i / 8 * TAU + PI / 8) * 1.04) for i in range(8)], [tuple(range(8))[::-1]], PLD); tor(k, (-.3, 0, .56), .38, .44, 0, HO); [fenster(k, (-.3 + math.sin(a) * .84, .22, -.3 + math.cos(a) * .84), .16, .2, a, None) for a in (PI / 2, -PI / 2, PI, PI * .75, -PI * .75)]; schlot(k, (.05, .7, -.5), .55, .09)
    bx(k, 0x5a4636, (.85, 0, .75), (.65, .07, .5)); [bx(k, GR2, (.85, 0, .75 + e * .27), (.72, .11, .07)) for e in (1, -1)]; [(k.rod(0xe8dcc4, (x, .05, z), (x, .05 + h, z), .025, 5), lat(k, [(.0751, 0), (.06, .035), (0, .06)], c, 7, (x, .04 + h, z), cap=False)) for x, z, h, c in ((.65, .62, .13, 0xc98a5a), (.82, .85, .2, 0xb56a48), (1.02, .66, .15, 0xd9b078), (.98, .9, .1, 0xc98a5a), (.7, .9, .1, 0xd9b078))]; zwerg(k, (.25, 0, .85), 1.0, T, 'alter'); fahne(k, (-1.18, 0, .9), 1.15, .72); steine(k, ((1.15, -.5, .13), (1.0, -.85, .1)))
def fhome_53_1(k):                                                      # a: Giebelhaus mit Anbau
    boden(k, 2.85, 2.85); haus(k, (-.25, 0, -.35), 1.5, .85, 1.55, 0, .58, (0,), (-.5, .5), (-.35, .35), (-.2,), .15, 5, (1,), (2, 3), 'giebel', T, (.4, -.4), tw=.42, th=.54); haus(k, (.93, 0, -.5), .75, .55, 1.0, 0, .3, (), (0,), (0,), (), .1, 3, (1,), (2,), zier=False); runenband(k, (-.25, .77, .405), 1.15, .13); laterne(k, (.4, 0, .75), .75); zwerg(k, (.15, 0, .95), .2); mauer(k, (-1.3, 1.27), (-.7, 1.27), .3, .15); mauer(k, (.6, 1.27), (1.3, 1.27), .3, .15); fahne(k, (-1.2, 0, .9), 1.3, .75); [bar(k, (x, 0, z), .75, HO) for x, z in ((1.15, .3), (.9, .35))]; erz(k, (1.05, 0, .85), .7)
def fhome_53_1_b(k):                                                    # b: Traufhaus mit Gemüsegarten und Bank, Ziege auf dem Dach
    boden(k, 2.85, 2.85); berge(k, ((-.95, -1.15, .42, .75, .22),)); haus(k, (.05, 0, -.4), 2.1, .72, 1.15, 0, .5, (0,), (-.68, .68), (-.62, 0, .62), (0,), .16, 5, (1,), (2, 3), 'trauf', HO, (.62, -.15), tw=.42, th=.5); beet(k, (-.75, 0, .75), .75, .42, 3, 0, (0x7fae4a, 0xd0742c, 0x5f9440), GR3); zwerg(k, (.35, 0, .65), -.2, T, 'frau'); fahne(k, (1.2, 0, .6), 1.3, .75); tisch(k, (.75, 0, .85), .1, .55); zaun(k, (-1.3, 1.25), (.1, 1.25), .26)
    with k.at((-.45, 1.31, -.4), 1.2, .42), ohne_teile(k): VZ.widder(k, 0xe8e0d0, 0xc9b8a0, 0x8a7a60, decke_=None, leicht=True)
def fhome_53_1_c(k):                                                    # c: Haus des Runenmeißlers: Turmstumpf mit Stufendach, Werkhof mit Runensteinen
    boden(k, 2.85, 2.85); quader(k, (-.4, 0, -.4), 1.45, 1.05, 1.4, .1, n=16); stumpfdach(k, (-.4, 1.05, -.4), 1.25, 1.2, .6); tor(k, (-.4, 0, .28), .44, .54, 0, T); [fenster(k, (-.4 + q * .47, .5, .245), .15, .22) for q in (1, -1)]; [fenster(k, (-.4 + q * .665, .42, -.4), .18, .25, q * PI / 2, T) for q in (1, -1)]; fenster(k, (-.4, .42, -1.045), .2, .26, PI, T); runenband(k, (-.4, .88, .235), 1.1, .13); schlot(k, (.75, 0, -.85), 1.1, .13)
    [runenstein(k, (x, 0, z), h, r, i) for i, (x, z, h, r) in enumerate(((.7, .1, .7, -.2), (1.12, .3, .55, -.5)))]; bx(k, GR3, (.7, 0, .85), (.6, .2, .3)); [(k.st.append(k.st[-1] @ Matrix.Translation((x, .203, .85)) @ Matrix.Rotation(-PI / 2, 4, 'X')), rune(k, i, .16), k.st.pop()) for i, x in enumerate((.52, .7, .88))]; zwerg(k, (.25, 0, .8), 1.4, KAS, 'schmied'); fahne(k, (-1.2, 0, .85), 1.3, .75)
def fhome_53_2(k):                                                      # a: Stadthaus: zwei Geschosse, das obere eingerückt, Eckturm
    boden(k, 2.85, 2.85); quader(k, (-.25, 0, -.3), 1.75, .8, 1.6, .06, n=14); haus(k, (-.25, .8, -.35), 1.45, .62, 1.3, 0, .55, (), (-.35, .35), (-.35, .35), (0,), .15, 5, (1,), (2, 3), 'giebel', T); tor(k, (-.25, 0, .49), .5, .54, 0, T); [fenster(k, (-.25 + q * .6, .28, .485), .17, .24, 0, None) for q in (1, -1)]; [fenster(k, (-.25 + q * .845, .3, -.3), .19, .26, q * PI / 2, T) for q in (-1,)]; fenster(k, (-.25, .3, -1.08), .19, .26, PI, T); runenband(k, (-.25, .655, .475), 1.5, .12); turm(k, (.93, 0, -.55), .72, 1.55, .08, 0, .42, False, n=9); schlot(k, (-.75, 1.3, -.65), .8, .1)
    laterne(k, (.45, 0, .8), .85); zwerg(k, (.0, 0, .95), .1); mauer(k, (-1.32, 1.28), (-.65, 1.28), .32, .16); mauer(k, (.65, 1.28), (1.32, 1.28), .32, .16); fahne(k, (-1.22, 0, .98), 1.5, .78); barren(k, (1.05, 0, .7), .2)
def fhome_53_2_b(k):                                                    # b: Zwillingshaus mit Brücke und gemeinsamem Hof
    boden(k, 2.85, 2.85)
    for q in (1, -1): haus(k, (q * .8, 0, -.35), 1.1, 1.05 if q < 0 else .85, 1.5, 0, .5, (0,), (), (0,), (), .12, 5, (1,), (2, 3), 'giebel', T, (.15 * q, -.45) if q > 0 else None, zier=False, tw=.4, th=.52); [fenster(k, (q * 1.33, .35, z), .17, .25, q * PI / 2, None) for z in (-.7, 0)]
    quader(k, (0, 0, -.7), .6, .62, .5, .0, n=3, kranz=False); bx(k, GR3, (0, .62, -.45), (.62, .1, 1.0), ohne=()); [bx(k, GR2, (0, .72, -.45 + e * .46), (.6, .14, .07)) for e in (1, -1)]; behang(k, (0, .64, .06), .34, .4); [schild(k, (q * .8, 1.05 + .2 * (q < 0), .39), .13) for q in (1, -1)]; runenstein(k, (0, 0, .5), .62, 0, 1); zwerg(k, (.4, 0, .9), -.4, T, 'frau'); zwerg(k, (-.42, 0, .85), .5, T, 'alter'); [fahne(k, (q * 1.22, 0, 1.0), 1.45, .75) for q in (1, -1)]
def fhome_53_2_c(k):                                                    # c: Brauhaus: Halle mit großem Kessel, Fässern und Schanktisch
    boden(k, 2.85, 2.85); haus(k, (-.4, 0, -.4), 1.7, 1.0, 1.55, 0, .62, (0,), (-.56, .56), (-.4, .4), (-.35, .3), .16, 5, (1,), (2, 3), 'giebel', T, (-.5, -.4), tw=.46, th=.58); runenband(k, (-.4, .92, .345), 1.35, .13); lat(k, [(.36, 0), (.42, .3), (.36, .62), (.14, .85), (.07, .9), (.07, 1.15)], [0xa86a3c, 0xc07c46, 0xb87440, 0xa86a3c, 0xa86a3c], 10, (.9, 0, -.55), cap=False); [lat(k, [(r, y), (r, y + .05)], EIS2, 10, (.9, 0, -.55), cap=False) for r, y in ((.4, .14), (.405, .42))]; k.mark('smoke', (.9, 1.3, -.55)); schlauch(k, 0xb87440, [(.9, .95, -.45), (.6, 1.0, -.3), (.36, .9, -.3)], [.035, .035, .035], 5)
    tisch(k, (.75, 0, .75), 0, .8); [bar(k, (x, y, z), .85, HO) for x, y, z in ((1.2, 0, .15), (.92, 0, .12), (1.06, .28, .13))]; zwerg(k, (.35, 0, .95), 1.2, KAS, 'schmied'); zwerg(k, (.05, 0, .7), .2, T, 'frau'); fahne(k, (-1.22, 0, .98), 1.5, .78); laterne(k, (-.95, 0, .85), .8, PI) if False else None
# ====================================================================== Volksbau: Runenschmiede
def uniq_53(k):                                                         # gewölbte Schmiedehalle im Fels, vorn offen: Riesenamboss, Glutbecken, zwei Statuen als Säulen, Schlot
    boden(k, 4.45, 4.45); k.aos = .5; weg(k, (0, 0, 1.45), 2.2, 1.3)
    berge(k, ((-1.7, -1.2, .5, 2.3, .9), (1.7, -1.2, .5, 2.0, .9), (-1.35, -1.72, .72, 2.6, .42), (1.35, -1.72, .72, 2.3, .42)))
    # Gewölbe: Tonne aus Steinbögen, außen Fels und Soden
    R0, R1, z0, z1, yb = 1.28, 1.72, -1.55, .55, 1.15; n = 8; A = [PI * i / n for i in range(n + 1)]; P = lambda r, a, z, f=1.: (math.cos(a) * r, yb + math.sin(a) * r * f, z)
    for i in range(n):
        a, b = A[i], A[i + 1]; k.add([P(R0, a, z0, .95), P(R0, a, z1, .95), P(R0, b, z1, .95), P(R0, b, z0, .95)], [(0, 1, 2, 3)], tint(GR2, .8 + .08 * (i % 2))); k.add([P(R1, a, z0), P(R1, a, z1), P(R1, b, z1), P(R1, b, z0)], [(3, 2, 1, 0)], [GR, SO3, SO, SO2, SO2, SO, SO3, GR][i], jit=.08); f = [P(R0, a, z1, .95), P(R1, a, z1), P(R1, b, z1), P(R0, b, z1, .95)]; o = .1 + .05 * (i % 2); g = [(x, y, z + o) for x, y, z in f]; k.add(f + g, [(4, 5, 6, 7), (1, 2, 6, 5), (3, 0, 4, 7), (0, 1, 5, 4), (2, 3, 7, 6)], GR3 if i % 2 else GR, jit=.04)
        m = (a + b) / 2; r = (R0 + R1) / 2; k.st.append(k.st[-1] @ Matrix.Translation((math.cos(m) * r, yb + math.sin(m) * r * .975, z1 + o + .006)) @ Matrix.Rotation(m - PI / 2, 4, 'Z')); rune(k, i, .26); k.st.pop()
    [soden(k, ((math.cos(a) * R1, yb + math.sin(a) * R1, z, 1.2),)) for a in (.7, 1.1, 1.6, 2.1, 2.5) for z in (-1.1, -.5, .1)]
    for e in (1, -1): quader(k, (e * 1.5, 0, -.5), .5, yb + .02, 2.1, .0, n=8, kranz=False); k.add([(e * 1.3, yb, z) for z in (z0, z1)] + [(e * 1.26, yb, z) for z in (z0, z1)], [(0, 1, 3, 2)], GR4)
    fl(k, [(-1.3, 0, z0 + .04), (1.3, 0, z0 + .04)] + [P(R0 + .02, a, z0 + .04, .95) for a in A], GR4); fl(k, ([(-R1, 1.1, z0 - .02), (R1, 1.1, z0 - .02)] + [P(R1, a, z0 - .02) for a in A])[::-1], GR2); f_ = [P(R1 + .03, a, z0 - .03) for a in A]; [k.beam(GR3, a, b, .14, .14, 0) for a, b in zip(f_, f_[1:])]; quader(k, (0, 0, z0 - .15), 3.3, 2.0, .3, .0, n=12, kranz=False); [fenster(k, (x, y, z0 - .31), .22, .3, PI) for x, y in ((-.42, .45), (.42, .45), (-.42, 1.25), (.42, 1.25))]
    # Schlussstein, Schild, Schlot
    with k.at((0, yb + R1 + .02, z1 - .02)): stumpf(k, GLD, (0, -.25, .1), .3, .3, .5, .34, .4); schild(k, (0, -.0, .3), .2)
    schlot(k, (0, yb + R1 - .15, -.85), 1.0, .24); [schlot(k, (q * .95, yb + 1.1, -1.15), .95, .15) for q in (1, -1)]
    # Esse und Glutrinnen an der Rückwand
    quader(k, (0, 0, -1.2), 1.5, .7, .6, .06, n=5, kranz=False); bx(k, GR3, (0, .7, -1.2), (1.5, .08, .62)); bx(k, EMBER, (0, .74, -1.18), (1.15, .06, .42), m='g'); fl(k, [(-.42, .12, -.878), (.42, .12, -.878), (.34, .5, -.912), (-.34, .5, -.912)], EMBER, 'g'); [k.cone(c, (x, .78, -1.15 + z), r, l, 5, m='g') for c, x, z, r, l in ((EMBER, -.3, 0, .15, .42), (0xffb04a, .0, .05, .17, .62), (0xff8a30, .32, -.03, .14, .4))]; k.mark('fire', (0, .9, -1.15)); stumpf(k, EIS2, (0, 1.35, -1.25), 1.5, .5, .5, .4, .7); bx(k, GLD, (0, 1.32, -1.25), (1.54, .06, .54), ohne=())
    for e in (1, -1): bx(k, GR2, (e * .85, 0, -.35), (.3, .09, 1.7)); bx(k, EMBER, (e * .85, .075, -.35), (.14, .03, 1.6), m='g'); becken(k, (e * .98, 0, 1.02), 1.15, e > 0)
    # Riesenamboss
    stumpf(k, GR2, (0, 0, .18), 1.35, 1.0, 1.1, .8, .24); runenband(k, (0, .13, .665), 1.05, .13)
    with k.at((0, .24, .18)):
        stumpf(k, EIS2, (0, 0, 0), .8, .56, .5, .38, .2); stumpf(k, EIS2, (0, .2, 0), .36, .32, .42, .34, .14); stumpf(k, EIS, (0, .34, 0), .46, .36, .8, .46, .14); bx(k, EIS, (0, .48, 0), (.92, .2, .46), ohne=()); stange(k, EIS, (.44, .59, 0), (.95, .63, 0), .11, 7, .15); bx(k, EIS2, (-.52, .5, 0), (.16, .12, .34), ohne=()); bx(k, GLD, (0, .5, 0), (.94, .035, .48), ohne=()); bx(k, 0xffa040, (-.02, .68, .0), (.6, .055, .13), m='g'); [(k.st.append(k.st[-1] @ Matrix.Translation((x, .6, .234))), rune(k, i, .11), k.st.pop()) for i, x in enumerate((-.3, -.1, .1, .3))]
        for x, s in ((-.62, -1),): zwerg(k, (x - .1, -.24, .55), 2.2, KAS, 'schmied', None, 1.05)
    # Statuen als Säulen
    for e in (1, -1): statue(k, (e * 1.5, 0, .98), 2.15, 0, 'hammer' if e > 0 else 'axt'); bx(k, GR3, (e * 1.5, 2.12, .78), (.72, .16, .5), ohne=()); behang(k, (e * 1.5, 2.12, 1.03), .01, .01) if False else None; fahne(k, (e * 1.95, 0, 1.9), 1.75, .9)
    amboss(k, (1.05, 0, 1.75), 1., -.5, True); zwerg(k, (.75, 0, 1.85), 1.3, KAS, 'schmied'); zwerg(k, (-.35, 0, 1.6), .4); zwerg(k, (.9, 0, .3), -1.3, T, 'schmied', None, 1.05) if False else None; gleis(k, (-1.15, 1.35), (-1.15, 2.1)); lore(k, (-1.15, .08, 1.7), PI / 2, 'gold', .9); barren(k, (-.65, 0, 2.0), .3); k.mark('spots', (0, 0, 2.05), PI)
# ====================================================================== Militär und Wirtschaft
def puppe(k, p, ry=0):
    """Übungspfahl: Holzklotz mit Eisenhelm und Schild"""
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .5, 0), .085, 7); k.rod(HO, (-.22, .34, .02), (.22, .34, .02), .03, 5); lat(k, [(.1, .48), (.1, .54), (.0, .62)], [GLD, EIS], 7, cap=False); schild(k, (0, .27, .1), .1)
def scheibe(k, p, ry=0, s=1.):
    """Zielscheibe auf Eisenbock"""
    with k.at(p, ry, s):
        [k.beam(HO2, (e * .22, 0, .1), (e * .1, .72, -.04), .06, .06, 0) for e in (1, -1)]; k.beam(HO2, (0, 0, -.3), (0, .62, -.06), .06, .06, 0); lat(k, [(.31, -.02), (.31, .04)], HO, 8, (0, .42, 0), PI / 8, rx=PI / 2, cap=0xd9c08a); bx(k, HO, (0, .11, -.026), (.5, .62, .02), ohne=(2,)); [disc(k, c, (0, .42, .046 + .006 * i), r, 8) for i, (r, c) in enumerate(((.24, T), (.165, 0xf0e6d0), (.09, T), (.04, GLD)))]
def halle_offen(k, p, w, d, h, ry=0, dh=.5, pf=3, rows=5, band=(1,), gras=(2, 3), over=.15, zier=True):
    """Offene Halle: Granitpfeiler mit Eisenbändern unter einem Plattendach"""
    with k.at(p, ry):
        for i in range(pf):
            for e in (1, -1): x, z = -w / 2 + .12 + (w - .24) * i / (pf - 1), e * (d / 2 - .1); stumpf(k, GR, (x, 0, z), .24, .24, .17, .17, h); bx(k, EIS2, (x, h * .3, z), (.23, .05, .23), ohne=()); bx(k, GR3, (x, h - .12, z), (.27, .08, .27), ohne=())
        [bx(k, HO2, (0, h - .05, e * (d / 2 - .1)), (w, .1, .14), ohne=()) for e in (1, -1)]; dach(k, (0, h + .04, 0), w, d, dh, 0, over, rows, band, gras, zier=zier); fl(k, [(-w / 2, h + .035, -d / 2), (w / 2, h + .035, -d / 2), (w / 2, h + .035, d / 2), (-w / 2, h + .035, d / 2)], PLD)
def waffen(k, p, ry=0, w=.8, kind='axe', n=4): stand_(k, p, ry, w, kind, n, HO2)
def flaggen(k, h=1.6, s=.95, z=1.8, x=2.0): [fahne(k, (q * x, 0, z), h, s) for q in (1, -1)]
def n53_barracks_0(k):                                                  # Wachstube: Granithaus am Fels, Übungspfähle, Axtständer
    boden(k, 4.45, 4.45); sand(k, (.3, 0, .95), 1.5, 1.0, 0xa39a80); berge(k, ((-1.35, -1.8, .75, 1.1, .4), (1.45, -1.75, .65, .95, .42))); haus(k, (-.35, 0, -.8), 2.7, .75, 1.35, 0, .55, (.25,), (-.75, 1.0), (-.2, .45), (0,), .17, 5, (1,), (2, 3), 'trauf', T, (-.8, -.2), tw=.52); runenband(k, (.25, .79, -.12), .9, .14) if False else None
    [puppe(k, (x, 0, z), r) for x, z, r in ((-.4, 1.2, .4), (.5, 1.5, -.2), (1.3, 1.05, -.5))]; waffen(k, (-1.7, 0, .5), .25, .85, 'axe', 4); waffen(k, (1.65, 0, -.2), -.6, .7, 'spear', 3); zwerg(k, (-.05, 0, .85), -.6); zwerg(k, (.95, 0, .85), .5); zwerg(k, (.05, 0, 1.75), 2.6); flaggen(k); mauer(k, (-1.75, 2.05), (-.6, 2.08), .34); mauer(k, (.7, 2.08), (1.75, 2.05), .34); becken(k, (-.55, 0, .2), .75); k.mark('spots', (0, 0, 1.75), PI)
def n53_barracks_1(k):                                                  # Kaserne: langer Bau mit Torfront und zwei Türmen, angetretene Wache
    boden(k, 4.45, 4.45); weg(k, (0, 0, 1.05), 3.0, 1.7); berge(k, ((0, -1.95, .55, 1.7, .24),)); haus(k, (0, 0, -.95), 2.5, .95, 1.35, 0, .55, (), (-.98, .98), (-.85, .85), (), .1, 5, (1,), (2, 3), zier=False); bergtor(k, (0, 0, -.68), 1.55, 1.35, 1.25, .66, .7, T, 0, 2)
    [turm(k, (q * 1.62, 0, -.75), .88, 1.75, .1, 0, .5 if q > 0 else 0) for q in (1, -1)]; reihe(k, -.55, 1.3, 4, 2); zwerg(k, (1.3, 0, 1.15), -PI / 2, KAS, 'alter'); waffen(k, (-1.75, 0, .35), .25, .75, 'axe', 4); puppe(k, (-1.75, 0, 1.15), .5); puppe(k, (1.8, 0, .5), -.4); [becken(k, (q * .72, 0, .35), .85, q > 0) for q in (1, -1)]; flaggen(k, 1.8, 1.); [mauer(k, (q * 1.8, 2.06), (q * .9, 2.08), .4) for q in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n53_range_0(k):                                                     # Schießstollen: Scheiben vor Fels, Schützenhaus
    boden(k, 4.45, 4.45); sand(k, (.2, 0, .1), 1.7, 1.6, 0xa39a80); berge(k, ((-1.1, -1.8, .85, 1.35, .38), (.45, -1.85, .85, 1.1, .33), (1.6, -1.75, .55, 1.3, .42))); [scheibe(k, (x, 0, -.95), r) for x, r in ((-1.0, .1), (.1, 0), (1.2, -.1))]; haus(k, (-1.55, 0, .75), 1.05, .6, 1.2, 0, .42, (0,), (), (0,), (0,), .13, 4, (1,), (2,), 'giebel', T, zier=False); schild(k, (-1.55, .78, 1.33), .1)
    [zwerg(k, (x, 0, 1.05), PI, T, a) for x, a in ((-.4, 'knappe'), (.3, 'alter'), (1.05, 'knappe'))]; waffen(k, (1.75, 0, .5), -PI / 2, .8, 'bow', 3); [k.rod(0xe9e0c8, (x + .03 * i, .46 + .05 * i, -.9), (x + .05 * i, .5 + .06 * i, -.62), .008, 3) for x in (-1.0, .1, 1.2) for i in (0, 1)]; fahne(k, (2.0, 0, 1.8), 1.55, .9); fahne(k, (-2.0, 0, 1.85), 1.4, .8); mauer(k, (-.6, 2.06), (1.65, 2.06), .3, .16); crt(k, (.75, 0, 1.55), .28, .3, EIS2, HO2); k.mark('spots', (.3, 0, 1.6), PI)
def n53_range_1(k):                                                     # Büchsenhalle: offene Schützenhalle vor Granitwand, Turm, Scheiben
    boden(k, 4.45, 4.45); sand(k, (.3, 0, .35), 1.6, 1.2, 0xa39a80); bx(k, GR2, (.3, 0, -1.25), (3.2, .14, 1.45)); quader(k, (.3, .14, -1.8), 3.1, 1.0, .26, .0, n=12, kranz=False, sockel=False); [fenster(k, (.3 + x, .48, -1.945), .2, .28, PI, T) for x in (-1.0, 0, 1.0)]; halle_offen(k, (.3, .14, -1.22), 3.1, 1.25, .92, 0, .55, 4)
    dach(k, (.3, 1.1, -.72), .7, 1.0, .5, -PI / 2, .1, 4, (1,), (2,), 3); turm(k, (-1.68, 0, -1.0), .92, 1.95, .1, 0, .55); [scheibe(k, (x, 0, z), r) for x, z, r in ((-.75, 1.25, PI - .2), (.35, 1.5, PI), (1.45, 1.25, PI + .2))]; [zwerg(k, (x, .14, -.95), 0, T, a) for x, a in ((-.6, 'knappe'), (.05, 'wache'), (.7, 'alter'), (1.35, 'knappe'))]; waffen(k, (1.9, 0, .1), -PI / 2, .8, 'bow', 4); [behang(k, (x, 1.0, -.6), .24, .38) for x in (-.45, 1.05)]; becken(k, (-1.75, 0, .35), .8); bar(k, (-1.75, 0, .95), .9, HO); flaggen(k, 1.7, .95, 1.85); mauer(k, (-1.7, 2.06), (1.7, 2.06), .3, .16); k.mark('spots', (.3, 0, .9), PI)
def boxenreihe(k, p, n, w, cs, h=.55):
    """Stalltore im Granit: dunkle Öffnung, halbe Tür mit Eisenband, Kopf eines Widders oder Keilers"""
    q = w / n
    for i in range(n):
        with k.at((p[0] - w / 2 + q * (i + .5), p[1], p[2])):
            W = q * .72; k.add([(-W * .62, 0, .05), (W * .62, 0, .05), (W * .54, h * 1.22, .05), (-W * .54, h * 1.22, .05), (-W * .64, 0, -.03), (W * .64, 0, -.03), (W * .56, h * 1.24, -.03), (-W * .56, h * 1.24, -.03)], [(0, 1, 2, 3), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], GR3); fl(k, [(-W * .48, 0, .054), (W * .48, 0, .054), (W * .42, h, .054), (-W * .42, h, .054)], DU, jit=0); bx(k, T if i % 2 == 0 else HO, (0, .0, .07), (W * .96, h * .42, .04)); bx(k, EIS2, (0, h * .18, .075), (W * .98, .035, .045), ohne=())
            c = cs[i % len(cs)]
            if c == 'w': k.ball(0xd9cfbc, (0, h * .66, .06), (.1, .09, .07), 0, .1); stange(k, 0x57493f, (0, h * .68, .08), (0, h * .52, .26), .06, 6, .6, ende=True); [schlauch(k, [0xc2a878, 0x97835c, 0xc2a878], [(s * .05, h * .76, .1), (s * .13, h * .82, .05), (s * .16, h * .66, .06), (s * .13, h * .6, .14)], [.03, .028, .02, 0], 4) for s in (1, -1)]
            elif c == 'k': stange(k, 0x5a4336, (0, h * .66, .04), (0, h * .5, .28), .1, 7, .45, ende=True); fl(k, [(math.cos(j / 6 * TAU) * .045, h * .5 + math.sin(j / 6 * TAU) * .045, .285) for j in range(6)], 0xb0806e); [stange(k, 0xefe6d0, (s * .05, h * .48, .22), (s * .085, h * .68, .26), .016, 4, 0) for s in (1, -1)]; [two(k, [(s * .04, h * .8, .07), (s * .1, h * .74, .07), (s * .1, h * .98, .05)], [(0, 1, 2)], 0x5a4336) for s in (1, -1)]
def n53_stable_0(k):                                                    # Widderstall mit Koppel
    boden(k, 4.45, 4.45); berge(k, ((-1.45, -1.92, .5, 1.0, .28), (1.5, -1.92, .5, .85, .28))); haus(k, (0, 0, -1.05), 3.3, .8, 1.2, 0, .5, (), (), (-.5, .5), (0,), .17, 5, (1,), (2, 3), cols=8); boxenreihe(k, (0, 0, -.45), 4, 2.9, ('w', None, 'k', None)); zaun(k, (-1.95, 1.95), (1.95, 1.95)); zaun(k, (-1.95, 1.95), (-1.95, .25), ab=1); zaun(k, (1.95, 1.95), (1.95, .25), ab=1)
    tier(k, (-1.0, 0, .85), .7); tier(k, (1.0, 0, 1.15), -1.2, 'widder', 0xa89888); trough(k, (-.2, 0, 1.55), 0, .8, GR2); hayb(k, (-1.5, 0, .1)); zwerg(k, (.15, 0, .65), -.5, T, 'knappe'); fahne(k, (2.05, 0, -.2), 1.6, .85); fahne(k, (-2.05, 0, -.2), 1.6, .85); k.mark('spots', (0, 0, 1.1), PI)
def n53_stable_1(k):                                                    # Reithof: Stallbau mit Torfront, Keiler und Widder auf dem Sandplatz
    boden(k, 4.45, 4.45); sand(k, (.35, 0, .95), 1.45, .95, 0xa39a80); berge(k, ((-.1, -1.98, .7, 1.3, .22),)); haus(k, (.1, 0, -1.15), 3.6, .92, 1.25, 0, .52, (), (), (-1.2, 0, 1.2), (0,), .15, 5, (1,), (2, 3)); boxenreihe(k, (1.12, 0, -.53), 2, 1.45, ('k', 'w'), .58); boxenreihe(k, (-1.15, 0, -.53), 1, .75, ('w',), .58); bergtor(k, (-.18, 0, -.95), 1.2, 1.35, 1.2, .56, .66, T, 0, 1, False); behang(k, (-.18, 1.52, -.42), .28, .3) if False else None; schild(k, (-.18, 1.25, -.28), .1)
    haus(k, (-1.62, 0, .3), .95, .65, 1.45, 0, .4, (0,), (), (0,), (0,), .12, 4, (1,), (2,), 'giebel', HO, zier=False, n=6); zaun(k, (-.95, 1.98), (1.98, 1.98)); zaun(k, (1.98, 1.98), (1.98, .1), ab=1); tier(k, (.05, 0, .9), .9, 'keiler'); tier(k, (1.25, 0, 1.15), -1.1, 'widder', 0x8a8078); zwerg(k, (.7, 0, 1.55), .3, T, 'knappe'); zwerg(k, (-.85, 0, 1.5), .5, T, 'schmied'); hayb(k, (-1.65, 0, 1.5)); trough(k, (.55, 0, .15), 0, .8, GR2); fahne(k, (2.05, 0, -.35), 1.8, .9); k.mark('spots', (.3, 0, 1.5), PI)
def bude(k, p, ry=0, w=1.05, art=0):
    """Marktstand: Eisenpfosten, gestreiftes Schrägdach in Spielerfarbe, Steintheke. art 0 Barren und Steine · 1 Waffen · 2 Gemüse und Pilze · 3 Krüge und Fässchen"""
    with k.at(p, ry):
        [k.rod(EIS2, (e * w / 2, 0, z), (e * w / 2, h, z), .028, 5) for e in (1, -1) for z, h in ((.32, .78), (-.3, 1.02))]; n = 4; P = [(-w / 2 - .08 + (w + .16) * i / n) for i in range(n + 1)]
        for i in range(n): a, b = P[i], P[i + 1]; c = T if i % 2 == 0 else 0xe2dccb; two(k, [(a, .8, .42), (b, .8, .42), (b, 1.05, -.36), (a, 1.05, -.36)], [(0, 1, 2, 3)], c, mt(c)); two(k, [(a, .8, .42), (b, .8, .42), (b, .7, .43), (a, .7, .43)], [(0, 3, 2, 1)], c, mt(c))
        bx(k, GR2, (0, 0, .12), (w - .08, .3, .3)); bx(k, GR3, (0, .3, .12), (w, .06, .4), ohne=())
        for i in range(4):
            x = -w * .36 + i * w * .24
            if art == 0: stumpf(k, (GLD, STA)[i % 2], (x, .36, .12), .16, .22, .11, .17, .07); i % 2 and perle(k, (0x4aa8c8, 0xc84a5a)[i // 2], (x, .47, .12), .04)
            elif art == 1: axe(k, (x, .37, .2), 0, 0, .3, STA, .6) if i % 2 else amboss(k, (x, .36, .1), .55, 0, False, False)
            elif art == 2: korb(k, (x, .36, .12), .8, (0xd0742c, 0x7fae4a, 0xb56a48, 0xd9b078)[i])
            else: bar(k, (x, .36, .12), .62, HO)
def n53_market_0(k):                                                    # Tauschplatz vor dem Kontor
    boden(k, 4.45, 4.45); weg(k, (0, 0, .5), 2.0, 2.2); berge(k, ((1.5, -1.75, .6, .95, .42), (-1.55, -1.8, .55, .8, .38))); haus(k, (-.1, 0, -1.2), 2.2, .75, 1.1, 0, .48, (0,), (-.68, .68), (-.6, .6), (0,), .16, 5, (1,), (2, 3), 'trauf', T); bude(k, (-1.4, 0, .15), .6, 1.05, 0); bude(k, (1.45, 0, .0), -.6, 1.05, 2); bude(k, (-1.3, 0, 1.45), 1.2, 1.0, 3); bude(k, (1.4, 0, 1.35), -1.1, 1.0, 1); becken(k, (0, 0, .4), 1.05, True)
    [zwerg(k, p, r, c, a) for p, r, c, a in (((-.75, 0, .7), -2.3, T, 'frau'), ((.75, 0, .35), 2.1, KAS, 'schmied'), ((.6, 0, 1.05), 1.4, T, 'alter'), ((-.35, 0, 1.3), .5, T, 'knappe'))]; [bar(k, (x, 0, z), 1., HO) for x, z in ((.35, 1.8), (.05, 1.9))]; lore(k, (-.3, 0, -.25), .3, 'erz', .85); fahne(k, (2.05, 0, -1.0), 1.6, .85); fahne(k, (-2.05, 0, -1.0), 1.6, .85); k.mark('spots', (0, 0, 1.55), PI)
def n53_market_1(k):                                                    # Handelshalle: offene Pfeilerhalle mit Mittelgiebel, vier Stände, Goldwaage
    boden(k, 4.45, 4.45); weg(k, (0, 0, .75), 3.6, 2.4, .45); quader(k, (0, 0, -1.8), 3.6, 1.12, .3, .0, n=14, kranz=False); [fenster(k, (x, .42, -1.965), .21, .3, PI, T) for x in (-1.2, -.4, .4, 1.2)]; halle_offen(k, (0, 0, -1.2), 3.7, 1.35, 1.06, 0, .62, 4); dach(k, (0, 1.12, -.72), .8, 1.35, .68, -PI / 2, .12, 5, (1,), (2, 3), 3); schild(k, (0, 1.36, -.28), .17) if False else None; runenband(k, (0, 1.08, -.38), 1.25, .15)
    [turm(k, (q * 1.75, 0, -1.55), .7, 1.75, .07, 0, .42, False, True, n=5) for q in ()]; [bude(k, *a) for a in (((-1.5, 0, .5), .5, 1.0, 0), ((1.5, 0, .5), -.5, 1.0, 1), ((-1.42, 0, 1.55), 1.1, .95, 2), ((1.42, 0, 1.55), -1.1, .95, 3))]; [bx(k, GR3, (x, 0, -1.1), (.9, .32, .35)) for x in (-1.0, 1.0)]; barren(k, (-1.15, .32, -1.1), 0, 3); barren(k, (-.75, .32, -1.1), 0, 3, STA); [topf(k, (x, .32, -1.1), .8, 0x9a6a3c) for x in (.8, 1.05, 1.28)]
    statue(k, (0, 0, .35), 1.0, 0, 'hammer'); [zwerg(k, p, r, c, a) for p, r, c, a in (((-.7, 0, .75), -1.2, T, 'frau'), ((.7, 0, .6), 1.2, KAS, 'schmied'), ((.45, 0, 1.35), 1.6, T, 'alter'), ((-.35, 0, 1.5), -1.4, T, 'knappe'), ((0, 0, -1.0), .0, T, 'alter'))]; [fahne(k, (q * 2.05, 0, -.3), 1.9, .85) for q in (1, -1)]; k.mark('spots', (0, 0, 1.6), PI)
def n53_temple_0(k):                                                    # Heilquelle: Achteckhaus im Steinkreis, Kräuterbeet, Kessel
    boden(k, 4.45, 4.45); weg(k, (0, 0, .95), 1.5, 1.9); z = -.6; lat(k, [(1.18, 0), (1.14, .12), (1.02, .8), (1.12, .82), (1.12, .92)], [GR4, GR, GR3, GR3], 8, (0, 0, z), PI / 8, cap=False, jit=.05); [bx(k, k.pick([GR2, GR3, GR5]), (math.sin(a) * r + math.cos(a) * u, y, z + math.cos(a) * r - math.sin(a) * u), (.26, .13, .05), (0, a, 0), ohne=()) for a, y, u, r in [(i * PI / 4, .18 + .16 * (i * 3 % 4), (-.2, .2)[i > 7], (1.13 - .176 * (.24 + .16 * (i * 3 % 4) - .12)) * .924) for i in range(1, 16) if i % 8]]
    lat(k, [(1.24, .88), (1.18, .98), (.92, 1.16), (.68, 1.32), (.34, 1.46), (.2, 1.5)], [PL, T, SO, SO2, SO2], 8, (0, 0, z), PI / 8, cap=False, jit=.06); k.add([(math.sin(i / 8 * TAU + PI / 8) * 1.24, .88, z + math.cos(i / 8 * TAU + PI / 8) * 1.24) for i in range(8)], [tuple(range(8))[::-1]], PLD); lat(k, [(.22, 1.46), (.18, 1.62), (.24, 1.64), (.0, 1.86)], [GR3, GR3, GLD], 8, (0, 0, z), PI / 8, cap=False); tor(k, (0, 0, z + 1.03), .46, .56, 0, T); [fenster(k, (math.sin(a) * .985, .3, z + math.cos(a) * .985), .18, .28, a, None) for a in (PI / 2, -PI / 2, PI, PI * .75, -PI * .75)]
    heil(k, (0, .98, z + 1.14), .13); [runenstein(k, (math.sin(a) * 1.75, 0, math.cos(a) * 1.75 - .1), h, a, i) for i, (a, h) in enumerate(((PI * .55, .85), (PI * .75, 1.05), (PI, 1.2), (-PI * .75, 1.05), (-PI * .55, .85)))]; [becken(k, (q * .75, 0, .8), .9, q > 0) for q in (1, -1)]; beet(k, (-1.4, 0, 1.0), .8, .5, 4, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705, 0x5f9440), GR3); kessel(k, (1.45, 0, .95), 1.1, EIS2)
    zwerg(k, (1.1, 0, 1.25), 1.6, T, 'frau'); zwerg(k, (-.85, 0, 1.4), -.8, WEI, 'frau'); zwerg(k, (.1, 0, 1.25), .2, T, 'alter'); flaggen(k, 1.5, .85, 1.75, 1.95); k.mark('spots', (0, 0, 1.75), PI)
def n53_temple_1(k):                                                    # Ahnenhalle: Stufenbau mit Kuppel aus Granit und Gold, Ahnenstatuen vor der Front
    boden(k, 4.45, 4.45); weg(k, (0, 0, 1.25), 2.2, 1.5); z = -.7; bx(k, GR2, (0, 0, z), (3.4, .16, 2.45)); stu(k, (0, 0, .7), 1.2, 1, .16, .16, GR3)
    with k.at((0, .16, z)):
        quader(k, (0, 0, 0), 3.0, 1.05, 2.0, .1, n=24); stumpf(k, SO, (0, 1.05, 0), 2.86, 1.86, 2.3, 1.7, .18); lat(k, [(.95, 1.1), (.9, 1.5), (.98, 1.52), (.98, 1.6)], [GR, GR3, T], 8, ph=PI / 8, cap=False); lat(k, [(.94, 1.6), (.86, 1.82), (.62, 2.04), (.3, 2.16), (.2, 2.18)], [PL, PL2, PL, GLD], 8, ph=PI / 8, cap=GR3); lat(k, [(.18, 2.16), (.14, 2.34), (.22, 2.36), (0, 2.62)], [GR3, GR3, GLD], 8, ph=PI / 8, cap=False); [(k.st.append(k.st[-1] @ Matrix.Rotation(i * PI / 4, 4, 'Y') @ Matrix.Translation((0, 1.3, .862))), fenster(k, (0, -.12, 0), .16, .22), k.st.pop()) for i in range(8)]
        [fenster(k, (s * 1.47, .4, zz), .2, .34, s * PI / 2, T) for s in (1, -1) for zz in (-.5, .4)]; [fenster(k, (x, .4, -.975), .2, .34, PI, T) for x in (-.9, 0, .9)]
        quader(k, (0, 0, .95), 1.35, 1.3, .5, .1, n=5); tor(k, (0, 0, 1.19), .56, .68, 0, T); runenband(k, (0, 1.02, 1.14), .95, .15); stumpfdach(k, (0, 1.3, .95), 1.15, .35, .4, .1, False); heil(k, (0, 1.5, 1.24), .14)
        [statue(k, (s * 1.08, 0, 1.0), 1.25, 0, 'hammer' if s > 0 else 'axt') for s in (1, -1)]
    for q in (1, -1): becken(k, (q * .98, 0, 1.15), 1.0, q > 0); mauer(k, (q * 1.75, 2.08), (q * .7, 2.08), .35)
    flaggen(k, 1.8, .95, 1.8, 1.95); zwerg(k, (.35, 0, 1.5), .2, T, 'alter'); zwerg(k, (-.35, 0, 1.65), .9, WEI, 'frau'); beet(k, (-1.5, 0, 1.45), .7, .4, 3, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705), GR3); runenstein(k, (1.6, 0, 1.4), .75, -.2, 2); k.mark('spots', (0, 0, 1.85), PI)
def schleuder(k, p, ry=0, s=1.):
    """Zwergenschleuder: Granitklotz am Hebelarm, Eisenräder"""
    with k.at(p, ry, s):
        [k.beam(HO2, (e * .26, .12, -.5), (e * .26, .12, .5), .09, .1, 0) for e in (1, -1)]; [bx(k, HO, (0, .08, zz), (.6, .08, .09)) for zz in (-.4, .4)]; [(k.beam(HO, (e * .26, .15, zz), (e * .24, .78, 0), .07, .07, 0)) for e in (1, -1) for zz in (.32, -.32)]; k.rod(EIS2, (-.32, .78, 0), (.32, .78, 0), .035, 6); k.beam(HO, (0, .98, .38), (0, .3, -.72), .09, .09, 0); bx(k, GR2, (0, .78, .36), (.36, .36, .28), ohne=()); bx(k, EIS2, (0, .92, .36), (.38, .06, .3), ohne=()); bx(k, T, (0, 1.14, .36), (.3, .05, .22), ohne=()); lat(k, [(.05, 0), (.14, .05), (.15, .1)], EIS, 8, (0, .3, -.74), cap=EIS2); k.ball(GR3, (0, .42, -.74), .11, 1, .1)
        for e in (1, -1):
            for zz in (.36, -.36): lat(k, [(.17, -.035), (.17, .035)], EIS2, 9, (e * .36, .17, zz), rx=0, rz=-e * PI / 2, cap=HO); lat(k, [(.05, .03), (.04, .06)], GLD, 6, (e * .36, .17, zz), rz=-e * PI / 2)
def n53_siege_0(k):                                                     # Rüstwerk: offene Halle mit Kran, Schleudern, Kugelstapel
    boden(k, 4.45, 4.45); berge(k, ((1.5, -1.78, .6, 1.2, .4),)); halle_offen(k, (-.55, 0, -.95), 2.6, 1.5, .98, 0, .58, 3); quader(k, (-.55, 0, -1.66), 2.5, .92, .22, .0, n=9, kranz=False); [fenster(k, (-.55 + x, .35, -1.785), .2, .28, PI, T) for x in (-.7, .7)]; schleuder(k, (-.45, 0, -.75), .15, .85); schleuder(k, (1.05, 0, .95), -.4, 1.1); haus(k, (1.55, 0, -.85), .95, .75, 1.1, 0, .42, (0,), (), (0,), (0,), .12, 4, (1,), (2,), 'giebel', T, (.15, -.2), zier=False)
    [k.ball(GR3 if i % 2 else GR, (x, y, z), .11, 1, .08) for i, (x, y, z) in enumerate(((-.2, .1, 1.7), (.03, .1, 1.74), (-.08, .1, 1.5), (-.08, .27, 1.65)))]; stp(k, (-1.55, 0, .75), 3, 4, .9, .085, .3, HO2, HOH); amboss(k, (-.9, 0, 1.3), 1.05, .3, True); zwerg(k, (-1.2, 0, 1.5), 1.6, KAS, 'schmied'); zwerg(k, (.35, 0, .6), 1.0, T, 'knappe'); zwerg(k, (1.75, 0, 1.65), -2.4, T, 'alter'); fahne(k, (-2.0, 0, 1.8), 1.7, .95); mauer(k, (-1.7, 2.06), (-.4, 2.06), .35); becken(k, (-1.75, 0, .1), .8, True); k.mark('spots', (.1, 0, 1.3), PI)
def n53_tower_0(k):                                                     # Wachturm: gedrungener Vierkant mit Stufendach und Laterne
    boden(k, 2.85, 2.85); turm(k, (0, 0, -.1), 1.35, 2.0, .16, 0, .72, True, True, True); steine(k, ((-.95, -.85, .2), (-1.15, -.6, .13), (1.05, -.9, .16))); becken(k, (.95, 0, .75), .8); fahne(k, (-1.15, 0, .9), 1.45, .8); zwerg(k, (.42, 0, 1.0), .2); mauer(k, (.4, 1.27), (1.3, 1.27), .3, .15); soden(k, ((-.8, 0, 1.1, 1.), (1.15, 0, .3, 1.))); k.mark('spots', (0, 0, 1.1), PI)
def n53_tower_1(k):                                                     # Runenturm: zwei Absätze, Zinnenkranz, oben eine Schildstatue und Feuer
    boden(k, 2.85, 2.85); quader(k, (0, 0, -.1), 1.75, .95, 1.75, .1, n=16); zinnen(k, 1.62, 1.62, .95, .22, .18); fl(k, [(-.75, .955, .65), (.75, .955, .65), (.75, .955, -.85), (-.75, .955, -.85)], GR2); turm(k, (0, .95, -.1), 1.15, 1.75, .12, 0, 0, True, True); tor(k, (0, 0, .765), .48, .58, 0, T); becken(k, (0, 2.84, -.1), 1.15, True); [fenster(k, (math.sin(a) * .84, .38, -.1 + math.cos(a) * .84), .19, .26, a) for a in (PI / 2, -PI / 2, PI)]; runenband(k, (0, .8, .735), 1.45, .13)
    [zwerg(k, (e * .34, 2.84, .22), 0) for e in (1, -1)]; zwerg(k, (.55, 0, 1.12), .1); fahne(k, (-1.15, 0, .98), 1.6, .85); mauer(k, (.7, 1.3), (1.3, 1.3), .28, .14); runenstein(k, (1.15, 0, .85), .6, -.3, 0); k.mark('spots', (0, 0, 1.15), PI)
def n53_arms_0(k):                                                      # Waffenschmiede: Haus mit offener Esse, Amboss, Rüstung am Pfahl
    boden(k, 2.85, 2.85); haus(k, (-.2, 0, -.6), 1.75, .7, 1.05, 0, .45, (-.4,), (.35,), (-.45, .45), (0,), .14, 5, (1,), (2, 3), 'trauf', HO, tw=.38, th=.48); schlot(k, (1.0, 0, -.35), 1.45, .19); quader(k, (.95, 0, .1), .62, .4, .5, .04, n=2, kranz=False); bx(k, EMBER, (.95, .39, .1), (.4, .05, .3), m='g'); k.mark('fire', (.95, .5, .1)); [bx(k, EIS2, (.95, .4, .1 + e * .2), (.55, .08, .06)) for e in (1, -1)]
    amboss(k, (.4, 0, .75), 1.15, .3, True); zwerg(k, (.05, 0, .8), 1.4, KAS, 'schmied'); puppe(k, (-.9, 0, .55), .3); waffen(k, (-.75, 0, 1.1), .1, .6, 'axe', 3); bar(k, (1.15, 0, .75), .8, HO); fahne(k, (1.2, 0, 1.15), 1.25, .68); barren(k, (.75, 0, 1.15), .1, 3, STA); k.mark('spots', (.2, 0, 1.15), PI)
def n53_know_0(k):                                                      # Runenarchiv: Achteckturm mit goldener Weltkugel, Steintafeln, Schreibpult
    boden(k, 2.85, 2.85); c = (-.4, 0, -.4); lat(k, [(.82, 0), (.8, .1), (.68, 1.2), (.8, 1.24), (.8, 1.36)], [GR4, GR, GR3, GR3], 8, c, PI / 8, cap=False, jit=.05); [bx(k, k.pick([GR2, GR3, GR5]), (c[0] + math.sin(a) * r + math.cos(a) * u, y, c[2] + math.cos(a) * r - math.sin(a) * u), (.2, .13, .05), (0, a, 0), ohne=()) for a, y, u, r in [(i * PI / 4, .2 + .2 * (i * 3 % 5), (-.14, .14)[i > 7], (.79 - .109 * (.16 + .2 * (i * 3 % 5))) * .924) for i in range(1, 16) if i % 8]]; lat(k, [(.9, 1.33), (.86, 1.42), (.66, 1.58), (.46, 1.72), (.24, 1.82)], [PL, T, SO, SO2], 8, c, PI / 8, cap=GR3, jit=.05); k.add([(c[0] + math.sin(i / 8 * TAU + PI / 8) * .9, 1.33, c[2] + math.cos(i / 8 * TAU + PI / 8) * .9) for i in range(8)], [tuple(range(8))[::-1]], PLD)
    with k.at((c[0], 1.82, c[2])): stumpf(k, GR3, (0, 0, 0), .3, .3, .16, .16, .14); k.ball(GLD, (0, .36, 0), .19, 1); [lat(k, [(.27, -.015), (.29, -.015), (.29, .015), (.27, .015)], EIS2, 12, (0, .36, 0), rx=rx, rz=rz, cap=False) for rx, rz in ((.5, .3), (PI / 2 - .2, .4))]
    tor(k, (c[0], 0, c[2] + .745), .4, .52, 0, T); runenband(k, (c[0], .95, c[2] + .665), .5, .15); [fenster(k, (c[0] + math.sin(a) * .7, .55, c[2] + math.cos(a) * .7), .17, .3, a) for a in (PI / 2, -PI / 2, PI, PI * .75, -PI * .75)]; haus(k, (.78, 0, -.55), .95, .62, .95, 0, .38, (), (0,), (0,), (), .11, 4, (1,), (2,), 'giebel', zier=False)
    [runenstein(k, (x, 0, z), h, r, i) for i, (x, z, h, r) in enumerate(((.55, .35, .62, -.2), (.95, .4, .78, -.35)))]; bx(k, HO, (-.5, 0, .85), (.6, .28, .28)); book(k, (-.6, .3, .85), .9, 0, .2, 0x4a5a7a); [bx(k, GR3, (-.35, .28 + .035 * i, .85), (.16 - .02 * i, .03, .2)) for i in range(3)]; zwerg(k, (-.5, 0, 1.15), PI, T, 'alter'); zwerg(k, (.35, 0, .85), 1.7, WEI, 'frau'); fahne(k, (1.22, 0, 1.0), 1.35, .72); k.mark('spots', (0, 0, 1.15), PI)
def n53_castle_0(k):                                                    # Bergfeste: dicke Mauern mit vier Vierkanttürmen, Torbau mit Statuen, innen der Königsturm
    boden(k, 6.0, 6.0); weg(k, (0, 0, .85), 2.6, 2.7, .45); R, h = 2.25, 1.15
    for i in range(4):
        with k.at((0, 0, 0), i * PI / 2):
            for x0, x1 in (((-R + .4, -.62), (.62, R - .4)) if i == 0 else ((-R + .4, R - .4),)):
                w, x = x1 - x0, (x0 + x1) / 2; quader(k, (x, 0, R), w, h, .54, .0, n=round(w * 5), kranz=False); bx(k, GR3, (x, h, R), (w, .07, .62), ohne=()); m = max(2, round(w / .36)); [stumpf(k, GR3 if j % 2 else GR, (x0 + w * (j + .5) / m, h + .07, R + .2), w / m - .1, .17, w / m - .14, .13, .22) for j in range(m)]
            if i: behang(k, (0, 1.05, R + .28), .46, .75); [fenster(k, (q * 1.0, .42, R + .275), .17, .3) for q in (1, -1)]; runenband(k, (0, 1.0, R + .28), 2.6, .13) if False else None
    for q in (1, -1):
        for e in (1, -1): turm(k, (q * R, 0, e * R), 1.12, 2.0, .11, 0, .6, e > 0, True, n=12)
    quader(k, (0, 0, R), 1.7, 1.55, .8, .08, n=8); tor(k, (0, 0, R + .39), .82, .86, 0, T, stufe=False); runenband(k, (0, 1.27, R + .36), 1.25, .17); zinnen(k, 1.6, .74, 1.55, .22, .2, (0, 2)) if False else None
    with k.at((0, 0, R)): zinnen(k, 1.62, .72, 1.55, .24, .2)
    fl(k, [(-.75, 1.555, R + .3), (.75, 1.555, R + .3), (.75, 1.555, R - .3), (-.75, 1.555, R - .3)], GR2); [statue(k, (q * .98, -.018, R + .5), 1.15, 0, 'axt' if q < 0 else 'hammer') for q in (1, -1)]
    # Königsturm
    quader(k, (0, 0, -.95), 2.1, 1.55, 1.8, .14, n=20); tor(k, (0, 0, -.06), .56, .68, 0, T); runenband(k, (0, 1.12, -.135), 1.35, .17); [fenster(k, (q * .72, .42, -.08), .19, .3) for q in (1, -1)]; [fenster(k, (q * .97, .75, -.95), .2, .32, q * PI / 2, T) for q in (1, -1)]; [fenster(k, (x, .75, -1.79), .2, .32, PI, T) for x in (-.5, .5)]
    turm(k, (0, 1.55, -.95), 1.5, 1.15, .1, 0, .85, True, True, n=8); [schlot(k, (q * .85, 1.5, -1.55), .85, .12) for q in (1, -1)]
    haus(k, (-1.42, 0, -.35), .9, .7, 1.2, PI / 2, .4, (0,), (), (), (), .11, 4, (1,), (2,), 'trauf', HO, zier=False, n=5); amboss(k, (1.25, 0, .55), 1.1, -.4, True); zwerg(k, (1.55, 0, .6), -1.6, KAS, 'schmied'); schleuder(k, (1.35, 0, -.45), .3, .72); gleis(k, (-1.3, .55), (-1.3, 1.55)); lore(k, (-1.3, .08, 1.05), PI / 2, 'gold', .9)
    [zwerg(k, p, 0) for p in ((.5, 0, .3), (-.5, 0, .3))]; zwerg(k, (.1, 0, 1.15), .3, T, 'alter'); [zwerg(k, (q * 1.4, h + .07, R - .12), 0) for q in (1, -1)]; [zwerg(k, (q * .4, 1.555, R), 0) for q in (1, -1)]; [becken(k, (q * .72, 0, .95), .9, q > 0) for q in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def n53_store_0(k):                                                     # Vorratsstollen: breites Lager am Hügel, Fässer, Säcke, Pilzkörbe
    boden(k, 4.4, 2.9); berge(k, ((-1.75, -.95, .4, 1.15, .42), (1.75, -.95, .4, .95, .42))); haus(k, (-.1, 0, -.5), 2.9, .72, 1.3, 0, .5, (0,), (-.9, .9), (-.9, 0, .9), (0,), .16, 5, (1,), (2, 3), 'trauf', T, tw=.62, th=.54); [bar(k, (x, y, z), 1., HO) for x, y, z in ((-1.75, 0, .5), (-1.45, 0, .55), (-1.6, .33, .52), (-1.5, 0, .85))]; [sck(k, (x, 0, z), 1.05) for x, z in ((1.35, .55), (1.62, .5), (1.5, .78))]; [korb(k, (x, 0, z), 1.1, c) for x, z, c in ((.75, .6, 0xb56a48), (1.0, .72, 0xd0742c))]; crt(k, (-.8, 0, .55), .3, .2, 0x7fae4a, HO); gleis(k, (-.95, 1.1), (1.7, 1.1), True); lore(k, (.5, .08, 1.1), 0, 'stein', .9); zwerg(k, (-.3, 0, .75), .3, T, 'knappe'); zwerg(k, (1.1, 0, .35), 1.2, T, 'frau'); fahne(k, (-2.0, 0, 1.15), 1.45, .8); fahne(k, (2.0, 0, .55), 1.45, .8); k.mark('spots', (0, 0, .85), PI)
def n53_wood_0(k):                                                      # Grubenholzhof: offene Halle, Stämme, Stützbalken, Säge
    boden(k, 4.4, 2.9); halle_offen(k, (-.7, 0, -.45), 2.1, 1.3, .82, 0, .48, 3); quader(k, (-.7, 0, -1.02), 2.0, .75, .2, 0, n=6, kranz=False); [fenster(k, (-.7 + x, .28, -1.135), .18, .25, PI, T) for x in (-.5, .5)]; brt(k, (-1.15, 0, -.4), 4, .5, .8, 0, HOH, HO); brt(k, (-.2, 0, -.4), 3, .5, .8, 0, HOH, HO); stp(k, (1.35, 0, -.55), 4, 5, 1.25, .1, 0, HO2, HOH); [k.beam(HO, (.75 + i * .16, .08, .5), (.75 + i * .16, .08, 1.15), .12, .12, 0) for i in range(4)]
    [k.beam(HO2, (x, 0, .75 + e * .12), (x, .34, .75 - e * .1), .05, .05, 0) for x in (-.85, -.25) for e in (1, -1)]; k.rod(HOH, (-1.05, .37, .75), (-.05, .37, .75), .085, 7); k.add([(-.5, .4, .62), (-.5, .54, .62), (-.5, .54, .98), (-.5, .4, .98)], [(0, 1, 2, 3), (3, 2, 1, 0)], STA); zwerg(k, (-.5, 0, 1.12), PI, KAS, 'schmied'); zwerg(k, (.4, 0, .35), .8, T, 'knappe'); axe(k, (-1.55, .2, .75), .4, .3); lat(k, [(.13, 0), (.12, .2)], HO2, 8, (-1.55, 0, .75), cap=HOH); tanne(k, (1.95, 0, .75), .75); tanne(k, (1.7, 0, 1.15), .55); fahne(k, (-2.0, 0, 1.05), 1.4, .8); k.mark('spots', (0, 0, 1.0), PI)
def n53_stone_0(k):                                                     # Steinbruch: Stollenmund im Granit, Quader, Kran, Lore
    boden(k, 4.4, 2.9); berge(k, ((-1.1, -.75, .95, 1.55, .6), (.3, -.85, .9, 1.25, .5), (1.55, -.85, .6, 1.0, .5))); tor(k, (-.95, 0, -.12), .62, .62, 0, DU, True, False, False); [k.beam(HO2, (-.95 + e * .33, 0, -.0), (-.95 + e * .28, .68, -.0), .09, .09, 0) for e in (1, -1)]; k.beam(HO2, (-1.4, .7, .0), (-.5, .7, .0), .1, .1, 0); bx(k, T, (-.95, .665, .052), (.4, .07, .01), ohne=()); gleis(k, (-.95, .05), (-.95, 1.25), True); lore(k, (-.95, .08, .65), PI / 2, 'erz')
    [bx(k, c, (x, y, z), (.36, .22, .26), (0, r, 0)) for x, y, z, r, c in ((.35, 0, .35, .1, GR3), (.75, 0, .4, -.1, GR), (.55, .22, .37, .05, GR5), (1.75, 0, .2, .3, GR3), (.4, 0, .85, .2, GR))]; k.rod(HO2, (1.25, 0, .25), (1.25, 1.15, .25), .055, 6); k.beam(HO, (1.45, 1.1, .1), (.6, 1.25, .78), .08, .08, 0); k.beam(HO2, (1.25, .7, .25), (.95, 1.15, .5), .05, .05, 0); k.rod(ROPE, (.63, 1.22, .75), (.63, .72, .75), .012, 3); bx(k, GR3, (.63, .48, .75), (.32, .22, .24), ohne=()); bx(k, EIS2, (.63, .47, .75), (.05, .245, .26), ohne=()); erz(k, (-1.7, 0, .55), 1.1); zwerg(k, (.05, 0, .75), 1.2, KAS, 'schmied'); zwerg(k, (1.3, 0, .95), -.9, T, 'knappe'); fahne(k, (-2.0, 0, 1.05), 1.4, .8); steine(k, ((1.9, .95, .14), (-1.35, 1.1, .1))); k.mark('spots', (0, 0, 1.0), PI)
def n53_harbor_0(k):                                                    # Erzhafen: Granitkai mit Lagerhaus, Kran auf eisernem Bock, Anleger mit Schienen
    with k.at((0, 0, -1.55)): boden(k, 4.35, 2.85)
    see(k); bx(k, GR2, (0, -1.4, -.28), (4.35, 1.55, .5)); [bx(k, GR3 if i % 2 else GR, (-1.9 + i * .475, .12, -.24), (.46, .1, .52), ohne=()) for i in range(9)]; haus(k, (-.95, 0, -1.9), 2.1, .85, 1.35, 0, .55, (.3,), (-.55,), (-.6, .6), (0,), .16, 5, (1,), (2, 3), 'trauf', T, (-.55, -.2), tw=.56, th=.56); turm(k, (1.5, 0, -2.1), .95, 1.7, .1, 0, .55)
    steg(k, -.9, .95, -.05, 2.15, (HO, HOH), HO2); steg(k, 1.2, .85, -.05, 1.9, (HO, HOH), HO2); [bx(k, EIS, (-.9 + e * .14, .21, .95), (.035, .035, 2.1)) for e in (1, -1)]; lore(k, (-.9, .24, .75), PI / 2, 'gold', .92); [bar(k, (x, .22, z), .9, HO) for x, z in ((1.45, 1.1), (1.4, 1.4), (1.0, 1.55))]
    quader(k, (.2, .2, -.45), .55, .3, .55, .04, n=0, kranz=False); k.beam(EIS2, (.2, .45, -.45), (.2, 1.45, -.45), .12, .12, 0); k.beam(EIS2, (.2, 1.4, -.8), (.2, 1.62, .75), .1, .12, 0); k.beam(EIS2, (.2, .9, -.45), (.2, 1.5, .1), .07, .07, 0); bx(k, GR2, (.2, 1.18, -.85), (.32, .28, .26), ohne=()); bx(k, T, (.2, 1.28, -.85), (.34, .08, .28), ohne=()); k.rod(ROPE, (.2, 1.6, .7), (.2, .95, .7), .012, 3); crt(k, (.2, .62, .7), .3, .2, 0x8a8d92, HO); lat(k, [(.12, -.1), (.12, .1)], EIS, 8, (.33, .65, -.45), rz=PI / 2)
    barren(k, (.85, .22, -.3), 0, 3); erz(k, (-1.85, .0, -.95), 1.1); laterne(k, (-1.3, .22, 1.95), .75); laterne(k, (1.55, .22, 1.75), .75, PI); zwerg(k, (-.35, .22, -.35), .4, T, 'knappe'); zwerg(k, (1.1, .22, .7), -.4, T, 'alter'); zwerg(k, (.7, 0, -1.1), .2, KAS, 'schmied'); fahne(k, (-2.0, 0, -.75), 1.55, .85); fahne(k, (2.0, .2, -.35), 1.55, .85); [stange(k, GR2, (x, -.4, -.02), (x, .34, .02), .07, 6, .9, ende=True) for x in (-2.0, .45)]; k.mark('spots', (.1, .2, .1), 0)
# ====================================================================== Mauern und Tor
def n53_walls_a(k):                                                     # sehr dickes Mauerstück 0 … .75: Granitblöcke mit Anzug, Runenband, eckige Zinnen
    k.ao = .6; k.aos = .35; q = lambda y: .3 - .07 * y; H = .92; X = .375
    k.add([(0, 0, q(0)), (.75, 0, q(0)), (.75, H, q(1)), (0, H, q(1)), (0, 0, -q(0)), (.75, 0, -q(0)), (.75, H, -q(1)), (0, H, -q(1))], [(0, 1, 2, 3), (5, 4, 7, 6), (1, 5, 6, 2), (4, 0, 3, 7)], GR); bx(k, GR3, (X, H, 0), (.75, .08, .56), ohne=())
    for e in (1, -1):
        for x, y, w, c in ((.14, .12, .24, GR3), (.52, .1, .3, GR2), (.33, .36, .26, GR5), (.64, .4, .18, GR3), (.1, .42, .16, GR2)): bx(k, c, (x, y, e * (q(y / H + .08) - .0)), (w, .17, .04), ohne=(3 if e > 0 else 2,))
        with k.at((X, .77, e * (q(.8) + .008)), 0 if e > 0 else PI): bx(k, EIS2, (0, -.06, 0), (.75, .12, .03), ohne=(3, 4, 5)); [(k.st.append(k.st[-1] @ Matrix.Translation((x, 0, .034))), rune(k, i, .08), k.st.pop()) for i, x in enumerate((-.19, .19))]
        [stumpf(k, (GR, GR3)[i], (.19 + i * .375, H + .08, e * .2), .27, .16, .23, .12, .22) for i in (0, 1)]
def n53_walls_c(k):                                                     # Eckturm: breiter Vierkant mit Zinnen und Spielerfarbe
    k.ao = .6; k.aos = .35; quader(k, (0, 0, 0), .92, 1.12, .92, .07, n=10, kranz=False); [runenband(k, (math.sin(a) * .41, .9, math.cos(a) * .41), .8, .13, a, 3) for a in (0, PI / 2, PI, -PI / 2)]; stumpf(k, GR2, (0, 1.06, 0), .8, .8, .96, .96, .1); bx(k, GR3, (0, 1.16, 0), (.96, .08, .96), ohne=(0,)); zinnen(k, .96, .96, 1.24, .24, .2); [schild(k, (math.sin(a) * .43, .5, math.cos(a) * .43), .14, a) for a in (0, PI / 2, PI, -PI / 2)]
def n53_gates(k):                                                       # Tor: zwei Vierkanttürme, Sturz mit Runenband, Torflügel aus Eisenplatten
    k.ao = .9; bod(k, 4.4, 1.5, GND)
    for q in (1, -1): turm(k, (q * 1.3, 0, 0), 1.15, 1.75, .1, 0, 0, True, True, n=12); behang(k, (q * 1.3, 1.3, -.5), .5, .7, PI); quader(k, (q * 1.98, 0, 0), .5, .95, .5, .0, n=4); becken(k, (q * .8, 0, .62), .62)
    bx(k, GR2, (0, 1.2, 0), (1.75, .36, .7), ohne=()); bx(k, GR3, (0, 1.56, 0), (1.75, .07, .78), ohne=()); [stumpf(k, GR3 if i % 2 else GR, (x, 1.63, e * .3), .26, .15, .22, .12, .2) for e in (1, -1) for i, x in enumerate((-.55, -.18, .18, .55))]; [runenband(k, (0, 1.38, e * .365), 1.3, .19, 0 if e > 0 else PI) for e in (1, -1)]; [schild(k, (0, 1.75, e * .39), .15, 0 if e > 0 else PI) for e in (1, -1)]
    for q in (1, -1): bx(k, GR3, (q * .67, 0, 0), (.14, 1.2, .5))
    with k.part('door', (0, 0, 0)):
        for q in (1, -1):
            bx(k, T, (q * .3, .0, 0), (.585, 1.17, .09), ohne=())
            for e in (1, -1):
                [bx(k, EIS2, (q * .3, y, e * .055), (.585, .1, .03), ohne=()) for y in (.06, .53, 1.02)]; [bx(k, EIS, (q * .3 + x, .06, e * .053), (.075, 1.06, .024), ohne=()) for x in (-.24, .24)]; [perle(k, GLD, (q * .3 + x, y + .05, e * .078), .02) for x in (-.24, 0, .24) for y in (.06, .53, 1.02)]; k.st.append(k.st[-1] @ Matrix.Translation((q * .3, .81, e * .049)) @ Matrix.Rotation(0 if e > 0 else PI, 4, 'Y')); rune(k, 1 + q, .26); k.st.pop()
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_53|fhome_53_\d(_[bc])?|uniq_53|n53_\w+)$', n)}
