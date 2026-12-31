# Bauwerke und Figuren der Karten Titanenwald (kx_, titan), Stollenberge (ks_, adit), Tal der Könige (kp_, ptomb), Schiffsfriedhof (kw_, plight), Räuberkönig (kb_, pking, u_bking) und Mammutsteppe (km_, u_mammut) → karten4.glb. Lage: js/maps_d.js, Bild: js/mapview_d.js.
# Zelle 1,5, Vorderseite +z. Material g leuchtet, v = feste Farbe. Kronen der Riesen baut flora.js aus Blattkarten, hier steht nur das Holz.
from common import *
from karten1 import stein, voll, pal, moss, vine, courses, fahne, MOSS, MOSS2
from karten3 import rund, zinnen, geroell, fenster, boot, kreuz, GRAN, SAND, KELP, WASH, DUNKEL
from sea import body_, fq, rev
import sea
RINDE = (0x6b5138, 0x7d6145, 0x58422d, 0x8a6e50); PILZ, PILZ2 = 0xd8743a, 0xe9c79a; FARN, FARN2 = 0x4f7f34, 0x7fae4a
FELS = (0x6f6a66, 0x827c76, 0x5c5855, 0x78706a); KRI, KRI2, KRI3 = 0x1fb4e0, 0x7446e6, 0x7cecff; GLUT = 0xffb55c
KALK = (0xd9bf8c, 0xe6d0a2, 0xc8ab77, 0xdfc696); BLAU, ROT, GRUEN = 0x2f6f9f, 0xb0472f, 0x3f8a6a; TIEF = 0x2a211b
SCHIFF = (0x5d4c3a, 0x74614b, 0x4b3d2f, 0x857159); PFAHL = (0x6d5137, 0x7f6244, 0x5a422c, 0x8c6d4c); BEIN = (0xe3d9c1, 0xd2c5a8, 0xefe7d4); FELL, FELL2, FELL3 = 0x5b3a26, 0x74503a, 0x412a1c
ring_ = lambda n, r, y, a0=0.: [(math.sin(a0 + i / n * TAU) * r, y, math.cos(a0 + i / n * TAU) * r) for i in range(n)]
def farn(k, p, s=.5, n=6):
    """Farnbusch: gebogene Wedel mit Fiederblättchen"""
    x, y, z = p
    for i in range(n):
        a = i / n * TAU + k.R(-.3, .3); L = s * k.R(.75, 1.1); P = [(x + math.sin(a) * L * u, y + L * .75 * math.sin(u * 2.2) , z + math.cos(a) * L * u) for u in (0, .35, .7, 1)]; c = mix(FARN, FARN2, k.R()); k.tube(c, P, .016, 3)
        for j in (1, 2, 3):
            for q in (1, -1): X, Y, Z = P[j]; w = L * (.34, .27, .12)[j - 1]; b = a + q * 1.2; m = P[j - 1]; k.add([(X, Y, Z), (X + math.sin(b) * w, Y - .06 * s, Z + math.cos(b) * w), ((X + m[0]) / 2 + math.sin(b) * w * .5, (Y + m[1]) / 2, (Z + m[2]) / 2 + math.cos(b) * w * .5)], [(0, 1, 2), (2, 1, 0)], tint(c, k.R(.9, 1.15)))
def konsole(k, p, a, r):                                                  # Baumpilz
    with k.at(p, a): k.add([(math.sin(b) * r, 0, math.cos(b) * r * .8) for b in [-PI / 2 + i / 7 * PI for i in range(8)]] + [(math.sin(b) * r * .5, r * .28, math.cos(b) * r * .35) for b in [-PI / 2 + i / 7 * PI for i in range(8)]], [(i, i + 1, 9 + i, 8 + i) for i in range(7)] + [tuple(range(15, 7, -1))[::-1], tuple(range(8))[::-1]], mix(PILZ, PILZ2, k.R()), jit=.08)
def riese(k, r, H, n=16, krumm=.5, tor=False, wurzeln=9):
    """Riesenstamm: gefurchte Rinde, Brettwurzeln, Efeu, Baumpilze, oben starke Äste. Gibt die Astenden zurück"""
    R = k.R; rows = 9; ph = R(0, TAU); bend = lambda y: (math.sin(y / H * 2.1 + ph) * krumm * y / H, math.cos(y / H * 1.7 + ph) * krumm * y / H); q = lambda y: r * (1 + .75 * math.exp(-y * 1.15) - .42 * y / H); F = [R(.9, 1.1) * (1.07 if i % 2 else .93) for i in range(n)]
    f = lambda i, j: ((lambda y: (bend(y)[0] + math.sin(i / n * TAU + j * .07) * q(y) * F[i % n], y, bend(y)[1] + math.cos(i / n * TAU + j * .07) * q(y) * F[i % n]))(-.4 + (H + .4) * (j / rows) ** 1.25))
    for j in range(rows):
        for i in range(n): c = mix(pal(k, RINDE), MOSS, max(0, .5 - j * .13) * R()); k.add([f(i, j), f(i + 1, j), f(i + 1, j + 1), f(i, j + 1)], [(0, 1, 2, 3)], tint(c, 1.08 if i % 2 else .82), jit=.09)
    for i in range(wurzeln):                                              # Brettwurzeln laufen im Bogen aus
        a = i / wurzeln * TAU + R(-.2, .2); L = r * R(1.35, 1.8); w = r * .17; b = a + R(-.25, .25); c = mix(pal(k, RINDE), MOSS, R(0, .35)); S = [(r * .8, r * R(1.0, 1.7), w), (r * 1.25, r * .48, w * .9), (L, r * .16, w * .7), (L * 1.18, -.08, w * .4)]; P = [(math.sin(a + (b - a) * t), math.cos(a + (b - a) * t)) for t in (0, .4, .8, 1)]
        for j in range(3):
            (d0, h0, w0), (d1, h1, w1) = S[j], S[j + 1]; (s0, c0), (s1, c1) = P[j], P[j + 1]; V = [(s0 * d0 - c0 * w0, -.2, c0 * d0 + s0 * w0), (s0 * d0, h0, c0 * d0), (s0 * d0 + c0 * w0, -.2, c0 * d0 - s0 * w0), (s1 * d1 - c1 * w1, -.2, c1 * d1 + s1 * w1), (s1 * d1, h1, c1 * d1), (s1 * d1 + c1 * w1, -.2, c1 * d1 - s1 * w1)]; k.add(V, [(0, 1, 4, 3), (1, 2, 5, 4), (3, 4, 1, 0), (4, 5, 2, 1)], c, jit=.08)
    for _ in range(12): y = R(.6, H * .7); a = R(0, TAU); d = q(y) * 1.02; b = bend(y); konsole(k, (b[0] + math.sin(a) * d, y, b[1] + math.cos(a) * d), a, R(.14, .3) * (1 + r * .2))
    for _ in range(7): y = R(H * .35, H * .8); a = R(0, TAU); d = q(y) * 1.06; b = bend(y); vine(k, (b[0] + math.sin(a) * d, y, b[1] + math.cos(a) * d), y * R(.5, .85), a, 9)
    [k.blob(mix(MOSS, MOSS2, R()), (math.sin(a) * d, h, math.cos(a) * d), (.42, .16, .36), 1, .2) for a, d, h in [(R(0, TAU), r * R(1.0, 1.35), R(.1, .7)) for _ in range(10)]]; [farn(k, (math.sin(a) * r * 1.62, -.03, math.cos(a) * r * 1.62), R(.4, .65)) for a in [R(0, TAU) for _ in range(6)]]
    E = []; bx, bz = bend(H)
    for i in range(7):                                                    # Kronenäste
        a = i / 7 * TAU + R(-.2, .2); L = r * R(2.0, 2.9); h = H + R(.5, 1.5); y0 = H - R(.2, H * .22); b = bend(y0); m = (b[0] + math.sin(a) * L * .5, (y0 + h) / 2 + .25, b[1] + math.cos(a) * L * .5); e = (b[0] + math.sin(a) * L, h, b[1] + math.cos(a) * L); k.tube(pal(k, RINDE), [(b[0], y0 - .3, b[1]), m, e], [r * .36, r * .24, r * .1], 7); E.append(e)
        for s in (1, -1): k.tube(pal(k, RINDE), [m, (m[0] + math.sin(a + s * .8) * L * .4, m[1] + .5, m[2] + math.cos(a + s * .8) * L * .4)], [r * .15, r * .05], 5)
    k.cone(pal(k, RINDE), (bx, H - .1, bz), r * .5, 1.2, 9); return E
def kx_riese(v):
    def f(k): k.ao = 1.4; riese(k, (1.12, .98, 1.22)[v], (8.2, 9.2, 7.4)[v], 16, (.5, .9, .3)[v])
    return f
def titan(k):                                                           # Fällbarer Riese an der Schlucht, 4,5 × 4,5: Kerbe, Keile, Seile und ein altes Gerüst der Holzfäller
    k.ao = 1.5; r, H = 1.38, 8.6; riese(k, r, H, 18, .2, wurzeln=10); R = k.R
    for a0 in (0, PI):                                                  # Kerben mit hellem Holz
        for j, (d, h) in enumerate(((.98, .5), (.8, .34), (.62, .2))): k.add([(math.sin(a0 + s * .62) * r * (1.2 if o else d), 1.35 + t * h, math.cos(a0 + s * .62) * r * (1.2 if o else d)) for s, o, t in ((-1, 1, 1), (1, 1, 1), (1, 0, .2), (-1, 0, .2))], [(0, 1, 2, 3), (3, 2, 1, 0)], (0xe2b77c, 0xd19c5e, 0xc08a4c)[j], jit=.1)
        with k.at((math.sin(a0) * r * 1.12, 1.1, math.cos(a0) * r * 1.12), a0): [k.cone(IRON, (x, .16, .06), .07, .34, 5, (-PI / 2, 0, 0)) for x in (-.4, 0, .4)]; k.rod(WOOD2, (.15, .1, .1), (.55, -.55, .5), .035, 6); k.box(STEEL, (.12, .08, .1), (.3, .16, .06), (0, .5, .8), b=.01); k.box(0xb53a2a, (0, .72, .04), (.62, .1, .03), (0, 0, .5), b=0); k.box(0xb53a2a, (0, .72, .05), (.62, .1, .03), (0, 0, -.5), b=0)
    for y in (2.6, 2.75): k.tube(ROPE, [*ring_(16, r * 1.08, y, .1), ring_(16, r * 1.08, y, .1)[0]], .05, 5)
    for a in (PI / 2, -PI / 2, PI / 4): k.tube(ROPE, [(math.sin(a) * r * 1.08, 2.65, math.cos(a) * r * 1.08), (math.sin(a) * r * 1.7, 1.2, math.cos(a) * r * 1.7), (math.sin(a) * 2.35, .1, math.cos(a) * 2.35)], .03, 4); k.rod(WOOD2, (math.sin(a) * 2.35, -.1, math.cos(a) * 2.35), (math.sin(a) * 2.5, .35, math.cos(a) * 2.5), .06, 6)
    for s in (1, -1):                                                   # Gerüst
        [k.rod(WOOD2, (s * 1.62, 0, z), (s * 1.5, 1.7, z), .06, 6) for z in (-.6, .6)]; [k.box(mix(WOOD, WOOD2, R()), (s * 1.66, 1.0, z), (.62, .06, .26), (0, R(-.05, .05), 0), b=.01) for z in (-.54, -.26, .02, .3, .58)]; [k.rod(ROPE, (s * 1.62, y, -.6), (s * 1.62, y, .6), .02, 4) for y in (.5, 1.5)]
    [k.box(0xe2b77c, (R(-2, 2), .02, R(-2, 2)), (R(.06, .16), .02, R(.05, .1)), (0, R(0, 3), 0), b=0) for _ in range(30)]
def kx_log(k):                                                          # Stück des gefallenen Stamms, 1,5 lang entlang x, 2,7 breit: oben flach gehauen, damit man darüber geht
    k.ao = .5; R = k.R; n = 15; r = 1.42; A = [PI * .5 + (.72 + (TAU - 1.44) * i / n) for i in range(n + 1)]; F = [1.04 if i % 2 else .96 for i in range(n + 1)]
    for i in range(n): p = lambda j, x: (x, math.sin(A[j]) * r * F[j] - r * .75, math.cos(A[j]) * r * F[j]); c = mix(pal(k, RINDE), MOSS, .45 if A[i] % TAU < 1.0 or A[i] % TAU > 5.6 else 0); [k.add([p(i, x), p(i + 1, x), p(i + 1, x + .5), p(i, x + .5)], [(3, 2, 1, 0)], tint(c, R(.88, 1.1)), jit=.08) for x in (-.75, -.25, .25)]
    y = math.sin(A[0]) * r - r * .75; w = math.cos(A[n]) * r
    for i in range(6): z = -w * .95 + i * w * 1.9 / 5; [k.box(mix(0x8d6c47, 0xa98758, R()), (x, y - .06, z), (.49, .1, w * .37), (0, R(-.03, .03), 0), b=.015) for x in (-.5, 0, .5)]
    for s in (1, -1): k.blob(mix(MOSS, MOSS2, R()), (R(-.5, .5), y + .02, s * w * .97), (.42, .12, .2), 1, .2); R() < .8 and farn(k, (R(-.6, .6), y - .05, s * w * 1.02), .34, 5); konsole(k, (R(-.5, .5), -.35, s * r * .98), PI / 2 - s * PI / 2, .2)
    k.tube(pal(k, RINDE), [(.2, y - .3, w * .9), (.35, y + .5, w * 1.35), (.3, y + 1.0, w * 1.6)], [.13, .09, .03], 6)
def kx_root(k):                                                         # Stumpf und hochgerissener Wurzelteller, 4,5 × 4,5; der Stamm geht nach +x ab
    k.ao = 1.; R = k.R; r = 1.45
    for i in range(18):                                                 # gezackter Bruch
        a = i / 18 * TAU; b = (i + 1) / 18 * TAU; h = R(.5, 1.25); g = R(.5, 1.25); k.add([(math.sin(a) * r * 1.35 - .5, -.3, math.cos(a) * r * 1.35), (math.sin(b) * r * 1.35 - .5, -.3, math.cos(b) * r * 1.35), (math.sin(b) * r - .5, g, math.cos(b) * r), (math.sin(a) * r - .5, h, math.cos(a) * r)], [(0, 1, 2, 3), (3, 2, 1, 0)], pal(k, RINDE), jit=.1); k.cone(0xe2b77c, (math.sin(a) * r * R(.2, .9) - .5, .3, math.cos(a) * r * R(.2, .9)), .13, R(.4, 1.0), 5)
    k.cyl(0xd1a066, (-.5, .3, 0), r * .98, .12, 18); [k.cyl(0xb98548, (-.5, .4 + i * .012, 0), r * (.8 - i * .2), .02, 16) for i in range(4)]
    for i in range(10): a = i / 10 * TAU + R(-.2, .2); L = R(1.9, 2.5); k.tube(mix(pal(k, RINDE), MOSS, R(0, .4)), [(math.sin(a) * 1.2 - .4, .45, math.cos(a) * 1.2), (math.sin(a) * 1.8 - .3, .22, math.cos(a) * 1.8), (math.sin(a) * L - .2, -.1, math.cos(a) * L)], [.3, .2, .06], 6)
    [k.box(0xe2b77c, (R(-1, 2.2), .03, R(-2, 2)), (R(.1, .5), .04, R(.05, .12)), (0, R(0, 3), 0), b=0) for _ in range(26)]; [farn(k, (math.sin(a) * 2.1 - .3, -.02, math.cos(a) * 2.1), .5) for a in (1.9, 3.4, 4.9)]; moss(k, [((-1.6, .5, .5), .3), ((-1.3, .5, -.8), .26)])
def kx_top(k):                                                          # Gebrochene Krone am anderen Ufer: Stammende von −x, dahinter gesplitterte Äste, in der Mitte bleibt ein Weg frei
    k.ao = .8; R = k.R
    for s in (1, -1):
        for i in range(5): x = -2.4 + i * .95; L = R(1.3, 2.1); k.tube(pal(k, RINDE), [(x, .2, s * 1.35), (x + .5, .5 + R(0, .5), s * (1.35 + L * .5)), (x + 1.0, R(.1, 1.0), s * (1.35 + L))], [.24, .16, .04], 6); [k.tube(pal(k, RINDE), [(x + .5, .6, s * (1.35 + L * .5)), (x + R(.2, 1), 1.3, s * (1.5 + L * R(.5, .9)))], [.09, .02], 4) for _ in range(2)]
        k.tube(pal(k, RINDE), [(-3, .15, s * 1.25), (-.6, .15, s * 1.3), (2.0, .1, s * 1.05)], [.42, .34, .1], 8)
    [k.box(0xe2b77c, (R(-2.6, 1.5), .03, R(-1, 1)), (R(.1, .5), .04, R(.05, .1)), (0, R(0, 3), 0), b=0) for _ in range(18)]
def kx_stein(k):                                                        # Bemooster Findling mit Farn, 3 × 3
    k.ao = .7; R = k.R; [k.rock(pal(k, FELS), (x, -.25, z), (a, b, c), 14) for x, z, a, b, c in ((-.2, -.1, 1.0, 1.35, .9), (.75, .5, .6, .7, .55), (-.85, .7, .45, .5, .5))]; [k.blob(mix(MOSS, MOSS2, R()), p, (a, .16, a * .8), 1, .16) for p, a in (((-.2, 1.0, -.1), .7), ((.75, .42, .5), .42), ((-.85, .24, .7), .32), ((.35, .75, -.3), .34))]; [farn(k, p, .6) for p in ((1.0, 0, -.7), (-1.15, 0, -.4), (.05, 0, 1.15))]; [(k.rod(PILZ2, p, (p[0], p[1] + .16, p[2]), .03, 5), k.cone(PILZ, (p[0], p[1] + .14, p[2]), .1, .09, 8)) for p in ((.5, 0, 1.1), (.65, 0, 1.2), (.35, 0, 1.25))]
def kx_stumpf(k):                                                       # Stumpf eines längst gefallenen Riesen, 3 × 3, darin ein junger Baum
    k.ao = .9; R = k.R
    for i in range(16): a, b = i / 16 * TAU, (i + 1) / 16 * TAU; h, g = [.9 + .45 * math.sin(j * 1.7) + .3 * math.sin(j * 2.9) for j in (i, (i + 1) % 16)]; [k.add([(math.sin(a) * o, -.2, math.cos(a) * o), (math.sin(b) * o, -.2, math.cos(b) * o), (math.sin(b) * o * .82, g, math.cos(b) * o * .82), (math.sin(a) * o * .82, h, math.cos(a) * o * .82)], [F], mix(pal(k, RINDE), MOSS, R(0, .5)), jit=.1) for o, F in ((1.15, (0, 1, 2, 3)), (.92, (3, 2, 1, 0)))]
    k.cyl(0x4a3826, (0, .0, 0), .95, .35, 14); [k.blob(mix(MOSS, MOSS2, R()), (math.sin(a) * .5, .38, math.cos(a) * .5), (.4, .12, .35), 1, .2) for a in (0, 2, 4)]
    for i in range(8): a = i / 8 * TAU + .2; k.tube(mix(pal(k, RINDE), MOSS, .3), [(math.sin(a) * .95, .4, math.cos(a) * .95), (math.sin(a) * 1.25, .14, math.cos(a) * 1.25), (math.sin(a) * 1.45, -.1, math.cos(a) * 1.45)], [.2, .13, .04], 5)
    k.rod(0x8a6e50, (0, .3, 0), (.1, 1.7, .05), .07, 6, .6); [k.blob(mix(FARN, FARN2, R()), (.1 + math.sin(a) * .3, 1.75 + b, .05 + math.cos(a) * .3), (.42, .32, .4), 1, .22) for a, b in ((0, 0), (2.1, .15), (4.2, .05), (1, .4))]; [konsole(k, (math.sin(a) * 1.0, y, math.cos(a) * 1.0), a, .2) for a, y in ((.3, .5), (.8, .75), (2.6, .55), (4.4, .6))]; farn(k, (-1.1, 0, .9), .5)
# ---------- Stollenberge ----------
def kristall(k, p, s=1., n=6, c=KRI, c2=KRI2):
    """Kristalldruse: sechskantige Spitzen, leuchten schwach"""
    with k.at(p, 0, s):
        for i in range(n):
            a = i * 2.4; d = .12 + .3 * math.sqrt(i / n); h = k.R(.55, 1.15) * (1.15 - d); t = d * 1.1; r = h * .16
            with k.at((math.sin(a) * d, -.06, math.cos(a) * d), a, 1, t): e = mix(c, c2, k.R()); k.cyl(e, (0, 0, 0), r, h * .72, 6, 1.12, jit=.16); k.cone(mix(e, KRI3, .4), (0, h * .72, 0), r * 1.12, h * .3, 6)
        [k.rock(pal(k, FELS), (math.sin(a) * .42, -.1, math.cos(a) * .42), .16, 8) for a in (.5, 1.9, 3.1, 4.6)]
def lampe(k, p, arm=0.):
    x, y, z = p; arm and k.rod(IRON, (x - arm, y + .26, z), (x, y + .26, z), .018, 4); k.rod(IRON, (x, y + .15, z), (x, y + .27, z), .012, 4); k.cyl(IRON, (x, y + .12, z), .075, .035, 6, .6); k.cyl(GLUT, (x, y, z), .055, .12, 6, m='g'); k.cyl(IRON, (x, y - .03, z), .07, .03, 6)
def schienen(k, z0, z1, x=0., y=.03):
    n = round((z1 - z0) / .3); [k.box(mix(PFAHL[0], PFAHL[2], k.R()), (x, y - .02, z0 + (i + .5) * (z1 - z0) / n), (.72, .05, .12), (0, k.R(-.06, .06), 0), b=0) for i in range(n)]; [k.box(0x6f665e, (x + s * .24, y + .04, (z0 + z1) / 2), (.05, .06, z1 - z0), b=0) for s in (1, -1)]
def lore(k, p, ry=0, voll_=True, c=0x6b5a48):
    """Förderwagen mit Eisenbändern, beladen mit Erz und Kristallen"""
    with k.at(p, ry):
        V = [(sx * w, y, sz * l) for y, w, l in ((.22, .22, .3), (.6, .32, .42)) for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; k.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (5, 1, 0, 4), (6, 2, 1, 5), (7, 3, 2, 6), (4, 0, 3, 7), (3, 2, 1, 0), (0, 1, 2, 3)], c, jit=.1); [k.rod(IRON, V[a], V[b], .025, 4) for a, b in ((4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7))]
        for sx in (1, -1):
            for sz in (1, -1): k.cyl(IRON, (sx * .24, .13, sz * .2), .11, .05, 10, 1, (0, 0, -sx * PI / 2)); k.ball(0x8c8577, (sx * .3, .13, sz * .2), .03, 0)
        if voll_: [k.rock(pal(k, FELS), (k.R(-.2, .2), .5, k.R(-.3, .3)), .15, 8) for _ in range(7)]; kristall(k, (0, .56, .05), .5, 5)
def adit(k):                                                            # Mundloch eines Stollens, 3 × 3, Vorderseite +z: Türstock aus Balken, Lampen, Gleise, Lore, Kristalle im Fels
    k.ao = .9; R = k.R; [k.rock(pal(k, FELS), (x, -.3, z), (a, b, c), 14) for x, z, a, b, c in ((-1.15, -.6, .75, 2.2, .9), (1.15, -.55, .75, 2.4, .95), (0, -1.1, 1.3, 2.7, .7), (-1.25, .35, .5, 1.1, .5), (1.3, .4, .45, 1.0, .5))]; k.rock(pal(k, FELS), (0, 1.55, -.65), (1.35, 1.1, .8), 16); k.box(0x0d0a0a, (0, -.1, -.45), (1.35, 1.6, .1), b=0)
    for z, h in ((.25, 1.5), (-.15, 1.42)):                             # Türstöcke
        [k.beam(pal(k, PFAHL), (s * .78, -.15, z), (s * .64, h, z), .2, .2) for s in (1, -1)]; k.beam(pal(k, PFAHL), (-.98, h + .08, z), (.98, h + .08, z), .24, .22); [k.beam(pal(k, PFAHL), (s * .68, h - .4, z), (s * .36, h, z), .1, .1) for s in (1, -1)]
    [k.box(pal(k, PFAHL), (x, 1.5, .05), (.24, .05, .62), (R(-.04, .04), 0, 0), b=.01) for x in (-.72, -.42, -.12, .18, .48, .76)]; [k.box(IRON, (s * .66, 1.2, .37), (.24, .06, .03), b=0) for s in (1, -1)]
    k.box(PFAHL[3], (0, 1.86, .34), (.86, .3, .06), (.1, 0, .04), b=.02); [k.rod(STEEL, (-.2 * s, 1.75, .4), (.2 * s, 1.98, .41), .02, 4) for s in (1, -1)]; [k.box(IRON, (.2 * s, 1.95, .41), (.16, .045, .03), (0, 0, s * .8), b=0) for s in (1, -1)]
    lampe(k, (-.95, 1.05, .52), 0); lampe(k, (.95, 1.05, .52), 0); schienen(k, -.4, 1.45); lore(k, (0, .04, .78)); kristall(k, (1.22, .55, .1), .62, 5); kristall(k, (-1.3, .75, .15), .72, 6, KRI2, KRI); kristall(k, (.75, 2.15, -.3), .7, 6); geroell(k, [(1.15, .05, 1.0, .2), (-1.1, .05, 1.0, .25)], FELS, 5); k.box(WOOD2, (-1.0, .1, 1.1), (.05, .9, .05), (.3, 0, -.35), b=0); k.box(IRON, (-.84, .52, .98), (.42, .06, .05), (0, 0, .3), b=.01)
def ks_kristall(v):
    def f(k):
        k.ao = .5; kristall(k, (0, 0, 0), (1.35, 1.0, 1.7)[v], (8, 6, 11)[v], *((KRI, KRI2) if v != 1 else (KRI2, 0xd052ea)))
    return f
def ks_gleis(k): k.ao = .2; schienen(k, -.75, .75); geroell(k, [(0, .0, 0, .5)], FELS, 4)
def ks_lore(k): k.ao = .35; lore(k, (0, 0, 0))
def ks_laterne(k): k.ao = .2; k.rod(PFAHL[0], (0, -.2, 0), (0, 1.5, 0), .06, 6, .8); k.rod(PFAHL[1], (0, 1.4, 0), (.42, 1.5, 0), .035, 5); lampe(k, (.4, 1.2, 0)); geroell(k, [(0, 0, 0, .15)], FELS, 4)
def ks_mine(k):                                                         # Altes Bergwerk, 6 × 4,5: Förderturm mit Seilscheibe, Sortierhaus auf Stelzen, Rutsche, Gleis mit Lore
    k.ao = 1.2; R = k.R; [k.rock(pal(k, FELS), (R(-2.8, -.6), -.2, R(-2, 1.6)), R(.25, .55), 10) for _ in range(10)]
    with k.at((-1.5, 0, -.2)):
        for s in (1, -1): [k.beam(pal(k, PFAHL), (s * .95, -.1, z * .85), (s * .42, 3.7, z * .4), .17, .17) for z in (1, -1)]; [k.beam(pal(k, PFAHL), (s * (.95 - .15 * y), y, .85 - .12 * y), (s * (.95 - .15 * (y + 1)), y + 1.0, -.85 + .12 * (y + 1)), .08, .08) for y in (.2, 1.3, 2.4)]
        for y, w in ((1.2, .78), (2.4, .6), (3.65, .46)): [k.beam(pal(k, PFAHL), (-w, y, s * w), (w, y, s * w), .12, .12) for s in (1, -1)]; [k.beam(pal(k, PFAHL), (s * w, y, -w), (s * w, y, w), .12, .12) for s in (1, -1)]
        k.tube(IRON, [(0, 4.05 + math.sin(i / 16 * TAU) * .5, math.cos(i / 16 * TAU) * .5) for i in range(17)], .05, 5); [k.rod(IRON, (0, 4.05, 0), (0, 4.05 + math.sin(i / 8 * TAU) * .5, math.cos(i / 8 * TAU) * .5), .02, 4) for i in range(8)]; k.cyl(IRON, (-.2, 4.05, 0), .08, .4, 8, 1, (0, 0, -PI / 2)); [k.beam(pal(k, PFAHL), (s * .22, 3.65, 0), (s * .22, 4.12, 0), .12, .3) for s in (1, -1)]; k.rod(ROPE, (0, 4.05, .5), (0, .3, .1), .02, 4); k.rod(ROPE, (0, 4.5, -.1), (2.9, 2.2, -.3), .02, 4); k.box(PFAHL[1], (0, .2, .1), (.6, .5, .6), b=.02); k.box(0x0d0a0a, (0, 0, 0), (1.0, .06, 1.0), b=0)
    with k.at((1.3, 0, -.3)):
        [k.beam(pal(k, PFAHL), (sx * .9, -.1, sz * .8), (sx * .85, 1.15, sz * .75), .16, .16) for sx in (1, -1) for sz in (1, -1)]; frame(k, (0, 1.15, 0), 1.9, .95, 1.7, 0x8c7458, DARK, 3, True, 0, True); roof(k, 'shingle' if False else 'slate', (0, 2.1, 0), 1.9, 1.7, .75, .16); window(k, (-.4, 1.4, .87), 0, .2, .22, True); window(k, (.4, 1.4, .87), 0, .2, .22, True); chimney(k, (.6, 2.3, -.4), .5, pal(k, FELS), .16, True)
        k.beam(PFAHL[1], (-.4, 1.2, .9), (-.9, .55, 1.75), .4, .06)
    with k.at((.3, 0, 1.62), PI / 2): schienen(k, -2.4, 2.4); lore(k, (0, .04, .5)); lore(k, (0, .04, -1.4), 0, False)
    kristall(k, (.35, 0, .9), .75, 7); kristall(k, (-2.7, 0, 1.3), .8, 6, KRI2, KRI); lampe(k, (2.35, 1.5, .8)); k.rod(PFAHL[0], (2.55, 0, .8), (2.55, 1.85, .8), .05, 6); k.rod(PFAHL[0], (2.55, 1.76, .8), (2.35, 1.76, .8), .03, 4); barrel(k, (2.5, 0, .2), .9); crate(k, (2.4, 0, -1.4), .45, .3)
def ks_halde(k):                                                        # Abraumhalde mit Kristallen und umgekippter Lore, 3 × 3
    k.ao = .7; R = k.R; k.cone(mix(FELS[2], 0x4a4542, .5), (-.1, -.15, -.2), 1.35, 1.15, 12); [k.rock(pal(k, FELS), (math.sin(a) * d, 1.0 - d * .8, -.2 + math.cos(a) * d), R(.14, .3), 9) for a, d in [(R(0, TAU), R(.1, 1.3)) for _ in range(28)]]; kristall(k, (.45, .45, .35), .8, 7); kristall(k, (-.7, .35, .2), .6, 5, KRI2, KRI)
    with k.at((.95, .25, .95), .6, 1, 0, 1.2): lore(k, (0, -.1, 0), 0, False)
def ks_haus(k):                                                         # Knappenhaus, 4,5 × 3: Bruchstein und Balken, Grubenlampen, Holzstoß, Werkzeug
    k.ao = .8; k.box(pal(k, FELS), (-.2, -.3, -.1), (3.3, .5, 2.2), b=.04); courses(k, -1.8, 1.4, .75, .08, 1.0, FELS, None, .22); k.box(tint(FELS[2], .9), (-.2, .1, -.1), (3.15, .8, 2.05), b=0); frame(k, (-.2, .85, -.1), 3.15, .7, 2.05, 0xa08e74, DARK, 4, True, 0, True); roof(k, 'slate', (-.2, 1.55, -.1), 3.15, 2.05, .95, .18); chimney(k, (-1.0, 2.0, -.4), .65, pal(k, FELS), .2, True); door(k, (-.4, .1, 1.02), 0, .4, .72); window(k, (.6, .45, 1.03), 0, .24, .24, True); window(k, (-1.3, .45, 1.03), 0, .24, .24, True); lampe(k, (.0, .95, 1.2)); [k.cyl(pal(k, PFAHL), (1.75, .08 + j * .15, -.8 + i * .17 + (j % 2) * .08), .075, .55, 7, 1, (0, 0, -PI / 2)) for j in range(4) for i in range(7 - j)]; [k.rod(WOOD2, (1.5, 0, .9 + i * .1), (1.42, .9, .8 + i * .1), .02, 4) for i in range(3)]; barrel(k, (-1.95, 0, 1.1), .8); kristall(k, (1.95, 0, .9), .5, 5)
# ---------- Tal der Könige ----------
def pyra(k, w, H, spitze=True, tuer=True):
    """Stufig verwitterte Pyramide aus Quaderlagen, oben Reste der glatten Verkleidung und ein goldener Schlussstein"""
    R = k.R; m = round(H / .42); h = H / m
    for j in range(m):
        a = w / 2 * (1 - j / m) + .05; b = w / 2 * (1 - (j + 1) / m) + .05; y = j * h; k.box(tint(KALK[2], .9), (0, y - .04, 0), (a * 2 - .1, h + .05, a * 2 - .1), b=0); glatt = j > m * .72 and spitze
        for s in range(4):
            with k.at((0, y, 0), s * PI / 2):
                n = max(2, round(a * 2 / .78)); e = a * 2 / n
                if glatt: k.add([(-a, 0, a + .02), (a, 0, a + .02), (b, h, b + .02), (-b, h, b + .02)], [(0, 1, 2, 3)], mix(0xf0e2c0, 0xe0cd9f, R()), jit=.05); continue
                for i in range(n):
                    if R() < .05: continue
                    stein(k, pal(k, KALK), -a + e * (i + .5) + (e * .0), 0, a - .08, e - .03, h - .02, .1 + R(0, .05), 1, .05)
    if spitze: V = w / 2 / m * 1.6; k.cone(GOLD, (0, H - h * 1.2, 0), V * 1.42, h * 2.5, 4, (0, PI / 4, 0))
    if tuer:
        with k.at((0, 0, w / 2 - .25)):
            [courses(k, s * .95 - .35, s * .95 + .35, 1.35, .3, .55, KALK, None, .27) for s in (1, -1)]; [k.box(KALK[2], (s * .95, 0, .15), (.7, 1.35, .8), b=.02) for s in (1, -1)]; k.box(KALK[1], (0, 1.3, .2), (2.7, .32, 1.0), b=.04); k.box(TIEF, (0, 0, .42), (1.2, 1.3, .1), b=0); k.box(GOLD, (0, 1.38, .72), (.5, .12, .04), b=.02); k.ball(GOLD, (0, 1.44, .73), .11, 1); [k.add([(s * .1, 1.38, .72), (s * .85, 1.36, .72), (s * .8, 1.5, .72), (s * .1, 1.5, .72)], [(0, 1, 2, 3), (3, 2, 1, 0)], BLAU) for s in (1, -1)]; steps(k, (0, 0, .7), 1.3, 3, KALK[1])
def kp_pyra(k): k.ao = 1.8; pyra(k, 11.4, 8.2); geroell(k, [(4.9, .1, 5.0, .6), (-5.0, .1, 4.8, .6), (-5.1, .1, -4.6, .5), (5.2, .1, -5, .5)], KALK, 9); [kp_fackel(k, (s * 1.7, 0, 5.85)) for s in (1, -1)]
def kp_pyra2(k): k.ao = 1.2; pyra(k, 6.9, 4.9, k.R() < 2, True); geroell(k, [(2.9, .1, 3.1, .5), (-3.1, .1, 2.7, .5), (-3, .1, -3, .5)], KALK, 6)
def kp_fackel(k, p): x, y, z = p; k.cyl(KALK[2], (x, y - .1, z), .16, .5, 8, .8); k.cyl(BRONZE, (x, y + .4, z), .13, .16, 8, 1.6); fire(k, (x, y + .5, z), .55)
def kp_sphinx(k):                                                       # Große Sphinx, 4,5 × 7,5: Löwenleib, Königskopf mit Tuch, Altar zwischen den Tatzen
    k.ao = 1.2; R = k.R; [k.box(pal(k, KALK), (0, -.25 + j * .2, 0), (4.1 - j * .3, .22, 7.1 - j * .3), b=.04) for j in range(2)]; c, c2 = 0xdcc08a, 0xc4a56f
    body_(k, [(.95, -2.9, .5, .4), (1.1, -2.5, 1.0, .85), (1.2, -1.6, 1.12, .95), (1.2, -.3, .98, .88), (1.35, .8, 1.02, 1.0), (1.55, 1.5, .85, .95), (1.6, 1.9, .4, .5)], lambda j, i: mix(c, c2, .25 + .5 * R()), 14)
    for s in (1, -1):                                                   # Tatzen, Schenkel, Schwanz
        k.box(mix(c, c2, .4), (s * .78, .1, 2.2), (.6, .52, 2.4), b=.12); [k.box(c2, (s * .78 + x, .1, 3.36), (.14, .34, .22), b=.05) for x in (-.18, 0, .18)]; k.ball(mix(c, c2, .5), (s * 1.0, .75, -2.0), (.5, .8, .95), 1); k.box(c, (s * 1.25, .1, -1.6), (.5, .36, 1.7), b=.1); [k.box(tint(c2, .85), (s * (1.0 - .03 * j), .55 + j * .28, .2 - j * .1), (.1, .03, 1.7), b=0) for j in range(4)]
    k.tube(c2, [(0, .9, -3.0), (.9, .4, -3.1), (1.4, .3, -2.3), (1.35, .35, -1.4)], [.16, .14, .13, .18], 7)
    with k.at((0, 2.3, 1.75)):                                          # Kopf mit gestreiftem Tuch
        k.cyl(c, (0, -.5, -.05), .5, .6, 12, .9); k.ball(c, (0, .5, .12), (.52, .66, .52), 2); k.box(c2, (0, .32, .62), (.13, .26, .1), (.2, 0, 0), b=.03); k.box(tint(c2, .72), (0, .12, .6), (.3, .05, .06), b=0); [k.box(0x3a2c20, (s * .2, .56, .59), (.18, .07, .05), b=0) for s in (1, -1)]; [k.box(BLAU, (s * .2, .68, .57), (.24, .035, .05), (0, 0, -s * .1), b=0) for s in (1, -1)]
        for i in range(9): u = i / 8; k.cyl(GOLD if i % 2 else BLAU, (0, .95 - u * 1.25, -.12), .58 + .24 * math.sin(u * 1.6), .16, 14, 1.03, sq=.86) if i < 3 else [k.box(GOLD if i % 2 else BLAU, (s * (.62 + .1 * u), .95 - u * 1.25, .02 - .1 * u), (.3, .165, .62), (0, s * .25, 0), b=.02) for s in (1, -1)]
        k.box(GOLD, (0, 1.0, .42), (.1, .32, .1), (-.2, 0, 0), b=.02); k.cyl(BLAU, (0, -.45, .5), .1, .5, 6, .8)
    k.box(KALK[1], (0, .1, 2.0), (.7, .7, .5), b=.04); k.box(GOLD, (0, .8, 2.0), (.6, .06, .42), b=.02); [kp_fackel(k, (s * 1.75, .1, 3.3)) for s in (1, -1)]; geroell(k, [(-1.7, .1, -3.1, .3), (1.8, .1, .4, .25)], KALK, 5)
def kp_obel(k):                                                         # Obelisk, 1,5 × 1,5, 5 hoch: Schriftzeichen, Goldspitze
    k.ao = .5; k.box(KALK[2], (0, -.15, 0), (1.2, .42, 1.2), b=.04); k.box(KALK[1], (0, .27, 0), (.92, .3, .92), b=.04); V = [(sx * w, y, sz * w) for y, w in ((.55, .33), (4.2, .23)) for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; k.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], 0xc98f6a, jit=.04); k.cone(GOLD, (0, 4.18, 0), .33, .55, 4, (0, PI / 4, 0))
    for s in range(4):
        with k.at((0, 0, 0), s * PI / 2):
            for j in range(11): y = .85 + j * .29; z = .33 - (y - .55) * .0274 + .004; g = k.pick((0, 1, 2, 3)); c = tint(0x8a5238, k.R(.85, 1.1)); g == 0 and k.box(c, (0, y, z), (.2, .05, .02), b=0); g == 1 and (k.box(c, (0, y, z), (.05, .18, .02), b=0), k.box(c, (0, y + .1, z), (.16, .04, .02), b=0)); g == 2 and k.cyl(c, (0, y + .08, z - .01), .075, .02, 8, 1, (PI / 2, 0, 0)); g == 3 and [k.box(c, (x, y + .04, z), (.04, .14, .02), b=0) for x in (-.07, 0, .07)]
def saeule(k, p, h, r=.26, bruch=False):                                  # Papyrussäule mit Farbringen
    with k.at(p): k.cyl(KALK[2], (0, 0, 0), r * 1.35, .14, 12, .95); k.cyl(pal(k, KALK), (0, .14, 0), r * .9, h - .14 - (0 if bruch else .5), 12, .96); [k.cyl(q, (0, .5 + i * .1, 0), r * .93, .07, 12) for i, q in enumerate((BLAU, GOLD, ROT))]; bruch or (k.cyl(GRUEN, (0, h - .52, 0), r * .9, .36, 12, 1.65), k.cyl(GOLD, (0, h - .3, 0), r * 1.32, .05, 12, 1.05), k.box(KALK[1], (0, h - .15, 0), (r * 2.3, .16, r * 2.3), b=.02))
def kp_halle(k):                                                        # Säulenhalle, 6 × 4,5: Pylone mit Bildern, Säulen, eingestürztes Dach
    k.ao = 1.; R = k.R; k.box(KALK[2], (0, -.2, 0), (5.6, .32, 4.1), b=.04); [k.box(pal(k, KALK), (-2.5 + i * .72, .1, -1.75 + j * .7), (.7, .04, .68), b=.01) for i in range(8) for j in range(6) if R() > .15]
    for i in range(5): [saeule(k, (-2.2 + i * 1.1, .12, z), 2.3, .25, (i, z) in ((4, -1.35), (3, .35), (0, .35))) if not ((i, z) == (4, .35)) else k.cyl(pal(k, KALK), (2.0, .3, .7), .23, 1.2, 12, 1, (0, .5, -PI / 2)) for z in (-1.35, .35)]
    [k.box(pal(k, KALK), (x, 2.42, -1.35), (1.08, .26, .5), b=.03) for x in (-1.65, -.55, .55)]; k.box(pal(k, KALK), (-1.1, 2.42, .35), (1.08, .26, .5), b=.03); [k.box(pal(k, KALK), (x, 2.68, -.5), (.62, .13, 2.3), (R(-.02, .02), 0, 0), b=.02) for x in (-1.4, -.75, -.1)]; k.box(pal(k, KALK), (1.4, .5, -.4), (.62, .13, 2.0), (.5, .3, .2), b=.02)
    for s in (1, -1):
        with k.at((s * 1.75, 0, 1.75)): V = [(sx * w, y, sz * d) for y, w, d in ((0, .95, .36), (2.7, .78, .24)) for sx, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; k.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], KALK[0], jit=.03); k.box(GOLD, (0, 2.68, 0), (1.72, .14, .62), b=.03); k.box(BLAU, (0, .15, .36), (.05, 1.8, .03), (-.045, 0, 0), b=0) ; [k.box(q, (x, .5 + e, .345 - e * .045), (.28, .5, .03), (-.045, 0, 0), b=0) for x, q in ((-.42, ROT), (.42, GRUEN)) for e in (0, .75)]; [k.ball(0x9a6540, (x, 1.1 + e, .345 - e * .045), (.1, .1, .04), 0) for x in (-.42, .42) for e in (0, .75)]; k.rod(WOOD2, (-s * .1, 0, .5), (-s * .1, 3.2, .42), .04, 6); fahne(k, (-s * .1, 2.6, .42), .8, s, 0xb0472f)
    [kp_fackel(k, (s * .7, .1, 1.75)) for s in (1, -1)]
def kp_koloss(k):                                                       # Sitzender Koloss, 3 × 3, verwittert
    k.ao = .8; c, c2 = 0xd2b27c, 0xb8955f; k.box(KALK[2], (0, -.2, 0), (2.2, .6, 2.4), b=.05); k.box(c2, (0, .4, -.45), (1.35, 1.1, 1.1), b=.05); k.box(c2, (0, 1.4, -.9), (1.3, 1.3, .3), b=.05)
    for s in (1, -1): k.box(c, (s * .32, .4, .55), (.36, 1.15, .42), b=.08); k.box(c, (s * .32, .4, .88), (.36, .2, .4), b=.05); k.box(c, (s * .32, 1.45, .15), (.4, .36, 1.1), b=.09); k.rod(c, (s * .62, 2.55, -.35), (s * .6, 1.85, -.2), .17, 7, .9); k.rod(c, (s * .6, 1.88, -.2), (s * .36, 1.86, .42), .14, 7, .85); k.box(GOLD, (s * .6, 2.1, -.25), (.38, .1, .4), b=.03)
    k.cyl(c, (0, 1.6, -.35), .5, 1.1, 10, 1.18, sq=.7); k.cyl(GOLD, (0, 2.62, -.33), .56, .12, 12, .8, sq=.75); k.cyl(BLAU, (0, 2.7, -.33), .46, .1, 12, .7, sq=.75); k.ball(c, (0, 3.1, -.28), (.32, .4, .33), 1); k.box(c2, (0, 2.98, .06), (.08, .16, .07), b=.02); [k.box(0x3a2c20, (s * .12, 3.14, .02), (.11, .045, .05), b=0) for s in (1, -1)]; [k.box(q, (s * .38, 3.4 - i * .16, -.33), (.18, .15, .42), b=.02) for i, q in enumerate((GOLD, BLAU, GOLD, BLAU, GOLD)) for s in (1, -1)]; k.cyl(0xe9dcc0, (0, 3.42, -.33), .27, .7, 10, .62); k.ball(0xe9dcc0, (0, 4.15, -.33), .16, 1); k.cyl(BLAU, (0, 2.45, .02), .06, .4, 6, .8); geroell(k, [(.9, .05, 1.1, .2), (-1.1, .05, .9, .2)], KALK, 4)
def ptomb(k):                                                           # Grabtempel, 4,5 × 4,5, eroberbar: Treppe hinab, Säulen, Falkenwächter, goldener Schein aus der Kammer
    k.ao = 1.1; R = k.R; k.box(KALK[2], (0, -.25, -.2), (4.2, .42, 3.8), b=.05); k.box(tint(KALK[2], .92), (0, .1, -.75), (3.5, 1.9, 2.2), b=.03)
    for s, w, z in ((0, 3.5, .35), (1, 2.2, 1.75), (-1, 2.2, 1.75), (2, 3.5, 1.1)):
        with k.at((0, 0, -.75), s * PI / 2 if s != 2 else PI): courses(k, -w / 2, w / 2, 1.9, .1, 1.1 if s in (0, 2) else 1.75, KALK, (lambda x: .0 if abs(x) < .55 else 9) if s == 0 else None, .32, .5, .85)
    k.box(KALK[1], (0, 2.0, -.75), (3.8, .3, 2.5), b=.05); [k.box((BLAU, GOLD, ROT)[i % 3], (-1.7 + i * .2, 2.04, .52), (.12, .22, .04), b=0) for i in range(18)]; k.box(KALK[3], (0, 2.3, -.75), (2.9, .5, 1.9), b=.05); k.cone(GOLD, (0, 2.8, -.75), 1.25, .9, 4, (0, PI / 4, 0))
    k.box(0x1d1511, (0, .1, .38), (1.0, 1.5, .08), b=0); k.box(0xffc65a, (0, .15, .43), (.62, 1.1, .02), b=0, m='g'); [k.box(KALK[1], (s * .62, .1, .5), (.26, 1.62, .3), b=.03) for s in (1, -1)]; k.box(KALK[1], (0, 1.7, .5), (1.7, .28, .4), b=.04); k.ball(GOLD, (0, 1.85, .7), .13, 1); [k.add([(s * .12, 1.76, .71), (s * .8, 1.78, .71), (s * .75, 1.93, .71), (s * .12, 1.93, .71)], [(0, 1, 2, 3), (3, 2, 1, 0)], BLAU) for s in (1, -1)]
    [saeule(k, (s * 1.3, .15, .85), 1.9, .2) for s in (1, -1)]; k.box(KALK[1], (0, 2.0, .85), (3.1, .2, .5), b=.03); steps(k, (0, -.02, 1.05), 1.5, 3, KALK[1], 0, .26, .1)
    for s in (1, -1):                                                   # Falken auf Sockeln
        with k.at((s * 1.55, .1, 1.72)): k.box(KALK[2], (0, 0, 0), (.62, .5, .62), b=.03); k.ball(0x4a4038, (0, .85, 0), (.2, .38, .22), 1, 0, (.2, 0, 0)); k.ball(0x4a4038, (0, 1.24, .06), (.15, .16, .17), 1); k.cone(GOLD, (0, 1.22, .2), .05, .14, 5, (PI / 2 + .4, 0, 0)); [k.box(GOLD, (q * .17, .72, -.02), (.05, .44, .26), (.2, 0, 0), b=.01) for q in (1, -1)]; k.cyl(GOLD, (0, 1.38, .04), .1, .12, 8, 1.15); [k.ball(0xffcf6a, (q * .08, 1.28, .17), .025, 0, m='g') for q in (1, -1)]
    [kp_fackel(k, (s * .95, .15, 1.5)) for s in (1, -1)]
# ---------- Schiffsfriedhof ----------
def rumpf(k, L, B, H, loch=(), deck=True, weg=0., n=8, z0=-1., z1=1., c=SCHIFF, streif=None):
    """Schiffsrumpf in Plankengängen entlang z, Heck bei −z. loch(i, j, s) = Planke fehlt, z0/z1 = nur ein Stück davon"""
    R = k.R; m = 12; S = [(-1, .62, .55), (-.86, .8, .28), (-.6, .95, .08), (-.25, 1, 0), (.15, .97, 0), (.5, .8, .1), (.78, .48, .3), (.94, .18, .55), (1, .02, .7)]; at = lambda z: next(((a[1] + (b[1] - a[1]) * (z - a[0]) / (b[0] - a[0]), a[2] + (b[2] - a[2]) * (z - a[0]) / (b[0] - a[0])) for a, b in zip(S, S[1:]) if z <= b[0] + 1e-6)); P = lambda z, u, s, o=0: ((lambda w, y: (s * (B / 2 * w * min(1, (.25 + .95 * math.sin(min(1, u * 1.15) * PI / 2))) + o), H * (y * (1 - u) + u * (1 + .35 * max(0, abs(z) - .45) ** 1.3)), z * L / 2))(*at(z)))
    Z = [z0 + (z1 - z0) * i / m for i in range(m + 1)]
    for i in range(m):
        for j in range(n):
            for s in (1, -1):
                if (loch and loch(i, j, s)) or R() < weg * (.4 + j / n): continue
                a = [P(Z[i], j / n, s), P(Z[i + 1], j / n, s), P(Z[i + 1], (j + 1) / n, s, .02), P(Z[i], (j + 1) / n, s, .02)]; k.add(a, [(0, 1, 2, 3), (3, 2, 1, 0)], streif if streif and j == n - 2 else mix(pal(k, c), KELP, .35 * max(0, 1 - j / 2.5)), jit=.12)
    for i in range(1, m):                                               # Spanten
        for s in (1, -1): k.tube(SCHIFF[2], [P(Z[i], u, s, -.05) for u in (0, .3, .6, 1.0)], .05 * (1 + B * .12), 5)
    k.beam(SCHIFF[2], (0, H * at(Z[0])[1] - .06, Z[0] * L / 2), (0, -.06, -.2 * L), .14, .2, 0); k.beam(SCHIFF[2], (0, -.06, -.2 * L), (0, -.06, .15 * L), .14, .2, 0); z1 > .9 and k.tube(SCHIFF[2], [(0, -.06, .15 * L), (0, .1 * H, .3 * L), (0, .5 * H, .46 * L), (0, 1.35 * H, .53 * L)], [.1, .1, .1, .08], 6)
    if deck: [k.box(mix(pal(k, c), WASH, .4), (0, H * .78, (Z[i] + Z[i + 1]) / 2 * L / 2), (B * at((Z[i] + Z[i + 1]) / 2)[0] * .96, .05, (z1 - z0) * L / 2 / m - .015), b=0) for i in range(m) if R() > weg * 1.4 and at((Z[i] + Z[i + 1]) / 2)[0] > .25]
    [k.tube(SCHIFF[3], [P(Z[i], 1, s, .05) for i in range(0, m + 1, 2)], .055, 5) for s in (1, -1) if weg < .35]; return P
def segelfetzen(k, a, b, l, c=0xc9bda2):
    n = 6
    for i in range(n): u, v = i / n, (i + 1) / n; p = lambda t: tuple(a[q] + (b[q] - a[q]) * t for q in range(3)); A, B = p(u), p(v); d, e = l * k.R(.35, 1), l * k.R(.35, 1); w = .18; k.add([A, B, (B[0], B[1] - e, B[2] + w), (A[0], A[1] - d, A[2] + w)], [(0, 1, 2, 3), (3, 2, 1, 0)], tint(c, k.R(.8, 1.05)))
def kw_schiff(v):
    def f(k):                                                           # Gestrandeter Dreimaster, 9,5 lang, liegt schief auf dem Riff
        k.ao = 1.2; R = k.R; L, B, H = (9.6, 3.0, 2.2) if v == 0 else (8.4, 2.7, 1.9)
        with k.at((0, -.75, 0), 0, 1, -.05, (.24, -.3)[v]):
            rumpf(k, L, B, H, (lambda i, j, s: s == (1, -1)[v] and i in (4, 5, 6) and 2 < j < 6), True, .07, 9, streif=(0x7a3a30, 0x35566b)[v])
            with k.at((0, H * .92, -L * .36)):                           # Achterdeck mit Heckfenstern
                k.box(SCHIFF[1], (0, 0, 0), (B * .8, .8, L * .2), b=.04); [k.box(GLUT if i == 1 and v == 0 else 0x232a30, (-B * .27 + i * B * .27, .3, -L * .1 - .02), (B * .17, .3, .04), b=0, m='g' if i == 1 and v == 0 else 'v') for i in range(3)]; [k.box(GOLD if i % 2 else SCHIFF[3], (-B * .4 + i * B * .1, .66, -L * .1 - .03), (B * .06, .1, .05), b=0) for i in range(9)]; k.box(SCHIFF[3], (0, .8, 0), (B * .86, .06, L * .22), b=.02); [k.rod(SCHIFF[3], (s * B * .4, .8, z), (s * B * .4, 1.1, z), .03, 4) for s in (1, -1) for z in (-L * .1, -L * .03, L * .04, L * .1)]; [k.rod(SCHIFF[3], (s * B * .4, 1.1, -L * .1), (s * B * .4, 1.1, L * .1), .035, 4) for s in (1, -1)]; lampe(k, (0, 1.05, -L * .1))
            for z, h, br in ((-L * .2, 3.6, 0), (L * .06, 4.6, 1), (L * .28, 2.2, 2)):    # Masten: einer gebrochen
                k.rod(SCHIFF[1], (0, .3, z), (0, H + h, z), .13, 8, .6); br < 2 and [(k.rod(SCHIFF[3], (-w, H + y, z + .12), (w, H + y + R(-.2, .2), z + .12), .06, 6), segelfetzen(k, (-w * .9, H + y, z + .12), (w * .9, H + y, z + .12), 1.1)) for w, y in ((1.5, h * .55), (1.05, h * .88))]; br < 2 and [k.rod(ROPE, (s * B * .48, H * 1.0, z + o), (0, H + h * .85, z), .014, 3) for s in (1, -1) for o in (-.4, 0, .4)]; br < 2 and [k.rod(ROPE, (-B * .48 * (1 - u), H + h * .85 * u, z - .4 * (1 - u)), (-B * .48 * (1 - u), H + h * .85 * u, z + .4 * (1 - u)), .01, 3) for u in (.2, .35, .5, .65)]
                if br == 2: k.rod(SCHIFF[1], (0, H + 2.1, z), (B * .9, H * .9, z + .8), .11, 7, .6); [k.cone(0xc9a06a, (0, H + 2.1, z), .06, .4, 4, (R(-.3, .3), 0, R(-.3, .3))) for _ in range(4)]; segelfetzen(k, (.3, H + 1.9, z + .1), (B * .8, H * 1.05, z + .7), .9)
            k.rod(SCHIFF[1], (0, H * 1.2, L * .5), (0, H * 1.75, L * .66), .09, 7, .5); k.cyl(SCHIFF[3], (0, H + 4.6 * .72, L * .06), .32, .3, 10, 1.15)
            with k.at((0, H * 1.02, L * .545), 0, 1, -.35): k.ball(0xd9c08a, (0, .15, 0), (.12, .15, .12), 1); k.cyl(0xd9c08a, (0, -.3, -.02), .13, .4, 8, .8); [k.rod(0xd9c08a, (s * .1, 0, 0), (s * .2, -.25, .14), .035, 5) for s in (1, -1)]      # Galionsfigur
        [k.rock(mix(pal(k, FELS), KELP, .3), (R(-1.6, 1.6), -.9, R(-3.6, 3.6)), R(.4, .75), 11) for _ in range(9)]; [k.box(pal(k, SCHIFF), (R(-2.2, 2.2), -.42, R(-4, 4)), (R(.5, 1.2), .05, .14), (0, R(0, 3), 0), b=0) for _ in range(9)]; [k.blob(mix(KELP, 0x6f7a3c, R()), (R(-1.5, 1.5), -.4, R(-3.5, 3.5)), (.36, .08, .26), 1, .2) for _ in range(8)]
    return f
def kw_rumpf(k):                                                        # Halber Rumpf am Strand, 4,5 × 6: Spanten ragen aus dem Sand, Ladung liegt verstreut
    k.ao = .9; R = k.R
    with k.at((0, -.35, 0), 0, 1, .04, .2): rumpf(k, 9.5, 3.1, 1.8, (lambda i, j, s: j > 5 - abs(i - 6) * .6 and s > 0), False, .24, 8, -.62, .62)
    for i in range(7): s = 1 if i % 2 else -1; z = -2.4 + i * .75; k.tube(SCHIFF[2], [(s * .4, -.2, z), (s * 1.35, .5, z), (s * 1.62, 1.5, z + .1), (s * 1.45, 2.1 + R(-.4, .2), z + .15)], [.1, .1, .08, .04], 6)
    crate(k, (.3, 0, .5), .5, .3); crate(k, (-.35, 0, 1.2), .42, .8); barrel(k, (.7, 0, 1.5), 1.); barrel(k, (-.2, .1, -.8), 1.); [k.ball(GOLD, (R(-.3, .5), .52, .5 + R(-.2, .2)), .035, 0) for _ in range(9)]; [k.blob(mix(0xd9c79a, 0xc9b482, R()), (R(-1.9, 1.9), -.06, R(-2.8, 2.8)), (.6, .14, .5), 1, .16) for _ in range(11)]; [k.box(pal(k, SCHIFF), (R(-1.8, 1.8), .03, R(-2.7, 2.7)), (R(.5, 1.1), .05, .13), (0, R(0, 3), R(-.1, .1)), b=0) for _ in range(9)]; k.rod(SCHIFF[1], (-1.7, .1, -1.6), (1.5, .35, 2.6), .11, 7, .6); segelfetzen(k, (-1.2, .3, -1.0), (.4, .4, 1.0), .4)
def kw_huette(k):                                                       # Strandräuberhütte, 4,5 × 3: umgedrehter Rumpf als Dach, Netze, Laterne
    k.ao = .8; R = k.R; [k.beam(pal(k, SCHIFF), (sx * 1.5, -.1, sz * .75), (sx * 1.5, 1.05, sz * .75), .14, .14) for sx in (1, -1) for sz in (1, -1)]; [k.box(pal(k, SCHIFF), (-1.5 + i * .25, 0, s * .74), (.24, 1.0 + R(-.05, .08), .06), b=.01) for i in range(13) for s in (1, -1) if not (s == 1 and i in (5, 6, 7))]; [k.box(pal(k, SCHIFF), (s * 1.52, 0, -.62 + i * .25), (.06, 1.02, .24), b=.01) for i in range(6) for s in (1, -1)]; k.box(0x14100e, (-.02, 0, .6), (.72, .95, .04), b=0)
    with k.at((0, 2.25, 0), PI / 2, 1, 0, PI): rumpf(k, 4.4, 2.2, 1.3, None, False, .02, 7, streif=0x4f7f8c)
    k.rod(WOOD, (1.95, 0, .9), (1.95, 1.9, .9), .05, 6); k.rod(WOOD, (1.95, 1.8, .9), (1.6, 1.8, .9), .03, 4); lampe(k, (1.62, 1.5, .9)); k.rod(WOOD, (-2.0, 0, 1.1), (-2.0, 1.3, 1.1), .045, 5); k.rod(WOOD, (-.7, 0, 1.2), (-.7, 1.3, 1.2), .045, 5); [k.rod(0xb9a27a, (-2.0 + i * .16, 1.25 - .18 * math.sin(i / 8 * PI), 1.1 + i * .012), (-1.9 + i * .14, .25, 1.2), .008, 3) for i in range(9)]; [k.rod(0xb9a27a, (-2.0, y, 1.12), (-.7, y - .05, 1.2), .008, 3) for y in (1.05, .8, .55, .35)]; barrel(k, (1.2, 0, 1.1), .9); crate(k, (.75, 0, 1.15), .32, .4); k.cyl(IRON, (.0, .02, 1.3), .2, .05, 10); fire(k, (0, .04, 1.3), .4)
def kw_anker(k):                                                        # Großer rostiger Anker im Sand
    k.ao = .4; c = 0x7a4a34
    with k.at((0, -.15, 0), .4, 1, 0, .3): k.rod(c, (0, 0, 0), (0, 1.75, 0), .085, 8, .8); k.tube(c, [(math.sin(a) * .72, .72 - math.cos(a) * .72, 0) for a in (-1.35, -.9, -.45, 0, .45, .9, 1.35)], [.05, .08, .1, .11, .1, .08, .05], 7); [k.add([(s * .7, .55, -.16), (s * .7, .55, .16), (s * .8, .95, 0)], [(0, 1, 2), (2, 1, 0)], c) for s in (1, -1)]; k.beam(SCHIFF[1], (0, 1.45, -.6), (0, 1.45, .6), .11, .11); k.tube(c, [(math.sin(a) * .16, 1.92 + math.cos(a) * .16, 0) for a in [i / 10 * TAU for i in range(11)]], .035, 5)
    [k.tube(IRON, [(x + math.sin(a) * .1, .05 + (.05 if i % 2 else 0), z + math.cos(a) * .07) for a in [j / 6 * TAU for j in range(7)]], .022, 4) for i, (x, z) in enumerate(((.4, .2), (.52, .32), (.6, .47), (.55, .62)))]; k.blob(KELP, (-.3, .0, .3), (.3, .07, .2), 1, .2)
def plight(k):                                                          # Alter Leuchtturm, 4,5 × 4,5, eroberbar, 9 hoch: Bruchstein, abgeblätterte Streifen, Wendelsteg, Feuer hinter Glas
    k.ao = 1.3; R = k.R; [k.rock(pal(k, FELS), (math.sin(a) * 1.75, -.25, math.cos(a) * 1.75), (.55, R(.5, .9), .5), 12) for a in (.7, 1.5, 2.3, 3.1, 3.9, 4.7, 5.5)]; k.cyl(pal(k, FELS), (0, -.2, 0), 1.75, .55, 16, .95); L1, L2 = (0xe6dfd0, 0xd6cdbb, 0xefe9dc), (0xa8432f, 0x94402f, 0xb9583f)
    for i in range(5): y = .3 + i * 1.3; r = 1.35 - i * .13; rund(k, r, 1.3, L1 if i % 2 == 0 else L2, y, None, .33, .5, .07, .13); k.cyl(tint(FELS[1], .95), (0, y, 0), r - .1, 1.32, 16, .92)
    [fenster(k, (math.sin(a) * r, y, math.cos(a) * r), .2, .44, a, GLUT if i % 2 else DUNKEL, KALK[2]) for i, (a, y, r) in enumerate(((0, 2.6, 1.17), (1.6, 3.9, 1.04), (3.4, 2.9, 1.14), (0, 5.2, .9), (4.6, 4.8, .95)))]; door(k, (0, .35, 1.36), 0, .5, .85, 'plank', WOOD2); steps(k, (0, -.05, 1.5), .9, 4, KALK[2], 0, .18, .1)
    for i in range(22): a = 1.0 + i * .27; y = .45 + i * .19; r = 1.38 - y * .1; k.box(pal(k, SCHIFF), (math.sin(a) * (r + .2), y, math.cos(a) * (r + .2)), (.3, .05, .46), (0, a, 0), b=0); i % 2 == 0 and k.rod(SCHIFF[2], (math.sin(a) * (r + .4), y, math.cos(a) * (r + .4)), (math.sin(a) * (r + .4), y + .45, math.cos(a) * (r + .4)), .02, 4)
    with k.at((0, 6.8, 0)):
        k.cyl(KALK[2], (0, -.1, 0), .85, .2, 16, 1.25); k.cyl(SCHIFF[1], (0, .1, 0), 1.12, .06, 16); [k.rod(IRON, (x, .15, z), (x, .55, z), .022, 4) for x, _, z in ring_(14, 1.05, 0)]; k.tube(IRON, [*ring_(14, 1.05, .55), ring_(14, 1.05, .55)[0]], .025, 4); k.cyl(IRON, (0, .12, 0), .5, .2, 12); [k.rod(IRON, (x, .3, z), (x, 1.3, z), .028, 4) for x, _, z in ring_(8, .56, 0)]; k.cyl(0xffd27a, (0, .35, 0), .3, .85, 10, .9, m='g'); [k.cyl(BRONZE, (0, .45 + j * .22, 0), .34, .035, 10) for j in range(4)]; k.cyl(IRON, (0, 1.28, 0), .68, .08, 12); k.cone(VERDI, (0, 1.34, 0), .74, .62, 12); k.ball(GOLD, (0, 2.0, 0), .09, 1); k.rod(IRON, (0, 2, 0), (0, 2.5, 0), .02, 4)
    boot(k, (1.75, .05, 1.35), .7, .75, .25); [k.rod(ROPE, (1.05, .2, 1.3), (1.5, .2, 1.5), .02, 4)]; barrel(k, (-1.4, .15, 1.45), .85); vine(k, (.9, 2.2, -.8), 1.6, 2.3, 8)
# ---------- Räuberkönig ----------
def spitzpfahl(k, x, h, r=.13, z=0., c=None): c = c or pal(k, PFAHL); k.cyl(c, (x, -.3, z), r, h + .3, 7, .95, jit=.05); k.cone(tint(0xc9a06a, k.R(.85, 1.05)), (x, h - .01, z), r * .95, r * 2.6, 7)
def kb_wall(v):
    def f(k):                                                           # Palisade, 1,58 lang entlang x, Außenseite +z: spitze Pfähle, Wehrgang innen, Schädel und Spieße außen
        k.ao = .7; R = k.R; [spitzpfahl(k, -.68 + i * .226, 2.15 + R(-.14, .2), .122, R(-.02, .02)) for i in range(7)]; [k.rod(ROPE, (-.79, y, s * .13), (.79, y + R(-.03, .03), s * .13), .03, 5) for y in (.75, 1.65) for s in (1, -1)]; k.beam(pal(k, PFAHL), (-.79, .72, -.17), (.79, .72, -.17), .1, .1)
        [k.box(pal(k, PFAHL), (-.66 + i * .22, 1.2, -.5), (.2, .06, .62), (0, R(-.04, .04), 0), b=.01) for i in range(7)]; k.beam(pal(k, PFAHL), (0, -.2, -.76), (0, 1.2, -.76), .11, .11); k.beam(pal(k, PFAHL), (0, .5, -.74), (0, 1.15, -.2), .08, .08)
        [k.rod(pal(k, PFAHL), (x, .02, .25), (x + R(-.05, .05), .75, .82), .045, 5) for x in (-.5, 0, .5)]; [k.cone(0xc9a06a, (x, .73, .8), .05, .18, 5, (.65, 0, 0)) for x in (-.5, 0, .5)]
        if v == 1: k.ball(BEIN[0], (.11, 2.55, 0), (.11, .13, .12), 1); [k.ball(DUNKEL, (.11 + s * .045, 2.56, .1), .03, 0) for s in (1, -1)]; k.cyl(BEIN[1], (-.35, 1.35, .17), .3, .06, 10, 1, (PI / 2, 0, 0)); k.cyl(0x7c2f24, (-.35, 1.35, .2), .25, .06, 10, 1, (PI / 2, 0, 0)); k.ball(IRON, (-.35, 1.35, .28), .07, 0)
        if v == 2: k.add([(-.5, 1.75, .17), (.35, 1.75, .17), (.3, .95, .2), (-.05, 1.1, .2), (-.42, .9, .2)], [(0, 4, 3, 2, 1), (0, 1, 2, 3, 4)], 0x8d2f26); k.ball(BEIN[0], (-.08, 1.42, .2), (.12, .14, .04), 1); [k.rod(BEIN[0], (-.26 * s - .08, 1.2, .205), (.2 * s - .08, 1.32, .205), .02, 4) for s in (1, -1)]
    return f
def kb_tor(k):                                                          # Tor, lichte Weite 5,2 entlang x, Außenseite +z: zwei Pfostentürme, Querbalken mit Schädeln und Bannern
    k.ao = 1.; R = k.R
    for s in (1, -1):
        with k.at((s * 3.05, 0, 0)):
            [k.beam(pal(k, PFAHL), (x, -.3, z), (x * .9, 3.4, z * .9), .2, .2) for x in (-.36, .36) for z in (-.36, .36)]; [spitzpfahl(k, x, 1.9 + R(-.1, .15), .12, .38) for x in (-.24, 0, .24)]; [k.box(pal(k, PFAHL), (-.42 + i * .21, 2.35, 0), (.2, .06, 1.0), b=.01) for i in range(5)]; [k.box(pal(k, PFAHL), (0, 2.42, z), (1.0, .5, .06), b=.01) for z in (-.48, .48)]; k.box(pal(k, PFAHL), (s * .48, 2.42, 0), (.06, .5, .95), b=.01); broof(k, 'thatch', (0, 3.35, 0), 1.05, 1.05, .6, 1.2, .2); standard(k, (s * .1, 3.8, 0), 1.0, .4, .5, WOOD, 0x8d2f26) if False else fahne(k, (0, 3.9, 0), .75, -s, 0x8d2f26, 0x3a2a20)
            fire(k, (-s * .35, 1.45, .75), .5); k.rod(IRON, (-s * .35, 1.0, .5), (-s * .35, 1.45, .75), .03, 4)
    k.tube(pal(k, PFAHL), [(-3.1, 3.0, 0), (0, 3.25, 0), (3.1, 3.0, 0)], .15, 8); [k.rod(ROPE, (x, 3.15, 0), (x, 2.75, 0), .015, 3) for x in (-1.5, -.6, .6, 1.5)]
    with k.at((0, 3.25, .1)): k.ball(BEIN[0], (0, .28, 0), (.24, .26, .34), 1); k.box(BEIN[1], (0, -.02, .16), (.2, .2, .3), b=.05); [k.tube(BEIN[0], [(q * .18, .36, 0), (q * .55, .5, .05), (q * .8, .85, .12)], [.08, .06, .015], 6) for q in (1, -1)]; [k.ball(DUNKEL, (q * .1, .28, .28), .055, 0) for q in (1, -1)]
    [(k.ball(BEIN[0], (x, 2.66, 0), (.1, .12, .11), 1), [k.ball(DUNKEL, (x + q * .04, 2.67, .09), .026, 0) for q in (1, -1)]) for x in (-1.5, -.6, .6, 1.5)]
    for s in (1, -1):                                                   # aufgeschlagene Torflügel
        with k.at((s * 2.62, 0, -.3), s * 1.35): [k.box(pal(k, PFAHL), (-s * (.12 + i * .22), .1, 0), (.2, 2.1 + R(-.1, .1), .09), b=.015) for i in range(6)]; [k.box(IRON, (-s * .65, y, .06), (1.3, .08, .03), b=0) for y in (.5, 1.7)]
def kb_turm(k):                                                         # Eckturm, 3,3 im Durchmesser: Pfahlring, Wehrplatte mit Schießscharten, Dach aus Fellen
    k.ao = 1.; R = k.R; [spitzpfahl(k, x, 2.7 + R(-.15, .15), .15, z) for x, _, z in ring_(20, 1.2, 0)]; [k.tube(ROPE, [*ring_(20, 1.35, y), ring_(20, 1.35, y)[0]], .035, 5) for y in (.7, 1.9)]; k.cyl(PFAHL[1], (0, 2.35, 0), 1.15, .1, 14); [k.beam(pal(k, PFAHL), (x, 2.4, z), (x * .8, 4.0, z * .8), .11, .11) for x, _, z in ring_(6, .98, 0, .3)]
    n = 10
    for i in range(n): a, b = i / n * TAU, (i + 1) / n * TAU; k.add([(0, 4.95, 0), (math.sin(a) * 1.35, 3.85 - .1 * (i % 2), math.cos(a) * 1.35), (math.sin(b) * 1.35, 3.85 - .1 * ((i + 1) % 2), math.cos(b) * 1.35)], [(0, 1, 2), (2, 1, 0)], (0x7a5a3e, 0x93704e, 0x6a4c34)[i % 3], jit=.08)
    k.rod(WOOD, (0, 4.6, 0), (0, 5.9, 0), .045, 6); fahne(k, (0, 5.0, 0), .9, 1, 0x8d2f26, 0x3a2a20); fire(k, (0, 2.45, .0), .6); [k.cyl(BEIN[1], (math.sin(a) * 1.38, 1.3, math.cos(a) * 1.38), .27, .07, 10, 1, (PI / 2, 0, 0) if a == 0 else (PI / 2, 0, -a)) for a in (0,)]
def zelt(k, p, w, d, h, ry=0, c=0x9a7a54, c2=0x7a5c3c):
    with k.at(p, ry):
        for s in (1, -1): [k.add([(0, h, z0), (0, h, z1), (s * w * .28, h * .42, z1), (s * w * .28, h * .42, z0), (s * w / 2, 0, z1), (s * w / 2, 0, z0)], [(0, 1, 2, 3), (3, 2, 4, 5), (3, 2, 1, 0), (5, 4, 2, 3)], mix(c, c2, k.R()), jit=.08) for z0, z1 in ((-d / 2, -d / 6), (-d / 6, d / 6), (d / 6, d / 2))]; k.add([(0, h, d / 2), (s * w / 2, 0, d / 2), (s * .15, 0, d / 2 + .05)], [(0, 1, 2), (2, 1, 0)], tint(c2, .85)); k.rod(WOOD, (s * .12, h + .25, d / 2), (-s * w * .1, h - .3, d / 2), .025, 4)
        k.add([(0, h, -d / 2), (w / 2, 0, -d / 2), (-w / 2, 0, -d / 2)], [(0, 1, 2), (2, 1, 0)], c2); k.rod(WOOD, (0, h, -d / 2 - .1), (0, h, d / 2 + .15), .03, 5)
def kb_zelt(k):                                                         # Lager, 3 × 3: zwei Zelte, Beute, Waffenständer
    k.ao = .7; zelt(k, (-.45, 0, -.35), 1.5, 1.7, 1.25, .2); zelt(k, (.85, 0, .55), 1.0, 1.2, .9, -.9, 0x8a4a38, 0x6a382c); crate(k, (.6, 0, -.85), .42, .3); barrel(k, (1.1, 0, -.6), .85); rackw(k, (-.75, 0, 1.0), .3); [k.ball(GOLD, (.6 + k.R(-.15, .15), .45, -.85 + k.R(-.15, .15)), .035, 0) for _ in range(8)]; k.box(0x7a5a3e, (-.4, .01, .8), (.9, .02, .6), (0, .3, 0), b=0)
def kb_feuer(k):                                                        # Lagerfeuer mit Bratspieß, 3 × 3
    k.ao = .5; [k.rock(pal(k, FELS), (x, -.06, z), .14, 8) for x, _, z in ring_(10, .5, 0)]; [k.rod(pal(k, PFAHL), (x, .02, z), (-x * .2, .3, -z * .2), .06, 6) for x, _, z in ring_(6, .36, 0)]; fire(k, (0, .08, 0), 1.); [k.rod(WOOD2, (s * .8, 0, 0), (s * .8, 1.0, 0), .04, 5) for s in (1, -1)]; k.rod(IRON, (-.95, .95, 0), (.95, .95, 0), .025, 5); k.ball(0x9a5a34, (0, .95, 0), (.36, .16, .17), 1); [k.rod(0x9a5a34, (s * .25, .95, .08), (s * .38, .8, .16), .04, 4) for s in (1, -1)]
    for a in (.8, 2.4, 3.9, 5.4): k.cyl(pal(k, PFAHL), (math.sin(a) * 1.15, .12, math.cos(a) * 1.15), .13, .75, 8, 1, (0, a, -PI / 2)) if a > 3 else k.cyl(pal(k, PFAHL), (math.sin(a) * 1.15, 0, math.cos(a) * 1.15), .2, .3, 9)
    barrel(k, (1.15, 0, -.2), .7)
def kb_kaefig(k): k.ao = .4; k.rod(pal(k, PFAHL), (0, -.2, 0), (0, 2.3, 0), .08, 6); k.rod(pal(k, PFAHL), (0, 2.2, 0), (.62, 2.3, 0), .06, 5); k.rod(IRON, (.55, 2.28, 0), (.55, 1.95, 0), .015, 4); [k.tube(IRON, [(.55, 1.95, 0), (.55 + x, 1.75, z), (.55 + x, 1.15, z), (.55 + x * .6, 1.0, z * .6)], .016, 4) for x, _, z in ring_(8, .24, 0)]; [k.tube(IRON, [(.55 + x, y, z) for x, _, z in [*ring_(8, .24, 0), ring_(8, .24, 0)[0]]], .016, 4) for y in (1.2, 1.7)]; k.ball(BEIN[0], (.55, 1.5, 0), (.09, .11, .1), 1); [k.rod(BEIN[1], (.55 + s * .03, 1.4, 0), (.55 + s * .08, 1.05, .05), .02, 4) for s in (1, -1)]; k.ball(DUNKEL, (.58, 1.5, .09), .02, 0)
def kb_hof(k):                                                          # Geplünderter Hof, 4,5 × 3: halb verbrannt, Dach eingestürzt, umgekippter Wagen
    k.ao = .8; R = k.R; k.box(pal(k, GRAN), (-.5, -.3, -.1), (2.7, .45, 2.0), b=.03); frame(k, (-1.15, .15, -.1), 1.35, .95, 1.85, 0xb9a47e, DARK, 2, True, 0, True); broof(k, 'thatch', (-1.15, 1.1, -.1), 1.35, 1.85, .85, 1.4, .18); door(k, (-1.15, .15, .85), 0, .38, .7)
    [k.beam(0x2b2420, (x, .1, z), (x + R(-.08, .08), h, z), .13, .13) for x, z, h in ((-.3, .8, 1.0), (.25, .8, .6), (.8, .8, 1.15), (.8, -.95, .8), (.25, -.95, 1.2), (-.3, -.95, 1.0))]; k.beam(0x2b2420, (-.4, 1.0, .8), (.9, .5, .7), .1, .1); [k.beam(0x352c26, (R(-.3, .3), .2, R(-.8, .6)), (R(.3, 1), .3 + R(0, .5), R(-.8, .6)), .09, .09) for _ in range(6)]; k.box(0x3a322c, (.25, .1, -.1), (1.1, .08, 1.7), b=0); [k.blob(0x4a423c, (R(-.2, .8), .15, R(-.7, .6)), (.26, .1, .22), 1, .2) for _ in range(6)]
    with k.at((1.55, .35, .75), .5, 1, 0, 1.0): k.box(WOOD2, (0, 0, 0), (.7, .1, 1.1), b=.01); [k.box(WOOD, (s * .35, .1, 0), (.05, .26, 1.1), b=.01) for s in (1, -1)]; [k.cyl(WOOD, (s * .42, -.05, .3), .3, .06, 12, 1, (0, 0, -s * PI / 2)) for s in (1, -1)]
    [k.box(0xd9b95a, (R(.9, 1.9), .02, R(-.6, 1.3)), (R(.1, .3), .03, .05), (0, R(0, 3), 0), b=0) for _ in range(14)]; rail(k, (1.0, 0, -1.2), (2.0, 0, -1.2)); k.rod(WOOD, (1.9, 0, -.6), (1.9, 1.5, -.6), .04, 5); fahne(k, (1.9, .7, -.6), .8, -1, 0x8d2f26, 0x3a2a20)
def kb_ausguck(k):                                                      # Ausguck, 3 × 3: Plattform im toten Baum mit Strickleiter
    k.ao = .7; R = k.R; k.tube(0x7a6a58, [(0, -.2, 0), (.1, 1.3, .05), (-.05, 2.6, 0), (.15, 3.9, -.1)], [.34, .26, .2, .08], 9); [k.tube(0x7a6a58, [(0, y, 0), (math.sin(a) * L * .6, y + .4, math.cos(a) * L * .6), (math.sin(a) * L, y + .9, math.cos(a) * L)], [.13, .08, .02], 5) for a, y, L in ((.5, 2.7, 1.2), (2.6, 3.0, 1.0), (4.3, 2.2, 1.3), (5.6, 3.3, .8))]; [k.box(pal(k, PFAHL), (-.62 + i * .21, 2.25, 0), (.2, .06, 1.35), b=.01) for i in range(7)]; [k.beam(pal(k, PFAHL), (s * .55, 2.22, z), (s * .1, 1.4, z * .2), .08, .08) for s in (1, -1) for z in (.5, -.5)]; [k.rod(pal(k, PFAHL), (x, 2.28, z), (x, 2.75, z), .03, 4) for x in (-.65, .65) for z in (-.62, 0, .62)]; [k.rod(ROPE, (s * .65, 2.72, -.62), (s * .65, 2.72, .62), .02, 4) for s in (1, -1)]; [k.rod(ROPE, (s * .13, 2.25, .72), (s * .15, .05, .95), .018, 4) for s in (1, -1)]; [k.rod(WOOD2, (-.14, y, .95 - y * .1), (.14, y, .95 - y * .1), .022, 4) for y in (.3, .6, .9, 1.2, 1.5, 1.8, 2.05)]; fahne(k, (.45, 2.3, -.5), 1.3, 1, 0x8d2f26, 0x3a2a20); crate(k, (.9, 0, -.7), .4, .4); [k.tube(0x7a6a58, [(0, .1, 0), (math.sin(a) * .55, .05, math.cos(a) * .55), (math.sin(a) * .9, -.1, math.cos(a) * .9)], [.2, .1, .03], 5) for a in (.2, 1.6, 3.2, 4.8)]
def pking(k):                                                           # Halle des Räuberkönigs, 4,5 × 4,5, eroberbar: Langhaus mit Drachenbalken, Thron, Schatzhaufen
    k.ao = 1.2; R = k.R; k.box(pal(k, FELS), (0, -.3, -.5), (3.9, .55, 3.0), b=.05); [k.box(pal(k, PFAHL), (-1.75 + i * .27, .2, -.5), (.25, .06, 2.9), b=.01) for i in range(14)]
    for s in (1, -1): [spitzpfahl(k, 0, 1.5, .14, 0) if False else k.cyl(pal(k, PFAHL), (s * 1.7, .25, -1.75 + i * .28), .14, 1.3, 7, .95) for i in range(9)]; [k.beam(pal(k, PFAHL), (s * 1.75, .2, z), (s * 1.75, 1.75, z), .22, .22) for z in (-1.85, .75)]; k.beam(pal(k, PFAHL), (s * 1.75, 1.6, -2.0), (s * 1.75, 1.6, .95), .2, .2)
    [k.cyl(pal(k, PFAHL), (-1.5 + i * .27, .25, -1.85), .135, 1.3 + .95 * (1 - abs(i - 5.5) / 6), 7, .95) for i in range(12)]; broof(k, 'thatch', (0, 1.62, -.55), 3.6, 2.9, 1.5, 1.6, .22, PI / 2 if False else 0)
    for s in (1, -1): k.beam(PFAHL[2], (s * 2.0, 1.45, 1.05), (-s * .35, 3.55, 1.05), .16, .12); k.tube(0x7c2f24, [(-s * .3, 3.5, 1.05), (-s * .6, 3.85, 1.1), (-s * .55, 4.15, 1.25), (-s * .85, 4.2, 1.45)], [.11, .1, .09, .04], 6); k.ball(GOLD, (-s * .62, 4.18, 1.35), .04, 0)
    with k.at((0, .25, .62)):                                           # Thron unter dem Vordach
        k.box(PFAHL[2], (0, 0, 0), (.95, .5, .75), b=.04); k.box(0x8d2f26, (0, .5, .05), (.75, .08, .6), b=.03); k.box(PFAHL[2], (0, .5, -.32), (.95, 1.15, .13), b=.03); [k.box(PFAHL[1], (s * .45, .5, .02), (.13, .34, .7), b=.03) for s in (1, -1)]; [k.ball(BEIN[0], (s * .45, .92, .34), (.09, .1, .1), 1) for s in (1, -1)]; [k.tube(BEIN[0], [(s * .3, 1.6, -.32), (s * .5, 1.95, -.3), (s * .4, 2.25, -.25)], [.07, .05, .012], 5) for s in (1, -1)]; k.ball(GOLD, (0, 1.72, -.3), .1, 1)
    steps(k, (0, -.02, 1.15), 1.6, 3, PFAHL[1], 0, .2, .1); [fire(k, (s * 1.35, .35, 1.35), .7) for s in (1, -1)]; [k.cyl(IRON, (s * 1.35, 0, 1.35), .1, .32, 6, 2.) for s in (1, -1)]
    for x, z, q in ((1.35, 1.95, 1.), (-1.45, 1.95, .8)): k.cone(GOLD, (x, -.02, z), .42 * q, .3 * q, 9); [k.ball(mix(GOLD, 0xf6dc8a, R()), (x + R(-.4, .4) * q, .06 + R(0, .15), z + R(-.3, .3) * q), .045, 0) for _ in range(16)]; k.box(0xb53a5a, (x + .1, .22 * q, z + .1), (.08, .08, .08), (.6, .5, 0), b=.02); k.box(0x3aa88a, (x - .16, .2 * q, z), (.07, .07, .07), (.3, .9, 0), b=.02)
    crate(k, (-.95, .0, 1.95), .4, .3); barrel(k, (.8, 0, 1.95), .8); [fahne(k, (s * 1.95, 1.7, .9), 1.5, -s, 0x8d2f26, 0x3a2a20) for s in (1, -1)]
def u_bking(k):                                                         # Räuberkönig: Hauptmann mit Krone, Bärenfell und goldener Kette
    sea.u_chief(k); S = 1.15
    with k.at((0, 0, 0), 0, S):
        k.cyl(GOLD, (0, .575, 0), .098, .045, 10, 1.06); [k.cone(GOLD, (x, .615, z), .022, .06, 4) for x, _, z in ring_(8, .1, 0)]; [k.ball(0xc2334a if i % 2 else 0x3aa88a, (x, .598, z), .013, 0) for i, (x, _, z) in enumerate(ring_(8, .104, 0, .39))]
        n = 7; P = lambda i, j: ((-.17 + i * .34 / n) * (1 + .28 * j), .44 - j * .115, -.1 - .035 * j - .015 * math.cos((i - n / 2) * .8)); [k.add([P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)], [(0, 1, 2, 3), (3, 2, 1, 0)], (0x4a3222, 0x5d4130, 0x3d2a1c)[(i + j) % 3], jit=.1) for i in range(n) for j in range(3)]
        for i in range(n): a, b = P(i, 3), P(i + 1, 3); k.add([a, b, ((a[0] + b[0]) / 2, a[1] - .05, a[2] - .01)], [(0, 1, 2), (2, 1, 0)], 0x3d2a1c)
# ---------- Mammutsteppe ----------
def stosszahn(k, p, s, L=1., c=None): x, y, z = p; k.tube(c or BEIN[0], [(x, y, z), (x + s * .28 * L, y - .28 * L, z + .42 * L), (x + s * .42 * L, y - .16 * L, z + .95 * L), (x + s * .26 * L, y + .28 * L, z + 1.28 * L), (x + s * .02 * L, y + .62 * L, z + 1.25 * L)], [.095 * L, .09 * L, .075 * L, .05 * L, .012], 8)
def zotteln(k, f, S, A, l, c=(FELL, FELL2, FELL3)):
    """Haarsträhnen, die von einem Leib herabhängen"""
    for j in S:
        for a in A: p = f(a, j, .01); w = .07; q = f(a, j, .05); d = l * k.R(.7, 1.15); k.add([(p[0], p[1] + .03, p[2] - w), (p[0], p[1] + .03, p[2] + w), (q[0], p[1] - d * .6, q[2] + w * .7), (q[0] * .98, p[1] - d, q[2] + k.R(-.05, .05)), (q[0], p[1] - d * .6, q[2] - w * .7)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], tint(k.pick(c), k.R(.85, 1.15)))
def u_mammut(k):                                                        # Mammut, Schulterhöhe 2,5. Teile: leg0–3 (Hüfte), head, trunk wie beim Elefanten
    F = 1.55
    for i, (x, z) in enumerate(((.27, .42), (-.27, .42), (.27, -.42), (-.27, -.42))):
        with k.part(f'leg{i}', (x * F, .82 * F, z * F)):
            with k.at((0, 0, 0), 0, F):
                k.rod(FELL, (0, .1, 0), (0, -.42, 0), .2, 9, .8, jit=.06); k.rod(FELL3, (0, -.4, 0), (0, -.82, 0), .15, 9, 1.12, jit=.06); [k.add([(math.sin(a - .24) * .172, -.82, math.cos(a - .24) * .172), (math.sin(a + .24) * .172, -.82, math.cos(a + .24) * .172), (math.sin(a) * .165, -.73, math.cos(a) * .165)], [(0, 1, 2)], 0xd9cdb8, jit=0) for a in (-.6, 0, .6)]
                for a in [i / 9 * TAU for i in range(9)]: p, q = (math.sin(a - .2) * .185, math.cos(a - .2) * .185), (math.sin(a + .2) * .185, math.cos(a + .2) * .185); y = -.18; k.add([(p[0], y, p[1]), (q[0], y, q[1]), (math.sin(a) * .21, y - k.R(.22, .34), math.cos(a) * .21)], [(0, 1, 2), (2, 1, 0)], k.pick((FELL, FELL2, FELL3)))
    k.ao = .5
    with k.at((0, 0, 0), 0, F):
        S = [(1.0, -.84, .14, .2), (1.03, -.7, .34, .38), (1.12, -.38, .45, .47), (1.24, .0, .46, .52), (1.4, .36, .43, .56), (1.42, .6, .3, .4)]; f = body_(k, S, lambda j, i: mix(FELL2, FELL, k.R()) if 2 < i < 5 else mix(FELL, FELL3, k.R()), 14)
        zotteln(k, f, (1, 2, 3, 4), [-.35, -.1, .15, PI - .15, PI + .1, PI + .35], .42); zotteln(k, f, (1, 2, 3, 4), [.5, .8, PI - .8, PI - .5], .26); zotteln(k, f, (2, 3), [-.75, -1.1, PI + .75, PI + 1.1], .3); [k.blob(mix(FELL, FELL2, k.R()), (k.R(-.14, .14), y, z), (.24, .13, .2), 1, .25) for y, z in ((1.86, .3), (1.9, .42), (1.78, .12), (1.62, -.2), (1.5, -.42))]
        k.rod(FELL3, (0, 1.16, -.82), (0, .66, -.94), .035, 5, .6); k.cone(0x241812, (0, .7, -.93), .05, -.2, 5)
    with k.part('head', (0, 1.56 * F, .7 * F)):
        with k.at((0, 0, 0), 0, F):
            g = body_(k, [(.02, -.12, .24, .32), (.12, .08, .3, .38), (.1, .28, .27, .33), (-.04, .44, .18, .24)], lambda j, i: mix(FELL, FELL2, k.R()), 12); k.blob(mix(FELL, FELL2, .4), (0, .48, .08), (.23, .22, .24), 1, .2); [k.add([(math.sin(a) * .16, .58, .08 + math.cos(a) * .16), (math.sin(a + .5) * .16, .58, .08 + math.cos(a + .5) * .16), (math.sin(a + .25) * .26, .34, .08 + math.cos(a + .25) * .27)], [(0, 1, 2), (2, 1, 0)], k.pick((FELL, FELL2, FELL3))) for a in [i / 10 * TAU for i in range(10)]]
            for s in (1, -1):
                E = [(s * .24, .2, .05), (s * .38, .26, -.03), (s * .47, .12, -.1), (s * .44, -.08, -.1), (s * .3, -.12, .0)]; up = [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)]; k.add(E, up, FELL3, jit=.06); stosszahn(k, (s * .15, -.16, .36), s, .86); k.cyl(0xb9a88a, (s * .15, -.22, .3), .1, .12, 8, 1, (.9, 0, 0)); k.ball(0x17100c, (s * .255, .1, .28), .03, 0); k.ball(0x8a6a50, (s * .25, .12, .27), .042, 0)
            zotteln(k, g, (0, 1, 2), [-.5, -.9, PI + .5, PI + .9], .26)
    with k.part('trunk', (0, 1.5 * F, 1.16 * F)):
        with k.at((0, 0, 0), 0, F): k.tube(mix(FELL, 0x8a6a50, .3), [(0, .08, -.06), (0, -.22, .1), (0, -.58, .12), (0, -.88, .14), (0, -1.05, .27)], [.155, .125, .095, .075, .055], 9); [k.add([(s * .12, -.1 - j * .18, .08), (s * .1, -.24 - j * .18, .11), (s * .16, -.36 - j * .18, .08)], [(0, 1, 2), (2, 1, 0)], FELL3) for s in (1, -1) for j in range(3)]
def rippe(k, p, s, h, w, r=.07): x, y, z = p; k.tube(pal(k, BEIN), [(x, y, z), (x + s * w * .75, y + h * .05, z), (x + s * w, y - h * .45, z + .03), (x + s * w * .72, y - h, z + .05)], [r, r * .95, r * .8, r * .4], 6)
def schaedel(k, p, ry=0, s=1.):
    with k.at(p, ry, s): k.ball(BEIN[0], (0, .5, -.05), (.4, .46, .42), 2); k.box(BEIN[1], (0, .1, .3), (.42, .5, .4), b=.12); [k.ball(DUNKEL, (q * .23, .42, .28), (.1, .12, .1), 1) for q in (1, -1)]; k.ball(DUNKEL, (0, .52, .37), (.13, .1, .06), 1); [stosszahn(k, (q * .17, .15, .45), q, 1.05) for q in (1, -1)]
def km_gerippe(k):                                                      # Mammutgerippe, 4,5 × 6, halb im Schnee
    k.ao = .9; R = k.R; P = [(0, 1.0 + 1.35 * math.sin((i + 1.6) / 13 * PI), -2.4 + i * .36) for i in range(12)]; k.tube(BEIN[1], P, .1, 7); [k.box(BEIN[0], (x, y + .05, z), (.09, .3 + .12 * math.sin(i / 11 * PI), .13), (.25, 0, 0), b=.02) for i, (x, y, z) in enumerate(P)]
    for i in range(2, 10): [(R() < .9) and rippe(k, P[i], s, 1.75 + .4 * math.sin(i / 11 * PI), .85 + .3 * math.sin(i / 11 * PI)) for s in (1, -1)]
    schaedel(k, (0, .75, 2.2), 0, 1.15); [(k.rod(pal(k, BEIN), (s * .75, -.1, z), (s * .55, 1.0, z + .15), .11, 7, 1.1), k.rod(pal(k, BEIN), (s * .55, .95, z + .15), (s * .35, 1.75, z), .13, 7, .9), k.ball(BEIN[0], (s * .55, 1.0, z + .15), .17, 1)) for s in (1, -1) for z in (1.3, -1.9) if not (s == 1 and z < 0)]; k.rod(BEIN[0], (1.2, .1, -1.9), (1.9, .12, -1.0), .11, 7); [k.ball(BEIN[0], p, .17, 1) for p in ((1.2, .1, -1.9), (1.9, .12, -1.0))]; k.tube(BEIN[1], [(0, 1.35, -2.4), (.1, .7, -2.75), (.3, .15, -2.95)], [.09, .06, .02], 5)
    [k.blob(SNOW, (R(-1.9, 1.9), -.08, R(-2.7, 2.7)), (R(.4, .8), .18, R(.35, .6)), 1, .14) for _ in range(11)]; [k.blob(SNOW, (P[i][0], P[i][1] + .2, P[i][2]), (.13, .07, .2), 1, .12) for i in (2, 4, 5, 7, 8)]
def km_huette(k):                                                       # Hütte der Mammutjäger, 4,5 × 4,5: Sockel aus Schädeln, Stoßzahnbogen, Felldach mit Knochen beschwert
    k.ao = 1.; R = k.R; n = 14; W1, W2 = 1.6, 2.0; prof = [(1.62, 0), (1.58, .75), (1.3, 1.45), (.8, 2.0), (.24, 2.25)]
    for j in range(4):
        for i in range(n):
            a, b = i / n * TAU + .2, (i + 1) / n * TAU + .2; m = (a + b) / 2 % TAU
            if j < 2 and (m < .42 or m > TAU - .42): continue
            (r0, y0), (r1, y1) = prof[j], prof[j + 1]; k.add([(math.sin(a) * r0, y0, math.cos(a) * r0), (math.sin(b) * r0, y0, math.cos(b) * r0), (math.sin(b) * r1, y1, math.cos(b) * r1), (math.sin(a) * r1, y1, math.cos(a) * r1)], [(0, 1, 2, 3), (3, 2, 1, 0)], (0x8a6446, 0x9d7755, 0x74523a, 0xa8865f)[(i * 3 + j * 2) % 4], jit=.1)
    for i in range(15): a = .5 + i * (TAU - 1.0) / 14; k.ball(pal(k, BEIN), (math.sin(a) * 1.72, .18, math.cos(a) * 1.72), (.3, .3, .26), 1); i % 2 == 0 and [k.ball(DUNKEL, (math.sin(a + q) * 1.95, .24, math.cos(a + q) * 1.95), .06, 0) for q in (-.05, .05)]; k.ball(pal(k, BEIN), (math.sin(a + .1) * 1.66, .52, math.cos(a + .1) * 1.66), (.2, .16, .2), 1)
    for s in (1, -1): k.tube(BEIN[0], [(s * .75, -.05, 1.75), (s * 1.0, .75, 1.95), (s * .72, 1.5, 1.95), (s * .1, 1.95, 1.8)], [.13, .12, .09, .03], 8); k.tube(BEIN[1], [(s * 1.6, .5, -.4), (s * 1.35, 1.35, -.5), (s * .5, 2.2, -.3)], [.09, .08, .03], 6); k.tube(BEIN[1], [(s * 1.35, .6, .9), (s * 1.15, 1.4, .75), (s * .45, 2.2, .3)], [.09, .07, .03], 6)
    k.box(0x17100c, (0, 0, 1.3), (1.0, 1.1, .05), b=0); k.box(0xffa24a, (0, .02, 1.33), (.5, .35, .03), b=0, m='g'); k.add([(-.55, 1.35, 1.62), (.1, 1.4, 1.62), (.2, .35, 1.75), (-.5, .5, 1.8)], [(0, 1, 2, 3), (3, 2, 1, 0)], 0x7a5a40); [k.rod(WOOD2, (math.sin(a) * .1, 2.1, math.cos(a) * .1), (math.sin(a) * .45, 2.85, math.cos(a) * .45), .035, 5) for a in (.3, 1.5, 2.8, 4.1, 5.3)]; [k.blob(SNOW, (math.sin(a) * r, y, math.cos(a) * r), (.42, .1, .34), 1, .14) for a, r, y in ((2.6, .95, 1.9), (3.5, 1.2, 1.62), (1.7, 1.15, 1.7), (4.6, .8, 2.05), (5.4, 1.4, 1.35))]
    fire(k, (1.35, .05, 1.85), .5); [k.rock(pal(k, FELS), (1.35 + x, -.05, 1.85 + z), .1, 7) for x, _, z in ring_(7, .28, 0)]; [k.rod(WOOD2, (-1.9, 0, 1.2 + s * .35), (-1.9, 1.3, 1.2), .035, 4) for s in (1, -1)]; k.rod(WOOD2, (-1.95, 1.25, .8), (-1.85, 1.25, 1.75), .03, 4); [k.box(0x9a4a34, (-1.9, .85, .95 + i * .2), (.03, .36, .13), b=.01) for i in range(4)]
def km_stein(k):                                                        # Findling mit Felszeichnungen und Schneehaube, 3 × 3
    k.ao = .7; k.rock(pal(k, FELS), (0, -.3, 0), (1.1, 1.75, .8), 16); k.rock(pal(k, FELS), (1.0, -.2, .4), (.4, .55, .42), 10); k.rock(pal(k, FELS), (-1.05, -.2, .35), (.32, .4, .36), 10); k.blob(SNOW, (0, 1.32, -.05), (.62, .17, .46), 1, .12); k.blob(SNOW, (1.0, .32, .4), (.3, .09, .28), 1, .1); [k.blob(SNOW, p, (.5, .12, .36), 1, .16) for p in ((-.7, -.03, .85), (.6, -.03, 1.0), (.2, -.04, -1.0))]
    with k.at((0, .55, .77), 0, 1, -.12): c = 0x9c3a24; k.add([(-.42, .0, 0), (-.36, .24, 0), (-.1, .34, 0), (.12, .28, 0), (.3, .32, 0), (.4, .12, 0), (.28, .02, 0), (.0, .08, 0)], [tuple(range(7, -1, -1)), tuple(range(8))], c); [k.box(c, (x, -.16, 0), (.05, .2, .02), b=0) for x in (-.36, -.24, .12, .24)]; k.tube(c, [(.4, .14, 0), (.52, .02, .01), (.5, -.14, .01)], .02, 4); k.tube(c, [(.38, .06, .01), (.56, .0, .02), (.62, .12, .02)], .012, 4); [k.box(c, (-.2 + i * .13, .52, -.02), (.025, .16, .02), (0, 0, .15), b=0) for i in range(3)]
def km_totem(k): k.ao = .4; k.rod(WOOD2, (0, -.2, 0), (0, 2.3, 0), .07, 7, .8); schaedel(k, (0, 1.75, .0), 0, .42); [k.rod(ROPE, (s * .2, 1.7, 0), (s * .24, 1.15, 0), .012, 3) for s in (1, -1)]; [k.cone(q, (s * .24, 1.16, 0), .035, -.3, 4) for s, q in ((1, 0xb5452f), (-1, 0xe9dcc0))]; [k.rock(pal(k, FELS), (x, -.08, z), .17, 9) for x, _, z in ring_(6, .34, 0)]; k.tube(0xb5452f, [(0, 1.0, .07), (.07, .95, 0), (0, .9, -.07), (-.07, .85, 0), (0, .8, .07)], .02, 4); k.blob(SNOW, (0, 2.2, -.02), (.17, .06, .16), 1, .1)
ALL = {**{f'kx_riese{v}': kx_riese(v) for v in range(3)}, 'titan': titan, 'kx_log': kx_log, 'kx_root': kx_root, 'kx_top': kx_top, 'kx_stein': kx_stein, 'kx_stumpf': kx_stumpf,
  'adit': adit, **{f'ks_kristall{v}': ks_kristall(v) for v in range(3)}, 'ks_gleis': ks_gleis, 'ks_lore': ks_lore, 'ks_laterne': ks_laterne, 'ks_mine': ks_mine, 'ks_halde': ks_halde, 'ks_haus': ks_haus,
  'kp_pyra': kp_pyra, 'kp_pyra2': kp_pyra2, 'kp_sphinx': kp_sphinx, 'kp_obel': kp_obel, 'kp_halle': kp_halle, 'kp_koloss': kp_koloss, 'ptomb': ptomb,
  'kw_schiff0': kw_schiff(0), 'kw_schiff1': kw_schiff(1), 'kw_rumpf': kw_rumpf, 'kw_huette': kw_huette, 'kw_anker': kw_anker, 'plight': plight,
  'kb_wall0': kb_wall(0), 'kb_wall1': kb_wall(1), 'kb_wall2': kb_wall(2), 'kb_tor': kb_tor, 'kb_turm': kb_turm, 'kb_zelt': kb_zelt, 'kb_feuer': kb_feuer, 'kb_kaefig': kb_kaefig, 'kb_hof': kb_hof, 'kb_ausguck': kb_ausguck, 'pking': pking, 'u_bking': sea.U(u_bking),
  'km_huette': km_huette, 'km_stein': km_stein, 'km_gerippe': km_gerippe, 'km_totem': km_totem, 'u_mammut': sea.U(u_mammut)}
