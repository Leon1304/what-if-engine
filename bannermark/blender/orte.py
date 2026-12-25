# Eroberbare Orte in der Kartenmitte (js/places.js): Alte Mine, Alter Steinbruch, Söldnerlager, Heilquelle, Alter Wachturm. Je 3 × 3 Zellen (4,5 × 4,5), Vorderseite +z.
# Fahnen und Banner in Spielerfarbe (Material t); ohne Besitzer sind sie weiß. Dazu das Feldlager des Helden (js/hero.js), ohne eigene Zellen.
from common import *
from sea import atent
from settle import chips
MOSS, WET1, GOLDO = 0x7f9a52, 0x9aa7a6, 0xf6c83e
def grund(k, c=0x8f8a5e, n=20):
    """Unregelmäßiger Vorplatz statt eines sauberen Vierecks, dazu Grasbüschel und Steine am Rand"""
    k.cyl(c, (0, -.05, 0), 2.12, .07, 14, .94, jit=.05); k.cyl(tint(c, 1.08), (.12, -.03, .3), 1.62, .06, 11, .93, jit=.05)
    for i in range(n):
        a = i / n * TAU + k.R(-.12, .12); r = k.R(1.75, 2.08); x, z = math.sin(a) * r, math.cos(a) * r
        if abs(x) < .5 and z > 0: continue
        k.rock(mix(STONE, STONE3, k.R()), (x, -.02, z), k.R(.07, .15), 8) if i % 3 == 0 else tuft(k, (x, 0, z), k.R(.8, 1.2))
def felsen(k, L, c=0x8c8577, c2=0xaaa292):
    [k.rock(mix(c, c2, k.R()), (x, -.04, z), (rx, h, rz), 14) for x, z, rx, h, rz in L]; [k.blob(MOSS, (x + k.R(-.1, .1), h * .93 - .04, z), (rx * .45, .06, rz * .4), 0, .1) for x, z, rx, h, rz in L if h > .7]
def schiene(k, a, b, w=.3, n=7):
    """Holzschwellen und zwei Eisenschienen"""
    ry = math.atan2(b[0] - a[0], b[1] - a[1]); [k.box(mix(WOOD2, DARK, k.R(0, .5)), (a[0] + (b[0] - a[0]) * (i + .5) / n, .025, a[1] + (b[1] - a[1]) * (i + .5) / n), (w + .16, .035, .085), (0, ry + k.R(-.05, .05), 0), b=0) for i in range(n)]
    ox, oz = math.cos(ry) * w / 2, -math.sin(ry) * w / 2; [k.beam(IRON, (a[0] + s * ox, .07, a[1] + s * oz), (b[0] + s * ox, .07, b[1] + s * oz), .03, .035, 0) for s in (1, -1)]
def lore(k, p, ry=0, erz=GOLDO, fels=0x6d6256):
    with k.at(p, ry):
        k.box(DARK, (0, .11, 0), (.3, .05, .44), b=0)
        for s in (1, -1): k.box(mix(WOOD, IRON, .35), (s * .17, .15, 0), (.04, .22, .5), (0, 0, -s * .14), b=0); k.box(WOOD2, (0, .15, s * .24), (.34, .21, .04), b=0); [k.box(IRON, (s * .19, .15, z), (.03, .24, .04), (0, 0, -s * .14), b=0) for z in (-.17, .17)]; [k.cyl(IRON, (s * .17 - .015, .075, z), .075, .03, 9, 1, (0, 0, -PI / 2)) for z in (-.14, .14)]
        for i in range(9): k.rock(erz if i % 3 == 0 else fels, (k.R(-.1, .1), .28 + k.R(0, .06), k.R(-.17, .17)), k.R(.05, .085), 8)
def pmine(k):                                                           # Stollen im Fels mit Holzzimmerung, Gleis, Lore, Haspel
    k.ao = .8; grund(k, 0x8a7b58)
    felsen(k, [(-1.15, -1.0, .95, 1.55, .85), (.05, -1.25, 1.05, 2.05, .8), (1.2, -1.0, .85, 1.35, .85), (-1.6, -.25, .5, .8, .55), (1.62, -.3, .46, .65, .5), (.62, -.85, .5, 1.75, .5), (-.6, -.85, .5, 1.7, .5)], 0x84796a, 0xa09381)
    k.box(0x17110d, (0, 0, -.52), (.98, 1.06, .5), b=0); k.box(0x241b14, (0, .02, -.25), (.86, .02, .3), b=0)
    for z in (-.2, .04):                                                 # Türstock: zwei Stempel, Kappe
        [k.rod(mix(WOOD, DARK, .25), (s * .56, 0, z), (s * .47, 1.12, z), .075, 7) for s in (1, -1)]; k.rod(mix(WOOD, WOOD2, .5), (-.74, 1.16, z), (.74, 1.16, z), .085, 7); [k.box(IRON, (s * .5, .98, z + .06), (.1, .05, .05), b=0) for s in (1, -1)]
    [k.box(mix(WOOD2, WOOD, k.R()), (-.6 + i * .2, 1.24, -.09), (.18, .045, .46), (0, k.R(-.05, .05), 0), b=0) for i in range(7)]; [k.beam(WOOD2, (s * .5, .8, .05), (s * .25, 1.1, .05), .05, .05, 0) for s in (1, -1)]
    schiene(k, (0, -.35), (.12, 1.55), .3, 10); lore(k, (.07, .04, .98), .06)
    for x, y, z, r in ((-.78, .62, -.3, .1), (.82, .8, -.33, .09), (-1.1, .95, -.32, .11), (1.22, .55, -.25, .1), (.7, 1.42, -.42, .08), (-.62, 1.4, -.42, .09), (1.42, .9, -.42, .08)): k.rock(GOLDO, (x, y, z), r, 7); k.ball(0xffe27a, (x + .03, y + r * .8, z + r * .55), r * .4, 0, .1, m='g')
    with k.at((-1.28, 0, .72), .5):                                      # Haspel über dem Schacht
        k.cyl(0x17110d, (0, .012, 0), .3, .02, 9); [k.box(mix(WOOD, WOOD2, k.R()), (math.sin(a) * .34, 0, math.cos(a) * .34), (.28, .15, .07), (0, a, 0), b=0) for a in [i / 8 * TAU for i in range(8)]]
        [(k.beam(WOOD, (s * .4, 0, -.2), (s * .4, .78, 0), .055, .055, 0), k.beam(WOOD, (s * .4, 0, .2), (s * .4, .78, 0), .055, .055, 0)) for s in (1, -1)]; k.rod(WOOD2, (-.5, .76, 0), (.5, .76, 0), .04, 7); k.rod(ROPE, (-.17, .76, 0), (.17, .76, 0), .065, 8); k.rod(ROPE, (0, .72, .06), (0, .3, .06), .012, 4); k.cyl(WOOD, (0, .16, .06), .085, .14, 8, 1.2); k.rod(IRON, (.5, .76, 0), (.5, .92, .06), .016, 4); k.rod(WOOD, (.5, .92, .06), (.64, .92, .06), .018, 4)
    [k.rock(mix(0x6d6256, 0x8c7f6c, k.R()), (1.35 + k.R(-.3, .3), 0, .72 + k.R(-.28, .28)), k.R(.09, .2), 9) for _ in range(9)]; [k.rock(GOLDO, (1.35 + k.R(-.2, .2), .16, .74 + k.R(-.2, .2)), .06, 7) for _ in range(4)]
    k.rod(WOOD, (.86, 0, 1.36), (.98, .52, 1.2), .018, 5); k.beam(IRON, (.82, .5, 1.2), (1.14, .53, 1.2), .03, .035, 0); barrel(k, (-.72, 0, .36), .95); crate(k, (.76, 0, .32), .28, .3); torch(k, (-.7, .0, .12), .95); torch(k, (.74, 0, .12), .95)
    hang(k, (0, 1.12, .16), .5, .5); mast(k, (-.05, 1.95, -1.2), 1.15, .8, .5)
def block(k, p, s, ry=0, c=0xb9b5aa):
    with k.at(p, ry): k.box(mix(c, 0xd8d4c8, k.R(0, .6)), (0, 0, 0), s, b=.02); [k.box(tint(c, .8), (x * s[0] * .3, s[1] * k.R(.3, .7), s[2] / 2), (.03, .1, .02), b=0) for x in (-1, 0, 1)]
def pquarry(k):                                                         # Abbauwand in Stufen, behauene Quader, Tretkran mit Block
    k.ao = .8; grund(k, 0xa39d88); C1, C2 = 0xaaa598, 0xc9c4b6
    for j, (z, d, h) in enumerate(((-1.62, .7, 1.75), (-1.12, .6, 1.15), (-.66, .5, .58))):      # drei Bänke aus einzeln gebrochenen Blöcken
        x = -1.78 + j * .1
        while x < 1.7 - j * .16:
            w = k.R(.34, .62); k.box(mix(C1, C2, k.R()), (x + w / 2, -.03, z + k.R(-.05, .05)), (w * .97, h * k.R(.88, 1.08), d), (0, k.R(-.05, .05), 0), b=.03)
            for y in (.3, .62, .95, 1.3):
                if y < h - .1: k.box(tint(C1, .72), (x + w / 2, y, z + d / 2 + .035), (w * .9, .025, .02), b=0)
            [k.box(tint(C1, .66), (x + w * f, h * .55, z + d / 2 + .04), (.02, .24, .02), b=0) for f in (.3, .65)]; x += w
    [k.blob(MOSS, (x, y, z), (.26, .06, .15), 0, .1) for x, y, z in ((-1.2, 1.72, -1.6), (.5, 1.75, -1.65), (1.2, 1.14, -1.15))]
    for x, z, s, a in ((-1.42, .5, (.5, .3, .36), .1), (-1.38, .92, (.46, .28, .34), -.06), (-1.42, .7, (.48, .28, .36), .3)): block(k, (x, .29 if a == .3 else 0, z), s, a)
    block(k, (1.52, 0, 1.0), (.42, .3, .4), .5); [k.rock(mix(C1, C2, k.R()), (k.R(-.5, .5) - .3, 0, k.R(-.2, .3)), k.R(.06, .14), 8) for _ in range(10)]; chips(k, -.9, 1.3, .9, .5, 12)
    with k.at((.72, 0, .42), -.45):                                      # Kran: Mast, Ausleger, Tretrad, hängender Block
        [k.beam(WOOD, (a * .5, 0, b * .5), (0, .12, 0), .09, .09, 0) for a, b in ((1, 1), (-1, 1), (1, -1), (-1, -1))]; k.rod(WOOD, (0, 0, 0), (0, 1.95, 0), .075, 8, .8); k.beam(WOOD2, (0, 1.35, 0), (-1.12, 2.12, 0), .08, .08, 0); k.beam(WOOD2, (0, 1.9, 0), (-.62, 1.75, 0), .055, .055, 0); k.rod(ROPE, (0, 1.95, 0), (-1.1, 2.12, 0), .014, 4); k.rod(ROPE, (-1.1, 2.1, 0), (-1.1, 1.12, 0), .016, 4); k.cyl(IRON, (-1.1, 2.06, -.03), .07, .06, 8, 1, (PI / 2, 0, 0))
        with k.at((-1.1, .72, 0), .5): k.box(mix(C2, 0xe2ded2, .5), (0, 0, 0), (.42, .28, .32), b=.02); k.box(ROPE, (0, -.01, 0), (.05, .3, .34), b=0); [k.rod(ROPE, (s * .02, .28, 0), (0, .42, 0), .012, 4) for s in (1, -1)]
        for z in (.2, .44):
            for i in range(12): a, b = i / 12 * TAU, (i + 1) / 12 * TAU; k.beam(WOOD2, (math.cos(a) * .48, .62 + math.sin(a) * .48, z), (math.cos(b) * .48, .62 + math.sin(b) * .48, z), .05, .035, 0)
            [k.beam(WOOD, (math.cos(a) * .46, .62 + math.sin(a) * .46, z), (-math.cos(a) * .46, .62 - math.sin(a) * .46, z), .035, .03, 0) for a in (0, PI / 3, 2 * PI / 3)]
        [k.box(WOOD, (math.cos(a) * .47, .62 + math.sin(a) * .47 - .02, .32), (.05, .04, .24), (0, 0, a), b=0) for a in [i / 12 * TAU for i in range(12)]]; k.rod(IRON, (0, .62, 0), (0, .62, .52), .03, 6)
    with k.at((-.35, .02, 1.25), .2): [k.rod(WOOD, (-.32, .04, z), (.32, .04, z), .035, 6) for z in (-.2, 0, .2)]; block(k, (0, .075, 0), (.52, .3, .4))
    k.rod(WOOD, (-1.0, 0, .36), (-.9, .5, .3), .017, 5); k.box(IRON, (-.9, .46, .3), (.2, .08, .08), (0, .3, 0), b=0); barrel(k, (1.72, 0, .3), .85); mast(k, (-1.05, 1.68, -1.62), 1.2, .8, .5); hang(k, (.1, 1.12, -.8), .55, .72)
def pmerc(k):                                                           # Drei Zelte um ein Feuer, Waffenständer, Kampfpuppe, Palisade hinten
    k.ao = .75; grund(k, 0x86764e); CV, CV2 = 0xcbb98f, 0xa8966e
    for i in range(17): a = -2.25 + i * .275 + PI; x, z = math.sin(a) * 1.98, math.cos(a) * 1.98; h = k.R(.72, .92); k.rod(mix(WOOD, BARK, k.R()), (x, -.02, z), (x * 1.01, h, z * 1.01), .075, 6); k.cone(CUT, (x * 1.01, h, z * 1.01), .075, .14, 6)
    k.tube(WOOD2, [(math.sin(a) * 1.9, .5, math.cos(a) * 1.9) for a in [-2.25 + i * .44 + PI for i in range(11)]], .025, 4)
    atent(k, (-1.0, .02, -.72), 1.15, 1.35, 1.0, .75, CV, CV2); atent(k, (1.02, .02, -.74), 1.1, 1.3, .95, -.72, 0xb8a27a, 0x8f7c58)
    with k.at((0, 0, -1.12)):                                            # Zelt des Hauptmanns: rund, Dach in Spielerfarbe gestreift
        k.cyl(CV, (0, 0, 0), .62, .72, 12, .97); [k.box(tint(CV2, .85), (math.sin(a) * .615, .02, math.cos(a) * .615), (.03, .7, .03), (0, a, 0), b=0) for a in [i / 12 * TAU for i in range(12)]]; k.box(0x241a12, (0, 0, .59), (.34, .56, .06), b=0); [k.box(tint(CV, 1.08), (s * .23, 0, .63), (.14, .58, .03), (0, s * .35, 0), b=0) for s in (1, -1)]
        for i in range(12): a, b = i / 12 * TAU, (i + 1) / 12 * TAU; k.add([(math.sin(a) * .76, .66, math.cos(a) * .76), (math.sin(b) * .76, .66, math.cos(b) * .76), (0, 1.32, 0), (math.sin((a + b) / 2) * .77, .54, math.cos((a + b) / 2) * .77)], [(0, 1, 2), (0, 3, 1), (1, 3, 0)], T if i % 2 else CV, 't' if i % 2 else 'v', jit=.02)
        mast(k, (0, 1.28, 0), .85, .7, .44)
    fire(k, (0, .02, .42), 1.3); [k.rod(BARK, (s * .36, 0, .42), (s * .3, .56, .42), .024, 5) for s in (1, -1)]; k.rod(BARK, (-.4, .54, .42), (.4, .54, .42), .018, 5); k.rod(IRON, (0, .54, .42), (0, .4, .42), .009, 3); k.cyl(0x3a3a3e, (0, .24, .42), .09, .13, 8, 1.25); [log(k, (math.sin(a) * .72, .0, .42 + math.cos(a) * .66), .55, .075, a, mix(BARK, WOOD, .3)) for a in (1.2, -1.25, .1)]
    rackw(k, (1.5, 0, .45), -1.2, 'spear', 5, .78); dummy(k, (-1.5, 0, .5), 1, .8); buckler(k, (1.02, .2, 1.22), .2, T, GOLD, .3, -.35); barrel(k, (-1.32, 0, 1.12), .95); barrel(k, (-1.05, 0, 1.34), .85); crate(k, (1.42, 0, 1.12), .3, .3); sack(k, (1.15, 0, 1.45), 0xc2ad86, .95)
    [k.cyl(GOLDO, (-1.3 + k.R(-.09, .09), .33, 1.12 + k.R(-.08, .08)), .04, .014, 7) for _ in range(6)]; standard(k, (-.62, 0, 1.55), 1.45, .42, .7); standard(k, (.62, 0, 1.55), 1.45, .42, .7)
def pspring(k):                                                         # Quelle in einem Steinbecken, Wasserlauf über bemooste Felsen, Säulenring mit Tüchern
    k.ao = .8; grund(k, 0x7c935a, 26); [k.box(mix(STONE2, MARBLE, k.R(0, .7)), (math.sin(a) * r, .0, math.cos(a) * r), (.3, .045, .26), (0, a + k.R(-.1, .1), 0), b=.01) for r, n in ((1.42, 22), (1.72, 26)) for a in [i / n * TAU for i in range(n)] if k.r.random() < .82]
    k.cyl(0x7f8a86, (0, -.02, .15), 1.18, .1, 16); k.cyl(0x3f97a8, (0, .07, .15), 1.04, .07, 16); k.cyl(0x8fe0e2, (0, .135, .15), .86, .012, 14, m='g')
    for i in range(18): a = i / 18 * TAU; k.box(mix(WET1, MARBLE, k.R(0, .8)), (math.sin(a) * 1.13, .0, .15 + math.cos(a) * 1.13), (.38, .25 * k.R(.92, 1.08), .2), (0, a, 0), b=.025)
    felsen(k, [(-.35, -1.05, .55, 1.05, .45), (.38, -1.1, .55, 1.3, .45), (0, -1.45, .8, 1.55, .5), (-.95, -1.25, .42, .6, .4), (1.0, -1.2, .4, .7, .4)], 0x7d8580, 0xa7aea6)
    W = [(0, 1.16, -1.0), (0, 1.1, -.74), (.03, .72, -.62), (.02, .4, -.52), (.02, .16, -.4)]                                                        # Wasserfall
    for i in range(4): a, b = W[i], W[i + 1]; w0, w1 = .15 + i * .035, .15 + (i + 1) * .035; k.add([(a[0] - w0, a[1], a[2]), (a[0] + w0, a[1], a[2]), (b[0] + w1, b[1], b[2]), (b[0] - w1, b[1], b[2])], [(0, 3, 2, 1), (0, 1, 2, 3)], 0x9be4ea if i % 2 else 0x6cc4d2, 'g' if i % 2 else 'v', jit=.02)
    [k.ball(0xe8fbfb, (k.R(-.24, .24), .15, -.36 + k.R(-.06, .1)), k.R(.03, .06), 0, m='v') for _ in range(9)]; [k.rock(WET1, (s * .3, .1, -.42), .14, 8) for s in (1, -1)]
    for a in (.95, 2.05, -.95, -2.05):
        x, z = math.sin(a) * 1.62, .1 + math.cos(a) * 1.5; column(k, (x, 0, z), 1.3, .11, mix(MARBLE, STONE2, .25)); k.blob(MOSS, (x, .06, z + .12), (.14, .07, .1), 0, .1)
    for s in (1, -1): x, z0, z1 = s * math.sin(.95) * 1.62, .1 + math.cos(2.05) * 1.5, .1 + math.cos(.95) * 1.5; X = s * math.sin(2.05) * 1.62; k.beam(mix(MARBLE, STONE2, .3), (X, 1.36, z0 - .12), (x, 1.36, z1 + .12), .2, .13, .01); hang(k, ((x + X) / 2, 1.3, (z0 + z1) / 2), .62, .72, s * PI / 2)
    [k.blob(mix(LEAF, LEAF2, k.R()), (x, .14, z), (.2, .16, .18), 1, .12) for x, z in ((-1.35, 1.25), (1.4, 1.2), (-1.75, -.55), (1.75, -.6))]; [flower(k, (x, 0, z)) for x, z in ((-1.2, 1.5), (-1.5, 1.05), (1.25, 1.45), (1.6, 1.0), (-1.85, -.3), (1.85, -.35), (-1.05, 1.55), (1.1, 1.58))]
    [k.add([(math.cos(q) * .1 + x, .152, math.sin(q) * .1 + z) for q in [i / 7 * 5.6 for i in range(8)]] + [(x, .152, z)], [(8, i + 1, i) for i in range(7)], 0x5f9a4a, jit=.05) for x, z in ((-.5, .6), (-.32, .78), (.55, .5), (.2, .85))]; jar(k, (.62, 0, 1.6), 1.1); jar(k, (.85, 0, 1.5), .9); mast(k, (0, 1.5, -1.45), 1.05, .8, .5)
def pwatch(k):                                                          # Halb verfallener Rundturm mit neuem Holzaufbau, Leiter, Feuerkorb
    k.ao = .85; grund(k, 0x8b8a62); C1 = 0x9b9688
    felsen(k, [(-.85, -.85, .6, .42, .55), (.9, -.8, .55, .36, .5), (1.05, .35, .4, .28, .4), (-1.1, .3, .4, .3, .42)], 0x827c70, 0x9d968a)
    k.cyl(tint(C1, .8), (0, -.02, -.15), 1.0, .34, 14, .95); R = 14
    for y in range(13):                                                 # Mauerwerk Stein für Stein, oben ausgebrochen
        r = .86 - y * .012
        for i in range(R):
            a = (i + .5 * (y % 2)) / R * TAU
            if y > 9 and math.cos(a - 2.3) > (.2 if y > 11 else .55): continue
            k.box(mix(C1, k.pick([STONE2, STONE3, C1]), k.R(0, .7)), (math.sin(a) * r, .3 + y * .165, -.15 + math.cos(a) * r), (TAU * r / R * .97, .16, .2), (0, a + k.R(-.03, .03), 0), b=.02)
    k.cyl(tint(C1, .55), (0, .3, -.15), .76, 1.9, 12, .92); door(k, (0, .28, .73), 0, .42, .7, 'arch'); steps(k, (0, 0, .98), .6, 3, STONE2); [slit(k, (math.sin(a) * .87, y, -.15 + math.cos(a) * .87), a, .3) for a, y in ((1.3, 1.2), (-1.3, 1.2), (.35, 1.65), (-.6, 1.75))]
    [k.blob(MOSS, (math.sin(a) * .88, y, -.15 + math.cos(a) * .88), (.16, .13, .08), 0, .12) for a, y in ((2.2, .6), (-2.0, .9), (-.9, .45), (.8, .5), (2.7, 1.5))]
    P = [(s * .78, z) for s in (1, -1) for z in (-.86, .56)]; k.box(mix(WOOD2, WOOD, .4), (0, 2.42, -.15), (1.9, .08, 1.76), b=0); [k.box(mix(WOOD, WOOD2, k.R()), (-.86 + i * .19, 2.5, -.15), (.18, .04, 1.84), b=0) for i in range(10)]
    for x, z in P: k.rod(WOOD, (x * .8, 1.95, -.15 + (z + .15) * .8), (x * 1.12, 2.45, -.15 + (z + .15) * 1.12), .05, 6); k.rod(WOOD, (x * 1.1, 2.5, -.15 + (z + .15) * 1.1), (x * 1.1, 3.35, -.15 + (z + .15) * 1.1), .05, 6)
    for a, b in (((-.86, .63), (.86, .63)), ((-.86, -.93), (.86, -.93)), ((-.86, -.93), (-.86, .63)), ((.86, -.93), (.86, .63))): [k.beam(WOOD2, (a[0], y, a[1]), (b[0], y, b[1]), .045, .05, 0) for y in (2.72, 2.92)]; n = 6; [k.box(mix(WOOD, CUT, k.R(0, .4)), (a[0] + (b[0] - a[0]) * (i + .5) / n, 2.54, a[1] + (b[1] - a[1]) * (i + .5) / n), (.22 if a[1] == b[1] else .035, .36, .035 if a[1] == b[1] else .22), b=0) for i in range(n)]
    with k.at((0, 3.36, -.15), 0, .8): conic(k, SHINGLE, 0x8a6242, (0, 0, 0), 1.5, .85, 12, 4, .06)
    ladder(k, (1.02, 0, .5), (.88, 2.5, .05), .24); k.cyl(IRON, (-.45, 2.54, .3), .1, .2, 7, 1.3); k.ball(EMBER, (-.45, 2.77, .3), .1, 0, .2, m='g'); k.mark('fire', (-.45, 2.78, .3))
    [k.rock(mix(C1, STONE3, k.R()), (math.sin(a) * r, 0, -.15 + math.cos(a) * r), k.R(.09, .2), 9) for a, r in ((2.0, 1.35), (2.3, 1.5), (2.5, 1.25), (2.2, 1.65), (2.75, 1.45), (-2.4, 1.5))]; hang(k, (0, 1.86, .8), .56, .8); hang(k, (0, 3.0, .7), .9, .36, tail=2); mast(k, (0, 3.98, -.15), .9, .75, .48); barrel(k, (-1.3, 0, .95), .9); crate(k, (1.35, 0, 1.05), .28, .4)
def feldlager(k):                                                       # Feldlager des Helden: Zelt, Feuer, Verbandskiste, Banner
    k.ao = .6; atent(k, (-.72, .0, -.5), 1.0, 1.15, .86, .6, 0xe6dcc0, 0xc9bb98); fire(k, (.35, .0, .25), 1.05); [log(k, (.35 + math.sin(a) * .56, 0, .25 + math.cos(a) * .52), .46, .065, a, mix(BARK, WOOD, .3)) for a in (1.3, 2.9)]; crate(k, (.95, 0, -.45), .32, .3); k.box(0xf4efe2, (.95, .26, -.45), (.3, .03, .3), (0, .3, 0), b=0); [k.box(0xb8322a, (.95, .285, -.45), d, (0, .3, 0), b=0) for d in ((.2, .012, .06), (.06, .012, .2))]
    [(k.rod(0xe6dcc0, (x, .05, z), (x + .22, .05, z + .08), .05, 6)) for x, z in ((.62, -.95), (.6, -.8))]; sack(k, (-.15, 0, -1.05), 0xc2ad86, .85); jar(k, (1.2, 0, -.05), .9); standard(k, (.25, 0, -.85), 1.7, .5, .85)
ALL = {f.__name__: f for f in (pmine, pquarry, pmerc, pspring, pwatch, feldlager)}
