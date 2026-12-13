# Siedeln: Lager, Sägewerk, Waffenmacher, Waren, Karren, Baustelle, Vorposten und Grenzpfähle. Vorderseite +z, Boden y = 0, Zelle 1.5.
# Offene Hallen: das Dach steigt nach vorn an (lean) oder sitzt hoch, damit die Spielkamera (schräg von vorn oben) die Waren darunter sieht.
from parts import *
import age0 as A0, age1 as A1, age2 as A2
WHITE, CREAM, BLUE, RED, GOLD, STEEL, BRONZE, ROPE, CLOTH = 0xf4efe4, 0xeadcc0, 0x3f78a8, 0xb5432f, 0xd9b04a, 0xc9ccd0, 0xc98a3a, 0xd9c79a, 0xf4f0e8
# ---------- Bauteile ----------
def lean(k, kind, p, w, d, h, over=.15):
    """Pultdach, das nach vorn (+z) ansteigt: hinten p.y, vorne p.y + h"""
    with k.at(p, PI): shed(k, kind, (0, 0, 0), w, d, h, over)
    k.beam(DARK, (p[0] - w / 2 - .06, p[1] + h - .07, p[2] + d / 2 - .05), (p[0] + w / 2 + .06, p[1] + h - .07, p[2] + d / 2 - .05), .08, .09, 0)
def post(k, x, z, h, kind='sq', c=WOOD, y=0, foot=True):
    if kind == 'rod': k.rod(c, (x, y, z), (x + k.R(-.02, .02), y + h, z), .05, 6, .85); foot and k.rock(STONE, (x + .05, y, z + .05), k.R(.07, .1), 8)
    else: foot and k.box(STONE2, (x, y, z), (.2, .1, .2), b=0); k.box(c, (x, y, z), (.11, h, .11), b=0)
def brace(k, x, z, h, q=1, y=0, c=WOOD): [k.beam(c, (x, y + h - .34, z), (x + s * .27, y + h - .03, z), .06, .06, 0) for s in ((1, -1) if q == 0 else (q,))]      # Kopfband
def along(k, a, b):
    """Rahmen mit x-Achse von a nach b (x/z), Ursprung in der Mitte"""
    return k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0]))
def wattle(k, a, b, h=.7, y=0):
    """Flechtwand"""
    L = math.dist(a, b)
    with along(k, a, b):
        k.box(0x7d5f3a, (0, y, 0), (L, h, .035), b=0); n = max(3, round(h / .16)); [k.rod(mix(WOOD2, STRAW2, k.R()), (-L / 2 - .02, y + h * (i + .5) / n, q * .02), (L / 2 + .02, y + h * (i + .5) / n + k.R(-.02, .02), q * .02), h / n * .42, 4) for i in range(n) for q in (1, -1)]
        m = max(1, round(L / .7)); [k.rod(BARK, (-L / 2 + L * i / m, 0, 0), (-L / 2 + L * i / m, y + h * 1.08, 0), .032, 5) for i in range(m + 1)]
def boards(k, a, b, h, c=WOOD2, y=0, t=.04):
    """Bretterwand"""
    L = math.dist(a, b); n = max(2, round(L / .15))
    with along(k, a, b): [k.box(mix(c, WOOD, k.R(0, .8)), (-L / 2 + L * (i + .5) / n, y, 0), (L / n * .93, h * k.R(.97, 1.0), t), b=0) for i in range(n)]; [k.box(DARK, (0, y + h * f, 0), (L, .06, t + .04), b=0) for f in (.15, .8)]
def mat(k, x, z, y=.045): k.box(mix(STRAW2, HIDE, k.R(0, .6)), (x, y, z), (.57, .018, .57), (0, k.R(-.05, .05), 0), b=0); [k.box(mix(STRAW, BARK, .35), (x + q * .16, y + .014, z), (.03, .008, .56), b=0) for q in (-1, 0, 1)]
def pallet(k, x, z, y=.045, c=WOOD2):
    [k.box(DARK, (x + q * .2, y, z), (.07, .035, .54), b=0) for q in (1, -1)]; [k.box(mix(c, CUT, k.R(0, .5)), (x, y + .033, z + (i - 1.5) * .145), (.58, .022, .125), b=0) for i in range(4)]
def slab(k, x, z, y=.045, c=STONE2): k.box(mix(c, MARBLE, k.R(0, .6)), (x, y, z), (.59, .03, .59), (0, k.R(-.02, .02), 0), b=.01)
def places(k, X, Z, kind=pallet, y=.045, top=.055):
    """Freie Stapelplätze: je einer pro Kreuzung, erst die hintere Reihe (unter Dach), dann die vordere"""
    for z in Z:
        for x in X: kind and kind(k, x, z, y); k.mark('spots', (x, y + (top if kind is pallet else .025 if kind is mat else .03 if kind else 0), z), 0)
def amphora(k, p, s=1., c=TERRA, rx=0):
    with k.at(p, k.R(0, 6), s, rx): k.cyl(c, (0, 0, 0), .03, .16, 7, 2.9); k.cyl(c, (0, .16, 0), .087, .12, 7, .42); k.cyl(tint(c, 1.12), (0, .28, 0), .036, .09, 6, 1.0); k.cyl(tint(c, .85), (0, .36, 0), .05, .025, 6); [k.tube(c, [(q * .035, .34, 0), (q * .085, .31, 0), (q * .075, .22, 0)], .012, 3) for q in (1, -1)]
def dolium(k, p, s=1., c=0xb8714a):
    with k.at(p, k.R(0, 6), s): k.cyl(c, (0, 0, 0), .17, .16, 10, 1.35); k.cyl(c, (0, .16, 0), .23, .16, 10, .72); k.cyl(tint(c, 1.15), (0, .31, 0), .18, .035, 10); k.cyl(WOOD2, (0, .34, 0), .15, .02, 8); k.box(DARK, (0, .355, 0), (.24, .02, .05), b=0)
def shelf(k, p, w, h=.75, ry=0, kind='jar', rows=2):
    """Regal an der Rückwand"""
    with k.at(p, ry):
        [k.box(DARK, (q * w / 2, 0, 0), (.05, h, .24), b=0) for q in (1, -1)]
        for j in range(rows):
            y = .07 + j * (h - .05) / rows; k.box(WOOD2, (0, y, 0), (w, .035, .24), b=0); n = max(2, int(w / .23))
            for i in range(n):
                x = -w / 2 + w * (i + .5) / n; a = (i + j) % 4
                if kind == 'jar': jar(k, (x, y + .035, 0), .72, mix(TERRA, k.pick([0xd9a06a, TERRA2]), k.R()))
                elif a == 0: crate(k, (x, y + .035, 0), .16, 0)
                elif a == 1: k.cyl(k.pick([0xb5563e, BLUE, 0xe0cfa8]), (x - .07, y + .09, 0), .05, .15, 6, 1, (0, 0, -PI / 2))
                elif a == 2: jar(k, (x, y + .035, 0), .6)
                else: sack(k, (x, y + .035, 0), 0xe4d4b0, .6)
def hoist(k, p, ry=0, load='sack'):
    """Ladebaum mit Seil und Last"""
    with k.at(p, ry): k.beam(DARK, (0, 0, -.25), (0, 0, .5), .08, .08); k.beam(DARK, (0, -.28, 0), (0, -.02, .34), .05, .05, 0); k.cyl(IRON, (-.02, -.06, .44), .05, .04, 8, 1, (0, 0, -PI / 2)); k.rod(ROPE, (0, -.05, .48), (0, -.52, .48), .01, 3); sack(k, (0, -.8, .48), 0xe4d4b0, .95) if load == 'sack' else crate(k, (0, -.74, .48), .22)
def pilasters(k, X, z, h, y=0, c=MARBLE): [k.box(c, (x, y, z), (.16, h, .08)) for x in X]
# ---------- 1. Lager ----------
def store(k, a, l, v): [store0, store1, store2][a](k, l, v)
X4 = lambda x0, p=.67: [x0 + (i - 1.5) * p for i in range(4)]
def store0(k, l, v):
    yard(k, 3.7 + l * .2, 2.5 + l * .08, 0x8a6b42, 21)
    if v == 0:                                                           # Flechtdach auf Pfosten → Pfostenhalle
        x0 = -.3 if l > 1 else -.2; W = 2.75 if l < 3 else 2.95; y = 0 if l < 3 else .13
        if l == 3: k.box(0x4a3a2c, (x0, 0, -.35), (W - .1, .08, 1.9), b=0); [k.box(mix(WOOD2, WOOD, k.R()), (x0 - W / 2 + W * (i + .5) / 15, .08, -.35), (W / 15 * .93, .05, 2.02 * k.R(.97, 1.02)), b=0) for i in range(15)]; [k.box(DARK, (x0 + q, 0, .72), (.5, .06, .16), b=0) for q in (-.4, .6)]
        places(k, X4(x0), (-.2, .46), mat if l < 3 else None, .045 if l < 3 else .13)
        if l < 3:
            for x in [x0 - W / 2 + .06 + i * (W - .12) / (l + 1) for i in range(l + 2)]: post(k, x, -1.12, .95, 'rod', BARK); (l == 2 or abs(x - x0) > W * .4) and post(k, x, .12, 1.42, 'rod', BARK)
            lean(k, 'thatch' if l == 2 else 'moss', (x0, .9, -.5), W + .1, 1.35, .5); wattle(k, (x0 - W / 2 + .05, -1.1), (x0 + W / 2 - .05, -1.1), .5 if l == 1 else .8)
        else:
            for x in (x0 - W / 2 + .05, x0 - W / 6, x0 + W / 6, x0 + W / 2 - .05): post(k, x, -1.2, 1.5, 'rod', BARK); post(k, x, .08, 1.5, 'rod', BARK)
            [k.rod(BARK, (x0 - W / 2 - .1, 1.45, z), (x0 + W / 2 + .1, 1.45, z), .05, 6) for z in (-1.2, .08)]; roof(k, 'thatch', (x0, 1.46, -.56), W, 1.3, .72, .17); wattle(k, (x0 - W / 2 + .05, -1.18), (x0 + W / 2 - .05, -1.18), .95, .13); [wattle(k, (x0 + q * (W / 2 - .05), -1.15), (x0 + q * (W / 2 - .05), -.35), .7, .13) for q in (1, -1)]
        [jar(k, (x0 - 1.05 + i * .24, .045 if l < 3 else .13, -.88), k.R(.85, 1.05), mix(TERRA2, 0x9a7a52, k.R())) for i in range(2 + l * 2)]
        if l == 1: [log(k, (1.45, 0, -.55 + i * .2), .6, .08, .1) for i in range(2)]; basket(k, (1.45, 0, .2)); basket(k, (1.68, 0, .42), .9, 0xe6a52e)
        if l == 2: A0.rack(k, (1.55, 0, -.35), .15, 'meat', .6); basket(k, (1.5, 0, .45), 1.2); sack(k, (1.75, 0, .1)); jar(k, (1.35, 0, .12), 1.3)
        if l == 3:                                                      # Speicher auf Stelzen gegen Mäuse
            with k.at((1.62, 0, -.45)):
                for q in (1, -1):
                    for z in (.3, -.3): k.rod(BARK, (q * .3, 0, z), (q * .28, .5, z), .045, 6); k.cyl(STONE2, (q * .28, .48, z), .1, .045, 8)
                k.cyl(WOOD2, (0, .52, 0), .5, .05, 10)
            A0.hut(k, (1.62, .56, -.45), .44, .42, .5, 0, 'wattle'); ladder(k, (1.62, 0, .42), (1.62, .6, .08), .2); basket(k, (1.3, 0, .6)); banner(k, (-2.0, 0, .55), 1.2, 0xc9822e, .2); A0.skull(k, (x0, 1.5, .24), .8); k.smoke.clear()
    else:                                                                # Erdkeller: Hügel mit Holztor, Vordächer zu beiden Seiten
        R = 1.35 + l * .22; H = .62 + l * .12
        k.blob(0x7d9a48, (0, -.06, -.86), (R, H, .6), 3, .035, jit=.1); [k.blob(mix(0x6b8a3c, 0x97a84e, k.R()), (k.R(-.75, .75) * R, H * k.R(.45, .75), -.86 + k.R(-.2, .25)), (k.R(.12, .25), .06, k.R(.1, .2)), 1, .2) for _ in range(5 + l * 2)]
        [tuft(k, (x, H * math.sqrt(max(0, 1 - (x / R) ** 2)) * .93 - .06, -.86), 1.2) for x in [k.R(-.8, .8) * R for _ in range(6)]]; [k.rock(k.pick([STONE, STONE2]), (q * k.R(.5, R * .95), 0, -.42 + k.R(-.08, .06)), k.R(.1, .17), 10) for q in (1, -1) for _ in range(3 + l)]
        k.box(0x1f150d, (0, 0, -.42), (.62, .72, .3), b=0); [k.rod(BARK, (q * .36, 0, -.24), (q * .33, .82, -.24), .07, 7) for q in (1, -1)]; k.rod(WOOD, (-.52, .83, -.24), (.52, .83, -.24), .08, 7); k.box(HIDE2, (.17, .05, -.25), (.28, .7, .03), (0, .3, .05), b=0); [k.box(mix(STONE, STONE2, k.R()), (0, .02 + i * .0, -.1 + i * .24), (.56 - i * .04, .035, .2), (0, k.R(-.06, .06), 0), b=.01) for i in range(5)]
        places(k, [-1.32, -.68, .68, 1.32], (.0, .66), mat)
        for q in ((-1,) if l == 1 else (1, -1)):
            kind = ['', 'hide', 'thatch', 'thatch'][l]; h = 1.12 + (l > 2) * .1
            for x in (.42, 1.62): post(k, q * x, -.45, .78, 'rod', BARK, 0, False); post(k, q * x, .24, h, 'rod', BARK)
            lean(k, kind, (q * 1.02, .76, -.12), 1.3, .78, h - .74, .12)
        if l > 1: l == 2 and A0.rack(k, (1.62, 0, 1.16), -.12, 'fish', .5); [jar(k, (q * 1.75, 0, -.35 + i * .25), 1.1, TERRA2) for q in (1, -1) for i in range(2)]; A0.skull(k, (0, .9, -.22), .9)
        if l > 2: A0.tusks(k, (0, 0, -.1), 1.0, 1.15); banner(k, (1.95, 0, .95), 1.2, 0xc9822e, .2); wall(k, (-1.95, -.42), (-.5, -.42), .42, .18); wall(k, (.5, -.42), (1.95, -.42), .42, .18); torch(k, (-.55, 0, .95), .55); torch(k, (.55, 0, .95), .55)
        basket(k, (-1.85, 0, .4), 1.1, 0xe6a52e); sack(k, (1.9, 0, .45), 0xc9a878)
def store1(k, l, v):
    yard(k, 4.25, 2.75, 0xc9b48a, 21)
    if v == 0:                                                           # Säulenhalle mit Amphorenregal
        x0 = [0, -.45, -.45, -.5][l]; W = [0, 2.8, 2.85, 3.0][l]; y = [0, .06, .09, .16][l]; k.box(STONE2, (x0, 0, -.22), (W + .16, y * .55 if l > 2 else y, 2.1)); l > 2 and k.box(MARBLE, (x0, 0, -.28), (W, y, 1.95))
        [k.box(mix(*[(0xd2bf9c, 0xc2ab84), (0xe9dcc0, 0xd8c6a2), (MARBLE, 0xe6d6b8)][l - 1], k.R()), (x0 - W / 2 + .12 + (W - .24) * (i + .5) / 6, y - .025, -.28 + (j - 1) * .62), ((W - .24) / 6 * .95, .03, .59), b=0) for i in range(6) for j in range(3)]
        places(k, X4(x0), (-.18, .48), None, y + .005); H = 1.34; k.box(CREAM, (x0, y, -1.18), (W, H if l > 1 else .92, .09), b=.015); k.box(0xb5563e, (x0, y, -1.13), (W - .04, .26, .03), b=0)
        [shelf(k, (x0 + q * W * .24, y, -.98), W * .44, .82 if l == 1 else .45, 0, 'jar', 2 if l == 1 else 1) for q in (1, -1)]
        if l == 1:
            for x in (x0 - W / 2 + .08, x0, x0 + W / 2 - .08): post(k, x, .1, 1.38, 'sq', 0xa8693f, y)
            [post(k, x0 + q * (W / 2 - .08), -1.15, .95, 'sq', 0xa8693f, y) for q in (1, -1)]; lean(k, 'tile', (x0, .96 + y, -.53), W + .1, 1.28, .46)
        else:
            n = 4 if l == 2 else 5; [column(k, (x0 - W / 2 + .13 + (W - .26) * i / (n - 1), y, .1), H, .08, WHITE if l == 2 else MARBLE) for i in range(n)]; k.box(MARBLE, (x0, y + H, .1), (W + .06, .12, .2)); k.box(BLUE if l == 2 else RED, (x0, y + H + .03, .205), (W, .05, .012), b=0); [k.box(CREAM, (x0 + q * (W / 2 - .05), y, -.72), (.09, H, .9), b=.015) for q in (1, -1)]; k.box(MARBLE, (x0, y + H, -1.16), (W + .06, .12, .14))
            roof(k, 'tile', (x0, y + H + .12, -.53), W, 1.36, .52, .14); A2._gab(k, (x0, y + H + .12, -.53), W, 1.36, .52, CREAM)
            if l == 3:                                                  # Ziergiebel über der Mitte
                with k.at((x0, y + H + .13, 0)): [k.gablewall(MARBLE, (0, 0, z), 1.5, .46, .07) for z in (.24,)]; k.cyl(GOLD, (0, .16, .27), .085, .025, 10, 1, (PI / 2, 0, 0)); [k.cyl(RED, (q * .3, .1, .27), .045, .02, 8, 1, (PI / 2, 0, 0)) for q in (1, -1)]
                with k.at((x0, y + H + .13, -.06), PI / 2): roof(k, 'tile', (0, 0, 0), .62, 1.5, .46, .06)
                [k.ball(GOLD, (x0 + q * (W / 2 + .1), y + H + .7, -.53), .07, 0) for q in (1, -1)]; [k.box(GOLD, (x0 - W / 2 + .13 + (W - .26) * (i + .5) / 4, y + H + .035, .21), (.1, .04, .012), b=0) for i in range(4)]
        if l == 1: [amphora(k, (1.25 + (i % 3) * .24, 0, -.55 + (i // 3) * .25), 1.05, mix(TERRA, 0xd9a06a, k.R())) for i in range(6)]; dolium(k, (1.6, 0, .3), .9)
        if l == 2: [amphora(k, (1.3 + (i % 3) * .24, 0, -.8 + (i // 3) * .24), 1.1, mix(TERRA, 0xd9a06a, k.R())) for i in range(9)]; [dolium(k, (1.45 + i * .45, 0, .2), 1.0) for i in range(2)]; k.box(MARBLE, (1.65, 0, .82), (.5, .16, .22))
        if l == 3: A1.villa(k, (1.6, 0, -.62), .85, 1.05, 1.0, .4, WHITE, 'tile', 0, 0xb5563e, True, 0); [amphora(k, (1.28 + i * .22, 0, .18), 1.05, mix(TERRA, 0xd9a06a, k.R())) for i in range(4)]; A1.statue(k, (1.85, 0, .72), .72); banner(k, (-2.08, 0, .9), 1.2, BLUE, .2); table(k, (1.3, 0, .68), .42, .28, .3); k.box(0xf7f0dc, (1.3, .305, .68), (.16, .012, .12), (0, .3, 0), b=0); k.cyl(BRONZE, (1.42, .305, .64), .03, .06, 6, .7)
    else:                                                                # Horreum: Speicher auf Pfeilern, davor eingelassene Vorratsgefäße
        x0 = .45; W = [0, 2.8, 2.9, 3.0][l]; y = .22; C = [0, 0xd9b98a, 0xd3a878, 0xc98f62][l]; [k.box(STONE2, (x0 - W / 2 + .16 + (W - .32) * i / 5, 0, z), (.2, y - .06, .2)) for i in range(6) for z in (-1.05, -.4, .25, .68)]; k.box(0x3a2a1e, (x0, .02, -.2), (W - .5, .1, 1.5), b=0)
        k.box(DARK, (x0, y - .07, -.2), (W + .04, .04, 2.0), b=0); [k.box(mix(WOOD2, CUT, k.R(0, .6)), (x0 - W / 2 + W * (i + .5) / 14, y - .035, -.2), (W / 14 * .94, .035, 2.02), b=0) for i in range(14)]
        places(k, X4(x0), (-.16, .48), None, y); H = 1.3; k.box(C, (x0, y, -1.12), (W, H if l > 1 else .9, .1), b=.015)
        for q in (1, -1):
            for i in range(2 if l == 1 else 3): k.box(mix(C, CREAM, .45), (x0 + q * (W / 2 - .0), y, -1.0 + i * .42), (.14, (.92 + i * .14) if l == 1 else H, .16), b=.02)
            k.box(C, (x0 + q * (W / 2 - .03), y, -.68), (.07, .88 if l == 1 else H, .9), b=.01)
        [k.box(0x2b1c12, (x0 + x, y + .55, -1.065), (.1, .24, .01), b=0) for x in (-.9, -.3, .3, .9)]; [sack(k, (x0 - 1.1 + i * .24, y, -.86), k.pick([0xd2b98a, 0xe4d4b0, 0xc9a878]), k.R(.9, 1.1)) for i in range(5)]; [amphora(k, (x0 + .25 + i * .21, y, -.88), 1.05, mix(TERRA, 0xd9a06a, k.R())) for i in range(5)]
        for i in range(4): post(k, x0 - W / 2 + .08 + (W - .16) * i / 3, .14, H + (.12 if l == 1 else 0), 'sq', 0x8a5a36, y, False)
        if l == 1: lean(k, 'tile', (x0, y + .92, -.5), W + .1, 1.28, .5)
        else:
            k.box(0x8a5a36, (x0, y + H - .02, .14), (W + .1, .11, .13)); [brace(k, x0 - W / 2 + .08 + (W - .16) * i / 3, .14, H, [1, 0, 0, -1][i], y, 0x8a5a36) for i in range(4)]
            if l == 2: roof(k, 'tile', (x0, y + H + .06, -.5), W, 1.34, .5, .15); A2._gab(k, (x0, y + H + .06, -.5), W, 1.34, .5, C)
            else:                                                       # Obergaden: zweites, höheres Dach mit Fensterreihe
                roof(k, 'tile', (x0, y + H + .06, -.5), W, 1.34, .42, .15); A2._gab(k, (x0, y + H + .06, -.5), W, 1.34, .42, C); k.box(CREAM, (x0, y + H + .22, -.5), (W - .8, .56, .66)); [window(k, (x0 - .75 + i * .5, y + H + .5, -.155), 0, .2, .17, True, None, False, 0x7a5a3c) for i in range(4)]; roof(k, 'tile', (x0, y + H + .78, -.5), W - .8, .66, .26, .05); A2._gab(k, (x0, y + H + .78, -.5), W - .8, .66, .26, CREAM)
        k.add([(x0 - .3, .02, 1.22), (x0 + .3, .02, 1.22), (x0 + .3, y, .8), (x0 - .3, y, .8)], [(0, 1, 2, 3), (3, 2, 1, 0)], WOOD); [k.box(DARK, (x0, .05 + i * .06, 1.13 - i * .12), (.56, .02, .03), (-.46, 0, 0), b=0) for i in range(3)]
        for i in range(2 + l * 2): dolium(k, (-1.4 - (i % 2) * .46, -.06, -.85 + (i // 2) * .46), k.R(.92, 1.06), mix(0xb8714a, 0xd09468, k.R()))
        if l > 1: A1.pergola(k, (-1.65, 0, -.45), .8, 1.1, .95, 0, 2, l == 3) if l == 3 else None; cart(k, (-1.45, 0, 1.0), .1, None); sack(k, (-1.5, .22, 1.0), 0xe4d4b0, .9)
        if l > 2: banner(k, (1.98, 0, 1.0), 1.2, RED, .2); lantern(k, (x0 - W / 2 + .08, y + 1.0, .24), 1.1)
def store2(k, l, v):
    yard(k, 4.3, 2.8, 0x93815f, 21)
    if v == 0:                                                           # Fachwerk-Remise
        x0 = -.45; W = [0, 2.8, 2.9, 2.95][l]; H = 1.42; inf = [0, A2.CREAMP, A2.CREAMP, A2.ROSE][l]; [k.box(mix(STONE, STONE2, k.R()), (x0 - W / 2 + W * (i + .5) / 7, 0, -.3 + (j - 1.5) * .5), (W / 7 * .95, .06, .48), b=.01) for i in range(7) for j in range(4)]
        places(k, X4(x0), (-.18, .48), pallet, .055); frame(k, (x0, 0, -1.16), W, H if l > 1 else 1.0, .14, inf, n=5, skirt=.14)
        P = [x0 - W / 2 + .08 + (W - .16) * i / 3 for i in range(4)]
        for i, x in enumerate(P): post(k, x, .1, H, 'sq', DARK if l > 1 else WOOD); brace(k, x, .1, H, [1, 0, 0, -1][i], 0, DARK if l > 1 else WOOD)
        l == 1 and shelf(k, (x0 - .72, .05, -.95), 1.2, .8, 0, 'mix'); [barrel(k, (x0 + .2 + i * .33, .05, -.9), .95) for i in range(4 if l == 1 else 2)]
        if l == 1: lean(k, 'shingle', (x0, 1.0, -.52), W + .1, 1.34, .5); [post(k, x0 + q * (W / 2 - .06), -1.1, 1.02, 'sq', WOOD) for q in (1, -1)]
        else:
            k.box(DARK, (x0, H - .04, .1), (W + .12, .12, .13)); [k.box(DARK, (x, H + .02, -.53), (.09, .09, 1.5), b=0) for x in P]; roof(k, 'brick', (x0, H + .06, -.53), W, 1.38, .72, .16); A2._gab(k, (x0, H + .06, -.53), W, 1.38, .72, inf)
            for q in (1, -1): frame(k, (x0 + q * (W / 2 - .05), 0, -.78), .1, H, .72, inf, n=1, diag=False, skirt=.14)
            if l == 3: [A2.dormer(k, (x0 + q * .7, H + .28, -.08), 'brick', inf) for q in (1, -1)]
        if l == 1: cart(k, (1.55, 0, -.2), PI / 2 + .2, 'hay'); crate(k, (1.3, 0, .75), .28, .2); barrel(k, (1.7, 0, .8)); sack(k, (1.5, 0, .5), 0xe4d4b0)
        if l == 2: A2.fach(k, (1.6, 0, -.62), .95, 1.1, .85, .55, 'brick', A2.SAGE, 0, 0, 0, True, True); crate(k, (1.35, 0, .55), .26, .2); barrel(k, (1.72, 0, .5)); sack(k, (1.55, 0, .85), 0xe4d4b0); crate(k, (1.9, 0, .85), .22, -.2, 0xd0342c)
        if l == 3: A2.fach(k, (1.57, 0, -.65), .85, 1.1, .85, .55, 'brick', A2.SAGE, 0, .7, 0, True, True); hoist(k, (1.25, 1.6, .12), 0, 'crate'); A2.sign(k, (1.95, .9, -.05), GOLD, 'box'); lantern(k, (P[0], 1.02, .22), 1.1); lantern(k, (P[3], 1.02, .22), 1.1); barrel(k, (1.85, 0, .55)); crate(k, (1.85, 0, .9), .26, .2, 0xe6a52e); banner(k, (-2.1, 0, .9), 1.3, 0xb5382e, .22)
    else:                                                                # Zehntscheune aus Naturstein
        x0 = .45; W = [0, 2.8, 2.9, 3.0][l]; H = 1.46; c = [0, 0xa89a82, 0xa39a8c, 0xb0a898][l]; rk = [0, 'thatch', 'shingle', 'slate'][l]; k.box(0x7a6444, (x0, 0, -.3), (W - .1, .06, 1.9), b=0); [k.box(mix(WOOD2, WOOD, k.R()), (x0, .055, -.3 + (i - 5.5) * .165), (W - .05, .025, .152), b=0) for i in range(12)]
        places(k, X4(x0), (-.18, .48), pallet, .08); masonry(k, (x0, 0, -1.18), W, H if l > 1 else 1.05, .16, c, 6, False)
        for q in (1, -1):
            masonry(k, (x0 + q * (W / 2 - .06), 0, -.6), .16, H if l > 1 else 1.0, 1.15, c, 7, False); l > 1 and [(k.box(mix(c, STONE2, .5), (x0 + q * (W / 2 + .09), 0, z), (.2, .8, .22)), k.box(mix(c, STONE2, .5), (x0 + q * (W / 2 + .05), .8, z), (.12, .3, .2))) for z in (-1.0, -.12)]
        P = [x0 - W / 2 + .06, x0 - .34 * 1.5, x0 + .34 * 1.5, x0 + W / 2 - .06]
        for i, x in enumerate(P): post(k, x, .12, H, 'sq', 0x6b4a2e); brace(k, x, .12, H, [1, 0, 0, -1][i], 0, 0x6b4a2e)
        [k.blob(STRAW, (x0 - 1.0 + i * .3, .2, -.9), (.2, .16, .16), 1, .15) for i in range(4)]; [sack(k, (x0 + .35 + i * .25, .08, -.9), k.pick([0xe4d4b0, 0xd2b98a]), 1.1) for i in range(4)]
        if l == 1: lean(k, rk, (x0, 1.0, -.52), W + .1, 1.36, .55)
        else: k.box(0x6b4a2e, (x0, H - .04, .12), (W + .14, .12, .14)); roof(k, rk, (x0, H + .06, -.53), W, 1.4, .82, .16, sag=.02); A2._gab(k, (x0, H + .06, -.53), W, 1.4, .82, c)
        if l == 1: haystack(k, (-1.6, 0, -.6), 1.1); crate(k, (-1.5, 0, .2), .28, .2); barrel(k, (-1.8, 0, .5)); sack(k, (-1.4, 0, .6), 0xd2b98a)
        if l > 1: cart(k, (-1.55, 0, -.75 if l == 2 else .95), .1, 'hay'); barrel(k, (-1.75, 0, .1)); barrel(k, (-1.45, 0, .2)); sack(k, (-1.75, 0, .5), 0xe4d4b0)
        if l == 2: haystack(k, (-1.5, 0, 1.0), .8)
        if l == 3:                                                      # Wiegehaus mit Treppengiebel
            masonry(k, (-1.6, 0, -.62), .85, 1.15, 1.0, mix(c, STONE2, .4), 10); A2.hip(k, (-1.6, 1.15, -.62), 1.05, 1.2, .62, SLATE, tint(SLATE, 1.25)); door(k, (-1.6, .03, -.1), 0, .34, .6, 'arch'); window(k, (-1.6, .82, -.11), 0, .18, .16); A2.dormer(k, (x0, H + .28, -.06), rk, WOOD2); hoist(k, (x0, H + .76, .12), 0); [torch(k, (x, 0, .98), .6) for x in (x0 - W / 2, x0 + W / 2 + .05)]
# ---------- 2. Sägewerk ----------
def framesaw(k, p, ry=0, h=.8, w=.34, rx=0, rz=0):
    """Rahmensäge (Blatt senkrecht, Breitseite +z)"""
    with k.at(p, ry, 1, rx, rz): [k.box(WOOD2, (q * w / 2, 0, 0), (.035, h, .035), b=0) for q in (1, -1)]; [k.box(WOOD2, (0, y, 0), (w + .1, .04, .045), b=0) for y in (.0, h - .04)]; k.box(STEEL, (0, .03, 0), (.06, h - .06, .012), b=0); [k.box(0xe2e5e8, (.036, .08 + i * (h - .2) / 7, 0), (.02, .03, .01), (0, 0, .7), b=0) for i in range(8)]; k.rod(ROPE, (-w / 2, h - .1, 0), (w / 2, h - .1, 0), .008, 3)
def trestle(k, x, z, h=.42, w=.5, ry=0):
    with k.at((x, 0, z), ry): [k.beam(WOOD, (q * .16, 0, e * w / 2), (q * .02, h, e * w / 2 * .7), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; k.box(WOOD2, (0, h - .04, 0), (.09, .07, w * .95), b=0)
def chips(k, x, z, w, d, n=14): [k.box(mix(CUT, STRAW, k.R(0, .5)), (x + k.R(-.5, .5) * w, .045, z + k.R(-.5, .5) * d), (k.R(.04, .1), .012, .035), (0, k.R(0, 3), 0), b=0) for _ in range(n)]
def squared(k, p, l=1.2, t=.16, ry=0, marks=2, kerf=0):
    """Halb zerlegter Stamm: unten Rundholz, oben schon Bretter"""
    with k.at(p, ry): log(k, (0, 0, 0), l, t * .62, 0); [k.box(mix(CUT, WOOD2, k.R(0, .4)), (l * .22, t * 1.06 + i * .04, 0), (l * .56, .034, t * 1.15), b=0) for i in range(marks)]; k.box(DARK, (l * .22, t * 1.06 + .036, 0), (l * .55, .006, t * 1.17), b=0); [k.box(0x7a5430, (l * .22 + .002, t * 1.06 + .02, (i - (kerf - 1) / 2) * .05), (l * .565, marks * .04 - .022, .009), b=0) for i in range(kerf)]
def gate(k, p, h=1.05, w=.62, n=4):
    """Sägegatter: Ständer quer zum Stamm (Stamm entlang x), Rahmen mit mehreren Blättern"""
    with k.at(p):
        for q in (1, -1): k.box(DARK, (-.09, 0, q * w / 2), (.09, h, .1)); k.box(DARK, (.09, 0, q * w / 2), (.09, h, .1)); k.box(WOOD2, (0, h * .14, q * (w / 2 - .07)), (.07, h * .74, .05), b=0)
        k.box(WOOD, (0, h - .02, 0), (.3, .11, w + .24)); k.box(DARK, (0, 0, 0), (.34, .1, w + .16)); [k.box(WOOD2, (0, y, 0), (.1, .08, w - .06), b=0) for y in (h * .12, h * .84)]
        for i in range(n): z = (i - (n - 1) / 2) * (.05 if n == 5 else .085); k.box(0xdfe3e7, (0, h * .18, z), (.075, h * .68, .014), b=0)
def carriage(k, p, L=2.1, w=.44):
    """Blockwagen auf Schienen mit Stamm"""
    with k.at(p): [k.box(WOOD, (0, .1, q * w / 2), (L, .08, .07), b=0) for q in (1, -1)]; [k.box(DARK, (-L / 2 + .1 + i * (L - .2) / 4, 0, q * w / 2), (.08, .12, .09), b=0) for i in range(5) for q in (1, -1)]; [k.box(WOOD2, (-L / 2 + .25 + i * (L - .5) / 3, .17, 0), (.07, .05, w * 1.15), b=0) for i in range(4)]
def saw(k, a, l, v): [None, saw1, saw2][a](k, l, v)
def saw1(k, l, v):
    yard(k, 4.25, 2.75, 0xb5935f, 21); s = 1 if v == 0 else -1
    if v == 0:                                                           # Sägegrube: einer steht oben, einer unten
        with k.at((.1, 0, .3)):
            k.box(0x2b2018, (0, 0, 0), (1.5, .05, .6), b=0); [k.box(mix(WOOD, BARK, k.R()), (0, 0, q * .36), (1.75, .13, .11)) for q in (1, -1)]; [k.box(mix(WOOD, BARK, k.R()), (q * .82, 0, 0), (.11, .12, .62)) for q in (1, -1)]; trestle(k, -.6, 0, .46, .62); trestle(k, .6, 0, .46, .62); squared(k, (0, .46, 0), 1.75, .2, 0, 2)
            k.box(WOOD2, (-.3, .44, -.28), (1.1, .035, .16), b=0); framesaw(k, (.0, .12, .0), 0, 1.02, .34); chips(k, 0, 0, 1.3, .5, 10)
        k.mark('spots', (-.15, 0, .95), PI); k.mark('spots', (.35, .48, .02), 0)
    else:                                                                # Sägeböcke unter freiem Himmel
        trestle(k, -.35, .42, .4, .5); trestle(k, .45, .42, .4, .5); squared(k, (.05, .4, .42), 1.45, .18, 0, 1); framesaw(k, (.12, .22, .42), .12, .8, .34, 0, .16); trestle(k, -.3, -.28 if l == 1 else .98, .3, .4); k.mark('spots', (.1, 0, .98), PI); k.mark('spots', (.1, 0, -.08), 0)
        if l == 1: trestle(k, .4, -.28, .3, .4); log(k, (.05, .3, -.28), 1.2, .1)
    pile(k, (s * (1.5 if l == 1 else 1.66), 0, -.72), 2 + (l > 1), 3 + (l > 1), 1.05 if l == 1 else .82, .09); planks(k, (-s * 1.5, 0, .55), 4 + l * 2, .55, 1.0); chips(k, 0, .7, 2.2, .9, 16)
    k.mark('spots', (-s * 1.5, 0, 1.08), PI)
    if l == 1: log(k, (s * 1.45, 0, .85), 1.2, .13, .12); k.cyl(BARK, (s * 1.8, 0, .25), .18, .24, 9, .92); k.cyl(CUT, (s * 1.8, .24, .25), .16, .012, 9); k.beam(WOOD, (s * 1.8, .25, .25), (s * 1.6, .6, .2), .035, .035, 0); k.box(STEEL, (s * 1.6, .54, .2), (.03, .1, .13), b=0); framesaw(k, (-s * 1.5, .02, -.35), .3, .75, .32, -.2)
    if l > 1:
        x0 = .1 if l == 2 else s * .13; W = 2.0 + (l > 2) * .1; kind = 'tile'; y = 0; c = 0x9a6238 if l == 2 else MARBLE
        for x in ([x0 - W / 2 + .06, x0 + W / 2 - .06] if l == 2 else [x0 - W / 2 + .08, x0 + W / 2 - .08]): (post(k, x, -.12, 1.5, 'sq', c), post(k, x, -1.2, 1.08, 'sq', c)) if l == 2 else (column(k, (x, 0, -.1), 1.52, .085, WHITE), k.box(CREAM, (x, 0, -.95), (.12, 1.14, .5), b=.015))
        k.box(CREAM, (x0, 0, -1.2), (W, 1.06, .09), b=.015); k.box(0x8a6a42, (x0, 0, -1.15), (W - .02, .24, .02), b=0); lean(k, kind, (x0, 1.08, -.62), W + .16, 1.2, .46)
        [planks(k, (x0 + q * .55, 0, -.82), 4, .46, .95) for q in ((1, -1) if l == 3 else (-1,))]; l == 2 and table(k, (x0 + .5, 0, -.8), .8, .34, .34); [k.box(STEEL, (x0 + .3 + i * .2, .55, -1.14), (.05, .34, .014), (0, 0, .15 * i), b=0) or k.box(WOOD2, (x0 + .3 + i * .2, .87, -1.13), (.1, .05, .03), b=0) for i in range(3)]
    if l == 2: cart(k, (s * 1.4, 0, 1.05), .12, 'wood')
    if l == 3: A1.villa(k, (-s * 1.6, 0, -.65), .85, 1.05, .95, .42, CREAM, 'tile', 0, 0x8a6a42, True, 0); cart(k, (s * 1.5, 0, 1.05), .12, 'wood'); banner(k, (s * 1.97, 0, .3), 1.2, 0x5d8f3a, .2); jar(k, (-s * .92, 0, -.1), 1.1)
def waterwheel(k, p, r=.6, w=.26, spd=1.2, n=12):
    with k.part('wheel', p, [spd, 0, 0]):
        for q in (-w / 2, w / 2): [k.beam(DARK, (q, 0, 0), (q, math.sin(a) * r, math.cos(a) * r), .045, .045, 0) for a in [i / 6 * TAU for i in range(6)]]; [k.beam(WOOD, (q, math.sin(a) * r, math.cos(a) * r), (q, math.sin(a + TAU / n) * r, math.cos(a + TAU / n) * r), .04, .08, 0) for a in [i / n * TAU for i in range(n)]]
        [k.box(WOOD2, (0, math.sin(a) * r - .07, math.cos(a) * r), (w, .14, .025), (-a, 0, 0), b=0) for a in [i / n * TAU for i in range(n)]]; k.cyl(IRON, (-w * .9, 0, 0), .055, w * 1.8, 8, 1, (0, 0, -PI / 2))
def saw2(k, l, v):
    yard(k, 4.3, 2.8, 0xa08052, 21); s = 1 if v == 0 else -1; x0 = -s * .25; W = 2.1 + l * .1; wood = [0, WOOD, DARK, DARK][l]; rk = [0, 'shingle', 'shingle', 'brick' if v == 0 else 'slate'][l]; H = 1.42
    [k.box(mix(WOOD2, WOOD, k.R()), (x0, .03, -.45 + (i - 4.5) * .17), (W, .03, .155), b=0) for i in range(10)]
    with k.at((x0, .045, .08), -PI / 2): carriage(k, (0, 0, 0), 2.15); squared(k, (.05, .215, 0), 1.75, .26, 0, 3, 5); gate(k, (0, 0, 0), 1.12, .72, 5)      # der Stamm läuft auf die Kamera zu, das Gatter steht quer
    P = [x0 - W / 2 + .06, x0 + W / 2 - .06]; [(post(k, x, -.25, H, 'sq', wood), post(k, x, -1.2, H if l > 1 else 1.0, 'sq', wood), brace(k, x, -.25, H, q, 0, wood)) for x, q in zip(P, (1, -1))]
    boards(k, (P[0], -1.2), (P[1], -1.2), (H if l > 1 else 1.0) - .06, WOOD2 if v == 0 else 0x9a5a3a)
    if l == 1: lean(k, rk, (x0, .98, -.7), W + .12, 1.06, .48)
    else:
        k.box(wood, (x0, H - .03, -.25), (W + .12, .12, .13)); roof(k, rk, (x0, H + .06, -.72), W, 1.06, .62, .14); [boards(k, (x, -1.16), (x, -.6), H - .05, WOOD2 if v == 0 else 0x9a5a3a) for x in P]; A2._gab(k, (x0, H + .06, -.72), W, 1.06, .62, 0x8a6238)
        if l == 3: A2.dormer(k, (x0 - s * .4, H + .22, -.42), rk, A2.CREAMP); chimney(k, (x0 + s * .75, H + .28, -.9), .62, BRICK)
    [planks(k, (x0 + q * .55, .04, -.88), 4 if l == 1 else 3, .46, .95) for q in (1, -1)]; pile(k, (-s * 1.68, 0, -.75), 3, 3 + (l > 1), .85, .09); planks(k, (-s * 1.62, 0, .3), 5 + l * 2, .55, .85); chips(k, x0, .8, 1.9, .8, 18)
    if v == 0:                                                           # Wasserrad mit hölzernem Zulauf
        r = .5 + l * .05; xw = 1.42; yw = .56 + l * .03; waterwheel(k, (xw, yw, -.35), r); [k.box(DARK, (xw + q * .24, 0, -.35), (.08, yw + .06, .16)) for q in (1, -1)]; k.box(STONE, (xw, 0, -.35), (.62, .1, 1.3), b=.02); k.box(0x4f9fbf, (xw, .085, -.35), (.36, .03, 1.2), b=0); ty = yw + r + .07
        k.box(WOOD, (xw, ty, -.95), (.3, .03, 1.0), b=0); [k.box(WOOD2, (xw + q * .15, ty, -.95), (.03, .13, 1.0), b=0) for q in (1, -1)]; k.box(0x6fb8d6, (xw, ty + .03, -.95), (.26, .05, 1.0), b=0); k.box(0x9fd4e8, (xw, ty - .28, -.44), (.22, .34, .03), (.25, 0, 0), b=0); [k.beam(DARK, (xw + q * .13, 0, -1.3), (xw + q * .13, ty, -1.3), .07, .07, 0) for q in (1, -1)]; k.beam(DARK, (xw - .13, .25, -1.3), (xw + .13, ty - .2, -1.3), .04, .04, 0)
        k.cyl(IRON, (xw - .2, yw, -.35), .04, .75, 7, 1, (0, 0, PI / 2)); [k.rock(k.pick([STONE, STONE2]), (xw + q * .42, 0, z), k.R(.09, .15), 10) for q in (1,) for z in (-.9, -.35, .2, .45)]
        with k.part('crank', (x0 + .52, yw, -.35), [1.2, 0, 0]): k.cyl(DARK, (-.03, 0, 0), .2, .06, 12, 1, (0, 0, -PI / 2)); k.cyl(IRON, (-.05, .13, 0), .025, .12, 6, 1, (0, 0, -PI / 2))
        if l > 1: log(k, (xw + .1, 0, .75), 1.1, .13, .2); log(k, (xw - .05, 0, 1.0), 1.0, .12, .05)
        if l > 2: lantern(k, (P[0], 1.0, -.14), 1.1); crate(k, (-1.0, 0, 1.18), .26, .2); barrel(k, (-1.25, 0, 1.1), .9); banner(k, (1.98, 0, .55), 1.15, 0x5d8f3a, .2)
    else:                                                                # Laufrad treibt das Gatter
        r = .56 + l * .03; xw = -1.5; zw = -.15; [k.beam(DARK, (xw + q * .3, 0, zw + e), (xw, r + .1, zw + e), .08, .08, 0) for q in (1, -1) for e in (.26, -.26)]
        with k.part('wheel', (xw, r + .08, zw), [0, 0, .9]):
            n = 12
            for q in (-.17, .17): [k.beam(DARK, (0, 0, q), (math.cos(a) * r, math.sin(a) * r, q), .045, .04, 0) for a in [i / 6 * TAU for i in range(6)]]; [k.beam(WOOD, (math.cos(a) * r, math.sin(a) * r, q), (math.cos(a + TAU / n) * r, math.sin(a + TAU / n) * r, q), .06, .045, 0) for a in [i / n * TAU for i in range(n)]]
            [k.beam(WOOD2, (math.cos(a) * r * .97, math.sin(a) * r * .97, -.17), (math.cos(a) * r * .97, math.sin(a) * r * .97, .17), .1, .03, 0) for a in [(i + .5) / n * TAU for i in range(n)]]; k.cyl(IRON, (0, 0, -.28), .055, .56, 8, 1, (PI / 2, 0, 0))
        k.beam(DARK, (xw, r + .08, .13), (x0 - .4, r + .08, .13), .05, .05, 0); log(k, (-1.5, 0, .75), 1.1, .13, .15); log(k, (-1.4, 0, 1.02), 1.0, .11, -.05)
        if l > 1: crate(k, (-.45, 0, 1.2), .24, .2); barrel(k, (1.12, 0, 1.15), .9)
        if l > 2: lantern(k, (P[1], 1.0, -.14), 1.1); banner(k, (1.98, 0, -.15), 1.15, 0x5d8f3a, .2); A2.sign(k, (x0, H - .05, -.18), STEEL)
    k.mark('spots', (x0 - .55, 0, .62), PI / 2); k.mark('spots', (x0 + .55, 0, .55), -PI / 2); k.mark('spots', (-s * 1.62, 0, .85), PI)
# ---------- 3. Waffenmacher ----------
def spear(k, a, b, tip=STONE3, r=.014, s=1.):
    a, b = (tuple(a), tuple(b)); L = math.dist(a, b); u = tuple((b[i] - a[i]) / L for i in range(3)); k.rod(mix(WOOD2, WOOD, k.R()), a, b, r, 5); k.rod(HIDE2, tuple(b[i] - u[i] * .05 for i in range(3)), b, r * 1.7, 5); k.rod(tip, b, tuple(b[i] + u[i] * .05 * s for i in range(3)), r * 1.2, 4, 2.0); k.rod(tip, tuple(b[i] + u[i] * .05 * s for i in range(3)), tuple(b[i] + u[i] * .15 * s for i in range(3)), r * 2.4, 4, .05)
def sword(k, p, rx=0, ry=0, rz=0, L=.4, c=0xdfe3e7, g=GOLD):
    """Spitze oben, Griff unten"""
    with k.at(p, ry, 1, rx, rz): k.cyl(DARK, (0, 0, 0), .014, .09, 5); k.ball(g, (0, -.005, 0), .022, 0); k.box(g, (0, .085, 0), (.13, .025, .03), b=0); k.box(c, (0, .11, 0), (.045, L * .8, .014), b=0); k.add([(-.0225, .11 + L * .8, .007), (.0225, .11 + L * .8, .007), (0, .11 + L, 0), (-.0225, .11 + L * .8, -.007), (.0225, .11 + L * .8, -.007)], [(0, 1, 2), (4, 3, 2), (1, 4, 2), (3, 0, 2)], c)
def buckler(k, p, r=.16, c=RED, c2=GOLD, ry=0, rx=0, kind='round'):
    """Schild, Vorderseite +z"""
    with k.at(p, ry, 1, rx):
        if kind == 'round': k.cyl(c2, (0, 0, -.012), r, .024, 14, .97, (PI / 2, 0, 0)); k.cyl(c, (0, 0, .01), r * .86, .014, 14, .96, (PI / 2, 0, 0)); k.ball(c2, (0, 0, .025), (r * .24, r * .24, r * .2), 1); [k.box(c2, (math.sin(b) * r * .52, math.cos(b) * r * .52 - .015, .022), (.028, .07, .01), (0, 0, -b), b=0) for b in (0, PI / 2, PI, -PI / 2)]
        elif kind == 'hide': k.cyl(HIDE2, (0, 0, -.01), r, .02, 9, 1, (PI / 2, 0, 0)); k.cyl(c, (0, 0, .008), r * .8, .012, 9, 1, (PI / 2, 0, 0)); k.box(c2, (0, -r * .6, .02), (.03, r * 1.2, .01), b=0); k.box(c2, (0, -.015, .02), (r * 1.2, .03, .01), b=0)
        else:
            P = [(-.8, .75), (-.4, .98), (.4, .98), (.8, .75), (.72, .05), (.4, -.6), (0, -1.1), (-.4, -.6), (-.72, .05)]; n = len(P)
            for q, z, col in ((1, 0, c2), (.82, .012, c)): k.add([(x * r * q, y * r * q, z) for x, y in P] + [(x * r * q, y * r * q, z - .02) for x, y in P], [tuple(reversed(range(n))), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], col)
            k.box(c2, (0, -r * .55, .014), (.032, r * 1.25, .012), b=0); k.box(c2, (0, r * .2, .014), (r * 1.1, .032, .012), b=0)
def helmet(k, p, c=BRONZE, crest=RED, s=1., ry=0):
    with k.at(p, ry, s): k.blob(c, (0, .06, 0), (.075, .08, .085), 1, 0); k.cyl(c, (0, .015, -.01), .08, .04, 9, .98); k.box(0x2a1d16, (0, .0, .068), (.09, .05, .03), b=0); crest and [k.box(crest, (0, .12 + .025 * math.sin(i / 5 * PI), -.09 + i * .036), (.022, .05, .04), b=0) for i in range(6)]
def rackw(k, p, ry=0, kind='spear', n=5, w=.75, c=WOOD):
    """Waffenständer"""
    with k.at(p, ry):
        [k.beam(c, (q * w / 2, 0, e * .13), (q * w / 2, .56, 0), .045, .045, 0) for q in (1, -1) for e in (1, -1)]; k.box(c, (0, .5, 0), (w + .1, .05, .05), b=0); k.box(c, (0, .12, .05), (w, .04, .1), b=0)
        for i in range(n):
            x = -w / 2 + w * (i + .7) / (n + .4)
            if kind == 'spear': spear(k, (x, .06, .1), (x + k.R(-.02, .02), .86 + k.R(-.04, .04), -.03), STONE3)
            elif kind == 'bronze': spear(k, (x, .06, .1), (x, .9 + k.R(-.03, .03), -.03), 0xd8a04a) if i % 2 else sword(k, (x, .14, .07), -.16, 0, 0, .34, 0xd8a04a, 0x8a5a2c)
            elif i % 3 == 2: k.rod(WOOD2, (x, .06, .1), (x, 1.0, -.03), .016, 5); k.add([(x, .97, -.02), (x + .11, 1.0, -.015), (x + .13, .9, -.01), (x + .1, .81, -.005), (x, .86, -.01)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], 0x9aa2ac); k.box(0x9aa2ac, (x - .04, .89, -.015), (.07, .03, .014), b=0); k.rod(STEEL, (x, .99, -.03), (x, 1.14, -.04), .02, 4, .1)
            else: sword(k, (x, .14, .07), -.16, 0, 0, .42)
def dummy(k, p, age=2, ry=0):
    """Rüstungsständer / Übungspuppe"""
    with k.at(p, ry):
        k.rod(WOOD, (0, 0, 0), (0, .62, 0), .03, 6); [k.beam(DARK, (q * .16, 0, 0), (0, .12, 0), .04, .04, 0) for q in (1, -1)]
        if age == 0: k.blob(STRAW, (0, .42, 0), (.12, .17, .1), 1, .12); k.ball(STRAW2, (0, .68, 0), .075, 1, .08); k.rod(WOOD, (-.24, .5, 0), (.24, .5, 0), .022, 5); spear(k, (.28, .62, .42), (.06, .46, .12))
        else: c = BRONZE if age == 1 else 0xb8bec6; k.blob(c, (0, .42, 0), (.125, .15, .085), 1, 0); k.cyl(c, (0, .24, 0), .12, .07, 9, .9); [k.box(0x8a5a32 if age == 1 else 0x8a9098, (math.sin(b) * .1, .13, math.cos(b) * .08), (.055, .13, .02), (0, b, 0), b=0) for b in [i / 7 * TAU for i in range(7)]]; [k.blob(c, (q * .135, .5, 0), (.05, .045, .055), 1, 0) for q in (1, -1)]; helmet(k, (0, .62, 0), c, RED if age == 1 else BLUE, 1.0)
def anvil(k, p, ry=0, c=0x6d737c):
    with k.at(p, ry): k.cyl(BARK, (0, 0, 0), .13, .25, 8, .92); k.box(tint(c, .85), (0, .25, 0), (.13, .07, .11)); k.box(c, (0, .32, 0), (.32, .09, .14)); k.cone(c, (.16, .365, 0), .06, .15, 6, (0, 0, -PI / 2)); k.box(EMBER, (-.03, .41, 0), (.17, .022, .035), b=0, m='g'); k.rod(WOOD, (-.02, .46, .12), (.14, .43, .02), .012, 4); k.box(IRON, (-.03, .44, .11), (.05, .05, .1), b=0)
def forge(k, p, ry=0, c=BRICK, H=1.3, s=1.):
    """Offene Esse mit Rauchfang und Blasebalg"""
    with k.at(p, ry, s):
        k.box(c, (0, 0, 0), (.64, .4, .5)); stones(k, .64, .38, .5, 6, c, s=.7); k.box(0x2a211c, (0, .39, .02), (.5, .03, .38), b=0); k.box(EMBER, (0, .4, .03), (.34, .05, .26), b=0, m='g'); [k.ball(EMBER if i % 2 else 0x3a2a24, (k.R(-.16, .16), .45, k.R(-.1, .15)), .045, 0, .2, m='g' if i % 2 else 'v') for i in range(7)]
        k.add([(-.32, .78, .24), (.32, .78, .24), (.32, .78, -.25), (-.32, .78, -.25), (-.13, 1.02, -.0), (.13, 1.02, 0), (.13, 1.02, -.24), (-.13, 1.02, -.24)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (3, 2, 1, 0)], tint(c, .85)); [k.box(c, (q * .28, .38, -.2), (.09, .42, .1)) for q in (1, -1)]; chimney(k, (0, 1.0, -.12), H - 1.0, c, .24, False); k.mark('fire', (0, .46, 0))
        k.beam(HIDE2, (.36, .42, .0), (.62, .5, .0), .2, .13, 0); k.beam(WOOD2, (.36, .5, 0), (.64, .62, 0), .24, .03, 0)
def grindstone(k, p, ry=0):
    with k.at(p, ry):
        [k.beam(WOOD, (e * .2, 0, q * .1), (e * .04, .36, q * .1), .045, .045, 0) for e in (1, -1) for q in (1, -1)]; k.box(WOOD2, (0, .06, 0), (.46, .05, .16), b=0)
        with k.part('grind', (0, .36, 0), [0, 0, -5]): k.cyl(STONE2, (0, 0, -.045), .19, .09, 14, 1, (PI / 2, 0, 0)); k.cyl(IRON, (0, 0, -.14), .022, .3, 6, 1, (PI / 2, 0, 0)); k.box(IRON, (.0, -.1, .15), (.025, .11, .02), b=0); k.cyl(WOOD, (0, -.1, .15), .018, .07, 5, 1, (PI / 2, 0, 0)); k.box(STONE, (.1, -.02, .047), (.06, .04, .004), b=0)
def arms(k, a, l, v): [arms0, arms1, arms2][a](k, l, v)
def arms0(k, l, v):
    yard(k, 2.45 + l * .13, 2.4 + l * .12, 0x7f6140, 18); s = 1 if v == 0 else -1
    if l == 1: [post(k, -s * .45 + q * .62, z, h, 'rod', BARK, 0, False) for q in (1, -1) for z, h in ((-1.0, .62), (-.12, 1.05))]; lean(k, 'hide', (-s * .45, .6, -.55), 1.25, .9, .42, .1); k.box(HIDE2, (-s * .45, .04, -.5), (.8, .03, .5), b=0); [spear(k, (-s * .45 - .3, .09, -.62 + i * .13), (-s * .45 + .28, .09, -.6 + i * .13)) for i in range(3)]
    elif v == 0: A0.hut(k, (-.42, 0, -.48), .62 + l * .05, .58, .78 + l * .06, 0, 'wattle' if l == 2 else 'stone')
    else: A0.tent(k, (.42, 0, -.45), .66 + l * .06, 1.2 + l * .12, 8, HIDE if l == 2 else 0xa8673f)
    rackw(k, (s * .72, 0, -.55), -s * .12, 'spear', 3 + l, .62 + l * .06); k.cyl(STONE2, (s * .1, 0, .5), .17, .22, 8, .9, jit=.05); k.rock(0x4a4e58, (s * .1, .21, .5), (.09, .07, .07), 9); [k.rock(k.pick([0x4a4e58, STONE3]), (s * .1 + k.R(-.35, .35), .02, .55 + k.R(-.2, .3)), (.035, .025, .05), 7) for _ in range(10)]
    fire(k, (-s * .55, 0, .58), .8); [k.rod(WOOD2, (-s * .55 + math.cos(b) * .36, .02, .58 + math.sin(b) * .36), (-s * .55 + math.cos(b) * .08, .2, .58 + math.sin(b) * .08), .012, 5) for b in (.4, 2.2, 3.6)]                # Spitzen im Feuer härten
    with k.at((s * .85, 0, .45), .2 * s): [k.rod(mix(WOOD2, CUT, k.R()), (-.24, .03 + (i // 3) * .04, (i % 3 - 1) * .05), (.26, .03 + (i // 3) * .04, (i % 3 - 1) * .05 + k.R(-.02, .02)), .018, 5) for i in range(6)]
    if l > 1: buckler(k, (s * 1.12, .2, .05), .17, RED, BONE, -s * .5, -.25, 'hide'); A0.skull(k, (-s * 1.15, 0, .2), .8); [buckler(k, (s * .72 + q * .24, .3, -.4), .14, [0xd9a04a, 0x3f6f7a][q > 0], BONE, 0, -.2, 'hide') for q in (1, -1)]
    if l > 2: A0.tusks(k, (-s * .42, 0, .22), .8, .9); dummy(k, (s * 1.1, 0, .85), 0, -s * .6); banner(k, (-s * 1.15, 0, .85), 1.15, 0xa8382e, .2); torch(k, (s * .32, 0, 1.05), .5); rackw(k, (s * .05, 0, -1.02), 0, 'spear', 4, .6) if v else None
    k.mark('spots', (s * .1, 0, .9), PI); k.mark('spots', (-s * .98, 0, .66), PI / 2 * s)
def kiln(k, p, s=1.):
    """Schachtofen für Bronze mit Gusstiegel"""
    with k.at(p, 0, s): k.cyl(0xa86a48, (0, 0, 0), .32, .5, 10, .78, jit=.05); k.cyl(0x9a5c3e, (0, .5, 0), .25, .4, 10, .7); k.cyl(0x2a1c16, (0, .89, 0), .145, .022, 10); k.box(0x2b1c12, (0, .06, .24), (.22, .2, .1), b=0); k.box(EMBER, (0, .07, .28), (.16, .13, .04), b=0, m='g'); [k.box(STONE2, (math.cos(b) * .16, .12 + math.sin(b) * .14, .29), (.09, .07, .08), (0, 0, b - PI / 2), b=0) for b in [PI * (i + .5) / 5 for i in range(5)]]; [k.cyl(0x8a5238, (0, y, 0), r, .035, 10) for y, r in ((.2, .31), (.48, .265))]; k.mark('smoke', (0, .95, 0)); k.mark('fire', (0, .14, .3))
def arms1(k, l, v):
    yard(k, 2.8, 2.8, 0xb89f78, 18); s = 1 if v == 0 else -1; x0 = -s * .3; W = 1.55 + l * .08; c = [0, CREAM, WHITE, WHITE][l]; H = 1.32
    k.box(STONE2, (x0, 0, -.55), (W + .14, .05, 1.3)); k.box(c, (x0, .04, -1.08), (W, .95 if l == 1 else H, .1), b=.015); k.box(RED, (x0, .05, -1.03), (W - .02, .24, .02), b=0); [k.box(c, (x0 + q * (W / 2 - .05), .04, -.82), (.1, .95 if l == 1 else H, .55), b=.015) for q in (1, -1)]
    if l == 1: [post(k, x0 + q * (W / 2 - .06), .0, 1.32, 'sq', 0x9a6238) for q in (1, -1)]; lean(k, 'tile', (x0, .98, -.52), W + .12, 1.16, .4)
    else:
        n = 3 if l == 2 else 4; [column(k, (x0 - W / 2 + .1 + (W - .2) * i / (n - 1), .05, .02), H, .07, c if l == 2 else MARBLE) for i in range(n)]; k.box(MARBLE, (x0, H + .05, .02), (W + .08, .11, .17)); k.box(RED, (x0, H + .08, .11), (W + .04, .045, .012), b=0); roof(k, 'tile', (x0, H + .16, -.52), W, 1.18, .46, .12); A2._gab(k, (x0, H + .16, -.52), W, 1.18, .46, c)
        if l == 3:
            with k.at((x0, H + .16, .13)): k.gablewall(MARBLE, (0, 0, 0), W * .62, .4, .08); buckler(k, (0, .15, .05), .12, RED, GOLD)
    [buckler(k, (x0 - W * .3 + i * W * .3, .56, -1.0), .16, [RED, BLUE, 0xe0c070][i], BRONZE) if l == 1 else buckler(k, (-s * .85 + (i - 1) * .25, .26, .72), .125, [RED, BLUE, 0xe0c070][i], BRONZE, 0, -.25) for i in range(3)]; table(k, (x0 - s * .3, .05, -.6), .62, .32, .32); [helmet(k, (x0 - s * .3 + q * .17, .37, -.6), BRONZE, RED if q > 0 else BLUE) for q in (1, -1)]
    kiln(k, (s * .95, 0, -.55), 1.0 + l * .07); anvil(k, (s * .15, 0, .5), 0, BRONZE); k.box(STONE2, (s * .72, 0, .3), (.34, .16, .2)); [k.box(0xe0a050, (s * .72 + (i - 1) * .1, .16, .3), (.07, .035, .15), b=0) for i in range(3)]; k.cyl(0x4a3a32, (s * .98, 0, .2), .08, .12, 8, 1.3); k.cyl(EMBER, (s * .98, .105, .2), .09, .02, 8, 1, m='g')
    rackw(k, (-s * .85, 0, .55), s * .1, 'bronze', 3 + l, .62 + l * .04)
    if l > 1: dummy(k, (s * 1.12, 0, .78), 1, -s * .3); amphora(k, (-s * 1.2, 0, -.2), 1.1); amphora(k, (-s * 1.02, 0, -.12), 1.0, 0xd9a06a); barrel(k, (s * .45, 0, 1.0), .8)
    if l > 2: A1.statue(k, (-s * 1.12, 0, 1.05), .7, 0xc98a3a); banner(k, (s * 1.22, 0, .2), 1.3, RED, .2); [torch(k, (s * x, 0, 1.12), .55) for x in (-.35, .8)]
    k.mark('spots', (s * .15, 0, .95), PI); k.mark('spots', (s * .62, 0, -.05), PI / 2 * s * 1.3)
def arms2(k, l, v):
    yard(k, 2.8, 2.8, 0x857c70, 18); s = 1 if v == 0 else -1; rk = 'brick' if v == 0 else 'slate'; x0 = -s * .62
    if v == 0: A2.fach(k, (x0, 0, -.6), 1.15, 1.1, .9, .6, rk, A2.CREAMP if l < 3 else A2.SKY, 0, 0 if l < 3 else .65, 1, True, False, 0x8f3f2c, False)
    else: h0 = .95 + (l > 2) * .5; masonry(k, (x0, 0, -.6), 1.15, h0, 1.1, 0x9f978c, 12); roof(k, rk, (x0, h0, -.6), 1.15, 1.1, .62, .15); A2._gab(k, (x0, h0, -.6), 1.15, 1.1, .62, 0x9f978c); door(k, (x0 + .22, .03, -.04), 0, .34, .6, 'arch'); window(k, (x0 - .3, .4, -.04), 0, .2, .24); l > 2 and [window(k, (x0 + q * .28, 1.0, -.04), 0, .18, .22, True, 0x8f3f2c) for q in (1, -1)]
    x1 = s * .62; [post(k, x1 + q * .55, z, h, 'sq', DARK if l > 1 else WOOD) for q in ((1, -1) if l == 1 else (1,)) for z, h in ((-1.1, 1.05), (-.05, 1.42))]; boards(k, (x1 - .55, -1.12), (x1 + .55, -1.12), 1.0, WOOD2); lean(k, rk if l > 1 else 'shingle', (x1, 1.04, -.58), 1.2, 1.06, .42, .1)
    forge(k, (x1 + s * .05, 0, -.72), 0 if s > 0 else 0, BRICK if v == 0 else STONE, 1.75 + l * .1); anvil(k, (x1 - s * .28, 0, .12), PI if s < 0 else 0); grindstone(k, (x1 + s * .25, 0, .72), 0)
    rackw(k, (-s * .78, 0, .42), 0, 'steel', 3 + l, .62 + l * .05); k.cyl(WOOD, (x1 + s * .48, 0, .2), .13, .24, 9, 1.1); k.cyl(0x4f8fae, (x1 + s * .48, .21, .2), .125, .02, 9)
    if l > 1: [buckler(k, (-s * .78 + q * .22, .24, .58), .12, [BLUE, RED][q > 0], 0xe8dcc0, 0, -.25, 'kite') for q in (1, -1)]; dummy(k, (-s * .05, 0, .95), 2, .1); A2.sign(k, (-s * .08, .95, -.03), STEEL); crate(k, (-s * 1.2, 0, .95), .24, .2); [sword(k, (-s * 1.2 + i * .07 - .07, .12, .95), .0, 0, .12 * (i - 1), .34) for i in range(3)]
    if l > 2: banner(k, (s * 1.25, 0, 1.0), 1.35, RED if v == 0 else BLUE, .22); [torch(k, (s * x, 0, 1.2), .55) for x in (-.55, .35)]; [buckler(k, (x1 + q * .3, 1.18, .02), .12, [BLUE, RED][q > 0], 0xe8dcc0, 0, 0, 'kite') for q in (1, -1)]
    k.mark('spots', (x1 - s * .28, 0, .5), PI); k.mark('spots', (x1 + s * .25, 0, 1.15), PI)
# ---------- 4. Waren (getragen vor dem Körper, Mitte x 0 / z .11, Unterkante y -.05) ----------
def c_plank(k):
    for j in range(3): [k.box(mix(CUT, WOOD2, k.R(0, .55)), (k.R(-.012, .012), -.05 + j * .032, .11 + (i - 1) * .05), (.36, .027, .046), b=0) for i in range(3)]
    [k.box(ROPE, (x, -.053, .11), (.018, .104, .157), b=0) for x in (-.1, .1)]
def c_flour(k): k.blob(0xf0e8d4, (0, .03, .11), (.082, .085, .072), 1, .04); k.cyl(0xf0e8d4, (0, .1, .11), .026, .05, 6, 1.7); k.cyl(0x9a6a3a, (0, .103, .11), .031, .016, 6); k.box(0xc98a45, (0, .0, .178), (.05, .05, .008), (-.1, 0, PI / 4), b=0); k.ball(0xfbf7ec, (.02, .152, .11), .022, 0)
def c_bread(k):
    k.cyl(STRAW2, (0, -.05, .11), .078, .07, 8, 1.25); k.cyl(BARK, (0, .015, .11), .102, .014, 8); k.tube(DARK, [(-.095, .02, .11), (-.06, .13, .11), (.06, .13, .11), (.095, .02, .11)], .009, 4)
    for x, z, r in ((-.035, .085, .3), (.04, .1, -.5), (0, .145, 1.3)): k.blob(mix(0xc98a45, 0xe0a860, k.R()), (x, .042, z), (.055, .032, .036), 1, .05); k.box(0xf0d09a, (x, .07, z), (.06, .006, .012), (0, r, 0), b=0)
def c_tools(k):
    k.box(WOOD2, (0, -.05, .11), (.21, .085, .12), b=0); [k.box(DARK, (q * .09, -.052, .11), (.02, .09, .126), b=0) for q in (1, -1)]; [k.box(WOOD, (q * .1, .03, .11), (.016, .09, .04), b=0) for q in (1, -1)]; k.rod(WOOD2, (-.1, .112, .11), (.1, .112, .11), .011, 5)
    k.rod(WOOD, (-.05, .02, .085), (-.075, .115, .07), .009, 4); k.box(0x7d838c, (-.076, .1, .07), (.065, .03, .03), b=0); k.box(STEEL, (.045, .03, .145), (.06, .075, .006), (0, 0, .25), b=0); k.box(0x9a5a32, (.035, .1, .145), (.05, .028, .016), (0, 0, .25), b=0)
def c_arms(k):
    for i, (y, z) in enumerate(((-.03, .085), (-.03, .135), (.006, .11))): q = 1 if i % 2 else -1; k.rod(mix(WOOD2, WOOD, k.R()), (-q * .23, y, z), (q * .19, y, z), .013, 5); k.rod(STEEL, (q * .19, y, z), (q * .215, y, z), .013, 4, 1.9); k.rod(STEEL, (q * .215, y, z), (q * .29, y, z), .026, 4, .05)
    k.box(0xdfe3e7, (.045, .022, .11), (.24, .03, .01), (PI / 2, 0, 0), b=0); k.box(GOLD, (-.08, .008, .11), (.02, .03, .085), b=0); k.rod(DARK, (-.15, .022, .11), (-.08, .022, .11), .011, 5); [k.box(0x8a4a32, (x, -.047, .11), (.022, .075, .088), b=0) for x in (-.115, .115)]
# ---------- 5. Karren und Esel ----------
def wheels(k, x, y, z, r, n=10, sp=3, t=.035):
    """Achse mit zwei Speichenrädern als ein drehbares Teil (um x)"""
    with k.part('wheel', (0, y, z)):
        k.rod(DARK, (-x, 0, 0), (x, 0, 0), .018, 5)
        for q in (1, -1):
            [k.beam(WOOD, (q * x, math.sin(a) * r * .9, math.cos(a) * r * .9), (q * x, math.sin(a + TAU / n) * r * .9, math.cos(a + TAU / n) * r * .9), t, r * .2, 0) for a in [i / n * TAU for i in range(n)]]; [k.beam(WOOD2, (q * x, math.sin(a) * r * .86, math.cos(a) * r * .86), (q * x, -math.sin(a) * r * .86, -math.cos(a) * r * .86), t * .6, r * .13, 0) for a in [i / sp * PI + .2 for i in range(sp)]]; k.rod(IRON, (q * (x - .03), 0, 0), (q * (x + .035), 0, 0), r * .2, 6)
def cart_hand(k):
    k.ao = .35; [k.box(mix(WOOD2, WOOD, k.R()), ((i - 2) * .068, .175, .0), (.063, .025, .5), b=0) for i in range(5)]; [k.box(DARK, (0, .15, z), (.36, .027, .035), b=0) for z in (-.18, .05, .2)]
    for q in (1, -1): k.box(WOOD, (q * .18, .19, 0), (.024, .075, .52), b=0); [k.box(DARK, (q * .18, .16, z), (.034, .125, .03), b=0) for z in (-.22, .22)]; k.beam(WOOD2, (q * .13, .17, .1), (q * .13, .265, -.42), .026, .026, 0); k.rod(HIDE2, (q * .13, .252, -.35), (q * .13, .268, -.44), .019, 5); k.beam(DARK, (q * .13, .17, -.2), (q * .13, .0, -.23), .028, .028, 0)
    k.box(WOOD, (0, .19, .25), (.37, .1, .024), b=0); k.box(WOOD, (0, .19, -.25), (.37, .045, .022), b=0); wheels(k, .225, .145, .05, .145, 8, 3, .03)
def cart_donkey(k):
    k.ao = .45; [k.box(mix(WOOD2, WOOD, k.R()), ((i - 3) * .07, .255, 0), (.066, .025, .74), b=0) for i in range(7)]; [k.box(DARK, (0, .22, z), (.5, .036, .045), b=0) for z in (-.28, 0, .28)]
    for q in (1, -1):
        [k.box(WOOD2, (q * .25, y, 0), (.022, .045, .74), b=0) for y in (.29, .355)]; [k.box(DARK, (q * .25, .24, z), (.034, .19, .035), b=0) for z in (-.34, 0, .34)]; k.beam(WOOD, (q * .14, .24, -.1), (q * .14, .3, 1.0), .034, .034, 0); k.rod(HIDE2, (q * .14, .285, .72), (q * .14, .29, .79), .026, 5)
    k.box(WOOD, (0, .28, .36), (.5, .13, .024), b=0); k.box(WOOD, (0, .28, -.36), (.5, .07, .024), b=0); k.tube(0x6b3a22, [(-.14, .3, .755), (-.115, .41, .755), (0, .455, .755), (.115, .41, .755), (.14, .3, .755)], .016, 5); k.tube(0x6b3a22, [(-.14, .3, .96), (0, .33, 1.0), (.14, .3, .96)], .014, 5)
    lantern(k, (.25, .43, .34), .8); wheels(k, .31, .215, 0, .215, 10, 4, .04)
def a_donkey(k):
    from life import quad, F4
    quad(k, 0x8f8378, (.108, .112, .205), .225, .026, (.44, .275, .056), F4(.055, .13), nose=0xe6dccc, ears=.0, tail=False); k.blob(0xe6dccc, (0, .255, 0), (.08, .055, .165), 1, .04); k.blob(0x8f8378, (0, .33, .14), (.075, .1, .085), 1, .03); [k.box(0x3f352e, (0, .37 + i * .022, .155 + i * .024), (.022, .05, .036), (.6, 0, 0), b=0) for i in range(4)]; k.blob(0x4a3f37, (0, .307, -.005), (.02, .114, .205), 1, 0); k.blob(0x4a3f37, (0, .309, .07), (.1, .11, .016), 1, 0)      # Aalstrich und Schulterkreuz
    k.tube(0x8f8378, [(0, .36, -.18), (0, .26, -.235)], [.014, .01], 4); k.blob(0x3f352e, (0, .22, -.24), (.02, .045, .02), 0)
    with k.part('head', (0, .44, .275)):                                  # lange Ohren, Stirnlocke (gehören zum Kopf-Gelenk)
        for q in (1, -1): k.blob(0x7d7167, (q * .034, .105, -.012), (.017, .068, .014), 1, 0); k.blob(0xd8b8a8, (q * .035, .105, .0), (.009, .05, .006), 0, 0)
        k.blob(0x3f352e, (0, .06, .0), (.024, .025, .03), 0, 0); k.tube(0x6b3a22, [(-.046, -.02, .05), (0, .04, .062), (.046, -.02, .05)], .006, 4)
# ---------- 6. Baustelle ----------
SZ = {'22': (3., 3.), '32': (4.5, 3.), '33': (4.5, 4.5)}
def scaf(k, w, d):
    """Gerüst: äußere Pfosten auf dem Grundstücksrand, innere .3 weiter innen; Bretterlage auf y .92, vorn bleibt die Mitte offen"""
    k.ao = .5; X, Z, g, H, P = w / 2 - .06, d / 2 - .06, .3, 1.5, .92; nx, nz = round(w / 1.5), round(d / 1.5); xs = [-X + 2 * X * i / nx for i in range(nx + 1)]; zs = [-Z + 2 * Z * i / nz for i in range(nz + 1)]
    pole = lambda x, z, h: k.rod(mix(WOOD2, BARK, k.R(0, .7)), (x, 0, z), (x + k.R(-.015, .015), h, z + k.R(-.015, .015)), .034, 5, .85)
    for x in xs: [pole(x, q * Z, H * k.R(.96, 1.04)) for q in (1, -1)]; 0 < xs.index(x) < nx and [pole(x, q * (Z - g), P + .05) for q in (1, -1)]
    for z in zs[1:-1]: [(pole(q * X, z, H * k.R(.96, 1.04)), pole(q * (X - g), z, P + .05)) for q in (1, -1)]
    [pole(q * (X - g), e * (Z - g), P + .05) for q in (1, -1) for e in (1, -1)]
    rail = lambda a, b, r=.022, c=WOOD: k.rod(c, a, b, r, 5)
    for q in (1, -1): [rail((-X - .05, y, q * Z), (X + .05, y, q * Z)) for y in (P - .04, 1.28)]; [rail((q * X, y, -Z - .05), (q * X, y, Z + .05)) for y in (P - .04, 1.28)]; rail((-X, P - .04, q * (Z - g)), (X, P - .04, q * (Z - g)), .02); rail((q * (X - g), P - .04, -Z), (q * (X - g), P - .04, Z), .02)
    for q in (1, -1): k.beam(WOOD2, (q * X, .06, q * Z), (q * (X - 2 * X / nx), P - .05, q * Z), .035, .03, 0); k.beam(WOOD2, (-q * X, .06, -q * Z * 0 + q * Z), (-q * (X - 2 * X / nx), P - .05, q * Z), .035, .03, 0); k.beam(WOOD2, (q * X, .06, Z), (q * X, P - .05, Z - 2 * Z / nz), .03, .035, 0); k.beam(WOOD2, (q * X, .06, -Z), (q * X, P - .05, -Z + 2 * Z / nz), .03, .035, 0)
    def lay(a, b, z, ax):                                                # Bretter entlang x (ax 0) oder z (ax 1)
        n = max(1, round((b - a) / 1.1))
        for i in range(n):
            for j in range(2):
                m, L, o = a + (b - a) * (i + .5) / n, (b - a) / n * k.R(.96, 1.05), z + (j - .5) * .145; k.box(mix(CUT, WOOD, k.R(.1, .9)), (m, P, o) if not ax else (o, P, m), (L, .03, .135) if not ax else (.135, .03, L), (0, k.R(-.015, .015), 0), b=0)
    lay(-X, X, -(Z - g / 2), 0); [lay(-Z + g, Z - g, q * (X - g / 2), 1) for q in (1, -1)]; lay(-X, -.5, Z - g / 2, 0); lay(.5, X, Z - g / 2, 0)
    ladder(k, (X - .75, 0, Z + .03 + .0), (X - .75, 1.12, Z - .1), .22)
    k.cyl(WOOD, (-X + .5, P + .03, Z - g / 2), .05, .08, 7, 1.25); [k.rod(ROPE, (-X + .45, P + .11, Z - g / 2), (-X + .5, P + .17, Z - g / 2), .006, 3), k.rod(ROPE, (-X + .5, P + .17, Z - g / 2), (-X + .55, P + .11, Z - g / 2), .006, 3)]; planks(k, (X - .2, P + .02, -Z * .3), 2, .2, .55, PI / 2)
    k.cyl(IRON, (-X + .03, 1.4, Z), .05, .03, 8, 1, (PI / 2, 0, 0)); [k.rod(HIDE2, (x, y - .02, q * Z), (x, y + .03, q * Z), .042, 5) for x in (-X, X) for q in (1, -1) for y in (P - .04, 1.28)]      # Seilbindungen an den Ecken
def found(k, w, d):
    """Abgestecktes Fundament: Erde, Graben mit ersten Steinen, Pflöcke und Schnur"""
    k.ao = .35; yard(k, w - .18, d - .18, 0x8f6f48); X, Z = w / 2 - .12, d / 2 - .12; x, z = X - .28, Z - .28
    for q in (1, -1): k.box(0x5a4330, (0, .02, q * z), (2 * x + .26, .034, .24), b=0); k.box(0x5a4330, (q * x, .02, 0), (.24, .033, 2 * z + .24), b=0); [k.blob(mix(0x8f6f48, 0xa5845a, k.R()), (k.R(-.9, .9) * x, .03, q * (z - .24)), (k.R(.14, .3), .05, .07), 1, .2) for _ in range(int(w * 1.4))]
    n = round(w * 3.2); [k.box(mix(STONE, k.pick([STONE2, STONE3]), k.R()), (-x + 2 * x * (i + .5) / n, .03, -z), (2 * x / n * .9, k.R(.05, .09), .17), (0, k.R(-.08, .08), 0), b=.015) for i in range(int(n * .75))]; m = round(d * 3.0); [k.box(mix(STONE, k.pick([STONE2, STONE3]), k.R()), (-x, .03, -z + 2 * z * (i + .5) / m), (.17, k.R(.05, .09), 2 * z / m * .9), (0, k.R(-.08, .08), 0), b=.015) for i in range(int(m * .6))]
    C = [(-X, -Z), (X, -Z), (X, Z), (-X, Z)]
    for i, (a, b) in enumerate(C):
        k.box(CUT, (a, -.02, b), (.05, .26, .05), (k.R(-.06, .06), .4, k.R(-.06, .06)), b=0); k.box(RED, (a, .2, b), (.054, .035, .054), (0, .4, 0), b=0); e = C[(i + 1) % 4]; k.rod(0xe9dcb8, (a, .17, b), (e[0], .17, e[1]), .008, 3); h = ((a + e[0]) / 2, (b + e[1]) / 2); k.box(CUT, (h[0], -.02, h[1]), (.04, .21, .04), (0, .2, 0), b=0)
    [k.rock(k.pick([STONE, STONE2]), (x * .55 + k.R(-.22, .22), .03, z * .35 + k.R(-.18, .18)), k.R(.07, .12), 9) for _ in range(7)]; planks(k, (-x * .4, .04, z * .35), 2, .34, .9, .25); k.rod(WOOD2, (x * .1, .05, z * .55), (x * .1 + .5, .09, z * .62), .016, 5); k.box(0x7d838c, (x * .1 + .55, .06, z * .625), (.13, .03, .11), (0, -.15, 0), b=0)
# ---------- 7. Gebiet ----------
def flag(k, p, w=.5, h=.34, kind='swallow', ry=0):
    """Wehendes Tuch am Mast, Material t: das Spiel färbt es ein"""
    n = 6; ff = lambda i: .035 * math.sin(i / n * TAU * .9) * (i / n + .25) / 1.1
    with k.at(p, ry):
        for i in range(n):
            a, b = i / n, (i + 1) / n; ya, yb = -.03 * math.sin(a * PI), -.03 * math.sin(b * PI); hs = lambda t: h * (1 - t * .62) if kind == 'pennant' else h; cut = lambda t: 0
            A, B = hs(a) / 2, hs(b) / 2; Q = [(a * w, ya + A, ff(i)), (b * w, yb + B, ff(i + 1)), (b * w, yb - B, ff(i + 1)), (a * w, ya - A, ff(i))]
            if kind == 'swallow' and i == n - 1: M = (a * w, ya, ff(i)); [k.add([Q[0], Q[1], M], [(0, 2, 1), (1, 2, 0)], CLOTH, 't', jit=0), k.add([M, Q[2], Q[3]], [(0, 2, 1), (1, 2, 0)], CLOTH, 't', jit=0)]; continue
            k.add(Q, [(0, 3, 2, 1), (1, 2, 3, 0)], tint(CLOTH, [1, .93, .86, .93, 1, .95][i]), 't', jit=0)
def drape(k, p, w=.42, h=.6, ry=0, tail=3):
    """Hängendes Banner an einer Querstange, Material t"""
    with k.at(p, ry):
        n = 4
        for i in range(n):
            x0, x1 = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; z = lambda j: .018 * (1 if j % 2 else -1); e = [.0, .1, .0, .1, .0] if tail == 3 else [0, .06, .12, .06, 0]; k.add([(x0, 0, z(i)), (x1, 0, z(i + 1)), (x1, -h + e[i + 1], z(i + 1) + .02), (x0, -h + e[i], z(i) + .02)], [(0, 3, 2, 1), (1, 2, 3, 0)], tint(CLOTH, .9 if i % 2 else 1), 't', jit=0)
def post_0(k):
    k.ao = .7; yard(k, 1.35, 1.3, 0x86683f, 18); [k.rock(k.pick([STONE, STONE2, STONE3]), (-.3 + math.cos(a) * .2, 0, -.3 + math.sin(a) * .18), k.R(.12, .18), 10) for a in (0, 1.3, 2.6, 3.9, 5.2)]; k.rock(STONE2, (-.3, .12, -.3), .17, 11); k.rod(BARK, (-.3, 0, -.3), (-.28, 2.15, -.3), .045, 7, .7)
    k.rod(WOOD2, (-.32, 1.98, -.26), (.28, 2.02, -.26), .022, 5); [k.rod(ROPE, (-.28, 2.12, -.28), (x, 2.0, -.26), .007, 3) for x in (.24,)]; drape(k, (.0, 1.99, -.25), .46, .72); [k.rod(BONE, (x, 1.98, -.25), (x, 1.9, -.24), .012, 4) for x in (-.16, 0, .16)]; A0.skull(k, (-.28, 2.1, -.28), .75)
    [k.rod(BARK, (x, 0, z), (x, .62, z), .04, 6) for x in (.05, .58) for z in (-.1, .38)]; [k.rod(mix(WOOD, WOOD2, k.R()), (-.0, .62 + .02, -.12 + i * .105), (.64, .64, -.12 + i * .105), .05, 5) for i in range(6)]; [k.rod(BARK, (x, .62, z), (x, .95, z), .028, 5) for x in (.02, .62) for z in (-.12, .4)]; [k.rod(WOOD2, a, b, .02, 4) for a, b in (((.02, .9, -.12), (.62, .9, -.12)), ((.62, .9, -.12), (.62, .9, .4)), ((.02, .9, .4), (.62, .9, .4)))]
    ladder(k, (.32, 0, .68), (.32, .78, .42), .22); torch(k, (-.42, 0, .38), .55); spear(k, (.56, .66, -.05), (.6, 1.32, -.1)); buckler(k, (.32, .78, .45), .12, 0xa8382e, BONE, 0, 0, 'hide'); k.mark('spots', (.32, .7, .14), 0)
def post_1(k):
    k.ao = .7; yard(k, 1.35, 1.3, 0xc0ab82, 18); k.box(STONE2, (.1, 0, -.12), (.98, .1, .9)); k.box(CREAM, (.1, .1, -.12), (.8, .62, .72), b=.02); k.box(0xb5563e, (.1, .1, -.12), (.82, .16, .74), b=0); k.box(MARBLE, (.1, .72, -.12), (.94, .08, .86)); door(k, (.1, .1, .25), 0, .26, .46, 'plank', BLUE); [k.box(MARBLE, (.1 + x * .4, .8, -.12 + z * .36), (.13, .2, .12)) for x in (-1, 0, 1) for z in (1, -1)]; [k.box(MARBLE, (.1 + x * .4, .8, -.12), (.12, .2, .14)) for x in (1, -1)]
    column(k, (-.48, 0, .28), .55, .075); k.cyl(BRONZE, (-.48, .55, .28), .06, .1, 9, 1.9); k.ball(EMBER, (-.48, .66, .28), .075, 0, .2, m='g'); k.mark('fire', (-.48, .68, .28))
    k.cyl(STONE2, (-.45, 0, -.42), .14, .12, 8, .85); k.rod(0x8a5a36, (-.45, .08, -.42), (-.45, 2.2, -.42), .035, 7, .8); k.rod(BRONZE, (-.72, 2.02, -.38), (-.18, 2.02, -.38), .02, 5); drape(k, (-.45, 2.01, -.37), .46, .66, 0, 1); [k.ball(GOLD, (-.45 + q * .27, 2.02, -.38), .03, 0) for q in (1, -1)]; k.cyl(GOLD, (-.45, 2.2, -.42), .07, .025, 9); k.blob(GOLD, (-.45, 2.3, -.42), (.05, .06, .04), 1, 0); [k.add([(-.45 + q * .03, 2.28, -.42), (-.45 + q * .17, 2.4, -.43), (-.45 + q * .13, 2.27, -.42)], [(0, 1, 2), (2, 1, 0)], GOLD) for q in (1, -1)]
    buckler(k, (.36, .48, .26), .11, RED, BRONZE); spear(k, (.55, .0, .34), (.47, .95, .3), 0xd8a04a); amphora(k, (-.2, 0, .42), .8); k.mark('spots', (.1, .8, -.12), 0)
def post_2(k):
    k.ao = .7; yard(k, 1.35, 1.3, 0x8f8674, 18); masonry(k, (.12, 0, -.12), .74, .66, .74, 0xa39b8f, 12); k.box(DARK, (.12, .66, -.12), (.94, .07, .94), b=0); [k.beam(DARK, (.12 + x * .3, .4, -.12 + z * .34), (.12 + x * .42, .68, -.12 + z * .44), .06, .06, 0) for x in (1, -1) for z in (1, -1)]; n = 6
    for q in (1, -1): [k.box(mix(WOOD2, WOOD, k.R()), (.12 - .44 + .88 * (i + .5) / n, .72, -.12 + q * .44), (.88 / n * .92, .24 if i % 2 else .3, .035), b=0) for i in range(n)]; [k.box(mix(WOOD2, WOOD, k.R()), (.12 + q * .44, .72, -.12 - .44 + .88 * (i + .5) / n), (.035, .24 if i % 2 else .3, .88 / n * .92), b=0) for i in range(n)]
    [k.box(DARK, (.12 + x * .42, .72, -.12 + z * .42), (.07, .72, .07), b=0) for x in (1, -1) for z in (1, -1)]; A1.hip(k, (.12, 1.42, -.12), 1.12, 1.12, .48, SLATE, tint(SLATE, 1.25), 3); door(k, (.12, .03, .26), 0, .28, .5, 'arch')
    k.cyl(STONE, (-.5, 0, -.38), .13, .14, 8, .85); k.rod(0x6b4a2e, (-.5, .1, -.38), (-.5, 2.35, -.38), .034, 7, .75); k.ball(GOLD, (-.5, 2.38, -.38), .045, 1); flag(k, (-.49, 2.1, -.38), .62, .4, 'swallow', -.12)
    lantern(k, (.5, .42, .3), 1.0); k.rod(IRON, (.5, .56, .24), (.5, .56, .34), .01, 4); spear(k, (-.36, 0, .34), (-.28, .98, .22), STEEL); barrel(k, (.56, 0, .48), .7); tuft(k, (-.55, 0, .45), 1.1); k.mark('spots', (.12, .73, -.12), 0)
def bord_0(k):
    k.ao = .25; k.rod(BARK, (0, 0, 0), (.015, .42, 0), .05, 7, .9); k.rod(BARK, (.015, .42, 0), (.015, .5, 0), .045, 6, .1); k.rod(CLOTH, (.008, .24, 0), (.012, .33, 0), .056, 8, m='t'); k.add([(.05, .31, .03), (.15, .22, .06), (.06, .2, .045)], [(0, 2, 1), (1, 2, 0)], CLOTH, 't'); [k.box(BONE, (0, y, .048), (.05, .014, .012), (0, 0, .3), b=0) for y in (.14, .18)]; [k.rock(k.pick([STONE, STONE2, STONE3]), (math.cos(a) * .09, 0, math.sin(a) * .09), k.R(.05, .07), 8) for a in (.4, 1.7, 3., 4.2, 5.4)]; tuft(k, (.1, 0, .08), .8)
def bord_1(k): k.ao = .25; k.box(STONE2, (0, 0, 0), (.22, .06, .2)); k.box(MARBLE, (0, .05, 0), (.15, .33, .12), b=.012); k.box(CLOTH, (0, .25, 0), (.158, .07, .128), b=0, m='t'); k.box(MARBLE, (0, .38, 0), (.19, .05, .16), b=.012); k.add([(-.095, .43, .08), (.095, .43, .08), (.095, .43, -.08), (-.095, .43, -.08), (0, .485, .08), (0, .485, -.08)], [(0, 1, 4), (2, 3, 5), (1, 2, 5, 4), (3, 0, 4, 5)], TERRA); [k.box(0x8a8478, (0, .1 + i * .035, .062), (.09 - i * .015, .01, .006), b=0) for i in range(3)]; tuft(k, (.12, 0, .07), .8); tuft(k, (-.11, 0, .08), .6)
def bord_2(k): k.ao = .25; k.box(STONE, (0, 0, 0), (.2, .07, .18)); k.box(STONE2, (0, .06, 0), (.14, .3, .12), b=.015); k.add([(-.07, .36, .06), (.07, .36, .06), (.07, .36, -.06), (-.07, .36, -.06), (0, .47, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], STONE2); k.add([(-.055, .3, .066), (.055, .3, .066), (.055, .2, .066), (0, .12, .066), (-.055, .2, .066)], [(0, 4, 3, 2, 1)], CLOTH, 't'); k.box(CLOTH, (0, .325, 0), (.146, .035, .126), b=0, m='t'); k.box(GOLD, (0, .13, .068), (.014, .16, .006), b=0); k.blob(0x7f9a4a, (.06, .05, .05), (.06, .03, .04), 0, .2); tuft(k, (-.11, 0, .06), .8)

ALL = {f'{t}_{a}_{l}_{v}': (lambda k, f=f, a=a, l=l, v=v: f(k, a, l, v)) for t, f, A in (('store', store, (0, 1, 2)), ('saw', saw, (1, 2)), ('arms', arms, (0, 1, 2))) for a in A for l in (1, 2, 3) for v in (0, 1)}
ALL |= {n: (lambda k, f=f: (setattr(k, 'ao', 0), setattr(k, 'cull', False), f(k))) for n, f in (('c_plank', c_plank), ('c_flour', c_flour), ('c_bread', c_bread), ('c_tools', c_tools), ('c_arms', c_arms))}
ALL |= {'cart_hand': cart_hand, 'cart_donkey': cart_donkey, 'a_donkey': a_donkey} | {f'scaf_{s}': (lambda k, q=q: scaf(k, *q)) for s, q in SZ.items()} | {f'found_{s}': (lambda k, q=q: found(k, *q)) for s, q in SZ.items()}
ALL |= {'post_0': post_0, 'post_1': post_1, 'post_2': post_2, 'bord_0': bord_0, 'bord_1': bord_1, 'bord_2': bord_2}
