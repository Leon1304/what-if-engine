# Völker 11 (Karthager, punische Antike) und 13 (Zulu, Königreich des frühen 19. Jahrhunderts): Haupthallen, Wohnhäuser, Volksbauten, alle Gebäudearten, Mauern, Hafen und Figuren.
# Grundmaße, Marken und Drehpunkte wie tribes.py, tribes2.py und walls.py (y hoch, Vorderseite +z). Oben je Volk der Baukasten, darunter die daraus abgeleiteten Gebäude.
from tribes2 import *
from units import SK, SK2, HIP, SHO, SX, STL, IRN, LEA, LEA2, two, legs, torso, head, cape, arm, spearw, swordw, quiver, plume, U
from sea import fq, plate, strap, feather, bowR, bowL, rhomb, body_, fringe
from sea import arms as hands
from mathutils import Vector
import re
KL, KL2, KL3, KS = 0xf8dfa8, 0xfdf2d6, 0xe2c68e, 0xc6a470                  # Kalkstein: Wand, Werkstein, Schatten, Sockel
KR, KP, KT, KG, CRE = 0xb5503a, 0x7f2f5c, 0x1f8b8d, 0xe0aa3e, 0xf4ead0      # Ziegelrot, Purpur, Türkis, Ockergold, Segeltuch
SIG, SIG2, SIGD, BLAU = 0xdda67c, 0xeabd94, 0xffc79c, 0x4fb0c4                              # Estrich aus Ziegelsplitt, Wasser
G1, G2, G3, GR = 0xc49c52, 0xe0c27a, 0x94713a, 0x77592e                     # Gras: Grund, hell, dunkel, Seil
ZS, ZS2, ZS3, ZL, ZE = 0x9c7f66, 0xbb9f83, 0x7a6150, 0xb9764c, 0x8a4b2e      # Trockenstein, Lehm, Erde
PEA = [0xf6f0e2, 0xc93a2c, 0x2b2422, 0x3f8f58, 0xf0c044]                    # Glasperlen
GND = {11: 0xcdb583, 13: 0xa9663f}
def mt(c): return 't' if c == T else 'v'
def base(k, f, w=4.4, d=4.38, n=13): yard(k, w, d, GND[f], n)
def Q(k, c, x0, y0, x1, y1, z, m=None, jit=None): k.add([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(0, 1, 2, 3)], c, m or mt(c), jit=jit)
def top(k, c, x0, z0, x1, z1, y, m=None, jit=None): k.add([(x0, y, z0), (x0, y, z1), (x1, y, z1), (x1, y, z0)], [(0, 1, 2, 3)], c, m or mt(c), jit=jit)
def blk(k, c, p, d, ry=0, m=None):
    """Quader ohne Unterseite"""
    w, h, t = d[0] / 2, d[1], d[2] / 2
    with k.at(p, ry): k.add([(-w, 0, t), (w, 0, t), (w, h, t), (-w, h, t), (-w, 0, -t), (w, 0, -t), (w, h, -t), (-w, h, -t)], [(0, 1, 2, 3), (1, 5, 6, 2), (5, 4, 7, 6), (4, 0, 3, 7), (3, 2, 6, 7)], c, m or mt(c))
def disk(k, c, p, r, n=10, m=None, sx=1.): k.add([(p[0] + math.sin(i / n * TAU) * r * sx, p[1], p[2] + math.cos(i / n * TAU) * r) for i in range(n)], [tuple(range(n))], c, m or mt(c), jit=.02)
def face_(k, c, p, r, n=8, m=None): k.add([(p[0] + math.cos(i / n * TAU) * r, p[1] + math.sin(i / n * TAU) * r, p[2]) for i in range(n)], [tuple(range(n))], c, m or mt(c), jit=0)
def prt(k, on, name, p): return k.part(name, p) if on else k.at(p)
# ---------- Banner, Schilde, Zeichen ----------
def tanit(k, p, s=.2, c=KG):
    """Punisches Zeichen: Dreieck, Querbalken, Scheibe"""
    with k.at(p): k.add([(-s * .42, -s * .6, 0), (s * .42, -s * .6, 0), (0, s * .2, 0)], [(0, 1, 2)], c, jit=0); Q(k, c, -s * .46, s * .12, s * .46, s * .24, .002, jit=0); face_(k, c, (0, s * .46, 0), s * .2, 8)
def beads(k, p, w, h=.06, n=5, cs=(0, 1), z=0.):
    """Perlenband: Zickzack aus Dreiecken auf hellem Grund"""
    with k.at(p): Q(k, PEA[cs[0]], -w / 2, 0, w / 2, h, z, jit=0); [k.add([(-w / 2 + w * i / n, 0, z + .004), (-w / 2 + w * (i + 1) / n, 0, z + .004), (-w / 2 + w * (i + .5) / n, h, z + .004)], [(0, 1, 2)], PEA[cs[1 + i % (len(cs) - 1)]], jit=0) for i in range(n)]
def ban(k, f, p, w=.46, h=.9, ry=0, tail=3):
    """Hängendes Tuch in Spielerfarbe mit dem Zeichen des Volks"""
    with k.at(p, ry):
        hang(k, (0, 0, 0), w, h, 0, KG if f == 11 else BONE, tail)
        if f == 11: tanit(k, (0, -h * .46, .055), w * .62, 0xfbe9b8)
        else: beads(k, (0, -h * .4, .055), w * .98, w * .2, 4, (0, 1)); beads(k, (0, -h * .4 - w * .26, .055), w * .98, w * .2, 4, (2, 4, 0))
def horns(k, p, s=1., c=BONE, ry=0):
    with k.at(p, ry, s): [sheet2(k, [(0, 0, 0), (g * .13, .02, 0), (g * .2, .16, 0), (g * .13, .3, 0), (g * .14, .15, 0), (g * .08, .07, 0)][::g], c, 'v') for g in (1, -1)]
def pole(k, f, p, h=1.9, w=.46, l=.92, ry=0):
    """Standarte des Volks"""
    x, y, z = p; k.rod(WOOD if f == 11 else BARK, p, (x, y + h, z), .045, 5, .85); ban(k, f, (x, y + h - .12, z + .07), w, l, ry)
    if f == 11: blk(k, KL2, p, (.22, .1, .22)); k.add([(x + math.cos(a) * q, y + h + .12 + math.sin(a) * q, z) for a, q in [(PI + i * PI / 4, .1) for i in range(5)] + [(TAU - .35, .065), (PI * 1.5, .045), (PI + .35, .065)]], [(0, 1, 2, 6, 7), (2, 3, 4, 5, 6), (7, 6, 2, 1, 0), (6, 5, 4, 3, 2)], KG, jit=0); bud(k, KG, (x, y + h + .13, z), .05)
    else: horns(k, (x, y + h - .03, z), .85); k.cone(PEA[0], (x, y + h + .02, z), .05, -.16, 5)
def oval(w, h, n=10): return [(math.sin(i / n * TAU) * w * (1 - .1 * abs(math.cos(i / n * TAU)) ** 3), math.cos(i / n * TAU) * h) for i in range(n)]
def shz(k, p, r=.17, ry=0, rx=0, stick=True, cow=0, thick=False):
    """Zulu-Schild: großes Fell-Oval in Spielerfarbe, Mittelstab mit Fellquaste, Durchzugriemen; thick = mit Kante (Figuren)"""
    with k.at(p, ry, r, rx):
        n = 8; P = oval(.82, 1.45, n); RA = [(x * 1.12, y * 1.07) for x, y in P]
        if thick: k.add([(x, y, 0) for x, y in RA] + [(x, y, .12) for x, y in RA], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 0x5d3b26, jit=.02)
        else: k.add([(x, y, .1) for x, y in RA], [tuple(range(n)), tuple(range(n - 1, -1, -1))], 0x5d3b26, jit=.02)
        k.add([(x, y, .145) for x, y in P], [tuple(range(n - 1, -1, -1))], T, 't', jit=0)
        if stick: k.rod(WOOD2, (0, -1.62, .05), (0, -1.5, .12), .05, 3); Q(k, WOOD2, -.05, -1.6, .05, 1.7, .175, jit=0); k.cone(PEA[0], (0, 1.62, .12), .17, .5, 4)
        for g in (1, -1): [Q(k, PEA[0], g * .26 - .1, y, g * .26 + .1, y + .16, .165, jit=0) for y in ((-.75, -.25, .25, .75) if thick else (-.65, -.08, .5))]
def shk(k, p, r=.17, ry=0, rx=0, em=True):
    """Punischer Rundschild mit Bronzerand und Zeichen"""
    with k.at(p, ry, 1, rx): k.cyl(0xc98a3a, (0, 0, -.015), r * 1.12, .04, 10, .96, (PI / 2, 0, 0)); face_(k, T, (0, 0, .032), r * .93, 10); em and tanit(k, (0, -r * .02, .04), r * 1.1, 0xfbe9b8)
def shd(k, f, p, r=.17, ry=0, rx=0): shk(k, p, r, ry, rx) if f == 11 else shz(k, p, r * .95, ry, rx)
def spears(k, f, p, ry=0, n=4, l=0, w=None):
    """Speerständer"""
    w = w or n * .17
    with k.at(p, ry):
        [k.beam(WOOD, (g * w / 2, 0, e * .12), (g * w / 2, .54, 0), .045, .045, 0) for g in (1, -1) for e in (1, -1)]; k.box(T if l else WOOD2, (0, .46, 0), (w + .1, .07, .06), b=0, m=mt(T) if l else 'v')
        for i in range(n): x = -w / 2 + w * (i + .5) / n; q = k.R(-.02, .02); h = k.R(.86, .98); k.rod(WOOD2, (x, .03, .11), (x + q, h, -.03), .016, 3); k.cone(BRONZE if f == 11 else STL, (x + q, h - .01, -.032), .036, .17, 4)
def puppe(k, f, p, ry=0):
    """Übungspuppe"""
    with k.at(p, ry): k.rod(WOOD, (0, 0, 0), (0, .62, 0), .03, 4); k.cyl(STRAW, (0, .24, 0), .1, .3, 6, 1.15); k.cyl(T, (0, .3, 0), .125, .16, 6, 1.08, m='t'); bud(k, STRAW2, (0, .66, 0), .1); k.rod(WOOD2, (-.27, .48, 0), (.27, .48, 0), .024, 4); shd(k, f, (-.22, .42, .06), .13); k.rod(WOOD2, (.22, .5, .3), (.07, .42, .1), .012, 3)
def ziel(k, f, p, ry=0, s=1.):
    """Zielscheibe mit Ringen"""
    with k.at(p, ry, s):
        if f == 11: blk(k, KL2, (0, 0, -.08), (.5, .2, .24)); blk(k, KP, (0, .2, -.08), (.4, .04, .18))
        else: [k.rod(BARK, (g * .28, 0, .02), (g * .07, .98, -.08), .028, 4) for g in (1, -1)]; k.rod(BARK, (0, 0, -.42), (0, .92, -.1), .028, 4)
        with k.at((0, .52, 0), 0, 1, -.14):
            R = .33; k.cyl(STRAW2, (0, 0, -.08), R, .08, 10, 1, (PI / 2, 0, 0)); [face_(k, c, (0, 0, .004 + j * .006), r * R, 10) for j, (r, c) in enumerate(((.88, T), (.62, 0xf8f0dc), (.4, T), (.2, KG)))]; [(k.rod(WOOD2, (x, q, .02), (x * 1.4, q + .05, .34), .012, 3), k.box(0xf2ede0, (x * 1.36, q + .03, .28), (.05, .05, .06), b=0)) for x, q in ((.06, .02), (-.1, .1))]
# ---------- Kleinzeug Karthago ----------
def amph(k, p, s=1., c=None, rx=0., rz=0.):
    """Amphore mit spitzem Fuß und Henkeln"""
    c = c or mix(0xc9704a, 0xd99a6a, k.R())
    with k.at(p, k.R(0, 6) if not rx else 0, s, rx, rz): rev(k, [(.025, 0), (.1, .14), (.112, .27), (.04, .37), (.052, .46)], c, 6); k.add([(math.sin(i / 6 * TAU) * .04, .45, math.cos(i / 6 * TAU) * .04) for i in range(6)], [tuple(range(6))], 0x3a2418, jit=0); [sheet2(k, [(g * .045, .44, 0), (g * .12, .42, 0), (g * .105, .28, 0), (g * .085, .3, 0)], tint(c, .85), 'v') for g in (1, -1)]
def ampr(k, p, n=4, ry=0, s=1.):
    """Amphorenreihe im Holzgestell"""
    with k.at(p, ry, s): w = n * .24; [k.box(WOOD2, (0, .13, g * .13), (w + .1, .05, .035), b=0) for g in (1, -1)]; [blk(k, WOOD, (g * (w / 2 + .05), 0, 0), (.05, .2, .3)) for g in (1, -1)]; [amph(k, (-w / 2 + .24 * (i + .5), .01, 0), 1.05) for i in range(n)]
def stash(k, f, p, n=2, s=1.):
    x, y, z = p
    if f == 11: [amph(k, (x + dx, y, z + dz), s * 1.08) for dx, dz in ((0, 0), (.24, .06))[:n]]; n > 2 and chest7(k, (x + .06, y, z + .32), .26 * s, .3, 0x8a5a36)
    else: [pot13(k, (x + dx, y, z + dz), s * q) for dx, dz, q in ((0, 0, 1.2), (.26, .07, .9))[:n]]; n > 2 and kob(k, (x + .04, y, z + .3), s * 1.1, 0xe8c060)
def flam(k, f, p, s=1.):
    """Feuerschale (Karthago) oder Feuerstelle (Zulu)"""
    with k.at(p, 0, s):
        if f == 11: blk(k, KL2, (0, 0, 0), (.24, .34, .24)); blk(k, KP, (0, .2, 0), (.26, .06, .26)); rev(k, [(.07, .34), (.17, .46)], BRONZE, 7); disk(k, EMBER, (0, .45, 0), .16, 7, 'g'); k.cone(0xffc860, (0, .44, 0), .09, .2, 5, m='g'); k.mark('fire', (0, .5, 0))
        else: [blk(k, mix(ZS, ZS3, k.R()), (math.cos(a) * .2, 0, math.sin(a) * .2), (.13, .08, .1), -a) for a in [i / 6 * TAU for i in range(6)]]; [k.rod(BARK, (math.cos(a) * .16, .02, math.sin(a) * .16), (-math.cos(a) * .03, .18, -math.sin(a) * .03), .026, 3) for a in (0, 2.1, 4.2)]; k.cone(EMBER, (0, .01, 0), .11, .22, 5, m='g'); k.mark('fire', (0, .06, 0))
def dpalm(k, p, s=1.):
    """Dattelpalme"""
    with k.at(p, k.R(0, 6), s):
        k.rod(0x9a7448, (0, 0, 0), (.06, .65, .02), .085, 6, .8); k.rod(0xa8845a, (.06, .64, .02), (.16, 1.3, .03), .07, 6, .75); w = .1
        for i in range(9):
            a = i / 9 * TAU + (i % 2) * .1; L = .82 if i % 2 else .66; q = lambda t, y, b=0.: (.16 + math.cos(a) * t * L - math.sin(a) * b, 1.3 + y, .03 + math.sin(a) * t * L + math.cos(a) * b); c = mix(0x4f8f3c, 0x93b84c, k.R()); u = .17 if i % 2 else .3
            k.add([q(.03, .03), q(.5, u, w), q(1.02, -.16 if i % 2 else .05), q(.5, u, -w), q(.5, u + .05)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (0, 3, 2, 1)], c)
        [bud(k, 0x9a4a22, (.16 + math.cos(a) * .1, 1.2, .03 + math.sin(a) * .1), .07) for a in (0, 2.1, 4.2)]
def olive(k, p, s=1., c=0x7f9a5c):
    with k.at(p, k.R(0, 6), s): k.rod(0x8a7358, (0, 0, 0), (.05, .42, 0), .06, 5, .7); [k.blob(mix(c, 0xa9b87a, k.R()), q, (.24, .2, .24), 0, .12) for q in ((.16, .55, .05), (-.12, .58, -.08), (.03, .74, .02))]
def rund(k, p, r, h=.16, n=12, c=KL2):
    """Rundes Wasserbecken"""
    with k.at(p): rev(k, [(r + .1, 0), (r + .1, h), (r, h), (r, h - .05)], c, n, KL); rev(k, [(r + .108, h * .3), (r + .108, h * .62)], T, n, None, 't'); disk(k, BLAU, (0, h - .045, 0), r, n)
def mos(k, x0, x1, y0, y1, z, n=None, bg=T, cs=(KG, KL2), bord=KP):
    """Mosaikband: Rauten auf farbigem Grund"""
    Q(k, bg, x0, y0, x1, y1, z, jit=0); n = n or max(1, round((x1 - x0) / .3)); h = (y1 - y0) / 2; u = (x1 - x0) / n
    if bord is not None: [Q(k, bord, x0, y, x1, y + h * .22, z + .005, jit=0) for y in (y0, y1 - h * .22)]
    for i in range(n): x = x0 + u * (i + .5); e = min(u * .34, h * .85); k.add([(x, y0 + h * .34, z + .004), (x + e, y0 + h, z + .004), (x, y1 - h * .34, z + .004), (x - e, y0 + h, z + .004)], [(0, 1, 2, 3)], cs[i % len(cs)], mt(cs[i % len(cs)]), jit=0)
def mauer(k, w, d, h, y=0, sides=(0, 1, 3), c=KL, sock=True, st=1., band=None, n=None):
    """Kalksteinkörper in punischer Bauweise: senkrechte Quaderpfeiler, dazwischen kleine Steine; band = Mosaikband unter der Traufe (y0, y1)"""
    k.box(c, (0, y, 0), (w, h, d), b=0)
    for q in (0, 1, 2, 3):
        W, D = (w / 2, d / 2) if q % 2 == 0 else (d / 2, w / 2)
        with k.at((0, y, 0), q * PI / 2):
            sock and Q(k, KS, -W, 0, W, .12, D + .018)
            if band and q != 2: mos(k, -W, W, h - band[0], h - band[1], D + .022, max(2, round(W * 2 / .3)))
            elif band: Q(k, T, -W, h - band[0], W, h - band[1], D + .02)
            if q not in sides: continue
            m = n or max(1, round(W * 2 / .95)); r = max(2, round(h / .3)); H = h - (band[0] if band else 0)
            for i in range(m + 1):
                x = -W + 2 * W * i / m
                for j in range(r): e = (.1 if j % 2 else .062) * (1.7 if i in (0, m) else 1); Q(k, mix(KL2, KL3, k.R(0, .75)), max(-W, x - e), H * j / r + .01, min(W, x + e), H * (j + 1) / r - .01, D + .012)
            for _ in range(int(W * H * 5 * st)): u, v, t = k.R(-W + .1, W - .32), k.R(.15, max(.16, H - .12)), k.R(.13, .23); Q(k, mix(c, KL3, k.R(.25, .9)), u, v, u + t, v + .085, D + .007)
def mer(k, p, s=.18, h=.19, ry=0, t=.11, c=None):
    """Gerundete Zinne"""
    a = s / 2; O = [(a, 0), (a, h * .6), (a * .5, h), (-a * .5, h), (-a, h * .6), (-a, 0)]
    with k.at(p, ry): k.add([(x, y, t / 2) for x, y in O] + [(x, y, -t / 2) for x, y in O], [(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6)] + [(i, 6 + i, 7 + i, i + 1) for i in range(5)], c or mix(KL, KL2, k.R()))
def zinnen(k, w, d, y, sp=.46, s=.19, h=.2, sides=(0, 1, 2, 3)):
    for q in sides:
        W, D = (w / 2, d / 2) if q % 2 == 0 else (d / 2, w / 2); L = 2 * W - s if q % 2 == 0 else 2 * W - s - .5; m = max(2 if q % 2 == 0 else 1, round(L / sp) + 1)
        with k.at((0, y, 0), q * PI / 2): [mer(k, (-L / 2 + L * (i / (m - 1) if m > 1 else .5), 0, D - .055), s, h) for i in range(m)]
def dachk(k, w, d, y, zin=1, sp=.46, dots=1.):
    """Flachdach: Gesims, Estrich aus Ziegelsplitt mit weißen Steinchen, Brüstung; Zinnen oder Eckhörner"""
    k.box(KL2, (0, y - .04, 0), (w + .14, .08, d + .14), b=0); top(k, SIGD, -w / 2, -d / 2, w / 2, d / 2, y + .046)
    for _ in range(int(w * d * 2.2 * dots)): x, z = k.R(-.42, .42) * w, k.R(-.4, .4) * d; top(k, KL2, x - .022, z - .022, x + .022, z + .022, y + .05)
    for g in (1, -1): blk(k, mix(KL, KL2, .5), (0, y + .03, g * (d / 2 - .055)), (w, .12, .11)); blk(k, mix(KL, KL2, .5), (g * (w / 2 - .055), y + .03, 0), (.11, .12, d - .22))
    if zin: zinnen(k, w, d, y + .15, sp)
    else:                                                               # Eckhörner
        for a in (1, -1):
            for b in (1, -1): x, z = a * (w / 2 - .09), b * (d / 2 - .09); q = .09; k.add([(x - q, y + .15, z - q), (x + q, y + .15, z - q), (x + q, y + .15, z + q), (x - q, y + .15, z + q), (x + a * q, y + .36, z + b * q)], [(0, 4, 1), (1, 4, 2), (2, 4, 3), (3, 4, 0)], KL2)
def segelk(k, p, w, d, h=.62, n=5, ry=0, lo=0., post=True, c2=CRE, val=True):
    """Gestreiftes Sonnensegel auf Stangen, Vorderkante um lo tiefer"""
    with k.at(p, ry):
        f = lambda x, t: (x, h - lo * t - .08 * math.sin(t * PI), -d / 2 + d * t)
        post and [k.rod(WOOD, (a * (w / 2 - .03), 0, b * (d / 2 - .03)), (a * (w / 2 - .03), h - (lo if b > 0 else 0) + .05, b * (d / 2 - .03)), .028, 4) for a in (1, -1) for b in (1, -1)]
        for i in range(n):
            x0, x1 = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; c = T if i % 2 == 0 else c2; [sheet2(k, [f(x0, t + .5), f(x1, t + .5), f(x1, t), f(x0, t)], c, mt(c)) for t in (0, .5)]
            val and [sheet2(k, [f(x0, t), f(x1, t), ((x0 + x1) / 2, h - lo * t - .15, -d / 2 + d * t + g * .03)], c, mt(c), 0) for t, g in ((1, 1),)]
def fenk(k, p, ry=0, w=.17, h=.26, lit=False, sh=None):
    with k.at(p, ry): Q(k, KL2, -w / 2 - .045, -.045, w / 2 + .045, h + .045, 0); Q(k, GLOW if lit else 0x3a2a22, -w / 2, 0, w / 2, h, .006, 'g' if lit else 'v'); Q(k, sh or KR, -w / 2 - .07, h + .03, w / 2 + .07, h + .085, .008)
def tork(k, p, w=.46, h=.74, ry=0, cur=True, step=True):
    """Tür mit hellem Gewände, Sturz mit Hohlkehle und Vorhang in Spielerfarbe"""
    with k.at(p, ry):
        k.box(KL2, (0, 0, 0), (w + .2, h + .05, .08), b=0); Q(k, 0x2a1c15, -w / 2, 0, w / 2, h, .045); k.add([(-w / 2 - .1, h + .04, .045), (w / 2 + .1, h + .04, .045), (w / 2 + .17, h + .17, .11), (-w / 2 - .17, h + .17, .11), (w / 2 + .17, h + .17, 0), (-w / 2 - .17, h + .17, 0)], [(0, 1, 2, 3), (3, 2, 4, 5)], KP); Q(k, KG, -w * .16, h + .08, w * .16, h + .13, .1)
        if cur: sheet2(k, [(-w * .48, h * .97, .055), (w * .08, h * .97, .055), (-w * .14, h * .5, .065), (-w * .2, .05, .09), (-w * .48, .04, .07)], T)
        step and k.box(KL3, (0, -.01, .13), (w + .26, .07, .2), b=0)
def vcol(k, p, h, r=.075, c=KL2, cap=KG, bas=True):
    """Säule mit Volutenkapitell"""
    with k.at(p):
        s = r / .075; bas and blk(k, KL3, (0, 0, 0), (r * 3.1, .07, r * 3.1)); rev(k, [(r * 1.08, .06 if bas else 0), (r * .86, h - .2 * s)], c, 7, jit=.02); y = h - .2 * s; O = [(.05, 0), (.1, .045), (.17, .02), (.21, .075), (.16, .13), (-.16, .13), (-.21, .075), (-.17, .02), (-.1, .045), (-.05, 0)]; n = 10; t = .065 * s
        k.add([(x * s, y + v * s, t) for x, v in O] + [(x * s, y + v * s, -t) for x, v in O], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + i + 1, i + 1) for i in range(n - 1)], cap); blk(k, KL2, (0, h - .07 * s, 0), (.4 * s, .07 * s, .22 * s))
def halle(k, p, w, d, h, n=4, ry=0, slab=True, r=.075, band=True):
    """Säulenvorhalle mit flachem Dach; Rückseite bei z = 0, Säulen bei z = d"""
    with k.at(p, ry):
        [vcol(k, (-w / 2 + .16 + (w - .32) * i / (n - 1), 0, d - .14), h, r) for i in range(n)]; k.box(KL, (0, h, d / 2), (w, .26, d), b=0); band and mos(k, -w / 2, w / 2, h + .04, h + .22, d + .004, max(3, round(w / .28)))
        for g in (1, -1): k.add([(g * (w / 2 + .004), h + .04, 0), (g * (w / 2 + .004), h + .04, d), (g * (w / 2 + .004), h + .22, d), (g * (w / 2 + .004), h + .22, 0)], [(3, 2, 1, 0) if g > 0 else (0, 1, 2, 3)], T, 't', jit=0)
        if slab: k.box(KL2, (0, h + .26, d / 2 + .02), (w + .16, .07, d + .1), b=0); top(k, SIG, -w / 2 + .04, .04, w / 2 - .04, d - .04, h + .334)
def bug(k, p, s=1., ry=0, c=0x8a4a2c, horse=False):
    """Schiffsbug als Zier: Rumpfspitze mit Auge, Streifen in Spielerfarbe, eingerollter Steven"""
    with k.at(p, ry, s):
        A = [(.34, .5, 0), (.25, .5, .34), (0, .56, .74)]; B = [(.31, .26, 0), (.2, .25, .38), (0, .28, .72)]; C = [(.12, .0, 0), (.07, .0, .3), (0, .07, .58)]; D = [(.35, .56, 0), (.26, .56, .34), (0, .62, .76)]
        for g in (1, -1):
            q = lambda P, o=0.: (g * (P[0] + o), P[1], P[2] + o); [fq(k, [q(Y[i]), q(Y[i + 1]), q(X[i + 1]), q(X[i])], (g, 0, .5), cc, mt(cc)) for X, Y, cc in ((A, B, T), (B, C, c), (D, A, KG)) for i in (0, 1)]
            e = lambda r, o: [(g * (.232 - math.cos(a) * r * .55 + o), .375 + math.sin(a) * r, .355 + math.cos(a) * r * 1.0 + o) for a in [i / 6 * TAU for i in range(6)]]; fq(k, e(.085, .012), (g, 0, .5), 0xfdf6e4, jit=0); fq(k, e(.042, .02), (g, 0, .5), 0x1c1512, jit=0)
        fq(k, [(.34, .54, 0), (.25, .54, .34), (0, .58, .74), (-.25, .54, .34), (-.34, .54, 0)], (0, 1, 0), CUT); k.tube(KG, [(0, .2, .68), (0, .62, .8), (0, .9, .72), (0, .92, .54), (0, .78, .56)], [.05, .05, .045, .04, .03], 4); k.cone(BRONZE, (0, .1, .5), .075, .42, 5, (PI / 2, 0, 0))
def pfad(k, x, z0, z1, w=.9, n=None, run=True):
    """Pflasterweg aus Kalksteinplatten mit Läufer in Spielerfarbe"""
    n = n or max(2, round((z1 - z0) / .42)); [top(k, mix(KL2, KL3, k.R(.1, .8)), x + w * (j - 1.5) / 3 + .012, z0 + (z1 - z0) * i / n + .012, x + w * (j - .5) / 3 - .012, z0 + (z1 - z0) * (i + 1) / n - .012, .058) for i in range(n) for j in range(3)]
    if run: top(k, T, x - w * .2, z0 + .05, x + w * .2, z1 - .05, .066, jit=0); [top(k, KG, x + g * w * .2 - .015, z0 + .05, x + g * w * .2 + .015, z1 - .05, .07, jit=0) for g in (1, -1)]
def hofk(k, x, z, w, d, s=.5, c=KL2, c2=KL3):
    """Gepflasterter Hof (nur Oberseiten)"""
    nx, nz = max(1, round(w / s)), max(1, round(d / s)); [top(k, mix(c, c2, k.R()), x - w / 2 + w * i / nx + .012, z - d / 2 + d * j / nz + .012, x - w / 2 + w * (i + 1) / nx - .012, z - d / 2 + d * (j + 1) / nz - .012, .056) for i in range(nx) for j in range(nz)]
def stiege(k, z0, y0, run, rise, w, n, x=0., r=.5, wang=True):
    """Freitreppe mit Läufer in Spielerfarbe und Mosaikwangen, Fuß bei z0"""
    stair(k, z0, y0, run, rise, w, n, r, KL2, .15 if wang else 0, KP, x)
def hausk(k, p, w, d, h=1.1, l=0, ry=0, doors=1, seg=1, alt=None, win=2, sp=.46, dh=.72):
    """Stadthaus: Kalkstein, Mosaikband, Flachdach; seg = Sonnensegel auf dem Dach, alt = Dachgemach (x, w, d, h)"""
    with k.at(p, ry):
        mauer(k, w, d, h, band=(.3, .08)); dachk(k, w, d, h, l, sp); z = d / 2 + .03
        for i in range(doors): tork(k, ((i - (doors - 1) / 2) * w / doors, 0, z), .44, dh)
        [fenk(k, (g * w * (.5 - .5 / (win + 1) * (j + 1) * .9), h * .38, z), lit=(g + j) % 2 == 0) for j in range(win // 2) for g in (1, -1)]
        if alt:
            x, w2, d2, h2 = alt
            with k.at((x, h + .04, -d / 2 + d2 / 2 + .06)): mauer(k, w2, d2, h2, band=(.22, .05), sock=False, n=1); dachk(k, w2, d2, h2, l, .42, .6); tork(k, (0, .0, d2 / 2 + .03), .3, min(.56, h2 * .62), 0, False, False)
        if seg: a = (alt[0], alt[1]) if alt else (0, 0); x = -math.copysign(1, a[0]) * (a[1] / 2) if alt and a[0] else 0; sw = (w - a[1] - .3) if alt else w * .62; segelk(k, (x, h + .05, 0), sw, d * .72, .58, max(3, round(sw / .34)) | 1)
        return h
# ---------- Tiere ----------
def ross(k, p, ry=0, c=0x8a5a34, s=1., rug_=True, mane=0x2a1d16, low=False):
    """Pferd für Stall und Koppel (sparsam)"""
    with k.at(p, ry, s):
        [k.rod(tint(c, .82), (x, 0, z), (x, .38, z * .95), .036, 4, 1.35) for x in (.075, -.075) for z in (.2, -.2)]; f = body_(k, [(.49, -.3, .05, .07), (.47, -.22, .11, .12), (.45, 0, .105, .11), (.47, .2, .11, .125), (.52, .31, .05, .07)], lambda j, i: c, 6)
        n = (.6, .4) if low else (.72, .38); k.rod(c, (0, .5, .2), (0, n[0], n[1]), .08, 5, .7); k.rod(c, (0, n[0] + .03, n[1] - .03), (0, n[0] - .07, n[1] + .16), .058, 5, .68); sheet2(k, [(0, .56, .14), (0, n[0] + .08, n[1] - .08), (0, n[0] + .07, n[1]), (0, .6, .28)], mane, 'v'); k.rod(mane, (0, .52, -.28), (0, .2, -.38), .04, 3, .4); [k.cone(c, (g * .035, n[0] + .06, n[1] - .02), .02, .06, 3) for g in (1, -1)]
        if rug_: V = [(g * w, y, z) for z in (-.17, .12) for g, w, y in ((-1, .135, .34), (-1, .12, .5), (-1, .05, .59), (1, .05, .59), (1, .12, .5), (1, .135, .34))]; k.add(V, [(i, 6 + i, 7 + i, i + 1) for i in range(5)], T, 't', jit=.02); [k.add([(g * .138, .34, -.17), (g * .138, .34, .12), (g * .136, .375, .12), (g * .136, .375, -.17)], [(1, 0, 3, 2) if g > 0 else (0, 1, 2, 3)], KG, jit=0) for g in (1, -1)]
def rind(k, p, ry=0, c=0xf1e8d8, c2=0x8a4a2c, s=1., low=False, seed=0):
    """Nguni-Rind: geflecktes Fell, geschwungene Hörner"""
    with k.at(p, ry, s):
        [k.rod(mix(c, c2, .2), (x, 0, z), (x, .34, z), .036, 4, 1.3) for x in (.085, -.085) for z in (.2, -.21)]; body_(k, [(.45, -.32, .07, .09), (.44, -.23, .13, .14), (.42, -.04, .135, .145), (.43, .13, .12, .14), (.47, .28, .07, .1)], lambda j, i: c2 if (j, i) in ((1, 0), (1, 1), (2, 1), (1, 3), (2, 3), (2, 4), (0, 2), (3, 7), (3, 0))[seed % 3:] else c, 8); k.blob(c, (0, .57, .13), (.06, .06, .09), 0, .05)
        y = .34 if low else .53; k.rod(c, (0, .48, .22), (0, y, .36), .075, 5, .8); k.rod(c2 if seed % 2 else c, (0, y + .03, .34), (0, y - .07, .53), .07, 5, .68); k.cyl(0x3a2a24, (0, y - .075, .525), .035, .03, 5, .9, (PI / 2 + .4, 0, 0))
        for g in (1, -1): k.tube(BONE, [(g * .05, y + .07, .37), (g * .16, y + .11, .38), (g * .19, y + .25, .36)], [.022, .017, .004], 3); sheet2(k, [(g * .06, y + .05, .37), (g * .15, y + .0, .35), (g * .08, y - .01, .36)][::g], c2, 'v')
        k.rod(c2, (0, .5, -.31), (0, .16, -.36), .018, 3, 1.2)
EL, EL2, IVO = 0x8d857e, 0x6f6761, 0xf6eedb
def schlauch(k, c, P, R, n=6, m='v', cap=True):
    """Durchgehender Schlauch durch die Punkte P in der y/z-Ebene"""
    V, F = [], []
    for j, (p, r) in enumerate(zip(P, R)): a, b = Vector(P[max(0, j - 1)]), Vector(P[min(len(P) - 1, j + 1)]); d = (b - a).normalized(); x = Vector((1, 0, 0)); u = d.cross(x).normalized(); V += [tuple(Vector(p) + x * math.cos(i / n * TAU) * r + u * math.sin(i / n * TAU) * r) for i in range(n)]
    for j in range(len(P) - 1): F += [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for i in range(n)]
    a, b, c_ = (Vector(V[F[0][q]]) for q in (0, 1, 2)); out = (a + Vector(V[F[0][2]])) / 2 - (Vector(P[0]) + Vector(P[1])) / 2
    if (b - a).cross(c_ - a).dot(out) < 0: F = [tuple(reversed(f)) for f in F]
    k.add(V, F, c, m, jit=.03)
    if cap: q = V[-n:]; fq(k, q, Vector(P[-1]) - Vector(P[-2]), tint(c, 1.15))
def eleph(k, on=False, arm_=True, rug_=True, low=0.):
    """Kriegselefant; on = bewegliche Teile (leg0–3, head, trunk), sonst unbeweglich. Schulterhöhe 1,5"""
    for i, (x, z) in enumerate(((.24, .4), (-.24, .4), (.24, -.42), (-.24, -.42))):
        with prt(k, on, f'leg{i}', (x, .78, z)): k.rod(EL, (0, .06, 0), (0, -.42, 0), .17, 7, .76, jit=0); k.rod(tint(EL, .93), (0, -.4, 0), (0, -.78, 0), .125, 7, 1.1, jit=0); [k.add([(math.sin(a - .24) * .142, -.78, math.cos(a - .24) * .142), (math.sin(a + .24) * .142, -.78, math.cos(a + .24) * .142), (math.sin(a) * .138, -.7, math.cos(a) * .138)], [(0, 1, 2)], 0xd9cdb8, jit=0) for a in (-.6, 0, .6)]; arm_ and rev(k, [(.139, -.6), (.137, -.52)], BRONZE, 7, jit=0, ph=PI / 14)
    S = [(1.04, -.74, .14, .2), (1.05, -.62, .3, .36), (1.05, -.3, .4, .43), (1.06, .05, .41, .44), (1.1, .38, .36, .42), (1.17, .6, .24, .31)]; f = body_(k, S, lambda j, i: EL2 if i in (6, 7, 8) else EL, 10); k.rod(EL2, (0, 1.18, -.72), (0, .68, -.86), .035, 4, .6); k.cone(0x2a2421, (0, .72, -.85), .04, -.17, 4)
    if rug_:
        A = [(i - .5) * TAU / 10 for i in range(7)]; U_ = (1.12, 2., 3., 3.78); P = lambda a, u, o: f(a, u, o)
        for i in range(6): [k.add([P(A[i], U_[j], .022), P(A[i + 1], U_[j], .022), P(A[i + 1], U_[j + 1], .022), P(A[i], U_[j + 1], .022)], [(0, 1, 2, 3)], T, 't', jit=.015) for j in (0, 1, 2)]; [k.add([P(A[i], u, .03), P(A[i + 1], u, .03), P(A[i + 1], u + .13, .03), P(A[i], u + .13, .03)], [(0, 1, 2, 3)], KG, jit=0) for u in (1.12, 3.65)]
        for a, b in ((A[0], A[0] + .13), (A[6] - .13, A[6])): [k.add([P(a, U_[j], .03), P(b, U_[j], .03), P(b, U_[j + 1], .03), P(a, U_[j + 1], .03)], [(0, 1, 2, 3)], KG, jit=0) for j in (0, 1, 2)]
        for a, g in ((.03, 1), (PI - .03, -1)): c = P(a, 2.5, .036); fq(k, [(c[0], c[1] + y, c[2] + z) for y, z in ((.1, 0), (0, .1), (-.1, 0), (0, -.1))], (g, 0, 0), KP, jit=0); fq(k, [(c[0] + g * .006, c[1] + y, c[2] + z) for y, z in ((.05, 0), (0, .05), (-.05, 0), (0, -.05))], (g, 0, 0), KG, jit=0)
    with prt(k, on, 'head', (0, 1.24, .6)):
        body_(k, [(.0, -.06, .2, .27), (.05, .12, .24, .3), (.03, .28, .205, .25), (-.06, .41, .13, .17)], lambda j, i: EL2 if i == 6 else EL, 8)
        for g in (1, -1):
            E = [(g * .19, .24, .08), (g * .4, .34, -.04), (g * .62, .22, -.16), (g * .64, -.06, -.2), (g * .5, -.32, -.14), (g * .32, -.4, -.02), (g * .2, -.16, .08)]; V = E + [(g * .41, .0, -.005)]; F = [(i, (i + 1) % 7, 7) for i in range(7)]; n = len(V); up = [F_ if g < 0 else F_[::-1] for F_ in F]; k.add(V, up, 0xa3968d, jit=.04); k.add([(x, y, z - .012) for x, y, z in V], [u[::-1] for u in up], EL2, jit=.04)
            k.tube(IVO, [(g * .12, -.17, .34), (g * .17, -.33, .52), (g * .15, -.3, .74)], [.046, .036, .008], 5); arm_ and k.rod(BRONZE, (g * .152, -.275, .455), (g * .165, -.32, .505), .047, 5, .97); fq(k, [(g * (.215 + o), .05 + y, .235 + z) for y, z, o in ((-.032, 0, 0), (0, .036, -.006), (.036, 0, 0), (0, -.036, .006))], (g, .1, .4), 0x17100c, jit=0)
        if arm_:                                                        # Stirnpanzer mit Feld in Spielerfarbe und Federbusch
            F = [[(-.15, .375, .1), (.15, .375, .1), (.17, .285, .32), (-.17, .285, .32)], [(-.17, .285, .32), (.17, .285, .32), (.12, .08, .47), (-.12, .08, .47)]]; [k.add(q, [(3, 2, 1, 0)], BRONZE, jit=.03) for q in F]; g = lambda x, t, o: (x, .285 - .205 * t + o * .8, .32 + .15 * t + o * .7); k.add([g(-.1, .0, .012), g(.1, .0, .012), g(.08, .6, .012), g(0, .95, .012), g(-.08, .6, .012)], [(4, 3, 2, 1, 0)], T, 't', jit=0)
            [sheet2(k, [(x * .4, .33, .1), (x + .035, .52, .04), (x * 1.15, .6, -.02), (x - .035, .52, .04)], T if i % 2 == 0 else KG, mt(T) if i % 2 == 0 else 'v') for i, x in enumerate((-.13, -.065, 0, .065, .13))]; k.cyl(KG, (0, .32, .09), .07, .05, 6)
    with prt(k, on, 'trunk', (0, 1.17, 1.0)): schlauch(k, EL, [(0, .02, -.08), (0, -.16, .03), (0, -.42, .06), (0, -.66, .05), (0, -.8, .13), (0, -.78, .25)], [.15, .13, .1, .078, .062, .05], 7); arm_ and rev(k, [(.106, -.44), (.104, -.38)], BRONZE, 7, p=(0, 0, .06), jit=0)
def turmk(k, y=1.5, z=-.1):
    """Turmkorb auf dem Elefantenrücken"""
    with k.at((0, y, z)):
        k.box(WOOD, (0, -.02, 0), (.62, .07, .76), b=0)
        for q in range(4):
            W, D = (.3, .37) if q % 2 == 0 else (.37, .3)
            with k.at((0, .05, 0), q * PI / 2): blk(k, WOOD2, (0, 0, D - .02), (2 * W, .25, .04)); Q(k, T, -W + .03, .04, W - .03, .2, D + .004, jit=0); [blk(k, CUT, (x, .25, D - .02), (.11, .08, .05)) for x in ((-W + .06, 0, W - .06) if q % 2 == 0 else (-.11, .11))]
        for g in (1, -1): k.beam(LEA2, (g * .3, .0, .2), (g * .44, -.42, .16), .05, .02, 0); k.beam(LEA2, (g * .3, .0, -.2), (g * .44, -.42, -.16), .05, .02, 0)
def elefant(k, p, ry=0, s=1., turm=False, **kw):
    with k.at(p, ry, s): eleph(k, False, **kw); turm and turmk(k)
# ---------- Karthager: Haupthallen ----------
def hall_0_11(k):                                                       # Kaufherrenhof: Haus mit Säulenvorhalle, Dachgemach, Hof mit Rundbecken
    yard(k, 5.8, 5.8, GND[11]); k.box(KS, (0, 0, -.95), (4.75, .14, 3.1), b=0); hofk_(k, 0, -.95, 4.7, 3.04, .146); z = -1.35
    with k.at((0, .12, 0)):
        hausk(k, (-.35, 0, z), 3.5, 1.9, 1.35, 0, 0, 1, 1, (-.85, 1.5, 1.15, .85), 2); halle(k, (-.35, 0, z + .95), 2.5, .85, 1.0, 4); bug(k, (-.35, 1.18, z + 1.78), .62); hausk(k, (1.85, 0, z + .35), 1.0, 2.3, .95, 0, 0, 0, 0, None, 0); fenk(k, (1.85, .35, z + 1.53)); segelk(k, (1.85, 1.02, z + .35), .85, 1.7, .5, 3)
        mast(k, (-1.2, 2.4, z - .2), 1.15, .75, .46)
    steps(k, (-.35, 0, .6), 2.2, 1, KL2, 0, .25, .1); pfad(k, -.35, .95, 2.65, 1.0); rund(k, (1.55, 0, 1.55), .55); dpalm(k, (2.15, 0, 2.15), .92); dpalm(k, (-2.15, 0, 1.0), .95); dpalm(k, (-2.2, .12, -1.6), .8); [pole(k, 11, (x, 0, 2.2), 1.9) for x in (-1.25, .55)]; ampr(k, (-2.0, 0, 2.1), 4, .25, 1.05); olive(k, (2.45, 0, .35), 1.05)
    stash(k, 11, (1.05, .12, .35), 3); flam(k, 11, (.95, 0, 2.5), .95); flam(k, 11, (-1.65, 0, 2.5), .95); k.mark('smoke', (1.85, 1.3, -1.6)); k.mark('spots', (-.35, 0, 2.5), PI)
def hall_1_11(k):                                                       # Palast der Richter: zweistöckig auf Sockel, Ecktürme, Säulenhalle, Dachpavillon
    yard(k, 5.85, 5.85, GND[11])
    with k.at((0, 0, -.5)): mauer(k, 5.4, 4.3, .42, c=KL3, sock=False, st=.5); mos(k, 1.0, 2.6, .12, .34, 2.175, 5); mos(k, -2.6, -1.0, .12, .34, 2.175, 5); hofk_(k, 0, 0, 5.36, 4.26, .425)
    stiege(k, 2.45, .02, .85, .42, 1.7, 4, 0, .5)
    with k.at((0, .42, 0)):
        with k.at((0, 0, -1.4)): mauer(k, 4.1, 2.0, 1.35, band=(.3, .08)); dachk(k, 4.1, 2.0, 1.35, 1, .48, .6); [fenk(k, (g * 1.62, .45, 1.03), lit=True) for g in (1, -1)]; tork(k, (0, 0, 1.03), .56, .84)
        halle(k, (0, 0, -.4), 2.5, .95, 1.06, 4, r=.082); bug(k, (0, 1.2, .5), .72)
        with k.at((0, 1.39, -1.62)): mauer(k, 2.7, 1.3, 1.05, band=(.28, .06), sock=False); dachk(k, 2.7, 1.3, 1.05, 1, .46, .6); [fenk(k, (x, .3, .68), 0, .2, .34, x != 0) for x in (-.8, 0, .8)]; segelk(k, (0, 1.1, 0), 2.0, .95, .68, 7); [ban(k, 11, (g * 1.14, .98, .72), .34, .72) for g in (1, -1)]; mast(k, (1.2, 1.1, -.5), 1.95, .8, .5)
        for g in (1, -1):
            with k.at((g * 2.12, 0, .95)): mauer(k, 1.0, 1.0, 1.85, n=1, band=(.3, .06)); dachk(k, 1.0, 1.0, 1.85, 1, .4, .4); ban(k, 11, (0, 1.42, .56), .44, .9); segelk(k, (0, 1.9, 0), .72, .72, .55, 3)
            dpalm(k, (g * 2.25, 0, -.05), .85); flam(k, 11, (g * 1.12, 0, 1.35), .9)
    [pole(k, 11, (g * 1.2, 0, 2.6), 2.0, .5, 1.0) for g in (1, -1)]; [rund(k, (g * 2.15, 0, 2.35), .4) for g in (1, -1)]; ampr(k, (2.5, .42, -1.2), 4, -PI / 2, 1.0); olive(k, (-2.45, .42, -1.6), .9); stash(k, 11, (-1.7, 0, 2.6), 2); k.mark('smoke', (-1.5, 2.2, -2.0)); k.mark('spots', (0, 0, 2.75), PI)
def hofk_(k, x, z, w, d, y, c=KL2, c2=KL3, s=.52):
    nx, nz = max(1, round(w / s)), max(1, round(d / s)); [top(k, mix(c, c2, k.R()), x - w / 2 + w * i / nx + .01, z - d / 2 + d * j / nz + .01, x - w / 2 + w * (i + 1) / nx - .01, z - d / 2 + d * (j + 1) / nz - .01, y) for i in range(nx) for j in range(nz)]
def mondscheibe(k, p, s=.3, ry=0):
    """Goldene Scheibe in der Mondsichel"""
    with k.at(p, ry, s): O = [(math.cos(a) * q, math.sin(a) * q) for a, q in [(PI * .93 + i / 8 * PI * 1.14, 1.) for i in range(9)]]; I = [(math.cos(a) * .72, .2 + math.sin(a) * .72) for a in [PI * .95 + i / 8 * PI * 1.1 for i in range(9)]]; [sheet2(k, [(*O[i], 0), (*O[i + 1], 0), (*I[i + 1], .02), (*I[i], .02)], KG, 'v', 0) for i in range(8)]; k.cyl(KG, (0, .3, -.08), .42, .16, 10, 1, (PI / 2, 0, 0)); face_(k, 0xfff0b8, (0, .3, .09), .26, 8, 'g')
def hall_2_11(k):                                                       # Burgpalast der Byrsa: zwei zinnenbewehrte Terrassen, Bergfried, Säulentempel mit Goldscheibe
    yard(k, 5.9, 5.9, GND[11])
    with k.at((0, 0, -.42)): mauer(k, 5.5, 4.6, .85, band=(.36, .1), st=.6); dachk(k, 5.5, 4.6, .85, 1, .56, .0); hofk_(k, 0, .2, 5.2, 4.0, .9, s=.6)
    with k.at((0, .9, -.85)): mauer(k, 4.1, 3.1, .85, band=(.36, .1), st=.6, sock=False); dachk(k, 4.1, 3.1, .85, 1, .54, .0); hofk_(k, 0, .1, 3.8, 2.7, .9, SIG, SIG2, .6)
    with k.at((0, 1.79, -1.2)): mauer(k, 2.8, 1.75, 1.2, band=(.34, .08), sock=False); dachk(k, 2.8, 1.75, 1.2, 1, .46, .5); tork(k, (0, 0, .9), .5, .78); [fenk(k, (g * .95, .3, .9), 0, .22, .38, True) for g in (1, -1)]
    with k.at((0, 3.03, -1.3)):
        mauer(k, 1.6, .9, 1.0, n=2, sock=False); halle(k, (0, 0, .42), 1.75, .42, 1.0, 4, r=.07); tork(k, (0, 0, .47), .36, .66, 0, True, False); k.box(KL2, (0, 1.24, -.05), (1.95, .1, 1.45), b=0); k.add([(-.8, 1.34, -.6), (.8, 1.34, -.6), (.8, 1.34, .5), (-.8, 1.34, .5), (-.95, 1.56, -.72), (.95, 1.56, -.72), (.95, 1.56, .62), (-.95, 1.56, .62)], [(4, 7, 6, 5), (3, 2, 6, 7), (1, 0, 4, 5), (2, 1, 5, 6), (0, 3, 7, 4)], T, 't'); mondscheibe(k, (0, 1.72, .05), .42); mast(k, (0, 1.56, -.5), 1.72, .9, .55); [mer(k, (x, 1.56, z), .2, .2) for x in (-.82, .82) for z in (-.62, .52)]
    stiege(k, 2.72, .02, .9, .87, 1.35, 6); stiege(k, 1.45, .92, .78, .87, 1.1, 6)
    for g in (1, -1):
        with k.at((g * 2.28, 0, 1.6)): mauer(k, 1.12, 1.12, 2.05, n=1, band=(.32, .06)); dachk(k, 1.12, 1.12, 2.05, 1, .42, .4); ban(k, 11, (0, 1.6, .62), .5, 1.0); segelk(k, (0, 2.1, 0), .8, .8, .62, 3); mast(k, (-.4, 2.1, -.4), 1.05, .55, .34)
        dpalm(k, (g * 1.45, .9, 1.25), .85); segelk(k, (g * 1.45, 1.82, -.35), 1.0, 1.1, .6, 3); rund(k, (g * 1.45, 0, 2.5), .4); ban(k, 11, (g * 1.0, 2.92, -.28), .4, .85); flam(k, 11, (g * .85, .9, 1.4), .9); flam(k, 11, (g * .78, 1.79, .3), .85); dpalm(k, (g * 2.25, .9, -1.0), .75); pole(k, 11, (g * .95, 0, 2.72), 1.95, .46, .95); fenk(k, (g * 1.35, .28, 1.905), 0, .22, .3)
    k.mark('smoke', (-1.0, 3.3, -1.8)); k.mark('spots', (0, 0, 2.85), PI)
def fhome_11_0(k):                                                      # Würfelhaus mit Dachsegel
    yard(k, 2.8, 2.8, GND[11], 13); hausk(k, (-.1, 0, -.35), 2.0, 1.45, 1.0, 0, 0, 1, 1, None, 2); ampr(k, (.75, 0, .75), 3, 0, .95); stash(k, 11, (-1.0, 0, .75), 2); dpalm(k, (1.0, 0, .35), .72); top(k, T, -.45, .6, .25, 1.15, .06); top(k, KG, -.45, .68, .25, .76, .064)
def fhome_11_1(k):                                                      # Haus mit Dachgemach, Vordach und Ölbaum
    yard(k, 2.85, 2.85, GND[11], 13); hausk(k, (0, 0, -.4), 2.3, 1.5, 1.08, 0, 0, 1, 1, (-.5, 1.15, 1.0, .78), 2); segelk(k, (.72, 0, .7), .85, .7, .85, 3); stash(k, 11, (.6, 0, .7), 3); olive(k, (-1.05, 0, .85), .9); [k.box(KL3, (x, 0, 1.1), (.28, .2, .18), b=0) for x in (-.62,)]; mast(k, (-.95, 1.9, -.95), .8, .5, .32)
def fhome_11_2(k):                                                      # Hochhaus der Byrsa-Gassen: drei Stockwerke, Seitenflügel mit Dachgarten
    yard(k, 2.9, 2.9, GND[11], 13)
    with k.at((-.35, 0, -.42)):
        mauer(k, 1.65, 1.45, 2.35, band=(.32, .08), n=1, st=.45); [mos(k, -.825, .825, y, y + .14, .745, 6, KP, (KG, KL2), None) for y in (.95,)]; dachk(k, 1.65, 1.45, 2.35, 1, .52, .6); tork(k, (0, 0, .755), .42, .68); [fenk(k, (x, y, .755), 0, .17, .28, (x > 0) == (y > 1.5)) for x in (-.52, 0, .52) for y in (1.22,)]; [fenk(k, (g * .55, 1.68, .755), 0, .17, .24, g > 0) for g in (1, -1)]; segelk(k, (0, 2.4, 0), 1.2, 1.0, .6, 5)
        k.box(WOOD2, (0, 1.6, .86), (.5, .05, .26), b=0)
    with k.at((.88, 0, -.3)): mauer(k, .95, 1.5, 1.0, band=(.28, .07), n=1); dachk(k, .95, 1.5, 1.0, 0, .42, .5); tork(k, (0, 0, .78), .34, .6, 0, False, False); olive(k, (.1, 1.02, -.3), .7); segelk(k, (0, 1.04, .35), .7, .6, .5, 3)
    ampr(k, (.55, 0, 1.0), 3, 0, .95); rund(k, (-.85, 0, .95), .26, .16, 8)
def uniq_11(k):                                                         # Elefantenhof: hoher Pfeilerstall, Aufsitztreppe, Wasserbecken, Futter
    yard(k, 4.45, 4.45, GND[11]); H = 2.0; z0 = -1.5
    k.box(KL, (0, 0, -2.08), (4.3, H, .16), b=0); Q(k, 0x8f7a58, -2.1, 0, 2.1, H, -1.99); [k.box(KL, (g * 2.1, 0, -1.6), (.16, H, 1.1), b=0) for g in (1, -1)]
    for i in range(4): x = -2.04 + i * 1.36; blk(k, KL2, (x, 0, -.98), (.28, H, .28)); blk(k, KP, (x, .5, -.98), (.295, .09, .295)); blk(k, KG, (x, H - .2, -.98), (.36, .09, .36)); blk(k, KL3, (x, 0, -.98), (.38, .16, .38)); 0 < i < 3 and blk(k, KL3, (x, 0, -1.6), (.14, .85, 1.05))
    with k.at((0, H - .02, -1.5)): mauer(k, 4.36, 1.32, .36, band=(.32, .06), sides=(), sock=False); dachk(k, 4.36, 1.32, .36, 1, .48, .5); segelk(k, (-1.05, .4, 0), 1.7, .95, .55, 5); bug(k, (0, .02, .66), .62); mast(k, (1.7, .4, -.2), 1.15, .75, .46)
    [top(k, STRAW, -2.0 + i * 1.36, -2.0, -.76 + i * 1.36, -.9, .05) for i in range(3)]; elefant(k, (-1.36, 0, -1.2), .0, .86, arm_=False, rug_=False); elefant(k, (1.36, 0, -1.25), .06, .8, arm_=False, rug_=False); haystack(k, (-.05, 0, -1.5), .95); hayb(k, (.35, 0, -1.0), .3, 1.1)
    elefant(k, (.15, 0, .7), -.42, .9, True); k.box(KL, (1.6, 0, .55), (.95, 1.25, .75), b=0)                          # Aufsitzpodest mit Treppe
    with k.at((1.6, 0, .55)): mauer(k, .95, .75, 1.25, n=1, sides=(0, 1, 2, 3), st=.6); top(k, SIG, -.47, -.37, .47, .37, 1.256); Q(k, T, -.4, .55, .4, 1.05, .4); tanit(k, (0, .78, .405), .36, 0xfbe9b8)
    for i in range(5): blk(k, mix(KL2, KL3, i % 2), (1.6, 0, 1.06 + i * .2), (.8, 1.04 - i * .21, .2)); top(k, T, 1.4, .97 + i * .2, 1.8, 1.15 + i * .2, 1.05 - i * .21)
    with k.at((-1.5, 0, 1.15)): k.box(KL2, (0, 0, 0), (1.15, .3, .95), b=0); k.box(T, (0, .1, 0), (1.17, .09, .97), b=0, m='t'); top(k, BLAU, -.47, -.37, .47, .37, .305); top(k, 0x8fd4e0, -.2, -.2, .25, -.1, .309)
    [herb(k, (-.55 + i * .22, .0, 1.95 + (i % 2) * .1), .26, 0x5f9a3e) for i in range(3)]; [k.ball(c, (-.5 + i * .15, .09, 1.72), .09, 0) for i, c in enumerate((0x7fae4a, 0xd98a2e, 0x7fae4a))]; pole(k, 11, (-2.03, 0, 1.95), 1.9); pole(k, 11, (.8, 0, 2.1), 1.9); dpalm(k, (-1.58, 0, .22), .74); k.mark('spots', (-.4, 0, 1.6), PI)
# ---------- Karthager: Bauten ----------
def platz(k, f, p, w, d):
    """Übungsplatz mit Einfassung"""
    x, y, z = p
    if f == 11: top(k, 0xd9c08a, x - w / 2, z - d / 2, x + w / 2, z + d / 2, .06); [blk(k, KL2, (x, 0, z + g * (d / 2 + .05)), (w + .2, .1, .1)) for g in (1, -1)]; [blk(k, KL2, (x + g * (w / 2 + .05), 0, z), (.1, .1, d)) for g in (1, -1)]
def b_barracks(k, l):
    f = 11; base(k, f); hausk(k, (0, 0, -1.3), 3.8 if l else 3.4, 1.4, 1.2 if l else 1.05, l, 0, 2 if l else 1, 1, (-1.1, 1.4, 1.0, .85) if l else None, 2)
    if l: [ban(k, f, (g * 1.72, .86, -.54), .3, .62) for g in (1, -1)]; mast(k, (-1.6, 2.2, -1.7), .95, .62, .4)
    platz(k, f, (0, 0, .95), 2.4, 1.45); [puppe(k, f, (x, .05, z), r) for x, z, r in ((-.7, .85, .25), (.65, 1.1, -.3), (0, .55, 0))[:2 + l]]; spears(k, f, (-1.85, 0, .8), PI / 2 - .12, 5, l); spears(k, f, (1.85, 0, .8), -PI / 2 + .12, 5, l); [shk(k, (-.55 + i * .37, .2, 1.95), .18, 0, -.3) for i in range(3 + l)]
    [pole(k, f, (g * 1.5, 0, 2.02), 1.75 + .2 * l) for g in (1, -1)]; flam(k, f, (2.0, 0, 1.75), .9); flam(k, f, (-2.0, 0, 1.75), .9); dpalm(k, (1.7, 0, -.15), .8) if not l else None; stash(k, f, (-1.85, 0, -.2), 2); k.mark('spots', (0, .05, .95), PI)
def b_range(k, l):
    f = 11; base(k, f); hausk(k, (-1.15, 0, -1.45), 1.85, 1.15, 1.0 + .1 * l, l, 0, 1, 1, (-.35, .95, .8, .72) if l else None, 2); segelk(k, (1.1, 0, -1.4), 1.95, 1.15, 1.15, 5, 0, .1); bowrack(k, (.7, 0, -1.5), 0, 4); k.box(KL, (1.1, 0, -1.98), (1.9, .8, .12), b=0); spears(k, f, (1.6, 0, -1.5), 0, 4, 1)
    n = 4 if l else 3; [ziel(k, f, (-1.5 + 3.0 * i / (n - 1), 0, -.05 + (i % 2) * .12), .1 * (n / 2 - .5 - i), 1.18) for i in range(n)]
    for i in range(n): x = -1.5 + 3.0 * i / (n - 1); blk(k, KL2, (x, 0, 1.4), (.6, .07, .2)); top(k, T, x - .24, 1.33, x + .24, 1.47, .074); k.cyl(LEA, (x + .42, 0, 1.42), .055, .28, 5, 1.15); [k.rod(CUT, (x + .42 + u, .26, 1.42), (x + .42 + u * 1.8, .44, 1.42), .012, 3) for u in (-.03, .03)]
    [k.rod(WOOD, (x, 0, .72), (x, .95, .72), .03, 4) for x in (-2.0, -1.15)]; k.rod(WOOD, (-2.06, .92, .72), (-1.09, .92, .72), .025, 4); [(k.rod(ROPE, (-1.83 + i * .26, .92, .72), (-1.83 + i * .26, .68, .72), .008, 3), amph(k, (-1.83 + i * .26, .28, .72), .9)) for i in range(3)]      # Krüge für die Schleuderer
    [k.rock(KL2, (1.82 + (i % 3) * .13 - .13, (i // 3) * .09, 1.5 + (i // 3) * .04), .085, 7) for i in range(5)]; k.box(KL, (0, 0, 2.08), (2.6, .22, .14), b=0); k.box(T, (0, .22, 2.08), (2.6, .035, .17), b=0, m='t'); [pole(k, f, (2.02 * g, 0, 1.95), 1.8 + .15 * l) for g in (1, -1)]; k.mark('spots', (0, 0, 1.55), PI)
def gelk(k, P, h=.42):
    for a, b in zip(P, P[1:]): n = max(1, round(math.dist(a, b) / .8)); [(blk(k, KL2, (a[0] + (b[0] - a[0]) * i / n, 0, a[1] + (b[1] - a[1]) * i / n), (.14, h * 1.1, .14)), blk(k, T, (a[0] + (b[0] - a[0]) * i / n, h * .8, a[1] + (b[1] - a[1]) * i / n), (.15, .07, .15))) for i in range(n + 1)]; [k.rod(WOOD2, (a[0], h * y, a[1]), (b[0], h * y, b[1]), .028, 4) for y in (.4, .82)]
def stallk(k, p, w, d, n, l=0):
    """Offener Pferdestall mit Pfeilern, Flachdach und Boxen"""
    with k.at(p):
        h = 1.08; k.box(KL, (0, 0, -d / 2 + .06), (w, h, .12), b=0); [k.box(KL, (g * (w / 2 - .06), 0, 0), (.12, h, d), b=0) for g in (1, -1)]; Q(k, 0x8f7a58, -w / 2 + .1, 0, w / 2 - .1, h, -d / 2 + .13); top(k, STRAW, -w / 2 + .1, -d / 2 + .1, w / 2 - .1, d / 2, .05)
        for i in range(1, n): blk(k, KL2, (-w / 2 + w * i / n, 0, d / 2 - .1), (.15, h, .15)); blk(k, KG, (-w / 2 + w * i / n, h - .12, d / 2 - .1), (.2, .06, .2)); blk(k, KL3, (-w / 2 + w * i / n, 0, -.05), (.08, .55, d * .7))
        for i in range(n): ross(k, (-w / 2 + w * (i + .5) / n, .04, .08), 0, (0x8a5a34, 0xd9cdb8, 0x5a3826, 0xb98a5a)[i % 4], 1.05, False); k.box(WOOD2, (-w / 2 + w * (i + .5) / n, .3, d / 2 - .06), (w / n - .12, .07, .05), b=0)
        with k.at((0, h, 0)): k.box(KL, (0, 0, 0), (w + .04, .26, d + .04), b=0); mos(k, -w / 2, w / 2, .04, .22, d / 2 + .03); [k.box(T, (g * (w / 2 + .015), .04, 0), (.03, .18, d), b=0, m='t') for g in (1, -1)]; dachk(k, w, d, .28, l, .46, .6)
def b_stable(k, l):
    f = 11; base(k, f)
    if l: hausk(k, (-1.35, 0, -1.4), 1.55, 1.25, 1.2, 1, 0, 1, 1, None, 0); stallk(k, (.93, 0, -1.4), 2.6, 1.2, 3, 1)
    else: stallk(k, (0, 0, -1.4), 3.7, 1.2, 4); segelk(k, (-.9, 1.42, -1.4), 1.4, .85, .5, 3)
    R = 2.05; gelk(k, [(-R, -.25), (-R, 2.05), (-.45, 2.05)]); gelk(k, [(.55, 2.05), (R, 2.05), (R, -.25)]); ross(k, (-1.0, 0, .7), 1.1, 0xc98a4a, 1.15); ross(k, (.4, 0, 1.15), -2.1, 0xeee4d2, 1.12); l and ross(k, (-.6, 0, 1.55), 2.5, 0x6a4028, 1.1, True, 0x2a1d16, True)
    k.box(KL2, (1.6, 0, .7), (.36, .26, 1.0), b=0); top(k, BLAU, 1.47, .25, 1.73, 1.15, .265); haystack(k, (-1.6, 0, 1.5), .7); blk(k, WOOD, (1.1, .42, -.15), (.9, .06, .06)); [blk(k, WOOD, (1.1 + g * .4, 0, -.15), (.06, .42, .06)) for g in (1, -1)]; [(k.box(T, (.92 + i * .36, .44, -.15), (.24, .06, .26), b=0, m='t'), k.box(LEA, (.92 + i * .36, .5, -.15), (.16, .07, .2), b=0)) for i in range(2)]; [pole(k, f, (g * 2.08, 0, 2.12), 1.75 + .15 * l, .42, .85) for g in (1, -1)]; stash(k, f, (-1.8, 0, -.35), 2); k.mark('spots', (0, 0, .5), PI)
def standk(k, p, ry=0, goods=0, w=1.1):
    """Verkaufsstand mit Steintheke und Markise"""
    FR = [0xd0342c, 0xe6a52e, 0x7fae4a, 0xf2cf3c, 0x8e5aa8]
    with k.at(p, ry):
        blk(k, KL, (0, 0, .15), (w, .36, .42)); mos(k, -w / 2, w / 2, .1, .28, .365, 4, KP, (KG, KL2), None); blk(k, CUT, (0, .36, .15), (w + .08, .05, .5)); [k.rod(WOOD, (g * (w / 2 + .03), 0, z), (g * (w / 2 + .03), y, z), .028, 4) for g in (1, -1) for z, y in ((-.36, 1.08), (.54, .84))]; awn(k, (0, 1.06, -.4), w + .18, 1.0, .22, 5, T, CRE)
        if goods == 0: [amph(k, (-.36 + i * .24, .41, .15), .85) for i in range(4)]
        elif goods == 1: [bud(k, FR[(goods + i // 3) % 5], (-.4 + (i % 6) * .16, .47, .05 + (i // 6) * .19), .085) for i in range(12)]
        elif goods == 2: [k.cyl([KP, 0x9a3f74, T, KP][i], (-.4 + i * .25, .47, -.05), .075, .4, 6, 1, (PI / 2, 0, 0), m=mt([KP, 0x9a3f74, T, KP][i])) for i in range(4)]
        else: [(rev(k, [(.08, .41), (.12, .5)], BRONZE, 6, p=(-.36 + i * .24, 0, .15)), k.cone(FR[i], (-.36 + i * .24, .48, .15), .11, .1, 6)) for i in range(4)]
def b_market(k, l):
    f = 11; base(k, f); k.box(KL3, (0, 0, -1.5), (3.95, .1, 1.35), b=0); k.box(KL, (0, .1, -2.0), (3.8, 1.3, .2), b=0); halle(k, (0, .1, -1.9), 3.8, 1.0, 1.04, 6 if l else 5); [stash(k, f, (x, .1, -1.55), 3) for x in (-1.25, .0, 1.2)]
    if l:
        with k.at((0, 1.44, -1.5)): mauer(k, 2.5, .9, .85, band=(.25, .06), sock=False); dachk(k, 2.5, .9, .85, 1, .44, .6); [fenk(k, (x, .22, .48), 0, .18, .28, True) for x in (-.8, 0, .8)]; mast(k, (0, .9, -.2), .9, .65, .4)
    else: segelk(k, (0, 1.46, -1.4), 2.2, .8, .48, 5)
    S = [(-1.42, .05, .3, 0), (1.42, .05, -.3, 1), (-.78, 1.4, .1, 2), (.92, 1.42, -.12, 3)]; [standk(k, (x, 0, z), r, g) for x, z, r, g in (S if l else S[:2] + [(0, 1.45, 0, 2)])]; rund(k, (0, 0, .38), .32, .18, 10)
    for x, c in ((2.0, KP), (1.72, 0xa8447a)): rev(k, [(.15, 0), (.19, .24), (.16, .24), (.16, .2)], 0xb8744c, 8, p=(x, 0, -.72 + (x < 1.9) * .2)); disk(k, c, (x, .2, -.72 + (x < 1.9) * .2), .16, 8)
    [pole(k, f, (g * 2.03, 0, 2.05 if l or g < 0 else 1.3), 1.8 + .15 * l) for g in (1, -1)]; ampr(k, (-1.95, 0, -.55), 3, PI / 2, .95); dpalm(k, (1.75, 0, .7), .75) if l else dpalm(k, (1.75, 0, 1.7), .78); k.mark('spots', (.1, 0, .95), PI)
def heils(k, f, p, s=1.):
    """Schale mit leuchtendem Heilwasser"""
    with k.at(p, 0, s):
        if f == 11: blk(k, KL2, (0, 0, 0), (.46, .1, .46)); rev(k, [(.13, .1), (.08, .18), (.12, .26)], KL2, 8); rev(k, [(.12, .25), (.34, .42), (.3, .43)], BRONZE, 10)
        else: rev(k, [(.3, 0), (.2, .12), (.14, .2)], ZL, 8); rev(k, [(.14, .2), (.32, .34), (.33, .43), (.28, .43)], 0x3a2a24, 10); rev(k, [(.331, .36), (.337, .4)], PEA[0], 10)
        disk(k, MINT, (0, .415, 0), .3, 10, 'g'); bud(k, MINT, (.07, .5, .02), .05, 'g'); bud(k, MINT, (-.09, .57, -.04), .035, 'g')
def liege(k, f, p, ry=0):
    with k.at(p, ry): c = KL2 if f == 11 else WOOD; blk(k, c, (0, 0, 0), (.42, .16, .88)); blk(k, 0xf4efe2, (0, .16, 0), (.38, .06, .84)); blk(k, T, (0, .165, .14), (.41, .07, .56)); blk(k, KP if f == 11 else PEA[1], (0, .17, -.08), (.415, .07, .06)); blk(k, 0xffffff, (0, .22, -.32), (.28, .06, .15))
def trocken(k, f, p, ry=0, w=1.05, h=.95, n=4):
    """Kräuter zum Trocknen"""
    c = WOOD if f == 11 else BARK
    with k.at(p, ry):
        [k.rod(c, (g * w / 2, 0, 0), (g * w / 2, h + .08, 0), .03, 4) for g in (1, -1)]; k.rod(c, (-w / 2 - .06, h, 0), (w / 2 + .06, h, 0), .025, 4)
        for i in range(n): x = -w / 2 + w * (i + .5) / n; k.cyl([0x6f9a48, 0x8a9a4a, 0x4f8a50][i % 3], (x, h - .34, 0), .1, .33, 5, .25); bud(k, HERBS[i % 4], (x, h - .37, 0), .09); k.cyl(T, (x, h - .12, 0), .05, .05, 4, m='t')
def b_temple(k, l):
    f = 11; base(k, f); X = 0; h0 = .34 if not l else .5; H = 1.3 if not l else 1.5; w, d = (2.5, 1.7) if not l else (2.9, 1.8)
    with k.at((0, 0, -1.05)): mauer(k, w + .5, d + .5, h0, c=KL3, st=.5, sock=False); hofk_(k, 0, 0, w + .46, d + .46, h0 + .006)
    stiege(k, .95 if not l else 1.0, .02, .78, h0, 1.3, 3 + l)
    with k.at((0, h0, -1.15)):
        mauer(k, w, d - .6, H, sock=False, st=.7); z = (d - .6) / 2
        for g in (1, -1): k.box(KL, (g * (w / 2 - .11), 0, z + .28), (.22, H, .58), b=0); vcol(k, (g * .42, 0, z + .46), H, .105)
        tork(k, (0, 0, z + .02), .5, .86, 0, True, False); k.box(KL, (0, H, .14), (w, .24, d - .3), b=0); mos(k, -w / 2, w / 2, H + .03, H + .21, z + .46, 8 + l); [k.box(T, (g * (w / 2 + .01), H + .03, .14), (.03, .18, d - .32), b=0, m='t') for g in (1, -1)]; a, b, y = w / 2, (d - .3) / 2, H + .24
        k.add([(-a, y, .14 - b), (a, y, .14 - b), (a, y, .14 + b), (-a, y, .14 + b), (-a - .14, y + .24, .0 - b), (a + .14, y + .24, .0 - b), (a + .14, y + .24, .28 + b), (-a - .14, y + .24, .28 + b)], [(3, 2, 6, 7), (1, 0, 4, 5), (2, 1, 5, 6), (0, 3, 7, 4)], KP); [Q(k, KG, x - .04, y + .03, x + .04, y + .2, .2 + b) for x in [-w / 2 + w * (i + .5) / 9 for i in range(9)]]; k.box(KL2, (0, y + .22, .14), (w + .3, .07, d + .02), b=0); top(k, SIG, -w / 2, .0 - b + .06, w / 2, .28 + b - .06, y + .294); [top(k, KP, g * (w / 2 - .1) - .05, .0 - b + .1, g * (w / 2 - .1) + .05, .28 + b - .1, y + .298) for g in (1, -1)]; top(k, T, -.45, .14 - b, .45, .28 + b, y + .3); [top(k, KG, g * .4 - .03, .14 - b, g * .4 + .03, .28 + b, y + .304) for g in (1, -1)]; mondscheibe(k, (0, y + .42, .2 + b), .3)
    if l:
        for g in (1, -1): k.box(KL3, (g * 1.85, 0, .05), (.4, .16, .4), b=0); vcol(k, (g * 1.85, .16, .05), 2.1, .12, bas=False); rev(k, [(.1, 2.26), (.2, 2.38)], BRONZE, 7, p=(g * 1.85, 0, .05)); k.cone(EMBER, (g * 1.85, 2.36, .05), .16, .34, 5, m='g'); k.mark('fire', (g * 1.85, 2.45, .05)); ban(k, f, (g * 1.85, 1.75, .2), .34, .75)
    else: flam(k, f, (-1.1, h0, -.12), .9); flam(k, f, (1.1, h0, -.12), .9)
    heils(k, f, (0, 0, 1.45), 1.2); [liege(k, f, (g * 1.75, 0, .6 + .15 * l), g * .1) for g in (1, -1)]; trocken(k, f, (-1.2, 0, 1.35), .35)
    for x in (1.1, -1.0): k.box(KL2, (x, 0, 1.88), (1.05, .1, .46), b=0); terrbed(k, (x, .06, 1.88), .95, .36, 'herb', 0, 3)
    [pole(k, f, (g * 2.03, 0, 2.02), 1.75 + .2 * l, .44, .88) for g in (1, -1)]; stash(k, f, (1.15, 0, 1.2), 2); k.mark('spots', (0, 0, 1.0), PI)
def b_tower(k, l):
    f = 11; base(k, f, 2.85, 2.85, 10); h = 1.9 if not l else 2.15
    with k.at((0, 0, -.12)):
        k.box(KS, (0, 0, 0), (1.75, .2, 1.75), b=0); mauer(k, 1.45, 1.45, h, n=1 if l else 2, band=(.34, .08), st=.8 - .3 * l); dachk(k, 1.45, 1.45, h, 1, .42, .5); tork(k, (0, .02, .76), .4, .68)
        for q in (0, 1, 3):
            with k.at((0, 0, 0), q * PI / 2): ban(k, f, (0, h - .42, .78), .42, .62 if q == 0 else 1.0); [Q(k, 0x2a1c15, g * .45 - .035, h * .5, g * .45 + .035, h * .5 + .3, .745) for g in (1, -1)]
        if l:
            with k.at((0, h + .04, 0)): mauer(k, .95, .95, .95, n=1, band=(.24, .05), sock=False, st=.3); dachk(k, .95, .95, .95, 1, .5, 0); [fenk(k, (0, .22, .5), 0, .2, .32, True)]; rev(k, [(.08, 1.0), (.17, 1.16)], BRONZE, 8, p=(-.2, 0, -.2)); k.cone(EMBER, (-.2, 1.14, -.2), .14, .32, 5, m='g'); k.mark('fire', (-.2, 1.22, -.2)); mast(k, (.36, 1.1, -.36), .85, .5, .34)
        else: segelk(k, (0, h + .05, 0), 1.1, 1.1, .82, 5); mast(k, (-.5, h + .1, -.5), 1.15, .6, .38)
    [pole(k, f, (g * 1.25, 0, 1.2), 1.35 + .2 * l, .36, .7) for g in ((1, -1) if l else (-1,))]; flam(k, f, (1.15, 0, 1.0 if not l else .45), .8); stash(k, f, (-1.12, 0, .25), 2 - l); spears(k, f, (1.05, 0, -.45), -PI / 2, 3, 0); k.mark('spots', (.12 * l, h + .05 + 1.0 * l, .1 * l - .12), 0)
def ofen(k, f, p, s=1., ry=0):
    """Schmelzofen mit offener Glut"""
    with k.at(p, ry, s):
        c = 0xb0674a if f == 11 else ZL
        if f == 11: blk(k, KL, (0, 0, 0), (.95, .3, .85)); rev(k, [(.4, .3), (.42, .5), (.3, .82), (.14, 1.0), (.13, 1.35)], c, 9, tint(c, .9)); rev(k, [(.43, .44), (.42, .53)], T, 9, None, 't'); y = 1.35; z = .42; y0 = .3
        else: rev(k, [(.46, 0), (.44, .3), (.32, .62), (.2, .8), (.2, .95)], c, 9, tint(c, .9)); rev(k, [(.4, .42), (.36, .52)], T, 9, None, 't'); y = .95; z = .5; y0 = .04
        disk(k, 0x2a1a14, (0, y, 0), .12, 7); k.box(0x2a1a14, (0, y0, z - .1), (.36, .34, .14), b=0); k.box(EMBER, (0, y0 + .02, z - .035), (.27, .24, .05), b=0, m='g'); k.box(0xffc860, (0, y0 + .04, z - .02), (.16, .12, .05), b=0, m='g'); k.mark('smoke', (0, y + .05, 0)); k.mark('fire', (0, y0 + .2, z))
def b_arms(k, l=0):
    f = 11; base(k, f, 2.88, 2.88, 10); k.box(KL, (-.45, 0, -1.28), (1.85, .95, .14), b=0); mos(k, -1.36, .46, .62, .82, -1.2, 6); segelk(k, (-.45, 0, -.72), 1.8, 1.1, 1.12, 5, 0, .14); ofen(k, f, (.92, 0, -.78), .95); anvil(k, (.38, 0, .28), .3); k.cyl(WOOD, (.98, 0, .4), .16, .28, 7); disk(k, BLAU, (.98, .285, .4), .13, 7); table(k, (-.5, 0, -.72), .9, .36, .36); [k.rod(BRONZE, (-.8 + i * .16, .39, -.85), (-.75 + i * .16, .39, -.55), .02, 4) for i in range(4)]
    spears(k, f, (-.8, 0, .5), .2, 4, 1); [shk(k, (-.85 + i * .45, .22, 1.2), .2, 0, -.3) for i in range(3)]; pole(k, f, (-1.3, 0, 1.22), 1.7, .42, .85); stash(k, f, (1.05, 0, 1.1), 3, .95); k.mark('spots', (.1, 0, .6), .4)
BUCH = [[((-.5, .1), (.5, .5)), ((-.5, .1), (.5, -.3)), ((.15, .7), (.15, -.6))], [((0, .6), (.4, .2)), ((.4, .2), (0, -.1)), ((0, .6), (0, -.6)), ((0, -.6), (-.3, -.5))], [((-.2, -.6), (.1, .6)), ((.1, .6), (.4, .2))], [((0, .6), (.4, -.4)), ((.4, -.4), (-.4, -.4)), ((-.4, -.4), (0, .6))], [((-.2, .6), (-.2, -.6)), ((-.2, .5), (.4, .5)), ((-.2, .1), (.4, .1))], [((-.4, .5), (-.2, -.1)), ((-.2, -.1), (.2, -.1)), ((.2, .5), (.2, -.6))]]
def glyph(k, i, p, s, c=0x6a3a2a, w=.16):
    """Phönizischer Buchstabe aus Strichen"""
    for a, b in BUCH[i % 6]: d = Vector((b[0] - a[0], b[1] - a[1])); n = Vector((-d.y, d.x)).normalized() * w / 2; k.add([(p[0] + (a[0] - n.x) * s, p[1] + (a[1] - n.y) * s, p[2]), (p[0] + (b[0] - n.x) * s, p[1] + (b[1] - n.y) * s, p[2]), (p[0] + (b[0] + n.x) * s, p[1] + (b[1] + n.y) * s, p[2]), (p[0] + (a[0] + n.x) * s, p[1] + (a[1] + n.y) * s, p[2])], [(0, 1, 2, 3)], c, jit=0)
def b_know(k, l=0):                                                     # Haus der Schreiber: Säulenvorhalle, Buchstabenstele, Kartentisch, Rollen
    f = 11; base(k, f, 2.88, 2.88, 10); hausk(k, (-.2, 0, -.72), 2.1, 1.15, 1.1, 0, 0, 1, 1, None, 0); halle(k, (-.2, 0, -.14), 1.7, .5, .86, 3, r=.065)
    with k.at((1.05, 0, .35), -.4): k.box(KS, (0, 0, 0), (.72, .14, .36), b=0); O = [(-.27, 0), (.27, 0), (.27, 1.05), (.16, 1.22), (0, 1.28), (-.16, 1.22), (-.27, 1.05)]; k.add([(x, y + .12, .07) for x, y in O] + [(x, y + .12, -.07) for x, y in O], [tuple(range(7)), tuple(range(13, 6, -1))] + [(i, 7 + i, 7 + (i + 1) % 7, (i + 1) % 7) for i in range(1, 7)], KL2); Q(k, T, -.2, .2, .2, .3, .074); [glyph(k, j * 2 + i, (-.1 + i * .2, 1.0 - j * .24, .076), .105) for j in range(3) for i in range(2)]; mondscheibe(k, (0, 1.22, .076), .075)
    table(k, (-.25, 0, .85), .8, .44, .36, 0, WOOD); k.box(0xf2e6c8, (-.25, .365, .85), (.68, .012, .36), b=0); [k.box(c, (-.25 + x, .375, .85 + z), (a, .006, b), (0, r, 0), b=0) for c, x, z, a, b, r in ((0x6fb0bb, -.1, .03, .3, .16, .3), (0xb9a86a, .18, -.05, .18, .14, -.2), (KP, .02, 0, .34, .014, .5))]; scrollbin_(k, (.42, 0, 1.0)); scrollbin_(k, (-.95, 0, .95)); pole(k, f, (-1.32, 0, 1.22), 1.65, .4, .8); dpalm(k, (1.05, 0, -.85), .55); k.mark('spots', (0, 0, 1.2), PI)
def scrollbin_(k, p): x, y, z = p; k.cyl(KP, p, .12, .26, 6, 1.1); [k.rod(0xf2e6c8, (x + a, y + .1, z + b), (x + a * 1.8, y + .42 + .03 * i, z + b * 1.6), .03, 4) for i, (a, b) in enumerate(((.04, .03), (-.05, .02), (.0, -.05)))]
def kran(k, p, ry=0, h=2.0, last=True):
    """Galgenkran"""
    with k.at(p, ry): k.rod(WOOD, (0, 0, 0), (0, h, 0), .06, 5); k.beam(WOOD, (0, h - .15, 0), (-.95, h + .05, .5), .08, .08, 0); k.beam(WOOD, (0, h - .7, 0), (-.5, h - .06, .26), .05, .05, 0); k.rod(ROPE, (-.9, h + .02, .48), (-.9, h - .75, .48), .014, 3); last and blk(k, KL2, (-.9, h - .98, .48), (.28, .24, .24), .3)
def b_siege(k, l=0):
    f = 11; base(k, f); k.box(KL, (0, 0, -2.02), (3.9, 1.25, .16), b=0); mos(k, -1.95, 1.95, .9, 1.12, -1.93, 12); segelk(k, (0, 0, -1.3), 3.85, 1.5, 1.62, 9, 0, .2); [vcol(k, (x, 0, -.6), 1.36, .07) for x in (-1.85, 1.85)]; ofen(k, f, (1.4, 0, -1.5), .92); table(k, (-.2, 0, -1.4), 1.1, .42, .38); k.box(0xf2ead2, (-.25, .39, -1.4), (.4, .012, .28), (0, .2, 0), b=0)
    catapult_(k, (-.75, 0, .85), .35, 1.12); [k.box(T, (-.75 + g * .34, .2, .95 - g * .12), (.04, .24, 1.0), (0, .35, 0), b=0, m='t') for g in (1.45, -1.45)]; [wheel(k, (.55 + i * .12, .25, 1.75), .25, .15, -.15) for i in range(2)]; [k.rock(KL2, (-1.8 + (i % 3) * .25, (i // 3) * .18, 1.95 - (i // 3) * .06), .14, 8) for i in range(5)]
    logs_(k, (1.75, 0, .25), 2, 3, 1.0, .11, PI / 2); planks_(k, (1.6, 0, 1.9), 3, .42, .8, .1); chip(k, -.4, 1.0, .2, 1.4, 8); kran(k, (.55, 0, -.1)); [pole(k, f, (g * 2.03, 0, 2.05 if g < 0 else -.2), 2.0, .48, .95) for g in (1, -1)]; k.mark('spots', (.3, 0, 1.6), PI)
def tonne(k, p, w, d, h, ry=0):
    """Tonnengewölbter Speicher"""
    with k.at(p, ry):
        mauer(k, w, d, h, n=1, st=.6, sides=(0, 1, 3)); n = 7; r = w / 2 + .05; rr = .62; A = [(-math.cos(i / n * PI) * r, h + math.sin(i / n * PI) * r * rr) for i in range(n + 1)]
        for i in range(n): (x0, y0), (x1, y1) = A[i], A[i + 1]; c = T if i == n // 2 else mix(SIG, SIG2, i % 2); [k.add([(x0, y0, z1), (x1, y1, z1), (x1, y1, z0), (x0, y0, z0)], [(0, 1, 2, 3)], c if i != n // 2 or j == 1 else SIG2, mt(c) if i != n // 2 or j == 1 else 'v') for j, (z0, z1) in enumerate(((-d / 2 - .04, -d / 4), (-d / 4, d / 4), (d / 4, d / 2 + .06)))]
        for g in (1, -1): q = [(x * .98, y, g * (d / 2 + .03)) for x, y in A]; k.add(q, [tuple(range(n, -1, -1)) if g > 0 else tuple(range(n + 1))], KL2)
        z = d / 2 + .04; B = [(math.cos(i / 6 * PI) * w * .27, h * .72 + math.sin(i / 6 * PI) * w * .24) for i in range(7)]; k.add([(x * 1.28, y * 1.03 if y > h * .73 else y, z + .002) for x, y in [(w * .27, 0)] + B + [(-w * .27, 0)]], [tuple(range(9))], KP); k.add([(x, y, z + .01) for x, y in [(w * .27, 0)] + B + [(-w * .27, 0)]], [tuple(range(9))], 0x2a1c15); sheet2(k, [(-w * .26, h * .7, z + .03), (.0, h * .78, z + .03), (-w * .1, .05, z + .07), (-w * .26, .04, z + .05)], T)
def b_store(k, l=0):
    f = 11; base(k, f, 4.4, 2.88, 11); [tonne(k, (-1.35 + i * 1.28, 0, -.65), 1.16, 1.35, .72 + .12 * (i == 1)) for i in range(3)]; ampr(k, (-1.35, 0, .62), 5, 0, 1.08); ampr(k, (.1, 0, 1.0), 5, 0, 1.08); [opensack(k, (x, 0, z), c, 1.25) for x, z, c in ((1.1, .62, 0xe6b84a), (1.42, .8, 0xd8c08a), (1.15, 1.05, 0xc86a3a))]; chest7(k, (1.72, 0, .45), .34, .2, 0x8a5a36); chest7(k, (1.75, .27, .45), .26, .4, 0x9a6a40); [pole(k, f, (g * 2.03, 0, 1.22), 1.6, .42, .85) for g in (1, -1)]; k.mark('spots', (.2, 0, .55), PI)
def b_wood(k, l=0):
    f = 11; base(k, f, 4.4, 2.88, 11); k.box(KL, (-1.0, 0, -1.28), (2.15, .9, .14), b=0); segelk(k, (-1.0, 0, -.72), 2.15, 1.15, 1.12, 5, 0, .14); [planks_(k, (-1.5 + i * 1.0, 0, -.72), 5 - 2 * i, .5, .9) for i in range(2)]; logs_(k, (1.25, 0, -.72), 3, 4, 1.35, .12, 0); [trestle(k, x, .55, .36, .5, 0) for x in (-.45, .45)]; logs_(k, (0, .36, .55), 1, 1, 1.45, .12); saw2(k, (.1, .3, .55), PI / 2, .8); k.cyl(BARK, (1.35, 0, .7), .2, .28, 7, .92); disk(k, CUT, (1.35, .285, .7), .18, 7); k.rod(WOOD2, (1.33, .3, .7), (1.62, .62, .78), .022, 4); k.box(STEEL, (1.31, .27, .69), (.05, .16, .12), (0, .2, -.7), b=0); chip(k, -.7, 1.6, .25, 1.0, 12)
    with k.at((-1.45, 0, .8), .2): [k.tube(WOOD2, [(x, 0, g * .05), (x, .12, g * .24), (x, .38, g * .34)], .026, 3) for x in (-.3, 0, .3) for g in (1, -1)]; k.beam(WOOD, (-.5, .03, 0), (.5, .03, 0), .07, .07, 0); k.rod(T, (.5, .05, 0), (.62, .5, 0), .04, 4, m='t')      # Spanten für den Schiffbau
    stash(k, f, (.75, 0, 1.05), 2); [pole(k, f, (g * 2.03, 0, 1.22), 1.6, .42, .85) for g in (1, -1)]; k.mark('spots', (0, 0, 1.05), PI)
def steinbruch(k, f):
    A, B = ((KL, KL3) if f == 11 else (ZS2, ZS3))
    for x, w, h, z, d in ((-1.55, .95, 1.15, -.95, .85), (-.65, .95, 1.5, -1.0, .8), (.2, .85, 1.2, -1.05, .7), (-1.25, .9, .62, -.4, .6), (-.35, .9, .78, -.5, .6), (.45, .6, .5, -.6, .55)): blk(k, mix(A, B, k.R(0, .7)), (x, 0, z), (w, h, d), k.R(-.05, .05)); top(k, mix(A, 0xffffff, .25) if f == 11 else mix(0x9a9a52, ZS2, k.R(0, .5)), x - w * .44, z - d * .42, x + w * .44, z + d * .42, h + .006); [Q(k, tint(B, .75), x + u * w, h * .12, x + u * w + .03, h * k.R(.5, .85), z + d / 2 + .02) for u in (-.3, -.05, .22)]; Q(k, tint(B, .85), x - w * .46, h * .52, x + w * .46, h * .55, z + d / 2 + .022)
    [k.rock(mix(A, B, k.R()), (x, .06, z), r, 8) for x, z, r in ((-1.95, .1, .2), (.85, -.2, .15), (-.9, .15, .13), (.15, .05, .12))]; return A, B
def b_stone(k, l=0):
    f = 11; base(k, f, 4.4, 2.88, 10); A, B = steinbruch(k, f); [blk(k, mix(KL2, KL, k.R()), (x, y, z), (.42, .24, .3), r) for x, y, z, r in ((-1.25, 0, .95, .1), (-.78, 0, .9, -.08), (-1.0, .24, .92, .2), (-.3, 0, 1.05, .3))]; segelk(k, (1.4, 0, -.65), 1.35, 1.05, 1.05, 3, 0, .12); vcol(k, (1.2, .0, -.75), .62, .085); k.cyl(KL2, (1.7, .0, -.5), .13, .42, 7); kran(k, (.35, 0, -.05), .1, 1.55); cart(k, (1.3, 0, .75), .5, None); [blk(k, KL2, (1.15 + i * .25, .22, .72 - i * .13), (.22, .18, .24), .5) for i in range(2)]; [k.rod(WOOD2, (.1 + i * .16, .03, .72), (.22 + i * .16, .42, .52), .016, 4) for i in range(2)]; [pole(k, f, (g * 2.03, 0, 1.22), 1.6, .42, .85) for g in (1, -1)]; k.mark('spots', (-.4, 0, .55), PI)
def b_castle(k, l=0):                                                   # Byrsa-Feste: Ringmauer mit Elefantennischen, vier Türme, Torburg mit Schiffsbug, Bergfried
    f = 11; base(k, f, 5.9, 5.9, 16); Z = 2.35; H = 1.35; w = .62
    for q in range(4):
        with k.at((0, 0, 0), q * PI / 2):
            for a, b in (((-1.85, 1.85),) if q else ((-1.85, -.95), (.95, 1.85))):
                c, L = (a + b) / 2, b - a
                with k.at((c, 0, Z)): mauer(k, L, w, H, sides=(0,), st=.35, n=max(1, round(L / 1.9)), band=(.3, .08)); k.box(KL2, (0, H - .03, 0), (L, .07, w + .1), b=0); m = max(2, round(L / .6)); [mer(k, (-L / 2 + L * (i + .5) / m, H + .04, w / 2 - .02), .26, .22) for i in range(m)]; blk(k, KL, (0, H + .04, -w / 2 + .03), (L, .1, .08))
                for x in ((-1.1, 0, 1.1) if L > 2 else ()):              # Rundbogennischen
                    B = [(math.cos(i / 6 * PI) * .3, .55 + math.sin(i / 6 * PI) * .28) for i in range(7)]; k.add([(x + u * 1.22, v * 1.07, Z + w / 2 + .02) for u, v in [(.3, 0)] + B + [(-.3, 0)]], [tuple(range(9))], KL2); k.add([(x + u, v, Z + w / 2 + .026) for u, v in [(.3, 0)] + B + [(-.3, 0)]], [tuple(range(9))], 0x33241b)
    for a in (1, -1):
        for b in (1, -1):
            with k.at((a * 2.3, 0, b * 2.3)): k.box(KS, (0, 0, 0), (1.32, .2, 1.32), b=0); mauer(k, 1.2, 1.2, 2.15, n=1, band=(.34, .08), sides=(0, 1, 3), st=.35); dachk(k, 1.2, 1.2, 2.15, 1, .8, 0); segelk(k, (0, 2.2, 0), .85, .85, .62, 3); b > 0 and ban(k, f, (0, 1.72, .66), .46, .95)
    for g in (1, -1):
        with k.at((g * .82, 0, Z + .05)): mauer(k, .56, .95, 2.0, n=1, st=.3, band=(.3, .06), sides=(0,)); dachk(k, .56, .95, 2.0, 1, .5, 0); ban(k, f, (0, 1.62, .53), .36, .85)
    k.box(KL, (0, 1.2, Z), (1.1, .55, .62), b=0); mos(k, -.54, .54, 1.5, 1.72, Z + .33, 4); k.box(KL2, (0, 1.74, Z), (1.1, .07, .72), b=0); bug(k, (0, 1.2, Z + .3), .52); [mer(k, (x, 1.8, Z + .28), .18, .2) for x in (-.25, .25)]; [k.box(BRONZE, (-.39 + j * .26, .5, Z + .12), (.05, .75, .045), b=0) for j in range(4)]; [k.box(BRONZE, (0, y, Z + .12), (.98, .045, .055), b=0) for y in (.65, 1.0)]
    with k.at((0, 0, -.55)):                                            # Bergfried
        mauer(k, 2.5, 1.9, 2.3, band=(.36, .08), n=2, st=.45); dachk(k, 2.5, 1.9, 2.3, 1, .6, .4); tork(k, (0, 0, .97), .52, .82); [fenk(k, (g * .78, y, .975), 0, .2, .32, True) for g in (1, -1) for y in (.5, 1.3)]; fenk(k, (0, 1.3, .975), 0, .2, .32, True); ban(k, f, (-.39, 2.0, 1.02), .34, .8); ban(k, f, (.39, 2.0, 1.02), .34, .8)
        with k.at((0, 2.34, -.15)): mauer(k, 1.5, 1.15, 1.0, band=(.28, .06), sock=False, n=1, st=.5); dachk(k, 1.5, 1.15, 1.0, 1, .6, .3); tork(k, (0, 0, .6), .3, .58, 0, False, False); mondscheibe(k, (0, 1.3, .45), .26); mast(k, (0, 1.05, -.3), 1.95, .9, .55)
    elefant(k, (1.45, 0, 1.15), -.5, .62, arm_=False); spears(k, f, (-1.6, 0, .7), PI / 2 - .2, 2, 1); ampr(k, (-1.35, 0, 1.5), 2, .3, 1.0); flam(k, f, (-.75, 0, 1.2), .9); dpalm(k, (1.65, 0, -.9), 1.05); k.mark('spots', (0, 0, 2.95), PI)
def seewasser(k, f): k.cull = False; k.ao = .9; k.aos = .62
def galeere(k, p, L=.72, ry=0, sail=True, c=0x8a5230):
    """Kleine punische Galeere: Auge am Bug, hochgezogenes Heck, Streifen in Spielerfarbe"""
    with k.at(p, ry):
        boat(k, (0, 0, 0), L, .25, .24, 0, c, 8, .45); k.tube(KG, [(L * .98, .2, 0), (L * 1.12, .5, 0), (L * 1.02, .66, 0), (L * .9, .56, 0)], .035, 4); k.tube(KG, [(-L * .98, .24, 0), (-L * 1.1, .52, 0), (-L * .9, .7, 0)], .035, 4); k.cone(BRONZE, (L * .95, .06, 0), .05, .3, 4, (0, 0, -PI / 2)); [fq(k, [(L * .74 + a, .25 + b, g * .135 + g * (-a) * .28) for a, b in ((-.06, 0), (0, .045), (.06, 0), (0, -.045))], (.2 * 0, 0, g), 0xfdf6e4, jit=0) for g in (1, -1)]
        if sail: k.rod(WOOD, (0, .05, 0), (0, 1.12, 0), .028, 4); k.rod(WOOD, (0, 1.02, -.42), (0, 1.02, .42), .02, 4); [sheet2(k, [(.02 + .07 * (j > 0), y0, z0), (.02 + .07 * (j > 0), y0, z1), (.02 + .07 * (j < 1), y1, z1), (.02 + .07 * (j < 1), y1, z0)], T if i % 2 == 0 else CRE, mt(T) if i % 2 == 0 else 'v') for i, (z0, z1) in enumerate(((-.4, -.13), (-.13, .13), (.13, .4))) for j, (y0, y1) in enumerate(((.42, .72), (.72, 1.02)))]
def b_harbor(k, l=0):                                                   # Kriegshafen: runde Admiralität, Säulenschuppen über der Helling, Steinkais
    f = 11; seewasser(k, f)
    with k.at((0, 0, -1.5)): base(k, f, 4.42, 2.95, 16)
    kai(k, -2.22, .45, -.6, .62); kai(k, 1.5, 2.22, -.6, .62); kai(k, -2.22, -1.44, .62, 2.98); kai(k, 1.52, 2.22, .62, 2.98); [top(k, T, x - .2, 1.2, x + .2, 2.6, .228) for x in (-1.83, 1.87)]
    with k.at((-1.08, 0, -1.78)):                                       # Admiralität
        n = 12; rev(k, [(1.06, 0), (1.06, .12), (1.0, .12)], KL3, n); rev(k, [(.94, .1), (.94, 1.0)], KL, n, mix(KL, KL3, .4)); rev(k, [(.96, .78), (.96, .93)], T, n, None, 't'); rev(k, [(.965, .74), (.965, .78)], KG, n); rev(k, [(1.06, .98), (1.06, 1.08), (0, 1.08)], KL2, n); disk(k, SIG, (0, 1.086, 0), .92, n)
        for i in range(n): a = (i + .5) / n * TAU + TAU / n / 2; k.rod(KL2, (math.sin(a) * .99, .1, math.cos(a) * .99), (math.sin(a) * .99, .72, math.cos(a) * .99), .05, 4, .85); mer(k, (math.sin(a) * .99, 1.08, math.cos(a) * .99), .2, .18, a)
        [k.box(0x2a1c15, (math.sin(a) * .93, .1, math.cos(a) * .93), (.26, .52, .06), (0, a, 0), b=0) for a in (0, TAU / 6, -TAU / 6, TAU / 3, -TAU / 3)]; rev(k, [(.5, 1.08), (.48, 1.75)], KL, 8, mix(KL, KL3, .3)); rev(k, [(.5, 1.52), (.5, 1.66)], KP, 8); rev(k, [(.64, 1.72), (.36, 2.02), (.0, 2.2)], T, 8, None, 't'); rev(k, [(.6, 1.74), (.64, 1.72)], KG, 8); mast(k, (0, 2.15, 0), .62, .55, .34)
    slipway(k, 1.05, -2.6, .95, .95, False); galeere(k, (1.05, .24, -1.25), .92, -PI / 2, False); X = .68                        # Schiffsschuppen
    for g in (1, -1): [vcol(k, (1.05 + g * X, 0, z), .95, .065) for z in (-2.7, -1.95)]
    n = 6; A = [(math.cos(i / n * PI) * (X + .12), .97 + math.sin(i / n * PI) * .42) for i in range(n + 1)]
    for i in range(n): (x0, y0), (x1, y1) = A[i], A[i + 1]; c = T if i % 2 == 0 else CRE; sheet2(k, [(1.05 + x0, y0, -1.82), (1.05 + x1, y1, -1.82), (1.05 + x1, y1, -2.85), (1.05 + x0, y0, -2.85)], c, mt(c))
    galeere(k, (-1.0, -.4, 1.75), .68, -PI / 2 + .06); towercrane(k, (-.3, .2, .05), 1.35, .95, 0, 1, 'crate'); fishbox(k, (-1.9, .22, .95), .15); ampr(k, (-1.25, .22, .12), 4, .05, .95); coil(k, (1.95, .22, .75), .15); stash(k, f, (1.82, .22, .1), 3); [flam(k, f, (x, .22, 2.82), .8) for x in (-1.83, 1.87)]; [k.cyl(KL2, (x, .22, 2.4), .075, .2, 6, .8) for x in (-1.52, 1.6)]
    [pole(k, f, (x, 0, z), 1.8, .44, .88) for x, z in ((-.02, -.85), (2.08, -.82))]; k.mark('spots', (-.6, .22, -.2), 0)
def kai(k, x0, x1, z0, z1, y=.22):
    """Kaimauer bis unter Wasser (sparsam)"""
    w, d = x1 - x0, z1 - z0
    with k.at(((x0 + x1) / 2, 0, (z0 + z1) / 2)):
        k.box(KL3, (0, -1.4, 0), (w, 1.4 + y, d), b=0)
        for q in range(4):
            W, D = (w / 2, d / 2) if q % 2 == 0 else (d / 2, w / 2)
            with k.at((0, 0, 0), q * PI / 2): m = max(1, round(W * 2 / .55)); [Q(k, mix(KL, KL2, k.R()), -W + 2 * W * (i + (.5 if j else 0)) / m + .012, -.42 + j * .31, min(W, -W + 2 * W * (i + 1 + (.5 if j else 0)) / m - .012), -.13 + j * .31, D + .012) for j in (0, 1) for i in range(m)]
        hofk_(k, 0, 0, w - .02, d - .02, y + .004, s=.42)
# ---------- Karthager: Mauern und Tor ----------
def spitze(k, p, s=1.):
    x, y, z = p; q = .13 * s; k.add([(x - q, y, z - q), (x + q, y, z - q), (x + q, y, z + q), (x - q, y, z + q), (x, y + .3 * s, z)], [(0, 4, 1), (1, 4, 2), (2, 4, 3), (3, 4, 0)], T, 't', jit=0); bud(k, KG, (x, y + .31 * s, z), .045)
def wall11_c(k):
    k.ao = .6; k.box(KS, (0, 0, 0), (.64, .15, .64), b=0); mauer(k, .55, .55, .8, .12, sides=(0, 1, 2, 3), sock=False, st=1.4, n=1, band=None); [Q_(k, T, (0, 0, 0), q * PI / 2, -.275, .64, .275, .8, .295) for q in range(4)]; k.box(KL2, (0, .92, 0), (.66, .07, .66), b=0); [mer(k, (a * .23, .98, b * .23), .17, .17, 0, .17) for a in (1, -1) for b in (1, -1)]; spitze(k, (0, .98, 0))
def Q_(k, c, p, ry, x0, y0, x1, y1, z):
    with k.at(p, ry): Q(k, c, x0, y0, x1, y1, z, jit=0)
def wall11_a(k, x0=0., w=.75):
    k.ao = .6
    with k.at((x0 + w / 2, 0, 0)):
        k.box(KS, (0, 0, 0), (w, .15, .5), b=0); k.box(KL, (0, .1, 0), (w, .68, .42), b=0); k.box(KL2, (0, .76, 0), (w, .06, .5), b=0); n = max(1, round(w / .375)); [mer(k, (-w / 2 + w * (i + .5) / n, .82, g * .19), .19, .2) for i in range(n) for g in (1, -1)]
        for g in (1, -1):
            with k.at((0, 0, 0), 0 if g > 0 else PI):
                for i in range(n + 1): x = -w / 2 + w * i / n; [Q(k, mix(KL2, KL3, k.R(0, .7)), max(-w / 2, x - e), .17 + j * .19, min(w / 2, x + e), .34 + j * .19, .222) for j, e in ((0, .05), (1, .085), (2, .05))]
                Q(k, T, -w / 2, .6, w / 2, .74, .226, jit=0); [k.add([(x, .61, .23), (x + .07, .67, .23), (x, .73, .23), (x - .07, .67, .23)], [(0, 1, 2, 3)], KG, jit=0) for x in [-w / 2 + w * (i + .5) / n for i in range(n)]]
def gates11(k):
    f = 11; base(k, f, 4.4, 1.4, 11); k.ao = .9
    for s in (1, -1):
        with k.at((s * 1.955, 0, 0)): wall11_a(k, -.295, .59)
    k.ao = .9
    for s in (1, -1):
        with k.at((s * 1.22, 0, 0)): k.box(KS, (0, 0, 0), (.96, .16, 1.38), b=0); mauer(k, .88, 1.3, 2.15, sides=(0, 1, 2, 3), n=1, st=.7, band=(.36, .08)); dachk(k, .88, 1.3, 2.15, 1, .4, .2); [ban(k, f, (0, 1.72, g * .71), .44, .95, 0 if g > 0 else PI) for g in (1, -1)]; segelk(k, (0, 2.2, 0), .66, .9, .62, 3); mast(k, (0, 2.2, -.35), 1.45, .6, .38)
    for z in (1, -1):
        k.box(KL, (0, 1.22, z * .42), (1.6, .75, .34), b=0); k.box(KL2, (0, 1.95, z * .42), (1.62, .08, .44), b=0); [mer(k, (x, 2.03, z * .52), .2, .2) for x in (-.54, -.18, .18, .54)]
        with k.at((0, 0, z * .42), 0 if z > 0 else PI): mos(k, -.78, .78, 1.64, 1.9, .176, 7); bug(k, (0, 1.24, .17), .27); [Q(k, KL2, g * .78 - .06, 0, g * .78 + .06, 1.22, .19) for g in (1, -1)]
    with k.part('door', (0, 0, 0)):
        for g in (1, -1): k.box(0x7a4a2c, (g * .385, .04, 0), (.75, 1.14, .08), b=0); [k.box(BRONZE, (g * .385, y, 0), (.76, .07, .1), b=0) for y in (.1, .6, 1.06)]
        for z in (1, -1):
            with k.at((0, 0, 0), 0 if z > 0 else PI): [Q(k, T, g * .385 - .3, y, g * .385 + .3, y + .3, .048) for g in (1, -1) for y in (.22, .71)]; [face_(k, KG, (g * .385, y, .054), .09, 6) for g in (1, -1) for y in (.37, .86)]
# ---------- Zulu: Baukasten ----------
def pot13(k, p, s=1., c=None):
    """Schwarz gebranntes Biergefäß mit Noppenband"""
    with k.at(p, k.R(0, 6), s): c = c or mix(0x3a2b25, 0x5a3c2e, k.R()); rev(k, [(.05, 0), (.125, .07), (.135, .13), (.08, .21), (.085, .235)], c, 8); rev(k, [(.139, .115), (.126, .155)], mix(c, 0xb98a6a, .55), 8); disk(k, 0xd9b27a, (0, .222, 0), .075, 7)
def kob(k, p, s=1., fill=None, lid=False):
    """Geflochtener Korb mit Zickzackmuster"""
    with k.at(p, k.R(0, 6), s):
        rev(k, [(.1, 0), (.15, .1), (.16, .17)], G2, 8, KR); rev(k, [(.155, .16), (.163, .2)], T, 8, None, 't')
        if lid: rev(k, [(.17, .19), (.1, .27), (0, .31)], G1, 8, G3)
        else: disk(k, 0x6a4a2a, (0, .18, 0), .15, 8); fill and [bud(k, fill, (math.cos(a) * .07, .2, math.sin(a) * .07), .06) for a in (0, 1.6, 3.1, 4.7)]
def tromm(k, p, s=1., h=.34):
    """Trommel mit Fellbespannung und Band in Spielerfarbe"""
    with k.at(p, k.R(0, 6), s): rev(k, [(.1, 0), (.15, h * .55), (.16, h)], 0x8a4a2a, 8); rev(k, [(.158, h * .62), (.166, h * .86)], T, 8, None, 't'); disk(k, 0xe6cfa2, (0, h + .004, 0), .155, 8); [k.add([(math.sin(a - .12) * .166, h, math.cos(a - .12) * .166), (math.sin(a) * .142, h * .25, math.cos(a) * .142), (math.sin(a + .12) * .166, h, math.cos(a + .12) * .166)], [(0, 1, 2)], PEA[0], jit=0) for a in [i / 4 * TAU for i in range(4)]]
def aloe(k, p, s=1., c=0x6f9c74, n=8, fl=2):
    """Aloe: Blattrosette mit orangeroten Blütenkerzen"""
    with k.at(p, k.R(0, 6), s):
        for i in range(n): a = i / n * TAU; L, u = (.3, .16) if i % 2 else (.2, .32); C, S_ = math.cos(a), math.sin(a); q = lambda t, y, b: (C * t - S_ * b, y, S_ * t + C * b); k.add([q(.02, .03, .05), q(L * .7, u * .8, .035), q(L, u * 1.15, 0), q(L * .7, u * .8, -.035), q(.02, .03, -.05), q(L * .45, u * .25, 0)], [(0, 1, 2, 3, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (4, 3, 5)], mix(c, 0x93b87c, k.R()))
        for i in range(fl): x = (i - (fl - 1) / 2) * .09; k.rod(0x7a5a3a, (x, .05, 0), (x * 1.6, .42, .01), .012, 3); k.cone(0xe8552c, (x * 1.6, .36, .01), .045, .22, 5)
def akazie(k, p, s=1.):
    """Schirmakazie"""
    with k.at(p, k.R(0, 6), s): k.rod(0x7a5a40, (0, 0, 0), (.05, .7, 0), .075, 5, .7); [k.rod(0x7a5a40, (.05, .65, 0), q, .045, 4, .6) for q in ((.4, 1.12, .12), (-.32, 1.1, -.15))]; [k.cyl(c, (x, y, z), r, .11, 8, .78, jit=.05) for x, y, z, r, c in ((.3, 1.1, .12, .42, 0x7c9440), (-.3, 1.06, -.12, .42, 0x6c863a), (.0, 1.19, -.0, .4, 0x8fa64c))]
def pfo(k, p, h, r=.045, c=None, lean=(0, 0), tip=True, n=5):
    """Zugespitzter Pfahl"""
    x, y, z = p; c = c or k.pick((0x8a6240, 0x9a7048, 0x7a5638)); a, b = lean; V = [(x + math.cos(i / n * TAU) * r + j * a, y + j * h, z + math.sin(i / n * TAU) * r + j * b) for j in (0, 1) for i in range(n)]; k.add(V, [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], c); t = (x + a * 1.1, y + h + (.1 if tip else .0), z + b * 1.1); k.add(V[n:] + [t], [(i, n, (i + 1) % n) for i in range(n)], CUT)
def zaun(k, P, h=.5, sp=.17, r=.045, rail=True, closed=False, v=.12):
    """Pfostenzaun (Kraal) entlang der Punkte (x, z), mit Seilbindung"""
    P = P + [P[0]] if closed else P
    for a, b in zip(P, P[1:]):
        L = math.dist(a, b); n = max(1, round(L / sp)); [pfo(k, (a[0] + (b[0] - a[0]) * (i + .5) / n + k.R(-.012, .012), 0, a[1] + (b[1] - a[1]) * (i + .5) / n), h * (1 + k.R(-v, v)), r * k.R(.88, 1.1), None, (k.R(-.02, .02), k.R(-.02, .02)), True, 4) for i in range(n)]
        if rail: [k.rod(GR, (a[0], h * y, a[1]), (b[0], h * y, b[1]), r * 1.25, 4) for y in ((.35, .78) if h > .6 else (.62,))]
def kreis(x, z, r, a0, a1, n): return [(x + math.sin(a0 + (a1 - a0) * i / n) * r, z + math.cos(a0 + (a1 - a0) * i / n) * r) for i in range(n + 1)]
def tmauer(k, P, h=.5, t=.28, rows=3, cap=True, closed=False, both=True):
    """Trockensteinmauer entlang der Punkte (x, z), begrünte oder erdige Krone"""
    P = P + [P[0]] if closed else P
    for a, b in zip(P, P[1:]):
        L = math.dist(a, b); ry = math.atan2(b[0] - a[0], b[1] - a[1]) - PI / 2
        with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry):
            blk(k, ZS3, (0, 0, 0), (L, h * .96, t * .9))
            for g in ((1, -1) if both else (1,)):
                with k.at((0, 0, 0), 0 if g > 0 else PI):
                    for j in range(rows): n = max(1, round(L / .3)); [Q(k, mix(ZS, ZS2, k.R()), max(-L / 2, -L / 2 + L * (i + .5 * (j % 2)) / n + .012), h * j / rows + .012, min(L / 2, -L / 2 + L * (i + 1 + .5 * (j % 2)) / n - .012), h * (j + 1) / rows - .012, t / 2 + k.R(.0, .016)) for i in range(-(j % 2), n) if i >= 0]
            if cap: n = max(1, round(L / .42)); [blk(k, mix(ZS2, ZS, k.R()), (-L / 2 + L * (i + .5) / n, h * .93, 0), (L / n * .94, .09 + k.R(0, .04), t * 1.12)) for i in range(n)]
def sockz(k, p, r, h, n=14, rows=2, top_=ZE, steps_=True):
    """Runde Trockensteinterrasse mit festgestampfter Lehmfläche"""
    with k.at(p):
        rev(k, [(r, 0), (r * .965, h)], ZS3, n, jit=.04)
        for j in range(rows):
            for i in range(n):
                a0, a1 = [(i + e + .5 * (j % 2)) / n * TAU for e in (.05, .95)]; R = lambda y: r * (1 - .035 * y) + .012; y0, y1 = (j + .06) / rows, (j + .94) / rows; k.add([(math.sin(a0) * R(y0), y0 * h, math.cos(a0) * R(y0)), (math.sin(a1) * R(y0), y0 * h, math.cos(a1) * R(y0)), (math.sin(a1) * R(y1), y1 * h, math.cos(a1) * R(y1)), (math.sin(a0) * R(y1), y1 * h, math.cos(a0) * R(y1))], [(0, 1, 2, 3)], mix(ZS, ZS2, k.R()))
        [blk(k, mix(ZS2, 0xd0b898, k.R()), (math.sin(a) * r * .93, h - .03, math.cos(a) * r * .93), (TAU * r / n * .9, .08, .16), a) for a in [(i + .5) / n * TAU for i in range(n)]]; disk(k, top_, (0, h + .012, 0), r * .9, n)
def huet(k, p, r, h, ry=0, n=12, rows=5, band=1, door=True, net=True, lit=False, t=.0):
    """Bienenkorbhütte: überlappende Graslagen, Seilnetz, Zierbänder in Spielerfarbe, niedriger Bogeneingang"""
    with k.at(p, ry):
        P = [(r, 0), (r * 1.03, h * .2), (r * .97, h * .42), (r * .83, h * .62), (r * .6, h * .8), (r * .32, h * .93), (.0, h)] if not t else [(r, 0), (r * .98, h * .3), (r * .88, h * .55), (r * .66, h * .76), (r * .36, h * .91), (0, h)]; S = rsurf(P, n)
        for j in range(rows):
            v0, v1 = j / rows * .93, min(1, (j + 1.12) / rows * .93); c = (G1, mix(G1, G2, .55), mix(G1, G3, .35))[j % 3]
            for i in range(n):
                a0, a1 = (i - .5) / n * TAU, (i + .5) / n * TAU; k.add([S(a0, v0, .045), S(a1, v0, .045), S(a1, v1, .0), S(a0, v1, .0)], [(0, 1, 2, 3)], mix(c, G2 if (i + j) % 2 else G3, k.R(0, .34)), jit=.04)
        k.add([S((i + .5) / n * TAU, .9, .03) for i in range(n)] + [S(0, 1, .05)], [(i, (i + 1) % n, n) for i in range(n)], G3)
        if net:                                                         # Seilnetz schräg über das Gras
            for i in range(n): [skin(k, S, [((i + g * (u0 - .035)) / n * TAU, v0), ((i + g * (u0 + .035)) / n * TAU, v0), ((i + g * (u1 + .035)) / n * TAU, v1), ((i + g * (u1 - .035)) / n * TAU, v1)], GR, 'v', .058, 0) for g in (1, -1) for u0, u1, v0, v1 in ((.45, .03, .345, .495), (.03, .45, .505, .63))]
        if band: ringband(k, S, n, .66, .78, T, 't', .062); ringband(k, S, n, .635, .66, PEA[0], 'v', .062); n > 11 and ringband(k, S, n, .78, .805, PEA[0], 'v', .062)
        if band > 1: ringband(k, S, n, .17, .29, T, 't', .06); [k.add([S((i + a) / n * TAU, v, .068) for a, v in ((-.4, .185), (.4, .185), (0, .275))], [(0, 1, 2)], PEA[0] if i % 2 else PEA[4], jit=0) for i in range(n)]
        k.cyl(G3, (0, h - .01, 0), r * .13, h * .07, 6, .8); k.cone(T, (0, h + h * .05, 0), r * .12, h * .13, 6, m='t')
        if door:
            w = min(.3, r * .36); H = min(.46, h * .46); z = r * 1.03; B = [(math.cos(i / 6 * PI) * w, H * .42 + math.sin(i / 6 * PI) * H * .58) for i in range(7)]; O = [(w, 0)] + B + [(-w, 0)]; m = len(O)
            f = lambda q, y, e: (q[0] * e, q[1] * (1 + (e - 1) * .9) if q[1] else 0, y)
            k.add([f(q, z + .16, 1) for q in O] + [f(q, z + .16, 1.36) for q in O] + [f(q, z - .22, 1.36) for q in O], [(i, m + i, m + i + 1, i + 1) for i in range(m - 1)] + [(m + i, 2 * m + i, 2 * m + i + 1, m + i + 1) for i in range(m - 1)], G3); k.add([f(q, z + .1, 1.02) for q in O], [tuple(range(m))], GLOW if lit else 0x23170f, 'g' if lit else 'v', jit=0); k.tube(T, [f(q, z + .165, 1.2) for q in O[::2]] if m % 2 else [f(q, z + .165, 1.2) for q in O], .028, 4, 't')
            top(k, KR, -w * .8, z + .16, w * .8, z + .42, .03); top(k, PEA[0], -w * .8, z + .25, w * .8, z + .31, .034)
        return h
def schatten(k, p, w, d, h=.95, ry=0, post=True, band=True, c=None):
    """Offenes Grasdach auf Pfosten"""
    with k.at(p, ry):
        post and [k.rod(BARK, (a * (w / 2 - .08), 0, b * (d / 2 - .08)), (a * (w / 2 - .08), h + .05, b * (d / 2 - .08)), .045, 5) for a in (1, -1) for b in (1, -1)]; H = h + d * .34; e = .12
        for g in (1, -1):
            nx = max(3, round(w / .38))
            for j in range(3):
                t0, t1 = j / 3, min(1, (j + 1.15) / 3); z0, z1 = (d / 2 + e) * (1 - t0), (d / 2 + e) * (1 - t1); y0, y1 = h - .06 + (H - h + .06) * t0 + .045, h - .06 + (H - h + .06) * t1
                for i in range(nx):
                    x0, x1 = [(-w / 2 - e + (w + 2 * e) * u / nx) for u in (i, i + 1)]; tt = band and j == 1 and i in (1, nx - 2); k.add([(x0, y0, g * z0), (x1, y0, g * z0), (x1, y1, g * z1), (x0, y1, g * z1)], [(0, 1, 2, 3) if g > 0 else (3, 2, 1, 0)], T if tt else mix(G1, G2 if (i + j) % 2 else G3, k.R(0, .5)), 't' if tt else 'v', jit=.04)
            k.add([(-w / 2 - e, h - .04, g * (d / 2 + e)), (w / 2 + e, h - .04, g * (d / 2 + e)), (w / 2 + e, H - .04, 0), (-w / 2 - e, H - .04, 0)], [(3, 2, 1, 0) if g > 0 else (0, 1, 2, 3)], G3)
        k.rod(GR, (-w / 2 - e - .06, H + .02, 0), (w / 2 + e + .06, H + .02, 0), .06, 5); [horns(k, (g * (w / 2 + e), H + .04, 0), .75, BONE, PI / 2) for g in ((1, -1) if band else ())]; return H
def wacht(k, p, h=1.9, s=.95, ry=0, roof=True, n=2, shields=True, ladd=True):
    """Aussichtsplattform auf Pfosten mit Leiter, Brüstung, Grasdach"""
    with k.at(p, ry):
        a = s / 2; [k.rod(BARK, (g * (a + .1), 0, e * (a + .1)), (g * a * .92, h, e * a * .92), .06, 5, .85) for g in (1, -1) for e in (1, -1)]; [k.beam(WOOD2, (-(a + .06), h * .2, e * (a + .07)), (a, h * .8, e * (a + .02)), .05, .03, 0) for e in (1, -1)]; [k.beam(WOOD2, (e * (a + .07), h * .2, -(a + .06)), (e * (a + .02), h * .8, a), .05, .03, 0) for e in (1, -1)]
        k.box(WOOD2, (0, h - .04, 0), (s + .24, .09, s + .24), b=0); [top(k, mix(WOOD2, CUT, k.R()), -a - .1, -a - .1 + (s + .2) * i / 5 + .01, a + .1, -a - .1 + (s + .2) * (i + 1) / 5 - .01, h + .056) for i in range(5)]
        for q in range(4):
            with k.at((0, h + .05, 0), q * PI / 2):
                m = max(3, round(s / .22)); [pfo(k, (-a + s * (i + .5) / m, 0, a + .06), .3 * k.R(.9, 1.12), .042, None, (0, 0), True, 3) for i in range(m) if not (q == 1 and abs(i - (m - 1) / 2) < 1)]; k.rod(GR, (-a - .08, .2, a + .06), (a + .08, .2, a + .06), .036, 4) if q != 1 else None
                shields and q != 1 and shz(k, (0, .1, a + .11), .19 * s, 0, 0, True, 1)
        if ladd: ladder(k, (a + .42, 0, 0), (a + .1, h + .1, 0), .24)
        if roof: [k.rod(BARK, (g * (a + .02), h, e * (a + .02)), (g * a * .9, h + .82, e * a * .9), .036, 4) for g in (1, -1) for e in (1, -1)]; dachz(k, (0, h + .74, 0), s * .86, .55, 10)
def dachz(k, p, r, h, n=10, band=True):
    """Kegeliges Grasdach"""
    with k.at(p):
        S = rsurf([(r, 0), (r * .62, h * .5), (0, h)], n)
        for j in range(3): [k.add([S((i - .5) / n * TAU, j / 3, .04), S((i + .5) / n * TAU, j / 3, .04), S((i + .5) / n * TAU, min(1, (j + 1.1) / 3), 0), S((i - .5) / n * TAU, min(1, (j + 1.1) / 3), 0)], [(0, 1, 2, 3)], T if band and j == 1 else mix(G1, G2 if (i + j) % 2 else G3, k.R(0, .5)), 't' if band and j == 1 else 'v', jit=.03) for i in range(n)]
        k.add([(math.sin((i + .5) / n * TAU) * r, -.02, math.cos((i + .5) / n * TAU) * r) for i in range(n)] + [(0, h * .75, 0)], [((i + 1) % n, i, n) for i in range(n)], G3); k.cone(PEA[0], (0, h - .03, 0), .06, .2, 5)
def stelz(k, p, r=.48, h=.62, H=.62, n=10):
    """Speicherhütte auf Stelzen"""
    with k.at(p, k.R(-.2, .2)): [k.rod(BARK, (g * r * .68, 0, e * r * .68), (g * r * .62, H, e * r * .62), .05, 5) for g in (1, -1) for e in (1, -1)]; k.cyl(WOOD2, (0, H - .04, 0), r * 1.12, .08, n); huet(k, (0, H + .03, 0), r, h, 0, n, 3, 1, False, False); ladder(k, (.12, 0, r + .42), (.06, H + .08, r * 1.02), .2); k.box(0x23170f, (0, H + .1, r * .97), (.26, .28, .1), b=0); k.box(T, (0, H + .4, r * .99), (.34, .05, .12), b=0, m='t')
def schildw(k, p, ry=0, n=4, w=None, l=1):
    """Schildständer: große Fellschilde am Balken, Speere dahinter"""
    w = w or n * .34
    with k.at(p, ry): [k.rod(BARK, (g * w / 2, 0, -.06), (g * w / 2, .62, -.06), .035, 4) for g in (1, -1)]; k.rod(BARK, (-w / 2 - .08, .56, -.06), (w / 2 + .08, .56, -.06), .03, 4); [shz(k, (-w / 2 + w * (i + .5) / n, .3, .05), .18, 0, -.16, True, i % 2) for i in range(n)]; l and [(k.rod(WOOD2, (-w / 2 + w * (i + 1) / n, 0, -.14), (-w / 2 + w * (i + 1) / n, .86, -.08), .016, 3), k.cone(STL, (-w / 2 + w * (i + 1) / n, .84, -.08), .034, .18, 4)) for i in range(n - 1)]
def tafel(k, p, w=.8, h=.5, ry=0, post=True, H=.35):
    """Perlentafel zwischen Pfosten"""
    with k.at(p, ry):
        post and [k.rod(BARK, (g * (w / 2 + .05), 0, 0), (g * (w / 2 + .05), H + h + .16, 0), .04, 5) for g in (1, -1)]; k.rod(BARK, (-w / 2 - .12, H + h + .05, 0), (w / 2 + .12, H + h + .05, 0), .032, 4); k.box(0x5a3c28, (0, H, 0), (w, h, .04), b=0); n = 4
        Q(k, T, -w / 2 + .02, H + h * .36, w / 2 - .02, H + h * .64, .024, jit=0); [beads(k, (0, H + y * h, .024), w * .95, h * .28, 5, cs) for y, cs in ((.05, (0, 1, 2)), (.67, (4, 2, 1)))]; [k.add([(x - .07, H + h / 2, .03), (x, H + h * .39, .03), (x + .07, H + h / 2, .03), (x, H + h * .61, .03)], [(0, 1, 2, 3)], PEA[0], jit=0) for x in [(-w / 2 + w * (i + .5) / n) for i in range(n)]]
def speerb(k, p, ry=0, n=5):
    """In die Erde gesteckte Speere als Bündel"""
    with k.at(p, ry): [(k.rod(WOOD2, (math.cos(a) * .14, 0, math.sin(a) * .14), (-math.cos(a) * .05, .85, -math.sin(a) * .05), .016, 3), k.cone(STL, (-math.cos(a) * .049, .84, -math.sin(a) * .049), .038, .2, 4)) for a in [i / n * TAU for i in range(n)]]; k.cyl(T, (0, .5, 0), .06, .09, 6, m='t')
def hocker(k, p, ry=0, c=WOOD): 
    with k.at(p, ry): blk(k, tint(c, 1.2), (0, .2, 0), (.34, .06, .22)); [blk(k, c, (x, 0, 0), (.06, .2, .16)) for x in (-.11, .11)]
def zahn(k, p, g=1, s=1.):
    """Aufgestellter Elefantenzahn am Eingang"""
    x, y, z = p; k.tube(IVO, [(x, y, z), (x + g * .16 * s, y + .4 * s, z), (x + g * .1 * s, y + .85 * s, z), (x - g * .14 * s, y + 1.18 * s, z)], [.085 * s, .075 * s, .055 * s, .012], 5); rev(k, [(.11 * s, 0), (.1 * s, .12 * s)], T, 6, None, 't', p=p)
def torz(k, x, z, w=1.0, h=1.15, s=1., quer=True):
    """Torpfosten mit Hornschmuck, Querholz und Schilden"""
    for g in (1, -1): pfo(k, (x + g * w / 2, 0, z), h, .085 * s, 0x7a5638, (0, 0), False, 6); horns(k, (x + g * w / 2, h - .02, z), 1.05 * s); shz(k, (x + g * w / 2, h * .52, z + .12), .23 * s, 0, 0, True, 1)
    if not quer: return
    k.rod(BARK, (x - w / 2 - .1, h * .88, z), (x + w / 2 + .1, h * .88, z), .05, 5); [sheet2(k, [(x + u - .07, h * .86, z + .06), (x + u + .07, h * .86, z + .06), (x + u, h * .86 - .2, z + .06)], T if i % 2 == 0 else PEA[0], mt(T) if i % 2 == 0 else 'v') for i, u in enumerate((-.28 * w, -.14 * w, 0, .14 * w, .28 * w))]
def mais(k, p, n=8, s=1.): [k.add([(p[0] + a * s + x * s, p[1] + y * s, p[2] + b * s + z * s) for x, y, z in ((-.05, 0, 0), (0, 0, .03), (.05, 0, 0), (0, .05, 0), (0, 0, -.03))], [(0, 1, 3), (1, 2, 3), (2, 4, 3), (4, 0, 3)], 0xf0c044) for a, b in [(k.R(-.22, .22), k.R(-.15, .15)) for _ in range(n)]]
# ---------- Zulu: Haupthallen ----------
def hall_0_13(k):                                                       # Gehöft: große Bienenkorbhütte, zwei Seitenhütten, Pfostenzaun mit Horntor
    yard(k, 5.8, 5.8, GND[13]); R = 2.72; zaun(k, kreis(0, 0, R, .3, TAU - .3, 18), .58, .2, .05); torz(k, 0, 2.62, 1.5, 1.3)
    sockz(k, (0, 0, -.95), 1.5, .16, 14, 1); huet(k, (0, .17, -.95), 1.32, 2.15, 0, 14, 6, 1, True, True, True); huet(k, (-1.85, 0, .25), .66, 1.0, .9, 10, 4, 1, True, False); huet(k, (1.85, 0, .25), .66, 1.0, -.9, 10, 4, 1, True, False); stelz(k, (1.75, 0, -1.35), .4, .55, .5)
    pole(k, 13, (-1.25, 0, 1.0), 2.05, .5, 1.0, .1); pole(k, 13, (1.25, 0, 1.0), 2.05, .5, 1.0, -.1); pole(k, 13, (-1.7, 0, -1.6), 3.35, .52, .9); flam(k, 13, (0, 0, 1.2), 1.3); [hocker(k, (math.sin(a) * .62, 0, 1.2 + math.cos(a) * .5), a) for a in (1.9, 4.4)]; tromm(k, (-.95, 0, 1.75), 1.05); tromm(k, (-.62, 0, 1.98), .8); [pot13(k, (x, 0, z), q) for x, z, q in ((.85, 1.85, 1.3), (1.18, 1.7, 1.0), (1.02, 2.1, .8))]; aloe(k, (-2.0, 0, 1.45), 1.15); aloe(k, (2.05, 0, 1.35), 1.0)
    k.mark('smoke', (0, 2.3, -.95)); k.mark('spots', (0, 0, 2.45), PI)
def hall_1_13(k):                                                       # Häuptlingssitz: Trockensteinterrasse, große Hütte, Wachplattform, Palisade
    yard(k, 5.85, 5.85, GND[13]); R = 2.78; zaun(k, kreis(0, 0, R, .34, TAU - .34, 16), .85, .25, .06); torz(k, 0, 2.62, 1.7, 1.55, 1.15); sockz(k, (0, 0, -.7), 2.02, .5, 18, 2); steps(k, (0, 0, 1.28), 1.1, 3, ZS2, 0, .17, .165)
    with k.at((0, .5, -.85)): sockz(k, (0, 0, 0), 1.66, .12, 14, 1); huet(k, (0, .13, 0), 1.46, 2.45, 0, 14, 7, 2, True, True, True); rev(k, [(.2, 2.6), (.13, 2.85), (.2, 2.95), (0, 3.3)], T, 8, None, 't'); horns(k, (0, 2.85, 0), 1.9)
    wacht(k, (-2.0, 0, -1.35), 2.5, .85); huet(k, (2.05, 0, -.85), .62, .95, -1.1, 10, 4, 1, True, False); huet(k, (-2.0, 0, .55), .64, 1.0, 1.1, 10, 4, 1, True, False); huet(k, (2.0, 0, .62), .64, 1.0, -1.1, 10, 4, 1, True, False); 
    [pole(k, 13, (g * .98, 0, 1.75), 2.15, .52, 1.05, -g * .1) for g in (1, -1)]; [flam(k, 13, (g * .95, .52, .72), .95) for g in (1, -1)]; schildw(k, (1.75, 0, 1.6), -.55, 3); [pole(k, 13, (g * 1.25, 0, -2.15), 4.5, .56, 1.1) for g in (1, -1)]; tromm(k, (-1.55, 0, 1.6), 1.15); tromm(k, (-1.2, 0, 1.95), .85); [pot13(k, (x, .51, z), q) for x, z, q in ((1.3, .2, 1.2), (1.55, -.05, .95))]; aloe(k, (-1.4, .5, .25), .85); aloe(k, (-2.2, 0, 1.5), .9); aloe(k, (.75, 0, 2.2), .6, n=6)
    k.mark('smoke', (0, 3.3, -.85)); k.mark('spots', (0, 0, 2.65), PI)
def hall_2_13(k):                                                       # Königssitz: zwei Steinterrassen, Königshütte mit Vordach, vier Wachplattformen, Palisade
    yard(k, 5.9, 5.9, GND[13]); R = 2.85; zaun(k, kreis(0, 0, R, .3, TAU - .3, 18), .95, .22, .06); torz(k, 0, 2.72, 1.6, 1.75, 1.2); sockz(k, (0, 0, -.45), 2.45, .62, 20, 2); sockz(k, (0, .62, -.75), 1.95, .5, 16, 2); steps(k, (0, 0, 2.0), 1.2, 4, ZS2, 0, .15, .155); steps(k, (0, .62, 1.12), 1.1, 3, ZS2, 0, .15, .165); top(k, T, -.3, 1.18, .3, 1.5, .645); 
    with k.at((0, 1.12, -.9)):
        huet(k, (0, .02, 0), 1.62, 2.95, 0, 16, 7, 2, True, True, True); rev(k, [(.24, 2.95), (.15, 3.25), (.26, 3.36), (.13, 3.55), (0, 4.0)], T, 8, None, 't'); horns(k, (0, 3.18, 0), 2.5); rev(k, [(.27, 3.33), (.27, 3.4)], PEA[0], 8); [k.cone(0xf7f2e6, (math.cos(a) * .1, 3.6, math.sin(a) * .1), .05, .55, 4, (0, 0, 0)) for a in (0, 2.1, 4.2)]
        for g in (1, -1): k.rod(BARK, (g * .62, 0, 1.72), (g * .62, 1.12, 1.72), .07, 6); k.add([(g * .78, .92, 1.9), (0, 1.5, 1.95), (0, 1.5, .9), (g * .78, .92, 1.2)], [(0, 1, 2, 3) if g > 0 else (3, 2, 1, 0)], G2); k.add([(g * .7, .98, 1.92), (0, 1.5, 1.96), (0, 1.36, 1.96), (g * .7, .84, 1.92)], [(0, 1, 2, 3) if g > 0 else (3, 2, 1, 0)], T, 't'); k.add([(g * .78, .88, 1.9), (0, 1.46, 1.95), (0, 1.46, .9), (g * .78, .88, 1.2)], [(3, 2, 1, 0) if g > 0 else (0, 1, 2, 3)], G3); zahn(k, (g * .82, 0, 1.45), g, .82)
    for g in (1, -1): wacht(k, (g * 2.08, 0, .95), 2.35, .74, 0, True, 2, True, False); pole(k, 13, (g * 1.55, 0, -2.1), 5.75, .64, 1.3); huet(k, (g * 2.1, .62, -.55), .5, .78, -g * 1.1, 9, 3, 1, True, False); flam(k, 13, (g * .9, .63, 1.25), 1.0); pole(k, 13, (g * 1.05, 0, 2.2), 2.1, .46, .95); aloe(k, (g * 1.45, .62, .95), .75, n=6); shz(k, (g * 1.25, .9, 1.12), .26, g * .55, -.15, True, 1)
    tromm(k, (-1.75, 0, 2.05), 1.1); tromm(k, (1.75, 0, 2.05), 1.1); k.mark('smoke', (0, 4.1, -.9)); k.mark('spots', (0, 0, 2.85), PI)
def fhome_13_0(k):                                                      # Bienenkorbhütte mit Kochstelle und Flechtzaun
    yard(k, 2.8, 2.8, GND[13], 13); huet(k, (0, 0, -.3), .96, 1.5, 0, 12, 5, 1, True, True); zaun(k, kreis(0, 0, 1.32, 1.5, TAU - 1.5, 7), .4, .2, .042); flam(k, 13, (.8, 0, .85), .9); pot13(k, (.45, 0, 1.12), 1.0); pot13(k, (-.75, 0, .85), 1.25); aloe(k, (-1.0, 0, .45), .7, n=6); shz(k, (-.5, .3, .78), .17, -.45, -.2)
def fhome_13_1(k):                                                      # Hütte auf Steinsockel, kleiner Speicher, Vorratskrüge
    yard(k, 2.85, 2.85, GND[13], 13); sockz(k, (-.2, 0, -.32), 1.12, .26, 12, 1); huet(k, (-.2, .27, -.32), .98, 1.62, 0, 12, 4, 2, True, False, True); steps(k, (-.2, 0, .9), .62, 1, ZS2, 0, .16, .14); stelz(k, (1.05, 0, .35), .3, .46, .45, 8); zaun(k, kreis(0, 0, 1.36, 2.2, TAU - 1.9, 5), .42, .22, .042); kob(k, (-1.0, 0, .92), 1.15, 0xe8c060); aloe(k, (-1.15, 0, .35), .55, n=6, fl=1); shz(k, (.55, .3, .85), .18, .35, -.2)
def fhome_13_2(k):                                                      # Familiengehöft: Steinterrasse, hohe Hütte mit Horngiebel, Nebenhütte, Perlentafel
    yard(k, 2.9, 2.9, GND[13], 13); sockz(k, (-.25, 0, -.35), 1.18, .42, 12, 2); huet(k, (-.25, .43, -.35), 1.02, 1.85, 0, 12, 5, 2, True, True, True); horns(k, (-.25, 2.3, -.35), 1.2); steps(k, (-.25, 0, .95), .66, 2, ZS2, 0, .16, .18); huet(k, (1.0, 0, .12), .42, .72, -.3, 8, 3, 1, True, False); pole(k, 13, (1.2, 0, .95), 1.45, .36, .7); tmauer(k, [(-1.3, .55), (-1.05, 1.15)], .3, .16, 2); tmauer(k, [(.35, 1.28), (1.05, 1.25)], .3, .16, 2); pot13(k, (.62, 0, .85), 1.1); aloe(k, (-1.15, 0, .95), .5, n=5, fl=1)
def uniq_13(k):                                                         # Königskral: runder Zaun, innerer Viehkraal, Königshütte auf Steinterrasse, Hütten im Halbkreis
    yard(k, 4.45, 4.45, GND[13]); R = 2.12; zaun(k, kreis(0, 0, R, .42, TAU - .42, 14), .62, .25, .062); torz(k, 0, 2.0, 1.7, 1.3, 1.05, False); [zahn(k, (g * .62, 0, 2.14), -g, .62) for g in (1, -1)]
    sockz(k, (0, 0, -1.05), 1.02, .42, 14, 2); huet(k, (0, .43, -1.05), .9, 1.72, 0, 14, 6, 2, True, True, True); horns(k, (0, 2.2, -1.05), 1.5); k.cone(T, (0, 2.2, -1.05), .1, .5, 6, m='t'); steps(k, (0, 0, .08), .7, 2, ZS2, 0, .14, .19)
    for x, z, a in ((-1.5, -.65, 1.1), (1.5, -.65, -1.1), (-1.62, .45, 1.5), (1.62, .45, -1.5)): huet(k, (x, 0, z), .44, .74, a, 9, 3, 1, True, False)
    zaun(k, kreis(0, .98, .86, .42, TAU - .42, 8), .34, .24, .045, True); top(k, 0x8a5a38, -.5, .5, .5, 1.5, .045); rind(k, (-.36, 0, 1.0), .5, 0xf1e8d8, 0x8a4a2c, 1.0, False, 1); rind(k, (.36, 0, 1.05), -.55, 0x7a4632, 0xf1e8d8, .98, False, 5); rind(k, (0, 0, .55), 1.6, 0xd09a62, 0xb5713e, .92, True, 2)
    pole(k, 13, (-1.15, 0, -1.55), 3.1, .5, .95); pole(k, 13, (1.15, 0, -1.55), 3.1, .5, .95); [flam(k, 13, (g * 1.22, 0, 1.32), .85) for g in (1, -1)]; shz(k, (-.62, .82, -.28), .2, -.4, -.15); shz(k, (.62, .82, -.28), .2, .4, -.15); k.mark('spots', (0, 0, 2.15), PI)
# ---------- Zulu: Bauten ----------
def z_barracks(k, l):                                                   # Regimentslager: Hüttenreihe, Übungsplatz, Schildständer, Trommeln
    f = 13; base(k, f)
    if l: sockz(k, (0, 0, -1.2), 1.02, .3, 14, 1); huet(k, (0, .31, -1.2), .9, 1.6, 0, 12, 5, 2, True, True, True); horns(k, (0, 1.95, -1.2), 1.3); [huet(k, (g * 1.6, 0, -1.4), .62, 1.0, -g * .25, 10, 4, 1, True, False) for g in (1, -1)]
    else: [huet(k, (x, 0, -1.4), .68, 1.08 + .12 * (x == 0), -x * .15, 11, 4, 1, True, False) for x in (-1.45, 0, 1.45)]
    zaun(k, [(-2.12, -1.6), (-2.12, .0)], .5, .2, .045); zaun(k, [(2.12, .0), (2.12, -1.6)], .5, .2, .045); top(k, 0xb9764c, -1.15, .2, 1.15, 1.65, .055); [puppe(k, f, (x, 0, z), r) for x, z, r in ((-.7, .8, .25), (.65, 1.05, -.3), (0, .48, 0))[:2 + l]]
    schildw(k, (-1.8, 0, .85), PI / 2 - .35, 3 + l, 1.2 + .2 * l); schildw(k, (1.8, 0, .85), -PI / 2 + .35, 3 + l, 1.2 + .2 * l); [shz(k, (-.6 + i * .4, .3, 1.98), .19, 0, -.2, True, i % 2) for i in range(4)]; [pole(k, f, (g * 1.5, 0, 2.02), 1.8 + .2 * l, .46, .92) for g in (1, -1)]; flam(k, f, (-1.15, 0, -.2), .9); tromm(k, (1.2, 0, -.15), 1.1); l and tromm(k, (.82, 0, -.0), .8); speerb(k, (-1.85, 0, 1.66)); speerb(k, (1.85, 0, 1.66)); k.mark('spots', (0, .05, 1.0), PI)
def z_range(k, l):
    f = 13; base(k, f); l and sockz(k, (-1.2, 0, -1.35), .86, .24, 12, 1); huet(k, (-1.2, .25 * l, -1.35), .76, 1.2 + .1 * l, .1, 11, 5 if l else 4, 1 + l, True, bool(l), bool(l)); schatten(k, (1.05, 0, -1.45), 1.7, .95, .88 + .1 * l); bowrack(k, (.75, 0, -1.4), 0, 4); speerb(k, (1.5, 0, -1.35), 0, 6)
    n = 4 if l else 3; [ziel(k, f, (-1.5 + 3.0 * i / (n - 1), 0, -.1 + (i % 2) * .12), .1 * (n / 2 - .5 - i), 1.15) for i in range(n)]; zaun(k, [(-1.5, 2.08), (1.5, 2.08)], .3, .2, .04)
    for i in range(n): x = -1.5 + 3.0 * i / (n - 1); k.rod(BARK, (x - .28, .035, 1.42), (x + .28, .035, 1.42), .04, 5); top(k, T, x - .24, 1.5, x + .24, 1.62, .05); k.cyl(LEA, (x + .42, 0, 1.45), .055, .26, 5, 1.1); [k.rod(WOOD2, (x + .42 + u, .1, 1.45), (x + .42 + u * 2, .6, 1.43), .012, 3) for u in (-.03, .03)]
    [k.rod(WOOD2, (x, .03, z), (x + .12, .5, z + .34), .014, 3) for x, z in ((-.55, .55), (.75, .4), (-1.0, .5))]; [pole(k, f, (g * 2.02, 0, 1.95), 1.8 + .15 * l, .46, .92) for g in (1, -1)]; aloe(k, (2.0, 0, .55), .7, n=6); pot13(k, (-2.0, 0, -.35), 1.2); k.mark('spots', (0, 0, 1.65), PI)
def z_stable(k, l):
    f = 13; base(k, f); h = .95; schatten(k, (0 if not l else .35, 0, -1.4), 3.5 if not l else 2.9, 1.15, h); w = 3.5 if not l else 2.9; cx = 0 if not l else .35; m = 4 if not l else 3
    [ross(k, (cx - w / 2 + w * (i + .5) / m, 0, -1.35), 0, (0x8a5a34, 0xd9cdb8, 0x5a3826, 0xb98a5a)[i], 1.05, False) for i in range(m)]; [k.box(WOOD2, (cx - w / 2 + w * (i + .5) / m, .3, -.82), (w / m - .1, .06, .05), b=0) for i in range(m)]; [k.rod(BARK, (cx - w / 2 + w * i / m, 0, -.84), (cx - w / 2 + w * i / m, .9, -.84), .045, 5) for i in range(1, m)]; top(k, STRAW, cx - w / 2, -1.95, cx + w / 2, -.85, .05)
    if l: sockz(k, (-1.6, 0, -1.4), .66, .22, 10, 1); huet(k, (-1.6, .23, -1.4), .57, 1.0, .1, 10, 4, 2, True, False, True)
    fe = (lambda P: tmauer(k, P, .36, .2, 2)) if l else (lambda P: zaun(k, P, .5, .18, .045)); R = 2.05; fe(kreis(0, .2, 1.95, 1.5, .42, 5)); fe(kreis(0, .2, 1.95, -.42, -1.5, 5)); ross(k, (-.85, 0, .7), 1.1, 0xc98a4a, 1.15); ross(k, (.6, 0, 1.15), -2.1, 0xeee4d2, 1.12); rind(k, (.95, 0, .25), -1.2, 0xf1e8d8, 0x6a3a28, .95, True, 1); l and ross(k, (-.4, 0, 1.5), 2.5, 0x6a4028, 1.1, True, 0x2a1d16, True)
    k.box(WOOD, (1.5, 0, .9), (.34, .24, .85), (0, .2, 0), b=0); top(k, BLAU, 1.4, .6, 1.6, 1.2, .25); haystack(k, (-1.5, 0, 1.15), .62); [pole(k, f, (g * .85, 0, 2.1), 1.75 + .15 * l, .42, .85) for g in (1, -1)]; aloe(k, (1.95, 0, -.5), .7, n=6); pot13(k, (-2.0, 0, -.45), 1.15); k.mark('spots', (0, 0, .5), PI)
def standz(k, p, ry=0, goods=0):
    """Marktplatz unter Grasdach mit Matte und Waren"""
    with k.at(p, ry):
        schatten(k, (0, 0, -.1), .95, .62, .8, 0, True, True); blk(k, WOOD2, (0, .12, .12), (1.05, .05, .5)); [blk(k, WOOD, (g * .42, 0, .12), (.07, .12, .42)) for g in (1, -1)]; top(k, T, -.5, .2, .5, .34, .176)
        if goods == 0: [pot13(k, (-.36 + i * .24, .17, .06 + (i % 2) * .12), .95) for i in range(4)]
        elif goods == 1: [kob(k, (-.34 + i * .34, .17, .1), .9, c) for i, c in enumerate((0xe8c060, 0xc8502c, 0x8fae4a))]
        elif goods == 2: [beads(k, (-.3 + i * .3, .2, .3), .24, .2, 3, cs, .0) for i, cs in enumerate(((0, 1, 2), (4, 2, 1), (0, 3, 2)))]; [k.cyl([T, PEA[1], PEA[4]][i], (-.3 + i * .3, .17, .08), .1, .07, 8, m=mt([T, 0, 0][i])) for i in range(3)]
        else: mais(k, (-.22, .17, .12), 8); [bud(k, 0xd98a2e, (x, .25, z), .09) for x, z in ((.15, .05), (.34, .12), (.24, .25))]
def z_market(k, l):
    f = 13; base(k, f)
    if l: sockz(k, (0, 0, -1.45), .82, .26, 12, 1); huet(k, (0, .27, -1.45), .72, 1.25, 0, 12, 4, 2, True, False, True); akazie(k, (1.5, 0, -1.4), 1.25); stelz(k, (-1.5, 0, -1.45), .46, .6, .55)
    else: schatten(k, (-.75, 0, -1.45), 2.1, 1.0, .95); [stash(k, f, (x, 0, -1.4), 3) for x in (-1.4, -.4)]; akazie(k, (1.35, 0, -1.4), 1.25)
    S = [(-1.42, .05, .3, 0), (1.42, .05, -.3, 1), (-.8, 1.4, .1, 2), (.85, 1.42, -.12, 3)]; [standz(k, (x, 0, z), r, g) for x, z, r, g in (S if l else S[:2] + [(0, 1.45, 0, 2)])]; flam(k, f, (0, 0, .25), .95); [pole(k, f, (g * 1.98, 0, 1.95), 1.85 + .15 * l) for g in (1, -1)]; kob(k, (-1.95, 0, .95), 1.3, 0xc8502c); pot13(k, (1.95, 0, .95), 1.4); tafel(k, (-.15, 0, -.5) if l else (.62, 0, -.85), .8, .42, 0, True, .3) if not l else None; k.mark('spots', (.1, 0, .85), PI)
def z_temple(k, l):                                                     # Haus der Heiler: Kuppelhütte, Heilschale, Kräutergestelle, Krankenlager
    f = 13; base(k, f)
    if l: sockz(k, (0, 0, -.95), 1.3, .4, 16, 2); sockz(k, (0, .4, -1.0), 1.1, .14, 14, 1); huet(k, (0, .55, -1.0), .98, 1.8, 0, 14, 6, 2, True, True, True); horns(k, (0, 2.4, -1.0), 1.7); steps(k, (0, 0, .45), .8, 2, ZS2, 0, .15, .18); [zahn(k, (g * .95, .4, -.02), -g, .8) for g in (1, -1)]
    else: sockz(k, (0, 0, -1.0), 1.18, .2, 14, 1); huet(k, (0, .21, -1.0), 1.0, 1.65, 0, 14, 5, 2, True, True, True); k.cone(T, (0, 1.9, -1.0), .1, .42, 6, m='t')
    heils(k, f, (0, 0, 1.15), 1.3); [liege(k, f, (g * 1.72, 0, .35), g * .12) for g in (1, -1)]; trocken(k, f, (-1.05, 0, 1.25), .45, 1.0); trocken(k, f, (1.05, 0, 1.25), -.45, 1.0) if l else [pot13(k, (x, 0, z), q) for x, z, q in ((1.0, 1.1, 1.2), (1.25, 1.3, .95))]; [terrbed(k, (x, .0, 1.9), .95, .36, 'herb', 0, 3) for x in (-.95, .95)]; [aloe(k, (g * 1.75, 0, -.75), 1.05) for g in (1, -1)]; [pole(k, f, (g * 2.0, 0, 1.98), 1.8 + .2 * l, .44, .9) for g in (1, -1)]; flam(k, f, (-1.55, 0, -1.55), .85); k.mark('spots', (0, 0, .72), PI)
def z_tower(k, l):                                                      # Wachplattform; Stufe 1 auf rundem Steinsockel mit Signalfeuer
    f = 13; base(k, f, 2.85, 2.85, 10); h = 2.2 if l else 1.65
    if l: sockz(k, (0, 0, -.1), 1.08, .62, 10, 2); wacht(k, (0, .6, -.1), h - .6, 1.0, 0, True, 2, True, False); ladder(k, (1.12, .0, .1), (.6, h + .05, -.05), .26); flam(k, f, (-1.0, 0, 1.05), .9); horns(k, (0, h + 1.15, -.1), 1.2)
    else: wacht(k, (0, 0, -.1), h, 1.0)
    pole(k, f, (-1.2, 0, .9) if not l else (-1.25, 0, -.2), 1.5 + .1 * l, .38, .75); k.rod(BARK, (-.5, h, -.6), (-.5, h + 1.75, -.6), .03, 4); flag(k, (-.5, h + 1.6, -.6), .55, .34); tromm(k, (.95, 0, .95), .95); l or pot13(k, (1.15, 0, .6), .95); aloe(k, (-.95, 0, -1.05), .6, n=6); l and [shz(k, (x, .34, 1.02), .2, 0, -.15, True, 1) for x in (-.36, 0, .36)]; k.mark('spots', (0, h + .05, -.1), 0)
def balg(k, p, ry=0):
    """Blasebalg aus Fell mit Tonröhre"""
    with k.at(p, ry): [(k.blob(0x7a4a30, (g * .14, .1, 0), (.12, .11, .15), 0, .06), k.rod(BONE, (g * .14, .18, 0), (g * .14, .36, .02), .018, 3)) for g in (1, -1)]; k.rod(ZL, (0, .07, .1), (0, .07, .4), .045, 5)
def z_arms(k, l=0):                                                     # Speerschmiede: Lehmofen mit Blasebälgen, Steinamboss, Schildmacher
    f = 13; base(k, f, 2.88, 2.88, 10); schatten(k, (-.5, 0, -.82), 1.45, .85, .95); ofen(k, f, (.9, 0, -.72), 1.0); balg(k, (.4, 0, -.5), PI / 2); blk(k, ZS3, (.35, 0, .3), (.36, .24, .28), .2); blk(k, ZS2, (.35, .24, .3), (.3, .04, .22), .2); k.box(EMBER, (.35, .28, .3), (.2, .03, .045), (0, .5, 0), b=0, m='g'); speerb(k, (-.95, 0, -.8), 0, 5); table(k, (-.4, 0, -.75), .7, .34, .34); [k.add([(-.6 + i * .16, .36, -.85), (-.56 + i * .16, .36, -.75), (-.6 + i * .16, .36, -.58), (-.64 + i * .16, .36, -.75)], [(3, 2, 1, 0)], STL) for i in range(3)]; schildw(k, (-.55, 0, 1.05), .08, 4, 1.25); pole(k, f, (-1.3, 0, .3), 1.75, .42, .85); pot13(k, (1.05, 0, .55), 1.4); kob(k, (1.15, 0, 1.0), 1.1, 0x3a3a3a); k.mark('spots', (.15, 0, .65), .4)
def z_know(k, l=0):                                                     # Rat der Alten: Erzählkreis unter der Akazie, Perlentafeln, Hütte
    f = 13; base(k, f, 2.88, 2.88, 10); huet(k, (-.55, 0, -.8), .64, 1.05, .25, 11, 4, 2, True, False, True); akazie(k, (.8, 0, -.7), 1.1); tafel(k, (.35, 0, -.35), .78, .52, -.15, True, .36); flam(k, f, (0, 0, .62), .95); [hocker(k, (math.sin(a) * .62, 0, .62 + math.cos(a) * .55), a, c) for a, c in ((.9, WOOD), (2.1, 0x8a5a36), (4.2, 0x8a5a36), (5.4, WOOD))]; top(k, KR, -.28, 1.0, .28, 1.35, .08); top(k, T, -.28, 1.12, .28, 1.23, .086); tromm(k, (1.15, 0, .35), 1.0); pole(k, f, (-1.3, 0, 1.1), 1.7, .4, .82); aloe(k, (1.15, 0, 1.1), .6, n=6); pot13(k, (-1.1, 0, .35), 1.15); k.mark('spots', (0, 0, 1.2), PI)
def z_siege(k, l=0):
    f = 13; base(k, f); schatten(k, (-.3, 0, -1.4), 3.0, 1.15, 1.25); ofen(k, f, (1.65, 0, -1.35), 1.05); table(k, (-.5, 0, -1.35), 1.1, .42, .38); [k.rod(BARK, (-1.5 + i * .12, 0, -1.8), (-1.45 + i * .12, 1.0, -1.85), .035, 4) for i in range(4)]
    catapult_(k, (-.75, 0, .85), .35, 1.12); [shz(k, (-.75 + g * .62, .34, .85 - g * .22), .2, .35 + g * PI / 2, 0, True, 1) for g in (1, -1)]; [k.rock(mix(ZS, ZS2, k.R()), (-1.8 + (i % 3) * .25, (i // 3) * .18, 1.95 - (i // 3) * .06), .14, 8) for i in range(5)]; logs_(k, (1.75, 0, .35), 2, 3, 1.0, .11, PI / 2); chip(k, -.4, 1.0, .2, 1.4, 8); [wheel(k, (.55 + i * .12, .25, 1.75), .25, .15, -.15) for i in range(2)]
    for g in (1, -1): k.rod(BARK, (.85 + g * .28, 0, .1), (.85, .78, .1), .035, 4); k.rod(BARK, (.85 + g * .28, 0, .95), (.85, .78, .95), .035, 4)                  # Rammbock im Bau
    k.rod(WOOD, (.85, .8, .0), (.85, .8, 1.05), .035, 4); k.rod(0x7a5638, (.85, .42, -.15), (.85, .42, 1.1), .1, 7); k.rod(T, (.85, .42, .75), (.85, .42, .95), .112, 7, 1, 't'); [k.rod(ROPE, (.85, .78, z), (.85, .45, z), .014, 3) for z in (.15, .85)]; planks_(k, (1.6, 0, 1.9), 3, .42, .8, .1); [pole(k, f, (g * 2.0, 0, 2.0 if g < 0 else -.45), 2.0, .48, .95) for g in (1, -1)]; k.mark('spots', (.3, 0, 1.5), PI)
def z_castle(k, l=0):                                                   # Königsfeste: Steinring mit Palisade, vier Wachplattformen, große Hütte auf Terrasse
    f = 13; base(k, f, 5.8, 5.8, 16); Z = 2.4
    for q in range(4):
        with k.at((0, 0, 0), q * PI / 2):
            for a, b in (((-1.9, 1.9),) if q else ((-1.9, -.85), (.85, 1.9))):
                tmauer(k, [(a, Z), (b, Z)], .72, .5, 3, both=False); n = round((b - a) / .25); [pfo(k, (a + (b - a) * (i + .5) / n, .7, Z - .08), .72 * k.R(.9, 1.12), .08, None, (0, 0), True, 3) for i in range(n)]; k.rod(GR, (a, 1.08, Z - .08), (b, 1.08, Z - .08), .095, 4); m = max(1, round((b - a) / 1.2)); [shz(k, (a + (b - a) * (i + .5) / m, 1.05, Z + .05), .25, 0, 0, True, i % 2) for i in range(m)]
    for a in (1, -1):
        for b in (1, -1): sockz(k, (a * 2.18, 0, b * 2.22), .76, .95, 9, 3); wacht(k, (a * 2.18, .93, b * 2.22), 1.25, .76, PI if a > 0 else 0, True, 2, b > 0, False)
    torz(k, 0, Z + .05, 1.45, 1.85, 1.2); [zahn(k, (g * .72, 0, 2.85), -g, .8) for g in (1, -1)]
    sockz(k, (0, 0, -.5), 1.55, .55, 16, 2); huet(k, (0, .56, -.5), 1.35, 2.6, 0, 14, 6, 2, True, True, True); horns(k, (0, 3.15, -.5), 2.2); rev(k, [(.2, 3.15), (.13, 3.45), (.2, 3.55), (0, 3.95)], T, 8, None, 't'); steps(k, (0, 0, 1.15), .9, 3, ZS2, 0, .15, .175); pole(k, f, (-1.2, 0, -1.65), 5.1, .62, 1.2); pole(k, f, (1.2, 0, -1.65), 5.1, .62, 1.2); huet(k, (-1.55, 0, 1.15), .46, .74, .7, 8, 3, 1, True, False); tromm(k, (1.45, 0, 1.2), 1.2); flam(k, f, (.9, 0, 1.5), .95); flam(k, f, (-.9, 0, 1.65), .85); k.mark('spots', (0, 0, 2.95), PI)
def z_store(k, l=0):
    f = 13; base(k, f, 4.4, 2.88, 11); [stelz(k, (x, 0, z), r, h, H) for x, z, r, h, H in ((-1.4, -.55, .52, .72, .55), (0, -.62, .58, .82, .62), (1.4, -.55, .52, .72, .55))]; [kob(k, (x, 0, z), s, c, False) for x, z, s, c in ((-.75, .85, 1.35, 0xf0c044), (.55, .95, 1.3, 0xc8502c))]; [pot13(k, (x, 0, z), q) for x, z, q in ((1.05, .85, 1.45), (1.38, 1.05, 1.15))]; mais(k, (.05, .0, 1.0), 5, 1.3); [pole(k, f, (g * 2.0, 0, 1.18), 1.6, .42, .85) for g in (1, -1)]; k.mark('spots', (.2, 0, .6), PI)
def z_wood(k, l=0):
    f = 13; base(k, f, 4.4, 2.88, 11); schatten(k, (-1.05, 0, -.72), 1.9, 1.0, .95); [planks_(k, (-1.45 + i * .85, 0, -.72), 5 - 2 * i, .5, .85) for i in range(2)]; logs_(k, (1.2, 0, -.72), 3, 4, 1.35, .12, 0); [trestle(k, x, .55, .36, .5, 0) for x in (-.45, .45)]; logs_(k, (0, .36, .55), 1, 1, 1.45, .12); k.cyl(BARK, (1.35, 0, .7), .2, .28, 7, .92); disk(k, CUT, (1.35, .285, .7), .18, 7); k.rod(WOOD2, (1.33, .3, .7), (1.62, .62, .78), .022, 4); k.box(STEEL, (1.31, .27, .69), (.05, .16, .12), (0, .2, -.7), b=0); chip(k, -.7, 1.6, .25, 1.0, 12); [pfo(k, (-1.75 + i * .13, 0, .55 + (i % 2) * .05), .75, .055) for i in range(5)]; k.rod(T, (-1.82, .45, .58), (-1.16, .45, .58), .075, 4, 1, 't'); [hocker(k, (-1.25 + i * .42, 0, 1.05 + i * .06), .3) for i in range(2)]; kob(k, (.85, 0, 1.12), 1.1); [pole(k, f, (g * 2.0, 0, 1.18), 1.6, .42, .85) for g in (1, -1)]; k.mark('spots', (0, 0, 1.0), PI)
def z_stone(k, l=0):
    f = 13; base(k, f, 4.4, 2.88, 10); steinbruch(k, f); schatten(k, (1.4, 0, -.7), 1.2, .95, .92); [blk(k, mix(ZS, ZS2, k.R()), (x, y, z), (.36, .18, .26), r) for x, y, z, r in ((-1.25, 0, .95, .1), (-.85, 0, .9, -.08), (-1.05, .18, .92, .2), (-.35, 0, 1.05, .3), (1.2, 0, -.7, .2), (1.6, 0, -.6, -.2))]; cart(k, (1.2, 0, .75), .5, None); [k.rock(ZS2, (1.1 + i * .16, .3, .7 - i * .1), .12, 8) for i in range(3)]; [k.rod(WOOD2, (.1 + i * .16, .03, .72), (.22 + i * .16, .42, .52), .016, 4) for i in range(2)]; kob(k, (.2, 0, 1.05), 1.15, ZS2); aloe(k, (-2.0, 0, .35), .55, n=6); tmauer(k, [(.45, -.1), (.95, .05)], .3, .18, 2); [pole(k, f, (g * 2.0, 0, 1.18), 1.6, .42, .85) for g in (1, -1)]; k.mark('spots', (-.4, 0, .5), PI)
def z_harbor(k, l=0):                                                   # Flusshafen: Holzplattform, Einbäume, Reusen, Trockengestell
    f = 13; seewasser(k, f)
    with k.at((0, 0, -1.5)): base(k, f, 4.42, 2.95, 16)
    plankway(k, -2.2, .42, -.42, .62, .22, WOOD2, False); plankway(k, 1.5, 2.2, -.42, .62, .22, WOOD2, False); [k.rod(BARK, (x, -1.4, .52), (x, .2, .52), .07, 5) for x in (-2.1, -.9, .34, 2.12)]; jetty(k, -2.2, -1.42, .62, 2.98, 0, poles=2); jetty(k, 1.54, 2.2, .62, 2.98, 0, poles=2)
    sockz(k, (-1.2, 0, -1.9), .88, .24, 12, 1); huet(k, (-1.2, .25, -1.9), .78, 1.35, .15, 11, 4, 2, True, True, True); schatten(k, (-.95, .22, .05), 1.35, .62, .78); slipway(k, 1.05, -2.6, .95, .95, False); canoe(k, (1.05, .26, -1.35), 1.15, -PI / 2, 0x7a4a2c); canoe(k, (-1.0, -.4, 1.75), .85, -PI / 2 + .06, 0x8a5a34)
    netrack(k, (-1.98, .22, 1.6), PI / 2, .95, .66); [pot13(k, (x, .22, z), q) for x, z, q in ((1.72, .1, 1.2), (2.0, .25, .95))]; [k.cyl(G3, (1.75 + i * .22, .3, .75 + i * .12), .09, .3, 6, .55, (PI / 2, .3, 0)) for i in range(2)]
    with k.at((.02, 0, -1.6), .15): [k.rod(BARK, (g * .34, 0, 0), (g * .34, .95, 0), .03, 4) for g in (1, -1)]; [k.rod(BARK, (-.4, y, 0), (.4, y, 0), .022, 4) for y in (.5, .9)]; [k.add([(x - .035, y - .04, .02), (x, y - .22, .02), (x + .035, y - .04, .02), (x, y, .02)], [(0, 1, 2, 3), (3, 2, 1, 0)], 0xb9c2c4) for y in (.5, .9) for x in (-.26, -.13, 0, .13, .26)]
    aloe(k, (-2.0, 0, -.95), .7, n=6, fl=1); [pole(k, f, (x, 0, z), 1.8, .44, .88) for x, z in ((-.02, -.8), (2.06, -.82))]; [flam(k, f, (x, .22, 2.75), .7) for x in (1.87,)]; k.mark('spots', (-.6, .22, .3), 0)
# ---------- Zulu: Mauern und Tor ----------
def wall13_c(k):
    k.ao = .6; blk(k, ZS3, (0, 0, 0), (.62, .62, .62))
    for q in range(4):
        with k.at((0, 0, 0), q * PI / 2): [Q(k, mix(ZS, ZS2, k.R()), max(-.31, x - .145), j * .2 + .012, min(.31, x + .145), j * .2 + .19, .318) for j in range(3) for x in ((-.155, .155) if j % 2 == 0 else (0,))]
    blk(k, ZS2, (0, .6, 0), (.66, .07, .66)); [pfo(k, (math.cos(a) * .19, .6, math.sin(a) * .19), .52 + .06 * (i % 2), .085, None, (0, 0), True, 4) for i, a in enumerate([j / 7 * TAU for j in range(7)])]; rev(k, [(.285, .82), (.285, .96)], T, 8, None, 't'); rev(k, [(.29, .79), (.29, .82)], PEA[0], 8); k.cone(T, (0, 1.05, 0), .14, .3, 6, m='t')
def wall13_a(k, x0=0., w=.75):
    k.ao = .6
    with k.at((x0 + w / 2, 0, 0)):
        blk(k, ZS3, (0, 0, 0), (w, .48, .44)); blk(k, ZS2, (0, .46, 0), (w, .06, .5)); n = max(2, round(w / .15)); [pfo(k, (-w / 2 + w * (i + .5) / n, .5, 0), .42 + .07 * (i % 2), .078, None, (0, 0), True, 4) for i in range(n)]; k.rod(GR, (-w / 2, .62, 0), (w / 2, .62, 0), .095, 4)
        for g in (1, -1):
            with k.at((0, 0, 0), 0 if g > 0 else PI): m = max(1, round(w / .25)); [Q(k, mix(ZS, ZS2, k.R()), max(-w / 2, -w / 2 + w * (i + .5 * (j % 2)) / m + .01), j * .16 + .01, min(w / 2, -w / 2 + w * (i + 1 + .5 * (j % 2)) / m - .01), j * .16 + .15, .228) for j in range(3) for i in range(m)]; Q(k, T, -w / 2, .7, w / 2, .84, .085, jit=0); [k.add([(x - w / n * .5, .71, .09), (x + w / n * .5, .71, .09), (x, .83, .09)], [(0, 1, 2)], PEA[0], jit=0) for x in [-w / 2 + w * (i + .5) / n for i in range(0, n, 2)]]
def gates13(k):
    f = 13; base(k, f, 4.4, 1.4, 11); k.ao = .9
    for s in (1, -1):
        with k.at((s * 1.955, 0, 0)): wall13_a(k, -.295, .59)
    k.ao = .9
    for s in (1, -1):
        with k.at((s * 1.22, 0, 0)):
            blk(k, ZS3, (0, 0, 0), (.84, 1.2, 1.16))
            for q in range(4):
                W, D = (.42, .58) if q % 2 == 0 else (.58, .42)
                with k.at((0, 0, 0), q * PI / 2): [Q(k, mix(ZS, ZS2, k.R()), max(-W, -W + 2 * W * (i - .5 * (j % 2)) / 3 + .012), j * .24 + .012, min(W, -W + 2 * W * (i + 1 - .5 * (j % 2)) / 3 - .012), j * .24 + .225, D + k.R(.004, .016)) for j in range(5) for i in range(3 + j % 2)]
            blk(k, ZS2, (0, 1.18, 0), (.92, .08, 1.24)); [k.rod(BARK, (g * .32, 1.24, e * .46), (g * .32, 2.85, e * .4), .05, 5) for g in (1, -1) for e in (1, -1)]; k.box(WOOD2, (0, 2.0, 0), (.86, .09, 1.14), b=0)
            for g in (1, -1): [pfo(k, (-.35 + i * .14, 2.06, g * .52), .34 * k.R(.9, 1.1), .04, None, (0, 0), True, 4) for i in range(6)]; k.rod(GR, (-.42, 2.24, g * .52), (.42, 2.24, g * .52), .045, 4); shz(k, (0, 1.6, g * .56), .3, 0 if g > 0 else PI, 0, True, 1)
            dachz(k, (0, 2.78, 0), .62, .5, 9); k.rod(BARK, (0, 3.1, 0), (0, 3.7, 0), .03, 4); flag(k, (0, 3.64, 0), .5, .3)
    k.rod(BARK, (-.9, 1.62, .36), (.9, 1.62, .36), .09, 6); k.rod(BARK, (-.9, 1.62, -.36), (.9, 1.62, -.36), .09, 6); k.box(WOOD2, (0, 1.66, 0), (1.62, .08, .95), b=0); [k.rod(BARK, (g * .78, 0, z), (g * .78, 1.66, z), .075, 6) for g in (1, -1) for z in (.36, -.36)]
    for z in (1, -1):
        with k.at((0, 0, 0), 0 if z > 0 else PI): horns(k, (0, 1.72, .42), 1.9); [sheet2(k, [(u - .1, 1.56, .46), (u + .1, 1.56, .46), (u, 1.3, .46)], T if i % 2 == 0 else PEA[0], mt(T) if i % 2 == 0 else 'v') for i, u in enumerate((-.6, -.4, -.2, 0, .2, .4, .6))]
    with k.part('door', (0, 0, 0)):
        for i in range(10): x = -.675 + i * .15; k.rod(k.pick((0x8a6240, 0x9a7048, 0x7a5638)), (x, .04, 0), (x, 1.16 + .05 * (i % 2), 0), .07, 5)
        for z in (1, -1):
            with k.at((0, 0, 0), 0 if z > 0 else PI): [k.box(GR, (0, y, .07), (1.48, .06, .04), b=0) for y in (.2, 1.0)]; [shz(k, (g * .37, .6, .09), .27, 0, 0, True, 1) for g in (1, -1)]
# ---------- Karthager: Fußvolk und Kriegselefant ----------
K11, SW11 = 0xc9946a, 0x2a1c14
def leinen(k):
    """Leinenpanzer: weiß, Schulterklappen, Schuppenband, Purpursaum"""
    torso(k, 0xf2ead6, 'v', T, 't', KP, 1.04, trim=KG); k.box(BRONZE, (0, .3, .077), (.1, .035, .012), b=0); [k.box(0xf2ead6, (g * .075, .375, 0), (.05, .035, .15), b=0) for g in (1, -1)]; [Q(k, 0xf2ead6, x - .014, .118, x + .014, .205, .102, jit=0) for x in (-.06, 0, .06)]
def phelm(k, crest=True):
    """Bronzehelm mit nach vorn geneigter Spitze, Wangenklappen und Federbusch"""
    rev(k, [(.096, .553), (.092, .59), (.07, .63), (.03, .66)], BRONZE, 8); k.add([(math.sin(a) * .096, y, math.cos(a) * .096) for a in (PI * .62, PI * .87, PI * 1.13, PI * 1.38) for y in (.47, .553)], [(0, 2, 3, 1), (2, 4, 5, 3), (4, 6, 7, 5)], BRONZE); k.cone(BRONZE, (0, .645, .0), .035, .06, 5, (.35, 0, 0)); k.box(BRONZE, (0, .55, .08), (.15, .014, .05), (.2, 0, 0), b=0); [k.box(BRONZE, (g * .082, .46, .025), (.014, .095, .05), b=0) for g in (1, -1)]
    if crest: [sheet2(k, [(g * .006, .62, .07), (g * .006, .72, .03), (g * .006, .72, -.06), (g * .006, .6, -.13), (g * .006, .53, -.11), (g * .006, .63, -.03)][::g], T, 't') for g in (1,)]; k.add([(x, y, z) for y, z in ((.715, .03), (.715, -.06), (.6, -.13)) for x in (-.02, .02)], [(0, 1, 3, 2), (2, 3, 5, 4)], T, 't', jit=0)
def u_worker_f11(k):
    legs(k, K11, 0x8a5a36); torso(k, T, 't', T, 't', KP, 1., trim=CRE); Q(k, CRE, -.018, .25, .018, .4, .077, jit=0); head(k, K11, SW11, SW11); rev(k, [(.096, .56), (.09, .61), (.05, .655), (0, .665)], KR, 8); k.cyl(KG, (0, .556, 0), .098, .018, 8)
    hands(k, lambda k: (lambda H: (k.rod(WOOD2, (H[0], H[1] - .1, H[2] + .01), (H[0], H[1] + .17, H[2] + .03), .012, 4), k.box(BRONZE, (H[0], H[1] + .13, H[2] + .045), (.03, .05, .12), b=0)))(arm(k, 1, T, 't', K11, .45)), lambda k: (lambda H: amph(k, (H[0] - .03, H[1] - .08, H[2] + .07), .52))(arm(k, -1, T, 't', K11, .7)))
def u_spear_f11(k):
    legs(k, K11, 0x8a5a36, BRONZE); leinen(k); head(k, K11, SW11, SW11); phelm(k, True); cape(k, T, 't', .3)
    hands(k, lambda k: spearw(k, arm(k, 1, CRE, 'v', K11, .35), .98, -.28, BRONZE, pen=True), lambda k: (lambda H: shk(k, (-.045, H[1] + .005, H[2] + .04), .185, -.3))(arm(k, -1, CRE, 'v', K11, .7)))
def u_archer_f11(k):
    """Schütze mit Kapuzentuch, Purpurtunika und Reflexbogen"""
    legs(k, K11, 0x8a5a36); torso(k, 0x9a3f74, 'v', T, 't', KG, .98, trim=CRE); head(k, K11, SW11, SW11); rev(k, [(.097, .56), (.095, .6), (.06, .645), (0, .655)], T, 8, None, 't'); k.cyl(CRE, (0, .553, 0), .1, .024, 8); cape(k, T, 't', .24); quiver(k); k.box(LEA, (0, .3, .075), (.035, .2, .014), (0, 0, .7), b=0)
    hands(k, lambda k: bowR(k, CRE, 'v', K11), lambda k: bowL(k, CRE, 'v', K11, .27, WOOD, True, T))
def u_sword_f11(k):
    """Schwertkämpfer der Heiligen Schar: weißer Panzer, Falcata, Rundschild"""
    legs(k, K11, 0x8a5a36, BRONZE); leinen(k); head(k, K11, SW11, SW11); phelm(k, True); k.box(T, (0, .205, 0), (.22, .03, .17), b=0, m='t')
    def falc(k): H = arm(k, 1, CRE, 'v', K11, .5); x, y, z = H; k.box(BRONZE, (x, y - .035, z), (.022, .07, .03), b=0); P = [(y + .03, z - .012), (y + .03, z + .022), (y + .14, z + .03), (y + .23, z + .06), (y + .32, z + .035), (y + .37, z - .01), (y + .25, z - .012), (y + .14, z - .006)]; two(k, [(x, a, b) for a, b in P], [tuple(range(8))], 0xdfe6ea)
    hands(k, falc, lambda k: (lambda H: shk(k, (-.045, H[1] + .005, H[2] + .04), .175, -.4))(arm(k, -1, CRE, 'v', K11, .7)))
def kampf(k, p, ry=0, s=.62, helm=True, sk=K11, body=0xf2ead6, low=False):
    """Oberkörper eines Kämpfers im Turm"""
    with k.at(p, ry, s): k.cyl(body, (0, 0, 0), .1, .24, 6, 1.12); k.cyl(T, (0, .06, 0), .112, .07, 6, m='t'); k.ball(sk, (0, .34, 0), (.09, .1, .09), 0, 0, (0, .4, 0)); k.box(SW11, (0, .255, .04), (.09, .06, .07), b=0); [k.box(0x1c1512, (g * .035, .335, .078), (.02, .03, .012), b=0) for g in (1, -1)]; helm and rev(k, [(.108, .365), (.09, .43), (.0, .52)], BRONZE, 7); helm and k.add([(x, y, z) for y, z in ((.49, .07), (.6, .0), (.52, -.12), (.4, -.12)) for x in (0,)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0)
def u_f11(k):                                                           # Kriegselefant: Schulterhöhe 1,5; Teile leg0–leg3, head, trunk, armR, armL
    eleph(k, True); k.ao = .28; turmk(k, 1.5, -.14)
    with k.at((0, 1.6, .06)): kampf(k, (0, 0, 0), 0, .95)
    with k.at((0, 1.6, -.32)): kampf(k, (0, 0, 0), PI, .95); k.rod(WOOD2, (.16, .0, -.05), (.2, .78, -.1), .012, 3); k.cone(BRONZE, (.2, .77, -.1), .03, .13, 4); shk(k, (-.13, .13, -.12), .12, PI, 0, False)
    with k.at((0, 1.47, .5)): k.cyl(T, (0, 0, 0), .085, .2, 6, 1.1, m='t'); k.ball(K11, (0, .285, .01), (.08, .09, .08), 0, 0, (0, .4, 0)); rev(k, [(.094, .31), (.08, .365), (0, .4)], CRE, 7); [k.box(0x1c1512, (g * .03, .285, .08), (.018, .026, .012), b=0) for g in (1, -1)]; [k.rod(K11, (g * .08, .17, .0), (g * .1, .06, .12), .026, 3) for g in (1, -1)]; [k.rod(K11, (g * .07, .02, .03), (g * .22, -.16, .16), .036, 4) for g in (1, -1)]; k.rod(WOOD2, (.1, .0, .1), (.13, .34, .26), .011, 3); k.cone(BRONZE, (.13, .33, .255), .022, .07, 3)
    def wurf(k): k.rod(CRE, (0, 0, 0), (.04, .02, .1), .034, 4); k.rod(K11, (.04, .02, .1), (.05, .1, .17), .03, 4); k.rod(WOOD2, (.05, .04, -.24), (.05, .16, .56), .012, 3); k.cone(BRONZE, (.05, .158, .55), .03, .13, 4, (PI / 2 - .15, 0, 0))
    def deck(k): k.rod(K11, (0, 0, 0), (-.05, .05, .11), .034, 4); shk(k, (-.05, .07, .12), .125, -.3, 0, False)
    with k.part('armR', (.115, 1.6 + .2, .06)): wurf(k)
    with k.part('armL', (-.115, 1.6 + .2, .06)): deck(k)
# ---------- Zulu: Fußvolk ----------
K13, SW13 = 0x8a5a3d, 0x1d1512
def ring_(k, p, r, c=PEA[0], h=.03, n=6, m=None): k.cyl(c, p, r, h, n, 1.12, m=m or mt(c), jit=.02)
def beine13(k):
    """Bloße Beine mit Fellquasten unter dem Knie"""
    for i, g in ((0, 1), (1, -1)):
        with k.part(f'leg{i}', (g * .052, HIP, 0)): k.rod(K13, (0, .01, 0), (0, -.1, 0), .042, 6, .82, jit=0); k.rod(K13, (0, -.1, 0), (0, -.175, .0), .034, 6, .85, jit=0); k.box(K13, (0, -.19, .018), (.05, .03, .1), b=0); rev(k, [(.056, -.165), (.036, -.088)], PEA[0], 7, jit=.03); k.cyl(T, (0, -.094, 0), .04, .018, 6, m='t')
def rumpf13(k, bel=True, fell=0x8a5a34, spots=True):
    """Oberkörper mit Fellschürze, Perlengurt und Halsband"""
    k.box(K13, (0, .2, 0), (.172, .2, .112), b=.02); k.box(K13, (0, .33, 0), (.2, .07, .118), b=.02); k.cyl(K13, (0, .39, 0), .042, .045, 6)
    n = 10
    for i in range(n): a0, a1 = (i + .04) / n * TAU, (i + .96) / n * TAU; f = math.cos((i + .5) / n * TAU); L = .105 if abs(f) < .5 else .135; c = T if i in (0, 9) else (mix(fell, 0x5a3a24, k.R()) if i % 2 else mix(fell, 0xe0c08a, .45)); q = lambda a, r_, y: (math.sin(a) * r_, y, math.cos(a) * r_ * .72); two(k, [q(a0, .1, .215), q(a1, .1, .215), q(a1 - .05, .128, .215 - L), q((a0 + a1) / 2, .132, .2 - L), q(a0 + .05, .128, .215 - L)], [(4, 3, 2, 1, 0)], c, mt(c))
    k.box(PEA[0], (0, .2, 0), (.19, .026, .13), b=0); [Q(k, PEA[1], x - .012, .202, x + .012, .224, .067, jit=0) for x in (-.06, 0, .06)]
    k.cyl(T, (0, .385, 0), .062, .022, 8, .9, m='t'); bel and [k.cone(0xf1e7cf, (math.sin(a) * .07, .385, .03 + math.cos(a) * .045), .014, -.045, 3) for a in (-.8, -.4, 0, .4, .8)]
def kopf13(k, kind='warrior'):
    """Kopf mit kurzem Haar, Stirnband in Spielerfarbe; 'ring' = poliertes Kopfring-Abzeichen"""
    head(k, K13, SW13, None, hairs=False); rev(k, [(.087, .548), (.08, .585), (.05, .618), (0, .628)], SW13, 8)
    if kind == 'ring': rev(k, [(.06, .6), (.066, .62), (.045, .632)], 0xb98a4a, 8)
    else: rev(k, [(.093, .556), (.09, .588)], T, 8, None, 't'); rev(k, [(.094, .552), (.0945, .56)], PEA[0], 8)
def arm13(k, g, bend=.5, tuft_=True):
    H = arm(k, g, K13, 'v', K13, bend)
    if tuft_: rev(k, [(.054, -.125), (.04, -.065)], PEA[0], 6, p=(g * .012, 0, .004), jit=.03)
    return H
def feder13(k, n=3):
    """Federschmuck: Straußen- und Kranichfedern am Stirnband"""
    for i in range(n): x = (i - (n - 1) / 2) * .045; H = .2 if x == 0 else .15; two(k, [(x * .6, .58, -.05), (x * 1.2 - .024, .58 + H * .6, -.07), (x * 1.7, .58 + H, -.1), (x * 1.2 + .024, .58 + H * .6, -.07)], [(0, 1, 2, 3)], (0xf7f2e6, 0x2c3a56, 0xf7f2e6)[i % 3])
    [k.blob(0x6a4a30, (g * .088, .5, -.01), (.035, .07, .045), 0, .06) for g in (1, -1)]
def speer13(k, H, L=.62, blade=.2):
    """Kurzer Stoßspeer mit breitem Blatt"""
    x, y, z = H; k.rod(WOOD2, (x, y - .17, z - .05), (x, y + L - .32, z + .07), .013, 4); d = (x, y + L - .33, z + .07); two(k, [(d[0], d[1], d[2]), (d[0] + .03, d[1] + blade * .45, d[2] + blade * .1), (d[0], d[1] + blade, d[2] + blade * .3), (d[0] - .03, d[1] + blade * .45, d[2] + blade * .1)], [(0, 1, 2, 3)], 0xe2e8ec); k.cyl(T, (x, y + L - .36, z + .06), .019, .035, 5, m='t')
def schild13(k, H, r=.17, dy=.0): shz(k, (-.05, H[1] + dy, H[2] + .045), r, -.28, 0, True, 0, True)
def u_worker_f13(k):
    beine13(k); rumpf13(k, False, 0xa8764a); kopf13(k, 'ring'); Q(k, T, -.06, .1, .06, .2, .098, jit=0); hands(k, lambda k: (lambda H: (k.rod(WOOD2, (H[0], H[1] - .12, H[2] - .02), (H[0], H[1] + .2, H[2] + .05), .013, 4), k.box(STL, (H[0], H[1] + .17, H[2] + .09), (.07, .02, .13), (.35, 0, 0), b=0)))(arm13(k, 1, .5, False)), lambda k: (lambda H: kob(k, (H[0] - .05, H[1] - .04, H[2] + .06), .52, 0xf0c044))(arm13(k, -1, .75, False)))
def u_spear_f13(k):
    beine13(k); rumpf13(k, True, 0x6a4a34); kopf13(k); feder13(k, 1)
    hands(k, lambda k: spearw(k, arm13(k, 1, .35), .95, -.28, STL), lambda k: schild13(k, arm13(k, -1, .7), .155, .02))
def u_archer_f13(k):
    """Jäger mit Langbogen, Fellüberwurf und Köcher"""
    beine13(k); rumpf13(k, True, 0xb98a52); kopf13(k); feder13(k, 1); quiver(k); two(k, [(-.1, .4, .062), (.0, .4, .07), (.105, .22, .075), (.07, .2, .075)], [(0, 3, 2, 1)], T, 't'); two(k, [(-.1, .4, -.07), (.0, .4, -.07), (.105, .22, -.072), (.07, .2, -.072)], [(0, 1, 2, 3)], T, 't')
    hands(k, lambda k: bowR(k, K13, 'v', K13), lambda k: bowL(k, K13, 'v', K13, .3, WOOD2, False, T))
def u_sword_f13(k):
    """Krieger mit Wurfkeule und kurzem Schild"""
    beine13(k); rumpf13(k, True, 0x4a3226); kopf13(k); feder13(k, 2)
    def keule(k): H = arm13(k, 1, .5); x, y, z = H; k.rod(WOOD, (x, y - .08, z - .02), (x, y + .26, z + .06), .014, 5, 1.2); k.ball(WOOD, (x, y + .28, z + .064), .052, 0, 0); k.cyl(T, (x, y + .05, z + .008), .02, .05, 5, m='t')
    hands(k, keule, lambda k: schild13(k, arm13(k, -1, .7), .145, .02))
def u_f13(k):                                                           # Zulu-Krieger: kurzer Stoßspeer, großer Fellschild, Federschmuck
    beine13(k); rumpf13(k, True, 0xc08a4a); kopf13(k); feder13(k, 3); [k.add([(g * .095, .41, .05), (g * .12, .36, .0), (g * .095, .41, -.05), (g * .05, .425, 0)], [(0, 1, 2, 3), (3, 2, 1, 0)], PEA[0], jit=.04) for g in (1, -1)]
    hands(k, lambda k: speer13(k, arm13(k, 1, .55)), lambda k: schild13(k, arm13(k, -1, .72), .18, .05))
# ---------- Verzeichnis ----------
_mk = lambda fn, l: lambda k: fn(k, l)
_B = {'barracks': 2, 'range': 2, 'stable': 2, 'market': 2, 'temple': 2, 'tower': 2, 'arms': 1, 'know': 1, 'siege': 1, 'castle': 1, 'store': 1, 'wood': 1, 'stone': 1, 'harbor': 1}
_G = dict(globals())
ALL = {n: _G[n] for n in _G if re.match(r'(hall_\d|fhome|uniq)_1[13]', n)} | {f'n{f}_{a}_{l}': _mk(_G[f'{p}_{a}'], l) for f, p in ((11, 'b'), (13, 'z')) for a, n in _B.items() for l in range(n) if f'{p}_{a}' in _G}
ALL |= {f'n{f}_{a}': _G[b] for f in (11, 13) for a, b in (('walls_c', f'wall{f}_c'), ('walls_a', f'wall{f}_a'), ('gates', f'gates{f}')) if b in _G}
ALL |= {n: U(_G[n]) for n in _G if re.match(r'u_.*f1[13]$', n)}
