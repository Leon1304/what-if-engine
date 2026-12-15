# Söldner: Einheiten ohne Volk mit eigenem Aussehen, Spielerfarbe nur über Material t. Maße wie units.py/sea.py: Mensch .62 hoch, Hüfte y .19, Schulter (±.105, .385), Vorderseite +z.
# Teile: leg0/leg1, armR/armL; Kamelreiter wie die Reiter (leg0–leg3 fürs Tier, armR/armL); Bauwagen wie u_trader (leg0–leg3, wheel0/wheel1), der Fahrer läuft im Spiel daneben.
# Waffenhaltung je nach Vorlage: Schleuder wie u_gren, Krummsäbel wie u_rider_1, Zweihänder wie u_f10, Armbrust wie u_xbow_1, Pistole und Büchse wie u_musk (gunR/gunL). Trachten und Zeichen sind frei erfunden.
from contextlib import contextmanager
from mathutils import Matrix
from sea import *
from nations import lat, mt
from schlank import pferd_s, rlegs_s
SKM, SKD, LIN, HAAR, OLIV, IND = 0xd29a6c, 0xa8724a, 0xe9dcc0, 0x2a1d16, 0x3b5636, 0x2e3550
C2 = [(T, 't'), (CREAM, 'v')]
# ---------- Werkzeuge (sparsam: kleine Knöpfe als Oktaeder, Ringe ohne Deckel, Schläuche ohne Zwischendeckel) ----------
def srev(k, P, C, n=10, p=(0, 0, 0), ph=0., sq=1., jit=.03):
    """Drehkörper aus Profil [(r, y), …] (y steigend) mit Längsstreifen: C = [(Farbe, Material), …] reihum je Segment oder eine Farbe; sq staucht z"""
    C = C if isinstance(C, list) else [(C, mt(C))]
    with k.at(p):
        for i in range(n):
            a, b = ph + i / n * TAU, ph + (i + 1) / n * TAU; V, F = [], []
            for r, y in P: V += [(math.sin(a) * r, y, math.cos(a) * r * sq), (math.sin(b) * r, y, math.cos(b) * r * sq)]
            for j in range(len(P) - 1): F.append((2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) if P[j + 1][0] > 1e-3 and P[j][0] > 1e-3 else ((2 * j, 2 * j + 1, 2 * j + 2) if P[j + 1][0] <= 1e-3 else (2 * j, 2 * j + 3, 2 * j + 2)))
            c, m = C[i % len(C)]; k.add(V, F, c, m, jit=jit)
@contextmanager
def along(k, a, b):
    """Rahmen mit Ursprung a und y-Achse nach b; liefert die Länge"""
    a, b = Vector(a), Vector(b); d = b - a; q = Vector((0, 1, 0)).rotation_difference(d.normalized()).to_matrix().to_4x4(); k.st.append(k.st[-1] @ Matrix.Translation(a) @ q); yield d.length; k.st.pop()
def dot(k, c, p, r, m=None):
    """Kleiner Knopf, Niet oder Quaste: Oktaeder (8 Dreiecke)"""
    x, y, z = p; r = r if isinstance(r, (tuple, list)) else (r, r, r); k.add([(x + r[0], y, z), (x - r[0], y, z), (x, y + r[1], z), (x, y - r[1], z), (x, y, z + r[2]), (x, y, z - r[2])], [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)], c, m or mt(c))
def band(k, c, p, r, h=.02, n=8, sq=1., m=None, top=1.):
    """Offener Ring ohne Deckel um die y-Achse, p = Mitte unten"""
    x, y, z = p; k.add([(x + math.cos(i / n * TAU) * r * q, y + d, z + math.sin(i / n * TAU) * r * q * sq) for d, q in ((0, 1), (h, top)) for i in range(n)], [((i + 1) % n, i, n + i, n + (i + 1) % n) for i in range(n)], c, m or mt(c))
def bandA(k, c, a, b, r, h=.02, n=6, m=None):
    """Offener Ring um die Achse von a nach b, beginnt bei a"""
    with along(k, a, b): band(k, c, (0, 0, 0), r, h, n, m=m)
def pipe(k, c, P, R, n=6, m=None, caps=(True, True), jit=None):
    """Durchgehender Schlauch durch die Punkte P mit Radien R, ohne Zwischendeckel"""
    P = [Vector(p) for p in P]; R = R if isinstance(R, list) else [R] * len(P); V = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); a = Vector((1, 0, 0)) - t * t.x
        if a.length < 1e-3: a = Vector((0, 0, 1)) - t * t.z
        a.normalize(); b = t.cross(a); V += [tuple(p + (a * math.cos(j / n * TAU) + b * math.sin(j / n * TAU)) * R[i]) for j in range(n)]
    N = len(P); F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(N - 1) for j in range(n)]
    if caps[0]: F.append(tuple(reversed(range(n))))
    if caps[1]: F.append(tuple(range((N - 1) * n, N * n)))
    k.add(V, F, c, m or mt(c), jit=jit)
def puff(k, a, b, r, C=C2, n=6, ph=0.):
    """Gepuffter, geschlitzter Ärmel- oder Hosenwulst von a nach b"""
    with along(k, a, b) as L: srev(k, [(r * .55, 0), (r, L * .28), (r, L * .72), (r * .55, L)], C, n, ph=ph)
def plume_(k, p, d1, d2, w, c, s=(1, 0, 0), m=None):
    """Lange, überhängende Feder als Band: von p um d1 hinaus, dann um d2 herab; s = Breitenrichtung"""
    p, s = Vector(p), Vector(s).normalized(); q = p + Vector(d1); e = q + Vector(d2); two(k, [tuple(p - s * w * .4), tuple(p + s * w * .4), tuple(q + s * w * .6), tuple(q - s * w * .6), tuple(e)], [(0, 1, 2, 3), (3, 2, 4)], c, m or mt(c))
def hip_(k, s=1, w=1.): return (s * SX * w, SHO, 0)
# ---------- 1 Schleuderer ----------
def sandals(k, skin=SKM, strap=LEA):
    """Nackte Beine mit Sandalen und Schnürung bis zur Wade"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)):
            k.rod(skin, (0, .01, 0), (0, -.15, 0), .041, 5, .8); k.box(skin, (0, -.186, .022), (.056, .036, .1), b=0); k.box(LEA2, (0, -.19, .024), (.066, .012, .12), b=0)
            [band(k, strap, (0, y, 0), r, .011, 5, top=.97) for y, r in ((-.142, .0345), (-.11, .036))]; k.box(strap, (0, -.168, .05), (.062, .012, .02), b=0)
def sling(k, H):
    """Schleuder: zwei Schnüre aus der Faust, unten die Ledertasche mit dem Stein"""
    x, y, z = H; P = (x + .012, y - .21, z + .05)
    for q in (1, -1): pipe(k, ROPE, [(x + q * .008, y - .01, z + .004), (x + q * .013, y - .11, z + .032), (P[0] + q * .013, P[1] + .012, P[2])], .0055, 3, caps=(False, False))
    k.ball(LEA, P, (.03, .02, .027), 0, 0, (0, 0, 0)); k.ball(STONE2, (P[0], P[1] + .012, P[2]), .019, 0)
def u_sling(k):                                                         # Schleuderer: kurze Tunika in Spielerfarbe, Strickgürtel, Steinbeutel, Stirnband, Sandalen
    torso(k, T, 't', T, 't', ROPE); band(k, LIN, (0, .104, 0), .1315, .026, 8, .82, top=.985); k.ball(SKM, (SX * .98, .397, 0), (.058, .036, .064), 0, 0, (0, 0, 0)); k.ball(T, (-SX * .98, .4, 0), (.06, .04, .066), 0, 0, (0, 0, 0), m='t')
    strap(k, -1, tint(T, .84), .03, .415, .3, .003, 't'); [(pipe(k, ROPE, [(x, .225, .086), (x * 1.5, .17, .1), (x * 1.3, .12, .108)], .007, 3), dot(k, ROPE, (x * 1.3, .115, .108), .012)) for x in (.02, -.012)]
    head(k, SKM, HAAR, HAAR, hairs=False); k.ball(HAAR, (0, .562, -.02), (.094, .068, .088), 0, 0, (0, 0, 0)); [k.ball(HAAR, (x, .555, -.07), .034, 0) for x in (.04, -.04)]
    band(k, T, (0, .538, -.006), .0935, .028, 8, top=.98); dot(k, T, (0, .553, -.098), .02); [two(k, [(q * .008, .56, -.1), (q * .03, .48, -.13), (q * .014, .475, -.122)], [(0, 1, 2)], T, 't') for q in (1, -1)]
    k.ball(LEA, (-.11, .135, .05), (.052, .058, .046), 0, 0, (0, 0, 0)); band(k, LEA2, (-.11, .17, .05), .034, .016, 6); [k.ball(c, (-.11 + x, .188, .05 + z), .018, 0) for c, x, z in ((STONE2, -.012, .006), (STONE3, .012, .0))]; k.rod(LEA2, (-.098, .225, .06), (-.106, .178, .055), .008, 3)
    k.cyl(HIDE2, (-.1, .33, -.108), .036, .2, 7, 1, (0, 0, -PI / 2)); [bandA(k, LEA2, (x, .33, -.108), (x + 1, .33, -.108), .039, .016, 7) for x in (-.065, .045)]     # Deckenrolle
    pipe(k, ROPE, [(.095, .22, -.06), (.12, .16, -.04), (.125, .12, .0), (.11, .14, .05)], .006, 3)                    # Ersatzschleuder am Gürtel
    sandals(k)
    def R(k): H = arm(k, 1, SKM, 'v', SKM, bend=False, w=1.04); bandA(k, LEA, (0, -.1, .01), (0, -.16, .026), .033, .035, 6); sling(k, H)
    def L(k): H = arm(k, -1, T, 't', SKM, w=1.04, E=(-.045, -.095, .03), H=(.075, -.06, .115)); k.ball(STONE2, (H[0] + .004, H[1] + .024, H[2] + .016), .019, 0)
    arms(k, R, L, w=1.02)
# ---------- 2 Kamelreiter ----------
CAM, CAM2, CAM3 = 0xc8a06a, 0x9c7646, 0xe2c898
CY, CZ = .43, -.19                                                      # Sitz des Reiters hinter dem Höcker
def cloth(k, Z, y0, y1, y2, c=T):
    """Decke über den Rücken, seitlich herabhängend: Z = [(z, halbe Breite)], y0 Saum, y1 Flanke, y2 Rücken"""
    V = []
    for z, w in Z: V += [(-w - .024, y0, z), (-w - .012, y1, z), (-w * .55, y2, z), (w * .55, y2, z), (w + .012, y1, z), (w + .024, y0, z)]
    F = [(j * 6 + i, (j + 1) * 6 + i, (j + 1) * 6 + i + 1, j * 6 + i + 1) for j in range(len(Z) - 1) for i in range(5)]; k.add(V, F, c, mt(c), jit=.02)
def camel(k):
    """Dromedar: lange, dünne Beine mit Knieschwielen und breiten Sohlen, ein Höcker, tief geschwungener Hals, Kopf mit Hängelippe"""
    for i, (x, z) in enumerate(((.068, .2), (-.068, .2), (.068, -.22), (-.068, -.22))):
        with k.part(f'leg{i}', (x, .41, z)):
            k.rod(CAM, (0, .05, 0), (0, -.2, 0), .046, 5, .58); dot(k, CAM2, (0, -.205, .006), (.03, .03, .032)); k.rod(CAM, (0, -.21, 0), (0, -.38, 0), .023, 5, 1.05); k.cyl(CAM2, (0, -.41, .016), .044, .034, 5, .8, sq=1.25)
    loft(k, CAM, [(0, .55, -.36, .035, .045), (0, .55, -.32, .088, .1), (0, .545, -.16, .1, .115), (0, .55, .04, .108, .12), (0, .56, .2, .1, .125), (0, .58, .27, .07, .1)], 7)
    lat(k, [(.13, .0), (.125, .06), (.092, .14), (.045, .19), (0, .205)], [CAM, CAM, tint(CAM, .93), CAM2], 7, (0, .62, .06), s=(.7, 1, 1))    # Höcker
    pipe(k, CAM, [(0, .62, .22), (0, .575, .32), (0, .57, .4), (0, .63, .48), (0, .74, .53), (0, .83, .54)], [.08, .066, .056, .05, .046, .042], 6)    # Hals: erst tief, dann steil hoch
    loft(k, CAM, [(0, .835, .5, .034, .04), (0, .85, .54, .046, .05), (0, .845, .6, .04, .046), (0, .82, .66, .034, .036), (0, .805, .7, .028, .028)], 7)   # Kopf
    k.ball(CAM3, (0, .784, .68), (.026, .016, .03), 0, 0, (0, 0, 0)); [fq(k, [(q * .012, .812, .708), (q * .024, .814, .7), (q * .022, .822, .698), (q * .01, .82, .706)], (q * .3, .4, 1), 0x2a1d16) for q in (1, -1)]   # Hängelippe, Nüstern
    for q in (1, -1): fq(k, [(q * .0445, .852, .565), (q * .0445, .852, .595), (q * .042, .866, .595), (q * .042, .866, .565)], (q, 0, 0), 0x1c1512); fq(k, [(q * .046, .866, .56), (q * .046, .866, .6), (q * .042, .876, .6), (q * .042, .876, .56)], (q, .5, 0), CAM2); k.cone(CAM2, (q * .03, .88, .515), .012, .032, 4, (-.4, 0, -q * .6))
    pipe(k, CAM2, [(0, .58, -.355), (0, .5, -.38), (0, .4, -.372)], [.015, .012, .009], 4, caps=(False, True)); dot(k, 0x4a3a2a, (0, .375, -.37), (.017, .04, .017))
    # Zaumzeug, Halsband mit Quasten in Spielerfarbe
    bandA(k, RED, (0, .843, .59), (0, .83, .7), .05, .016, 7); pipe(k, RED, [(.042, .82, .62), (.07, .72, .4), (.085, .72, .08), (.07, .74, -.08)], .006, 3, caps=(False, False)); bandA(k, T, (0, .615, .26), (0, .58, .35), .078, .032, 8)
    [k.cone(T, (math.sin(a) * .078, .6, .28 + math.cos(a) * .045), .014, -.06, 4, m='t') for a in (-1.2, 0, 1.2)]
    # Sattel hinter dem Höcker: Decke in Spielerfarbe mit Goldborte und Quasten, Vorder- und Hinterzwiesel, Satteltaschen
    Z = [(-.35, .09), (-.25, .105), (-.15, .11), (-.05, .112)]; cloth(k, Z, .45, .6, .672)
    [k.add([(s * (w0 + .025), .45, z0), (s * (w1 + .025), .45, z1), (s * (w1 + .023), .475, z1), (s * (w0 + .023), .475, z0)], [(1, 0, 3, 2) if s > 0 else (0, 1, 2, 3)], GOLD) for s in (1, -1) for (z0, w0), (z1, w1) in zip(Z, Z[1:])]
    [k.cone(c, (s * .137, .452, z), .011, -.05, 4, m=mt(c)) for s in (1, -1) for z, c in ((-.3, T), (-.1, T))]
    k.box(WOOD2, (0, .665, -.085), (.2, .03, .05), b=0); k.beam(WOOD2, (0, .66, -.08), (0, .8, -.065), .04, .04, 0); k.box(GOLD, (0, .8, -.065), (.1, .025, .025), b=0); dot(k, GOLD, (0, .835, -.065), .022)
    k.box(WOOD2, (0, .655, -.31), (.2, .03, .05), b=0); k.beam(WOOD2, (0, .65, -.31), (0, .76, -.33), .05, .035, 0); k.box(GOLD, (0, .76, -.33), (.09, .02, .03), b=0)
    for s in (1, -1):
        with k.at((s * .13, .47, -.29)): k.box(0x8a4a2a, (0, -.06, 0), (.05, .13, .11), (0, 0, s * .12), b=0); [fq(k, [(s * .0265, y, -.056), (s * .0265, y, .056), (s * .0265, y + .016, .056), (s * .0265, y + .016, -.056)], (s, 0, 0), c, mt(c), jit=0) for y, c in ((-.02, GOLD), (-.045, T))]
def u_camel(k):                                                         # Kamelreiter: Turban und Gesichtstuch, Krummsäbel, kleiner Lederschild
    camel(k)
    with k.at((0, CY, CZ)):
        torso(k, T, 't', CREAM, 'v', 0x7a2f24, robe=True); k.box(GOLD, (0, .215, .1), (.05, .03, .012), b=0); fq(k, [(-.03, .41, .075), (.03, .41, .075), (0, .3, .08)], (0, 0, 1), CREAM); cape(k, CREAM, 'v', .27, .12, flare=1.5)
        head(k, SKD, hairs=False); lat(k, [(.089, .546), (.103, .575), (.095, .625), (.055, .652), (0, .657)], [IND, tint(IND, 1.2), IND, IND], 7, (0, 0, -.006))      # Turban
        lat(k, [(.1, .424), (.09, .455), (.087, .507)], IND, 7, (0, 0, .002), cap=False); pipe(k, IND, [(.0, .6, -.09), (.02, .52, -.13), (.01, .4, -.14)], [.03, .026, .012], 3)   # Gesichtstuch bis unter die Augen, Turbanende
        [(k.rod(CREAM, (s * .06, .21, .02), (s * .155, .14, .09), .047, 4, .9), k.rod(0x8a3a2a, (s * .155, .15, .09), (s * .16, -.01, .05), .036, 4, .9), k.box(0x8a3a2a, (s * .16, -.045, .07), (.05, .045, .11), b=0)) for s in (1, -1)]
    def R(k): H = arm(k, 1, T, 't', SKD, fist=LEA2); swordw(k, H, .44, .05, 0xdde2e8, GOLD, .5, curve=True)
    def L(k):
        H = arm(k, -1, T, 't', SKD, fist=LEA2)
        with k.at((-.05, H[1] + .03, H[2]), -1.1): lat(k, [(.125, -.012), (.122, .006), (.06, .02), (0, .03)], [0x6a4026, T, T], 8, rx=PI / 2); k.add([(math.sin(i / 8 * TAU) * .125, math.cos(i / 8 * TAU) * .125, -.012) for i in range(8)], [tuple(range(8))[::-1]], 0x4a2c1a); dot(k, GOLD, (0, 0, .034), (.03, .03, .02))
    arms(k, R, L, CY, CZ)
# ---------- 3 Landsknecht ----------
def larm(k, s, E, H, w=1.):
    """Landsknechtsärmel: großer Puff bis zum Ellbogen, enger Unterärmel mit Stulpe, Faust"""
    puff(k, (0, .03, 0), E, .058 * w, C2 if s > 0 else C2[::-1], 6); e, h = Vector(E), Vector(H); k.rod(CREAM, e, e + (h - e) * .86, .033 * w, 5, .9); bandA(k, T, e + (h - e) * .62, h, .036 * w, .024, 6); k.ball(SK, H, .034 * w, 0); return H
def zweih(k, H, ang=.38, ry=.75, rz=-.1):
    """Zweihänder mit langem Griff, geschwungener Parierstange, Lederwicklung an der Fehlschärfe und Parierhaken; Klinge nach oben vorn"""
    with k.at(H, 0, 1, ang, rz), k.at((0, 0, 0), ry):
        k.rod(LEA2, (0, -.135, 0), (0, .035, 0), .0145, 5); [band(k, LEA, (0, y, 0), .016, .008, 5) for y in (-.09, -.045)]; dot(k, STL, (0, -.148, 0), (.02, .026, .02))
        k.rod(IRN, (0, .045, -.088), (0, .045, .088), .0095, 4); [pipe(k, IRN, [(0, .045, q * .084), (0, .06, q * .104), (0, .082, q * .1)], .008, 3, caps=(False, False)) for q in (1, -1)]; [dot(k, IRN, (0, .084, q * .099), .012) for q in (1, -1)]
        band(k, IRN, (0, .032, 0), .02, .028, 6); k.box(LEA, (0, .05, 0), (.018, .075, .03), b=0); [k.cone(IRN, (0, .125, q * .014), .009, .04, 4, (q * PI / 2, 0, 0)) for q in (1, -1)]
        plate(k, [(-.022, .12), (.022, .12), (.024, .2), (.02, .5), (0, .58), (-.02, .5), (-.024, .2)], .012, 0xd6dbe1); [fq(k, [(q * .0062, .14, -.004), (q * .0062, .14, .004), (q * .0062, .48, .003), (q * .0062, .48, -.003)], (q, 0, 0), 0x9aa2ab, jit=0) for q in (1, -1)]
def kuhmaul(k, c=0x2f2622):
    """Beine mit Pluderhosen (Längsstreifen), Kniebändern und breiten Kuhmaulschuhen"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .056, HIP, 0)):
            srev(k, [(.052, -.112), (.07, -.07), (.066, -.02), (.04, .02)], C2 if i else C2[::-1], 6, ph=.3); band(k, T, (0, -.13, 0), .04, .022, 6); k.rod(CREAM, (0, -.12, 0), (0, -.168, 0), .032, 5)
            k.box(c, (0, -.19, .026), (.08, .036, .118), b=0); k.box(tint(c, 1.35), (0, -.156, .052), (.07, .006, .05), b=0)
def u_lands(k):                                                         # Landsknecht: geschlitztes, gepufftes Wams in Streifen, Pluderhosen, Barett mit Federn, Zweihänder
    w = 1.1
    srev(k, [(.13, .12), (.142, .15), (.118, .2)], C2, 8, sq=.84); band(k, LEA2, (0, .196, 0), .108, .034, 8, .82); fq(k, [(-.018, .2, .091), (.018, .2, .091), (.018, .228, .091), (-.018, .228, .091)], (0, 0, 1), GOLD)
    srev(k, [(.106, .225), (.116, .29), (.112, .36), (.082, .405), (.05, .43)], C2, 10, ph=PI / 10, sq=.8)
    for x, y, a in ((-.045, .3, .5), (.045, .3, -.5), (-.04, .355, .5), (.04, .355, -.5)): fq(k, [(x + math.cos(a) * u * .011 - math.sin(a) * v * .03, y + math.sin(a) * u * .011 + math.cos(a) * v * .03, .093) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], (0, 0, 1), RED)
    srev(k, [(.07, .405), (.082, .425), (.06, .445)], CREAM, 7, sq=.9)                                                     # gefältelter Hemdkragen
    head(k, SK, 0xa0622a, 0xa0622a, hairs=False); k.box(0xa0622a, (0, .484, .083), (.08, .016, .018), b=0); k.ball(0xa0622a, (0, .54, -.04), (.088, .06, .06), 0, 0, (0, 0, 0))
    with k.at((-.01, .582, -.008), 0, 1, -.14, .2):                                                                       # Barett: breiter, schräger Teller mit geschlitzter Krempe
        srev(k, [(0, -.004), (.162, -.002)], CREAM, 10); srev(k, [(.162, -.002), (.176, .01), (.155, .03), (.08, .046), (0, .05)], [(T, 't'), (T, 't'), (CREAM, 'v')], 10, ph=.2)
        for d1, d2, c, s in (((-.1, .05, .02), (-.08, -.1, -.03), CREAM, (0, 0, 1)), ((-.07, .06, -.07), (-.05, -.11, -.07), T, (.6, 0, -.6)), ((-.03, .05, -.11), (-.01, -.1, -.08), CREAM, (1, 0, 0))): plume_(k, (-.03, .04, -.02), d1, d2, .05, c, s)
    pipe(k, 0x2f2a28, [(-.12, .215, .05), (-.135, .15, -.02), (-.14, .1, -.1)], [.016, .015, .01], 4); k.rod(0x3a2418, (-.12, .215, .05), (-.1, .26, .08), .01, 4); pipe(k, IRN, [(-.124, .22, .04), (-.1, .232, .07), (-.13, .24, .09)], .006, 3, caps=(False, False)); dot(k, IRN, (-.098, .264, .084), .012)   # Katzbalger
    k.box(LEA, (.12, .15, .02), (.04, .07, .08), b=0)
    kuhmaul(k)
    arms(k, lambda k: zweih(k, larm(k, 1, (.03, -.1, .01), (.02, -.13, .108), w)), lambda k: larm(k, -1, (-.045, -.095, .03), (.05, -.15, .115), w), w=1.08)
# ---------- 4 Pavesenschütze ----------
def hxbow(k, H):
    """Schwere Armbrust: langer Schaft, Stahlbogen mit Bindung, Steigbügel, Nuss, Abzug, eingelegter Bolzen; waagerecht nach +z wie xbow"""
    with k.at((H[0] - .02, H[1] + .03, H[2])):
        k.box(WOOD2, (0, -.026, .03), (.04, .05, .4), b=0); k.box(WOOD, (0, -.05, -.15), (.046, .06, .1), b=0); k.box(IRN, (0, -.04, -.205), (.048, .07, .012), b=0)
        pipe(k, STL, [(-.25, .018, .17), (-.14, .02, .232), (0, .02, .26), (.14, .02, .232), (.25, .018, .17)], [.012, .018, .02, .018, .012], 4)
        k.box(ROPE, (0, -.012, .25), (.05, .05, .03), b=0); pipe(k, IRN, [(-.035, .0, .27), (-.032, .0, .335), (.032, .0, .335), (.035, .0, .27)], .007, 3, caps=(False, False))
        [k.rod(0xf2ede0, (q * .25, .018, .17), (0, .02, .02), .004, 3) for q in (1, -1)]; k.box(BONE, (0, -.004, .02), (.026, .016, .03), b=0); k.rod(IRN, (0, -.05, .0), (0, -.075, -.12), .007, 3)
        k.rod(WOOD, (0, .012, .03), (0, .012, .25), .007, 3); k.cone(STL, (0, .012, .25), .014, .04, 4, (PI / 2, 0, 0)); two(k, [(0, .012, .04), (0, .035, .06), (0, .035, .09), (0, .012, .085)], [(0, 1, 2, 3)], RED)
def pavise(k, p, w=.29, h=.42):
    """Pavese auf dem Rücken: hoher Setzschild, Feld in Spielerfarbe, Rand, Kreuz mit Buckel, zwei Sterne; Bildseite nach −z"""
    with k.at(p, 0, 1, -.04):
        O = [(-w / 2, 0), (w / 2, 0), (w / 2 + .006, h * .92), (w * .3, h), (-w * .3, h), (-w / 2 - .006, h * .92)]; n = len(O)
        k.add([(x, y, 0) for x, y in O] + [(x, y, .022) for x, y in O], [tuple(range(n))[::-1], tuple(range(n, 2 * n))[::-1]] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 0x6a4a30, jit=.03)
        fq(k, [(x * .9, y * .94 + h * .025, -.004) for x, y in O], (0, 0, -1), T, 't'); fq(k, [(x * .98, y * .985 + h * .006, -.002) for x, y in O], (0, 0, -1), CREAM)
        k.box(CREAM, (0, h * .05, -.02), (.05, h * .88, .02), b=0); k.box(CREAM, (0, h * .6, -.012), (w * .86, .045, .01), b=0); k.cyl(GOLD, (0, h * .62, -.036), .036, .02, 6, 1, (PI / 2, 0, 0)); k.cone(GOLD, (0, h * .62, -.036), .02, -.025, 6, (PI / 2, 0, 0))
        [dot(k, GOLD, (x * w * .4, y, -.008), (.01, .01, .006)) for x in (1, -1) for y in (h * .1, h * .84)]
        [k.add([(x + math.sin(a) * (.04 if i % 2 == 0 else .016), h * .3 + math.cos(a) * (.04 if i % 2 == 0 else .016), -.008) for i, a in enumerate([j / 10 * TAU for j in range(10)])], [tuple(range(10))[::-1]], GOLD) for x in (-w * .26, w * .26)]
def u_pavis(k):                                                         # Pavesenschütze: wattierter Waffenrock, Eisenhut, schwere Armbrust, Pavese auf dem Rücken
    Q = [(T, 't'), (tint(T, .84), 't')]
    srev(k, [(.14, .06), (.134, .11), (.112, .205)], Q, 10, sq=.84); band(k, CREAM, (0, .052, 0), .143, .016, 8, .84); band(k, LEA2, (0, .196, 0), .108, .034, 8, .82)
    srev(k, [(.106, .225), (.114, .3), (.108, .38), (.072, .425)], Q, 8, sq=.8); band(k, tint(T, .78), (0, .3, 0), .1145, .008, 8, .8, 't'); band(k, CREAM, (0, .405, 0), .086, .032, 8, .9)
    head(k, SK, 0x5a3a22, hairs=False); k.box(0x5a3a22, (0, .488, .082), (.075, .016, .016), b=0); k.ball(0x5a3a22, (0, .52, -.04), (.086, .07, .06), 0, 0, (0, 0, 0))
    lat(k, [(.098, .55), (.1, .58), (.088, .62), (.04, .645), (0, .65)], IRN, 8); lat(k, [(.162, .545), (.1, .562)], tint(IRN, 1.1), 10, cap=False); dot(k, tint(IRN, 1.25), (0, .652, 0), (.016, .012, .016)); k.rod(LEA2, (.085, .55, .0), (.05, .46, .04), .006, 3)
    pavise(k, (0, .1, -.158)); [k.rod(LEA2, (q * .075, .415, -.06), (q * .085, .47, -.15), .009, 3) for q in (1, -1)]; k.box(LEA2, (0, .24, -.12), (.2, .03, .04), b=0)
    k.box(WOOD2, (.12, .12, .0), (.06, .12, .09), b=0); k.box(IRN, (.12, .23, .0), (.064, .015, .094), b=0); [two(k, [(.12 + x, .24, z), (.12 + x, .29, z), (.12 + x, .27, z + .02)], [(0, 1, 2)], RED) for x, z in ((-.015, -.02), (.012, .0), (-.005, .022))]
    k.cyl(IRN, (-.112, .14, .02), .038, .03, 6, 1, (0, 0, PI / 2)); k.box(IRN, (-.13, .05, .02), (.014, .1, .018), b=0); k.rod(IRN, (-.15, .14, .02), (-.15, .14, .08), .006, 3); dot(k, WOOD, (-.15, .14, .088), .013)     # Winde
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): k.rod(0x6b5a44, (0, .01, 0), (0, -.09, 0), .043, 5, .95); k.rod(LEA2, (0, -.17, 0), (0, -.075, 0), .037, 5, 1.12); k.box(LEA2, (0, -.19, .018), (.07, .05, .12), b=0)
    arms(k, lambda k: hxbow(k, arm(k, 1, T, 't', SK, fist=LEA2, w=1.06)), lambda k: arm(k, -1, T, 't', SK, fist=LEA2, w=1.06), w=1.04)
# ---------- 5 Freibeuter ----------
def pistol(k, p, L=.2, wood=0x6a3a20, lite=False):
    """Steinschlosspistole waagerecht nach +z, p = Griffpunkt; Kolben mit Messingkappe nach unten hinten"""
    with k.at(p):
        plate(k, [(-.03, .025), (.06, .02), (L * .72, .016), (L * .72, -.006), (.05, -.012), (.0, -.03), (-.045, -.075), (-.07, -.072), (-.05, -.02)], .028, wood); 
        k.rod(IRN, (0, .028, .0), (0, .028, L), .012, 6 if not lite else 4, .9)
        if lite: return
        dot(k, GOLD, (0, -.076, -.058), (.018, .012, .02)); bandA(k, GOLD, (0, .028, L - .016), (0, .028, L), .0135, .016, 6)
        k.box(IRN, (.017, .012, .025), (.008, .03, .05), b=0); pipe(k, IRN, [(.0, .035, .0), (.0, .062, .008), (.0, .056, .028)], .006, 3, caps=(False, True)); pipe(k, GOLD, [(0, -.012, .0), (0, -.03, .02), (0, -.012, .045)], .0045, 3, caps=(False, False))
        k.add([(-.008, .0281 - .008, L + .001), (.008, .0281 - .008, L + .001), (.008, .0281 + .008, L + .001), (-.008, .0281 + .008, L + .001)], [(0, 1, 2, 3)], 0x15110e, jit=0)
def cutlass(k, p, s=1.):
    """Entermesser in der Scheide: kurze, breite Klinge, Messingschale als Handschutz"""
    with k.at(p, 0, s): pipe(k, 0x2f2a28, [(0, .02, .05), (-.01, -.05, -.05), (-.016, -.08, -.14)], [.021, .019, .012], 4); k.rod(0x3a2418, (0, .03, .058), (0, .06, .115), .011, 4); dot(k, GOLD, (0, .064, .12), .013); pipe(k, GOLD, [(.0, .022, .06), (.024, .032, .09), (.0, .062, .118)], .006, 3, caps=(False, False)); dot(k, GOLD, (.01, .032, .07), (.02, .022, .016))
def u_corsair(k):                                                       # Freibeuter: langer Rock in Spielerfarbe, Schärpe, Stiefel, Dreispitz über dem Kopftuch, Pistolen, Entermesser
    torso(k, robe=True, belt=0x3a2418, trim=None); k.box(CREAM, (0, .26, .072), (.07, .16, .012), b=0); buttons(k, .045, .245, 4, .082, GOLD, .04); [k.box(T, (q * .05, .06, .128), (.03, .17, .014), (-.2, 0, q * .05), b=0, m='t') for q in (1, -1)]
    [fq(k, [(q * .035, .41, .072), (q * .075, .4, .066), (q * .06, .3, .084), (q * .036, .3, .086)], (0, 0, 1), tint(T, .78), 't') for q in (1, -1)]
    band(k, RED, (0, .192, 0), .106, .05, 8, .8); [pipe(k, RED, [(x, .2, .075), (x * 1.3, .14, .102), (x * 1.45, .075, .115)], [.019, .02, .014], 3) for x in (-.07, -.045)]
    strap(k, 1, 0x3a2418, .03, f=1.0); k.box(GOLD, (.0, .29, .088), (.03, .03, .01), (0, 0, .6), b=0)
    with k.at((.045, .215, .094), PI, 1, -1.72, -.3): pistol(k, (0, 0, 0), .15, lite=True)                            # zweite Pistole in der Schärpe: Lauf nach unten, Kolben schräg nach oben vorn
    cutlass(k, (-.13, .19, -.02))
    head(k, SK, HAAR, HAAR, hairs=False); k.box(HAAR, (0, .486, .082), (.07, .014, .016), b=0); k.rod(HAAR, (0, .48, -.08), (0, .38, -.105), .02, 4, .6); band(k, RED, (0, .43, -.1), .016, .02, 5)
    band(k, RED, (0, .535, -.004), .093, .024, 8, top=1.01); k.cone(RED, (0, .548, -.09), .028, .045, 4, (-1.9, 0, 0)); two(k, [(.0, .55, -.1), (.035, .47, -.14), (.008, .46, -.13)], [(0, 1, 2)], RED); tricorn(k, .555, OBSI, GOLD, .158); feather(k, (-.08, .59, -.03), .13, CREAM, T, .024, (-.7, 0, .5), 'v')
    dot(k, GOLD, (-.086, .455, .02), (.006, .012, .012))                                                               # Ohrring
    bootlegs(k, 0x4a3a30, 0x2a2220, 0x5a4030)
    def cuff(k, E, H): a = Vector(E) + (Vector(H) - Vector(E)) * .3; b = Vector(E) + (Vector(H) - Vector(E)) * .58; k.rod(CREAM, a, b, .044, 4, 1.1); dot(k, CREAM, b + (Vector(H) - b) * .3, .024)
    arms(k, lambda k: (gunR(k, lambda k, p: pistol(k, p, .2), T, 't'), cuff(k, (.05, -.07, .025), (-.03, .015, .105))), lambda k: (gunL(k, T, 't', z=.16), cuff(k, (.01, -.05, .115), (.165, .015, .16))), w=1.04)
# ---------- 6 Scharfschütze ----------
def rifle(k, p, L=.74, r=.0125):
    """Gezogene Büchse mit Zielfernrohr, Messing-Kolbenkasten und Riemen; waagerecht nach +z, p = Griffpunkt"""
    musket(k, p, L, r, 0x5a3420, IRN, GOLD, butt=1.08)
    with k.at(p):
        k.rod(0x2a2a2e, (0, .064, -.03), (0, .064, .25), .011, 6); k.cyl(0x2a2a2e, (0, .064, .25), .017, .05, 6, .8, (PI / 2, 0, 0)); k.cyl(0x2a2a2e, (0, .064, -.06), .014, .035, 6, 1, (PI / 2, 0, 0)); k.add([(-.011, .052, .301), (.011, .052, .301), (.011, .076, .301), (-.011, .076, .301)], [(0, 1, 2, 3)], 0x7fc0e0, 'g', jit=0)
        [k.box(GOLD, (0, .04, z), (.012, .026, .016), b=0) for z in (.0, .2)]; fq(k, [(.0175, -.012, -.16), (.0175, -.012, -.1), (.0175, -.05, -.1), (.0175, -.055, -.16)], (1, 0, 0), GOLD); pipe(k, LEA, [(0, -.03, -.12), (0, -.09, .05), (0, -.03, L * .55)], .006, 3, caps=(False, False))
def u_sniper(k):                                                        # Scharfschütze: dunkelgrüne Jägerjacke mit Besatz in Spielerfarbe, Schlapphut mit Feder, Büchse mit Zielfernrohr, Pulverhorn
    k.cyl(OLIV, (0, .13, 0), .118, .1, 8, .8, sq=.8); k.cyl(LEA2, (0, .222, 0), .096, .03, 8, sq=.8); rev(k, [(.09, .245), (.097, .385), (.05, .435)], OLIV, 8); band(k, T, (0, .128, 0), .119, .02, 8, .8, top=.98)
    k.box(T, (0, .25, .079), (.022, .15, .012), b=0, m='t'); buttons(k, .022, .27, 3, .088, GOLD, .04); rev(k, [(.1, .375), (.105, .405), (.06, .445)], T, 8, m='t'); [dot(k, T, (q * SX * 1.02, .405, 0), (.062, .03, .066), 't') for q in (1, -1)]
    head(k, SK2, 0x6b4a2e, 0x6b4a2e); widehat(k, .565, 0x3a3328, .185, T, 't'); two(k, [(.11, .57, .1), (.165, .64, .04), (.165, .65, -.05), (.11, .58, -.1)], [(0, 1, 2, 3)], 0x332c22); dot(k, T, (.142, .615, .0), (.006, .02, .02))
    feather(k, (.14, .63, -.02), .17, 0x2f3a24, 0x10140c, .022, (-.6, 0, -.25)); feather(k, (.135, .62, .0), .12, 0x6f8f4f, 0x2f3a24, .018, (-.3, 0, -.5))
    strap(k, -1, LEA, .028); pipe(k, BONE, [(.105, .25, .04), (.135, .2, .07), (.13, .16, .11)], [.03, .025, .01], 5); band(k, GOLD, (.1, .248, .035), .032, .016, 5); dot(k, 0x2a2420, (.128, .155, .112), .009)     # Pulverhorn
    strap(k, 1, 0x5a4632, .024, o=.004, back=False); k.box(0x5a4632, (-.12, .14, .02), (.04, .1, .12), b=0); k.box(tint(0x5a4632, 1.2), (-.14, .17, .02), (.01, .06, .124), b=0)                 # Jagdtasche
    pipe(k, 0x2f2a28, [(-.11, .2, -.06), (-.125, .14, -.13), (-.13, .1, -.18)], [.014, .013, .01], 4); k.rod(0x3a2a20, (-.105, .215, -.04), (-.1, .25, -.0), .01, 4); k.box(GOLD, (-.106, .212, -.045), (.04, .008, .012), b=0)   # Hirschfänger
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): k.rod(0x8a7a5a, (0, .01, 0), (0, -.1, 0), .043, 4, .95); k.rod(0x3a3028, (0, -.165, 0), (0, -.07, 0), .036, 4, 1.12); dot(k, GOLD, (s * .03, -.12, .022), .007); k.box(0x2f2622, (0, -.19, .018), (.068, .05, .118), b=0)
    def cuff(k, E, H): a = Vector(E) + (Vector(H) - Vector(E)) * .42; b = Vector(E) + (Vector(H) - Vector(E)) * .62; k.rod(T, a, b, .041, 4, 1.08, m='t')
    arms(k, lambda k: (gunR(k, lambda k, p: rifle(k, p, .74), OLIV, 'v', SK2, w=.95), cuff(k, (.05, -.07, .025), (-.03, .015, .105))), lambda k: (gunL(k, OLIV, 'v', SK2, w=.95, z=.27), cuff(k, (.01, -.05, .115), (.165, .015, .27))), w=.98)
# ---------- 7 Bauwagen ----------
def donkey(k, c=0x8d8378, z0=0.):
    """Esel wie beim Händler (Teile leg0–leg3), mit Kummet, Decke in Spielerfarbe und Zaumzeug"""
    for i, (x, z) in enumerate(((.062, .62), (-.062, .62), (.062, .34), (-.062, .34))):
        with k.part(f'leg{i}', (x, .26, z + z0)): k.rod(c, (0, .03, 0), (0, -.225, 0), .034, 4, .72); k.box(0x2a1d16, (0, -.26, .004), (.044, .042, .05), b=0)
    with k.at((0, 0, z0)):
        loft(k, c, [(0, .34, .25, .04, .05), (0, .34, .3, .095, .1), (0, .33, .48, .095, .1), (0, .35, .64, .085, .1), (0, .36, .69, .035, .05)], 6)
        k.rod(c, (0, .38, .62), (0, .54, .74), .064, 5, .75); k.rod(tint(c, 1.12), (0, .57, .71), (0, .5, .88), .048, 5, .7); dot(k, 0xd8d0c4, (0, .5, .875), (.042, .036, .042)); [fq(k, [(q * .041, .552, .765), (q * .041, .552, .78), (q * .04, .566, .78), (q * .04, .566, .765)], (q, 0, 0), 0x1c1512) for q in (1, -1)]
        [(k.box(c, (s * .036, .575, .715), (.026, .15, .036), (-.3, 0, -s * .32), b=0), fq(k, [(s * .036 - .006, .6, .742), (s * .036 + .006, .6, .742), (s * .05, .7, .725), (s * .036, .7, .728)], (0, .3, 1), 0x3a3028)) for s in (1, -1)]
        k.box(0x3a3028, (0, .5, .62), (.02, .06, .14), (-.62, 0, 0), b=0); pipe(k, tint(c, .8), [(0, .4, .25), (0, .34, .22), (0, .22, .23)], [.02, .015, .01], 3, caps=(False, False)); dot(k, 0x2a1d16, (0, .2, .232), (.017, .04, .017))
        bandA(k, 0x7a2f24, (0, .505, .8), (0, .48, .9), .05, .014, 6); pipe(k, 0x7a2f24, [(.045, .5, .8), (.07, .43, .62), (.07, .4, .5)], .005, 3, caps=(False, False))
        bandA(k, LEA2, (0, .4, .64), (0, .5, .72), .088, .06, 8); bandA(k, T, (0, .43, .664), (0, .5, .72), .094, .022, 8)       # Kummet
        k.add([(-.1, .28, .36), (-.1, .4, .36), (.1, .4, .36), (.1, .28, .36), (-.1, .28, .56), (-.1, .4, .56), (.1, .4, .56), (.1, .28, .56)], [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)], T, 't', jit=.02); [fq(k, [(s * .101, .285, .36), (s * .101, .285, .56), (s * .101, .3, .56), (s * .101, .3, .36)], (s, 0, 0), GOLD) for s in (1, -1)]
def saw(k, p, ry=0):
    """Bügelsäge, flach an der Bordwand"""
    with k.at(p, ry): k.box(STL, (0, -.004, 0), (.005, .024, .27), b=0); pipe(k, WOOD2, [(0, .01, -.13), (0, .12, -.11), (0, .14, 0), (0, .12, .11), (0, .01, .13)], .007, 3, caps=(False, False))
def keg(k, p, s=1., c=WOOD2):
    """Kleines Fass (sparsam)"""
    lat(k, [(.1, 0), (.136, .1), (.136, .22), (.1, .32)], [IRN, c, IRN], 6, p, 0, DARK, s=s)
def u_wagon(k):                                                         # Bauwagen: Esel vor einem schweren Karren mit Balken, Brettern, Zeltbahn, Werkzeug, Fässern und Fähnlein
    k.ao = .25; donkey(k, z0=.06); BED = .32
    [k.rod(WOOD, (s * .125, .29, .7), (s * .16, .3, -.16), .016, 4) for s in (1, -1)]; k.rod(WOOD2, (-.14, .3, .4), (.14, .3, .4), .012, 4)
    k.box(WOOD2, (0, .26, -.56), (.5, .06, .84), b=0); k.box(IRN, (0, .21, -.54), (.6, .03, .03), b=0)
    for s in (1, -1): [k.box(WOOD, (s * .245, .29, z), (.03, .19, .03), b=0) for z in (-.17, -.95)]; k.box(mix(WOOD, WOOD2, .4), (s * .245, .33, -.56), (.018, .1, .8), b=0); k.box(DARK, (s * .247, .43, -.56), (.022, .025, .82), b=0)
    k.box(WOOD, (0, .3, -.96), (.49, .14, .025), b=0); k.box(WOOD, (0, .3, -.16), (.49, .1, .025), b=0)
    [k.box(mix(CUT, WOOD2, i * .3), (0, BED + i * .036, -.62 + (i % 2) * .02), (.13, .034, .92 - i * .04), b=0) for i in range(2)]                                                                       # Bretter
    B = ((-.17, 0), (-.17, .072), (-.1, 0)); [k.box(mix(BARK, WOOD, k.R(0, .5)), (x, BED + y, -.66), (.07, .07, 1.0), b=0) for x, y in B]; [fq(k, [(x - .03, BED + y + .004, -1.161), (x + .03, BED + y + .004, -1.161), (x + .03, BED + y + .066, -1.161), (x - .03, BED + y + .066, -1.161)], (0, 0, -1), CUT) for x, y in B]   # Balken, hinten herausragend
    k.cyl(T, (-.15, .5, -.42), .075, .3, 8, 1, (0, 0, -PI / 2), m='t'); [k.add([(x, .5 + math.cos(i / 8 * TAU) * .05, -.42 + math.sin(i / 8 * TAU) * .05) for i in range(8)], [tuple(range(8))[::q]], tint(T, .8), 't') for x, q in ((-.151, -1), (.151, 1))]; [bandA(k, ROPE, (x, .5, -.42), (x + 1, .5, -.42), .079, .018, 8) for x in (-.1, .08)]   # Zeltbahn, gerollt
    keg(k, (.15, BED, -.82), .58, WOOD2); keg(k, (.17, BED, -.6), .5, WOOD); k.box(WOOD2, (.13, BED, -.26), (.16, .12, .12), b=0)
    with k.at((.13, BED + .14, -.26)): k.rod(WOOD2, (-.06, .0, -.02), (.08, .02, .04), .01, 4); k.box(IRN, (.08, -.012, .04), (.03, .045, .06), (0, .4, 0), b=0)   # Hammer
    k.rod(WOOD2, (.21, .38, -.12), (.18, .62, -.2), .01, 4); k.box(IRN, (.18, .3, -.11), (.07, .1, .012), (.1, 0, 0), b=0)         # Schaufel
    band(k, ROPE, (-.15, BED + .14, -.84), .065, .04, 8); k.add([(-.15 + math.cos(i / 8 * TAU) * .065, BED + .18, -.84 + math.sin(i / 8 * TAU) * .065) for i in range(8)], [tuple(range(8))[::-1]], tint(ROPE, .85))    # Seilrolle
    saw(k, (.27, .31, -.66)); pipe(k, ROPE, [(-.26, .44, -.3), (-.05, .52, -.32), (.1, .52, -.36), (.26, .44, -.38)], .007, 3, caps=(False, False))
    k.rod(WOOD2, (-.23, .4, -.16), (-.23, .96, -.16), .011, 4); dot(k, GOLD, (-.23, .975, -.16), .022); flag(k, (-.23, .86, -.16), .26, .17, 'swallow', 0)
    [wheel(k, i, (s * .3, .22, -.54), .22, .05, 10) for i, s in enumerate((1, -1))]
# ---------- 8 Kundschafter mit Gewehr (Held, einmal je Spieler) ----------
def cartridges(k, s=1, n=5, c=0xb08a4a, y0=.4, y1=.235, o=.004):
    """Patronenhülsen auf der Vorderseite eines Schulterriemens (gleiche Bahn wie strap)"""
    P = [Vector((math.sin(a) * (.106 + o), y0 + (y1 - y0) * i / 3, math.cos(a) * (.0825 + o))) for i, a in enumerate(s * (.98 - 1.96 * i / 3) for i in range(4))]
    for j in range(n):
        u = (j + .5) / n * 3; i = min(int(u), 2); f = u - i; q = P[i].lerp(P[i + 1], f); t = (P[i + 1] - P[i]).normalized(); nv = Vector((q.x, 0, q.z)).normalized(); b = t.cross(nv).normalized(); q = q + nv * .005
        fq(k, [tuple(q + t * x * .009 + b * y * .013) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], tuple(nv), c, jit=0)
def u_pathf(k):                                                         # Kundschafter: langer Reisemantel in Spielerfarbe mit Schulterkragen, Schlapphut mit großer Feder, Halstuch, Patronengurt, Fernrohr, Feldflasche, Rucksack mit Deckenrolle, hohe Stiefel, langes Gewehr mit Bajonett
    BR, BOOT, HAT = 0x5b4a36, 0x2c221c, 0x4b3a2a
    srev(k, [(.158, .05), (.134, .14), (.108, .215)], [(BR, 'v')] + [(T, 't')] * 9, 10, ph=-PI / 10, sq=.84); band(k, tint(T, .8), (0, .05, 0), .159, .018, 10, .84, 't', top=.99)          # Mantelschöße, vorn offen (Hosenstreifen)
    k.cyl(T, (0, HIP + .06, 0), .098, .165, 8, .95, m='t', sq=.76); band(k, LEA2, (0, .2, 0), .104, .032, 8, .8); k.box(GOLD, (0, .206, .082), (.032, .022, .01), b=0); k.box(LEA, (0, .24, .071), (.044, .15, .012), b=0)
    srev(k, [(.136, .325), (.128, .372), (.09, .41), (.06, .425)], [(tint(T, .74), 't')], 8, sq=.84, jit=.02); band(k, GOLD, (0, .319, 0), .1375, .012, 8, .84, top=.99)  # Schulterkragen mit Goldborte
    band(k, RED, (0, .405, 0), .068, .034, 7, .95); two(k, [(-.03, .41, .06), (.03, .41, .06), (.0, .33, .086)], [(0, 1, 2)], RED); dot(k, RED, (0, .408, .068), (.018, .016, .012))      # Halstuch mit Knoten
    strap(k, 1, LEA2, .032, o=.006); cartridges(k, 1, 5, 0xc8a050, o=.008)                                                 # Patronengurt quer über der Brust
    k.rod(GOLD, (-.11, .17, .07), (-.116, .19, -.07), .014, 5); bandA(k, LEA, (-.112, .18, .0), (-.113, .182, -.03), .0155, .03, 5); k.add([(-.11 + math.cos(i / 5 * TAU) * .009, .17 + math.sin(i / 5 * TAU) * .009, .0705) for i in range(5)], [tuple(range(5))], 0x1a2228, jit=0)    # Fernrohr am Gürtel
    k.cyl(0x6a5a40, (.12, .12, -.02), .044, .032, 7, 1, (0, 0, PI / 2)); dot(k, 0x3a2a1e, (.104, .168, -.02), (.008, .014, .008)); k.rod(LEA2, (.104, .156, -.02), (.09, .24, .02), .004, 3)          # Feldflasche
    k.box(LEA, (0, .2, -.115), (.15, .16, .07), b=0); k.box(tint(LEA, .8), (0, .3, -.152), (.152, .065, .012), (.25, 0, 0), b=0); [k.box(LEA2, (x, .21, -.151), (.016, .1, .006), b=0) for x in (-.04, .04)]   # Rucksack
    k.cyl(0x8a7a5a, (-.11, .39, -.12), .036, .22, 7, 1, (0, 0, -PI / 2)); [bandA(k, LEA2, (x, .39, -.12), (x + 1, .39, -.12), .038, .014, 7) for x in (-.075, .06)]     # Deckenrolle obenauf
    head(k, SK, 0x6b4a2e, 0x6b4a2e); k.box(0x6b4a2e, (0, .486, .082), (.07, .014, .016), b=0); widehat(k, .568, HAT, .192, T, 't'); two(k, [(-.12, .58, .08), (-.17, .66, .02), (-.17, .67, -.06), (-.12, .59, -.1)], [(0, 1, 2, 3)], tint(HAT, .85))   # Krempe links hochgeschlagen
    feather(k, (-.13, .62, -.03), .2, CREAM, T, .03, (-.55, 0, .35), 'v'); feather(k, (-.125, .615, -.01), .15, 0xb8402a, 0x2a2420, .022, (-.3, 0, .6)); dot(k, GOLD, (-.148, .625, .0), (.006, .018, .018))
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): k.rod(BR, (0, .01, 0), (0, -.06, 0), .043, 4, .95); k.rod(BOOT, (0, -.168, 0), (0, -.05, 0), .037, 5, 1.12); band(k, tint(BOOT, 1.3), (0, -.072, 0), .046, .03, 6, top=1.08); k.box(BOOT, (0, -.19, .02), (.07, .05, .124), b=0)
    def cuff(k, E, H): a = Vector(E) + (Vector(H) - Vector(E)) * .4; b = Vector(E) + (Vector(H) - Vector(E)) * .62; k.rod(tint(T, .82), a, b, .042, 4, 1.08, m='t')
    arms(k, lambda k: (gunR(k, lambda k, p: musket(k, p, .72, .016, 0x6a3e22, IRN, GOLD, bay=True), T, 't', fist=LEA2), cuff(k, (.05, -.07, .025), (-.03, .015, .105))), lambda k: (gunL(k, T, 't', fist=LEA2, z=.27), cuff(k, (.01, -.05, .115), (.165, .015, .27))), w=1.02)
def u_pathf_1(k):                                                       # berittener Kundschafter (ab der Burgenzeit): Mantel, Hut, Halstuch, Patronengurt und Büchse mit Bajonett wie u_pathf, auf einem Braunen mit Blesse und Satteldecke in Spielerfarbe; Deckenrolle, Satteltaschen und Feldflasche am Sattel statt des Rucksacks. Teile leg0–leg3, armR, armL
    BR, BOOT, HAT = 0x5b4a36, 0x2c221c, 0x4b3a2a
    pferd_s(k, 0x6e4228, 0x231812, sock=0x4a2e1c, blesse=0xe8e0d0); wrap_(k, [(-.17, .1), (.12, .12)], .33)                                       # Brauner mit Blesse, Satteldecke
    k.cyl(0x8a7a5a, (-.15, .6, -.25), .042, .3, 7, 1, (0, 0, -PI / 2)); [bandA(k, LEA2, (x, .6, -.25), (x + 1, .6, -.25), .044, .014, 7) for x in (-.09, .075)]   # Deckenrolle quer hinter dem Sattel
    [k.box(LEA if s > 0 else tint(LEA, .86), (s * .137, .505, -.24), (.042, .11, .11), (0, 0, s * .1), b=0) for s in (1, -1)]                    # Satteltaschen
    k.cyl(0x6a5a40, (.12, .5, .1), .042, .03, 7, 1, (0, 0, PI / 2)); dot(k, 0x3a2a1e, (.137, .548, .1), (.008, .014, .008))                           # Feldflasche vorn am Sattel
    with k.at((0, SY, SZ_)):
        srev(k, [(.152, .1), (.132, .158), (.108, .215)], [(BR, 'v')] + [(T, 't')] * 9, 10, ph=-PI / 10, sq=.84); band(k, tint(T, .8), (0, .1, 0), .153, .016, 10, .84, 't', top=.99)   # Mantelschöße über dem Pferderücken, vorn offen
        k.cyl(T, (0, HIP + .06, 0), .098, .165, 8, .95, m='t', sq=.76); band(k, LEA2, (0, .2, 0), .104, .032, 8, .8); k.box(GOLD, (0, .206, .082), (.032, .022, .01), b=0); k.box(LEA, (0, .24, .071), (.044, .15, .012), b=0)
        srev(k, [(.136, .325), (.128, .372), (.09, .41), (.06, .425)], [(tint(T, .74), 't')], 8, sq=.84, jit=.02); band(k, GOLD, (0, .319, 0), .1375, .012, 8, .84, top=.99)  # Schulterkragen mit Goldborte
        band(k, RED, (0, .405, 0), .068, .034, 7, .95); two(k, [(-.03, .41, .06), (.03, .41, .06), (.0, .33, .086)], [(0, 1, 2)], RED); dot(k, RED, (0, .408, .068), (.018, .016, .012))      # Halstuch mit Knoten
        strap(k, 1, LEA2, .032, o=.006); cartridges(k, 1, 5, 0xc8a050, o=.008)                                                 # Patronengurt quer über der Brust
        k.rod(GOLD, (-.11, .17, .07), (-.116, .19, -.07), .014, 5); bandA(k, LEA, (-.112, .18, .0), (-.113, .182, -.03), .0155, .03, 5)                    # Fernrohr am Gürtel
        head(k, SK, 0x6b4a2e, 0x6b4a2e); k.box(0x6b4a2e, (0, .486, .082), (.07, .014, .016), b=0); widehat(k, .568, HAT, .192, T, 't'); two(k, [(-.12, .58, .08), (-.17, .66, .02), (-.17, .67, -.06), (-.12, .59, -.1)], [(0, 1, 2, 3)], tint(HAT, .85))   # Krempe links hochgeschlagen
        feather(k, (-.13, .62, -.03), .2, CREAM, T, .03, (-.55, 0, .35), 'v'); feather(k, (-.125, .615, -.01), .15, 0xb8402a, 0x2a2420, .022, (-.3, 0, .6)); dot(k, GOLD, (-.148, .625, .0), (.006, .018, .018))
        rlegs_s(k, BR, BOOT)                                                                                                  # Reiterbeine in hohen Stiefeln
    def cuff(k, E, H): a = Vector(E) + (Vector(H) - Vector(E)) * .4; b = Vector(E) + (Vector(H) - Vector(E)) * .62; k.rod(tint(T, .82), a, b, .042, 4, 1.08, m='t')
    arms(k, lambda k: (gunR(k, lambda k, p: musket(k, p, .72, .016, 0x6a3e22, IRN, GOLD, bay=True), T, 't', fist=LEA2), cuff(k, (.05, -.07, .025), (-.03, .015, .105))), lambda k: (gunL(k, T, 't', fist=LEA2, z=.27), cuff(k, (.01, -.05, .115), (.165, .015, .27))), SY, SZ_, w=1.02)
# ---------- 9 Handgeräte (wie t_torch/t_hammer): Ursprung = Griffpunkt in der Faust, Achse +y, wie der Stiel dort um .2 nach vorn (+z) geneigt; Schneide nach +z ----------
def tool_(f):
    def g(k): k.ao = .12; k.cull = False; f(k)
    g.__name__ = f.__name__; return g
BLADE, SHINE = 0xd0d6dd, 0xf6f9fc
def t_sword(k):                                                         # Kurzschwert/Falchion: Griff y -.05….046, Parierstange .046….062, Klinge .062….425 mit breiter, gebogener Schneide vorn
    with k.at((0, 0, 0), 0, 1, .2):
        dot(k, IRN, (0, -.06, 0), (.016, .016, .016)); k.rod(LEA2, (0, -.05, 0), (0, .046, 0), .0115, 5); band(k, IRN, (0, .034, 0), .0125, .012, 5)
        k.box(IRN, (0, .046, .004), (.02, .016, .09), b=0); dot(k, IRN, (0, .054, .052), .011); dot(k, IRN, (0, .054, -.044), .011)
        plate(k, [(-.013, .062), (.015, .062), (.019, .16), (.024, .28), (.021, .35), (.008, .4), (-.02, .425), (-.017, .33), (-.014, .2)], .007, BLADE)
        for q in (1, -1): fq(k, [(q * .0036, .075, -.009), (q * .0036, .075, -.004), (q * .0036, .31, -.008), (q * .0036, .31, -.013)], (q, 0, 0), 0x98a0a9, jit=0); fq(k, [(q * .0036, .08, .011), (q * .0036, .08, .015), (q * .0036, .28, .022), (q * .0036, .34, .017), (q * .0036, .3, .015)], (q, 0, 0), SHINE, jit=0)
def t_knife(k):                                                         # Dolch: Griff y -.04….036, Parierstange, zweischneidige Klinge bis y .21
    with k.at((0, 0, 0), 0, 1, .2):
        dot(k, IRN, (0, -.048, 0), .013); k.rod(LEA2, (0, -.042, 0), (0, .036, 0), .01, 4); k.box(IRN, (0, .036, 0), (.016, .012, .06), b=0)
        plate(k, [(-.012, .048), (.012, .048), (.009, .15), (0, .21), (-.009, .15)], .006, BLADE); [fq(k, [(q * .0031, .055, .0), (q * .0031, .17, .0), (q * .0031, .15, .006), (q * .0031, .055, .007)], (q, 0, 0), SHINE, jit=0) for q in (1, -1)]
ALL = {f.__name__: U(f) for f in (u_sling, u_camel, u_lands, u_pavis, u_corsair, u_sniper, u_wagon, u_pathf, u_pathf_1)} | {f.__name__: tool_(f) for f in (t_sword, t_knife)}
