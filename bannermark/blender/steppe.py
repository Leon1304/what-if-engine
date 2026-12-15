# Volk 15: Mongolen. Runde Jurten aus weißem Filz mit Seilbändern, bemalten Türen und Dachkrone, Rossschweif-Standarten, Steinhügel mit Tüchern,
# Wagenjurten, Steppenpferde. Grundrisse aus drei.py, eigene Bauten (Ovoo, Tempel mit Stupas, Wachgerüst, Lehmburg, Flusslände, Ordu) hier.
# Dazu u_yurtcart: Karren mit zusammengepackter Jurte und Yak (Maße und Teile wie u_wagon). Muster frei erfunden.
import sys
from drei import *
import drei as D
from units import wheel as uwheel
F = 15
GND15 = 0xcbbf90
SAND, HOLZ, HOLZ2, HOLZ3 = 0xd2c196, 0x9a6a3e, 0xb5834e, 0x6a4628
FILZ, FILZ2, FILZ3 = 0xf6f1e6, 0xe8dfcc, 0xd8ccb2                                # Filz neu, alt, Schatten
ROT, ORANGE, TUERK, BLAU = 0xc0392b, 0xdf7a2a, 0x2f9fae, 0x2f62a8
SEIL = 0xa8865a
FELS, FELS2 = 0xa9a291, 0x878070; KRONE = 0xb7ae8c
PF = (0x8a5a34, 0xd8c8a8, 0x5a3a26, 0xb98a5a, 0x3a2a22, 0xe8e0d0)                    # Steppenpferde
def base(k, w=4.42, d=4.42, n=13): yard(k, w, d, GND15, n)
# ---------- Jurte ----------
def muster(k, r0, y0, r1, y1, n, c=FILZ, ph=0.):
    """Dreieckmuster auf einem Kegelband (zwischen Radius/Höhe r0, y0 und r1, y1)"""
    for i in range(n):
        a, b, m = ph + i / n * TAU, ph + (i + 1) / n * TAU, ph + (i + .5) / n * TAU; e = .012
        k.add([(math.sin(a) * (r0 + e), y0 + .005, math.cos(a) * (r0 + e)), (math.sin(b) * (r0 + e), y0 + .005, math.cos(b) * (r0 + e)), (math.sin(m) * (r1 + e), y1, math.cos(m) * (r1 + e))], [(0, 1, 2)], c, mt(c), jit=0)
def jurte(k, p, r=.8, h=None, rh=None, ry=0, reich=0, tuer=True, n=12, rauch=True):
    """Jurte: Filzwand mit Seilbändern, flaches Kegeldach mit Holzkrone und Ofenrohr, bemalte Tür vorn (+z).
    reich = Dachband in Spielerfarbe mit Dreieckmuster und goldener Krone; sonst Band in Türkis und Spielerfarbe-Saum an der Tür"""
    h = h or r * .6; rh = rh or r * .55
    with k.at(p, ry):
        rev(k, [(r * 1.03, 0), (r, .05), (r, h)], FILZ, n, FILZ2)
        [rev(k, [(r + .012, y), (r + .012, y + .035)], SEIL, n) for y in (h * .28, h * .72)]
        R = [(r * 1.09, h - .04), (r * .62, h + rh * .5), (r * .24, h + rh)]; rev(k, R, FILZ2, n, FILZ3)
        if reich: rev(k, [(r * 1.1, h - .035), (r * .88, h + rh * .25)], T, n, None, 't'); muster(k, r * 1.1, h - .035, r * .9, h + rh * .21, n * 2, 0xfdf8ec); rev(k, [(r * 1.11, h - .06), (r * 1.11, h - .02)], GOLD, n)
        else: rev(k, [(r * 1.1, h - .035), (r * .96, h + rh * .12)], TUERK, n)
        [k.rod(SEIL, (math.sin(a) * r * 1.06, h - .02, math.cos(a) * r * 1.06), (math.sin(a + .9) * r * .3, h + rh * .98, math.cos(a + .9) * r * .3), .012, 3) for a in (.4, 2.5, 4.6)]
        rev(k, [(r * .25, h + rh - .02), (r * .26, h + rh + .04), (r * .22, h + rh + .05)], HOLZ3, 8); k.add([(math.sin(i / 8 * TAU) * r * .22, h + rh + .045, math.cos(i / 8 * TAU) * r * .22) for i in range(8)], [tuple(range(8))[::-1]], FILZ3)
        with k.at((0, h + rh, 0)): fq(k, [(-r * .24, .05, r * .16), (r * .24, .05, r * .16), (r * .26, .13, -r * .26), (-r * .26, .13, -r * .26)], (0, 1, .4), FILZ3); ropeline(k, [(-r * .32, .14, -r * .32), (-r * .5, .0, -r * .6)], .008, SEIL); reich and k.cone(GOLD, (0, .14, -r * .05), .035, .14, 5)
        k.rod(IRON, (r * .1, h + rh - .1, -r * .08), (r * .1, h + rh + .32, -r * .08), .022, 5); rauch and k.mark('smoke', (r * .1, h + rh + .34, -r * .08))
        if tuer:
            dw, dh = min(.36, r * .44), min(.5, h * .92)
            with k.at((0, 0, r - .015)):
                k.box(HOLZ3, (0, 0, 0), (dw + .1, dh + .06, .07), b=0); k.box(ORANGE, (0, .02, .03), (dw, dh, .03), b=0); [k.box(c, (0, dh * y, .047), (dw * .8, .02, .01), b=0) for c, y in ((BLAU, .3), (BLAU, .72))]
                k.add([(0, dh * .4, .05), (dw * .2, dh * .51, .05), (0, dh * .62, .05), (-dw * .2, dh * .51, .05)], [(0, 1, 2, 3)], GOLD, jit=0); k.box(T if not reich else GOLD, (0, dh + .02, .04), (dw + .12, .05, .02), b=0, m=mt(T) if not reich else 'v')
                k.cyl(FILZ2, (-dw / 2 - .05, dh + .1, .05), .045, dw + .1, 6, 1, (0, 0, -PI / 2)); k.box(FELS, (0, 0, .14), (dw + .06, .04, .16), b=0)
    return h + rh
def zeltdach(k, p, w, d, h, c=FILZ2, band=T, ry=0):
    """Filzzelt mit Firststange (First entlang x), Spielerfarbe-Saum"""
    with k.at(p, ry):
        for s in (1, -1): fq(k, [(-w / 2, 0, s * d / 2), (w / 2, 0, s * d / 2), (w / 2, h, 0), (-w / 2, h, 0)], (0, d / 2, s * h), c, jit=.03); fq(k, [(-w / 2, .0, s * d / 2 * 1.01), (w / 2, .0, s * d / 2 * 1.01), (w / 2, .1, s * d / 2 * .9), (-w / 2, .1, s * d / 2 * .9)], (0, .2, s), band, mt(band), jit=0)
        for g in (1, -1): fq(k, [(g * w / 2, 0, -d / 2), (g * w / 2, 0, d / 2), (g * w / 2, h, 0)], (g, 0, 0), FILZ3)
        k.rod(HOLZ3, (-w / 2 - .06, h + .02, 0), (w / 2 + .06, h + .02, 0), .025, 4); [k.rod(HOLZ3, (g * (w / 2 + .03), 0, 0), (g * (w / 2 + .03), h + .1, 0), .022, 4) for g in (1, -1)]
def haus(k, l, p, w, d):
    x, y, z = p
    if w > d * 1.5: r = min(d * .47, w * .24); [jurte(k, (x + g * w / 4, y, z), r, reich=l and g < 0) for g in (1, -1)]; return r
    return jurte(k, p, min(w, d) * .46, reich=l)
def dach(k, l, p, w, d, h=1.0):
    """Filzbaldachin: flaches Satteldach aus Filzbahnen auf Stangen (First entlang x), Seile darüber, Saum in Spielerfarbe, hinten eine Filzwand"""
    rh = .2 + d * .12
    with k.at(p):
        [k.rod(HOLZ3, (g * (w / 2 - .05), 0, e * (d / 2 - .05)), (g * (w / 2 - .05), h, e * (d / 2 - .05)), .03, 4) for g in (1, -1) for e in (1, -1)]; [k.rod(HOLZ3, (g * (w / 2 - .05), 0, 0), (g * (w / 2 - .05), h + rh, 0), .03, 4) for g in (1, -1)]
        n = max(2, round(w / .55))
        for s in (1, -1):
            for i in range(n): x0, x1 = -w / 2 - .04 + (w + .08) * i / n, -w / 2 - .04 + (w + .08) * (i + 1) / n; fq(k, [(x0, h, s * (d / 2 + .08)), (x1, h, s * (d / 2 + .08)), (x1, h + rh, 0), (x0, h + rh, 0)], (0, d, s * rh * 2), (0xd9ccb0, 0xc4b494)[(i + (s < 0)) % 2], jit=.03)
            q = lambda x, t, e=.008: (x, h + rh * t + e, s * (d / 2 + .08) * (1 - t)); fq(k, [q(-w / 2 - .04, 0), q(w / 2 + .04, 0), q(w / 2 + .04, .22), q(-w / 2 - .04, .22)], (0, d, s * rh * 2), T if s > 0 or l else TUERK, 't' if s > 0 or l else 'v', jit=0)
            [ropeline(k, [(x, h - .05, s * (d / 2 + .12)), (x, h + rh + .02, 0)], .008, SEIL) for x in (-w / 4, w / 4)]
        for g in (1, -1): fq(k, [(g * (w / 2 + .04), h, -d / 2 - .08), (g * (w / 2 + .04), h, d / 2 + .08), (g * (w / 2 + .04), h + rh, 0)], (g, 0, 0), FILZ3)
        fq(k, [(-w / 2, 0, -d / 2 + .02), (w / 2, 0, -d / 2 + .02), (w / 2, h, -d / 2 + .02), (-w / 2, h, -d / 2 + .02)], (0, 0, 1), FILZ3); k.box(BLAU, (0, h * .7, -d / 2 + .03), (w, .05, .01), b=0)
def zaun(k, P, h=.42): pen(k, P, HOLZ3, h)
def tug(k, p, h=1.9, c=0x1e1a18, n=1):
    """Rossschweif-Standarte: Stange, vergoldeter Dreizack, Ring mit Rosshaar"""
    x, y, z = p; k.rod(HOLZ3, p, (x, y + h, z), .04, 5, .8); k.cyl(GOLD, (x, y + h - .05, z), .1, .04, 8); k.cone(c, (x, y + h - .03, z), .12, -.42, 7)
    with k.at((x, y + h, z)): k.rod(GOLD, (0, 0, 0), (0, .34, 0), .02, 4); [k.tube(GOLD, [(0, .06, 0), (g * .1, .1, 0), (g * .1, .26, 0)], .014, 3) for g in (1, -1)]; [k.cone(GOLD, (g * .1, .25, 0), .022, .08, 4) for g in (1, -1, 0)]; k.cone(GOLD, (0, .33, 0), .025, .1, 4)
def fahne(k, p, h=1.8, w=.46, l=.9, ry=0):
    """Rossschweif-Standarte mit Banner in Spielerfarbe (Flammensaum)"""
    x, y, z = p; tug(k, p, h); hang(k, (x, y + h - .5, z + .07), w, l, ry, HOLZ3, 3)
    with k.at((x, y + h - .5 - l * .45, z + .1), ry): k.add([(0, .1, 0), (.07, 0, 0), (0, -.1, 0), (-.07, 0, 0)], [(0, 1, 2, 3)], GOLD, jit=0); k.add([(0, .05, .003), (.035, 0, .003), (0, -.05, .003), (-.035, 0, .003)], [(0, 1, 2, 3)], ROT, jit=0)
def licht(k, p, s=1.):
    """Feuerschale auf drei Beinen"""
    with k.at(p, 0, s): [k.rod(IRON, (math.cos(a) * .13, 0, math.sin(a) * .13), (math.cos(a) * .06, .45, math.sin(a) * .06), .014, 4) for a in (.3, 2.4, 4.5)]; lat(k, [(.05, .42), (.14, .5), (.15, .56)], IRON, 8, cap=EMBER); k.ball(EMBER, (0, .58, 0), .07, 0, .2, m='g'); k.mark('fire', (0, .6, 0))
def truhe(k, p, ry=0, s=1.):
    """Bemalte Truhe: orange mit blauem Rahmen und Goldknoten"""
    with k.at(p, ry, s): k.box(ORANGE, (0, 0, 0), (.36, .22, .22), b=0); k.box(BLAU, (0, .2, 0), (.38, .04, .24), b=0); [k.box(BLAU, (x, 0, .112), (.03, .2, .006), b=0) for x in (-.15, .15)]; k.add([(0, .07, .116), (.05, .11, .116), (0, .15, .116), (-.05, .11, .116)], [(0, 1, 2, 3)], GOLD, jit=0)
def rolle(k, p, ry=0, c=FILZ2, s=1.):
    with k.at(p, ry, s): k.cyl(c, (-.22, .1, 0), .1, .44, 7, 1, (0, 0, -PI / 2)); [k.cyl(SEIL, (x, .1, 0), .104, .03, 7, 1, (0, 0, -PI / 2)) for x in (-.12, .1)]
def vorrat(k, p, n=2, s=1.):
    with k.at(p, 0, s): truhe(k, (0, 0, 0), .2); n > 1 and rolle(k, (.15, 0, .3), .3); n > 2 and sack(k, (-.3, 0, .2), 0xd2b98a, .9); n > 2 and rolle(k, (.05, .2, .32), .5, 0xd8ccb2, .9)
def schild(k, p, r=.15, ry=0, rx=0):
    """Rundschild aus Weidengeflecht: Spiralringe um eine Mitte in Spielerfarbe"""
    with k.at(p, ry, 1, rx): k.cyl(0xb89868, (0, 0, -.015), r * 1.04, .03, 10, 1, (PI / 2, 0, 0)); [k.cyl(c, (0, 0, .015 + i * .003), r * q, .005, 10, 1, (PI / 2, 0, 0), m=mt(c)) for i, (c, q) in enumerate(((0xd0b080, .86), (T, .62), (0xd0b080, .36)))]; k.ball(IRON, (0, 0, .02), (r * .16, r * .16, r * .12), 0)
def ross(k, p, ry=0, i=0, s=1.): nag(k, p, ry, PF[i % len(PF)], s, True, 0x2a1d16, 'pony')
def bogen(k, p, ry=0, s=1., c=0x8a5a30):
    """Kompositbogen mit zurückgebogenen Enden"""
    with k.at(p, ry, s): k.tube(c, [(0, -.42, .02), (0, -.38, -.05), (0, -.2, -.1), (0, 0, -.06), (0, .2, -.1), (0, .38, -.05), (0, .42, .02)], .014, 4); k.rod(0xe8dcc0, (0, -.41, .02), (0, .41, .02), .004, 3); k.box(0x3a2a1c, (0, -.05, -.07), (.03, .1, .03), b=0)
def waffen(k, p, ry=0, n=4, kind='spear'):
    """Ständer: Lanzen mit Haken und Rosshaar, Bögen und Köcher"""
    w = n * .2
    with k.at(p, ry):
        [k.rod(HOLZ3, (g * w / 2, 0, 0), (g * w / 2, .62, 0), .03, 4) for g in (1, -1)]; k.rod(HOLZ3, (-w / 2 - .05, .58, 0), (w / 2 + .05, .58, 0), .025, 4)
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n
            if kind == 'bow' or i % 2: bogen(k, (x, .5, .05), PI / 2 * 0, .9)
            else: k.rod(HOLZ2, (x, .02, .07), (x, 1.12, -.02), .015, 4); k.cone(STEEL, (x, 1.1, -.024), .028, .2, 4); k.cone(0x1e1a18, (x, 1.02, -.02), .05, -.12, 5); k.tube(STEEL, [(x, .98, -.02), (x + .06, .96, -.02), (x + .06, 1.0, -.02)], .008, 3)
def ziel(k, p, ry=0, s=1.):
    """Bogenziel der Steppe: niedrige Wand aus Lederrollen, dahinter eine Filzscheibe"""
    with k.at(p, ry, s):
        [k.cyl((0xc0392b, 0xf0e6d0, T)[(i + j) % 3], (-.24 + i * .12 + .06 * j, .07 * j + .0, 0), .055, .07, 7, 1, (PI / 2, 0, 0), m=mt((0xc0392b, 0xf0e6d0, T)[(i + j) % 3])) for j in range(2) for i in range(5 - j)]
        [k.rod(HOLZ3, (g * .2, 0, -.15), (g * .2, .62, -.15), .02, 4) for g in (1, -1)]; k.cyl(FILZ2, (0, .42, -.15), .2, .04, 10, 1, (PI / 2, 0, 0)); [k.cyl(c, (0, .42, -.11 + i * .004), q, .005, 10, 1, (PI / 2, 0, 0), m=mt(c)) for i, (c, q) in enumerate(((T, .15), (ROT, .06)))]
def koecher(k, p):
    x, y, z = p; k.box(0x7a4a2a, p, (.12, .3, .07), (0, .2, .15), b=0); k.box(GOLD, (x, y + .18, z + .02), (.13, .03, .075), (0, .2, .15), b=0); [k.rod(HOLZ2, (x + a, y + .25, z), (x + a * 1.5, y + .45, z + .02), .006, 3) for a in (-.03, 0, .03)]
def stand(k, p, ry=0, i=0):
    """Händlerplatz: Teppich, Filzbaldachin auf zwei Stangen, Waren"""
    with k.at(p, ry):
        k.box((ROT, BLAU, ORANGE, 0x7a2a3a)[i % 4], (0, 0, .05), (1.0, .02, .7), b=0); k.box(T, (0, .005, .05), (.84, .02, .54), b=0, m='t'); [k.box(GOLD, (0, .01, .05 + e * .27), (.84, .02, .03), b=0) for e in (1, -1)]
        [k.rod(HOLZ3, (g * .5, 0, -.3), (g * .5, .85, -.3), .025, 4) for g in (1, -1)]; [k.rod(HOLZ3, (g * .5, 0, .3), (g * .5, .7, .3), .025, 4) for g in (1, -1)]; awn(k, (0, .85, -.34), 1.1, .7, .16, 4, FILZ, FILZ2, 0, 'v', 'v')
        if i % 4 == 0: [k.cyl(c, (-.3 + j * .2, .03, -.05), .05, .36, 7, 1, (PI / 2, 0, 0)) for j, c in enumerate((0xc0392b, 0x2f62a8, 0xe8c040, 0x3a8a5a))]
        elif i % 4 == 1: [k.box(0x5a3a22, (-.25 + j * .17, .03 + .06 * (j % 2), .0), (.14, .06, .2), b=0) for j in range(4)]; truhe(k, (.3, .03, -.15), -.3, .8)
        elif i % 4 == 2: [sack(k, (-.3 + j * .2, .02, .05), c, .8) for j, c in enumerate((0xf0ece0, 0xd2b98a, 0xc8a070, 0xe8e0c8))]
        else: [lat(k, [(.05, 0), (.09, .06), (.07, .16), (.04, .2)], c, 7, (-.25 + j * .17, .02, .05), cap=0x3a2a1c) for j, c in enumerate((0xd8d0c0, 0x2f62a8, 0xd8d0c0, 0x8a5a3a))]
def esse(k, p):
    """Schmiedeplatz: Steinring mit Glut, zwei Blasebälge aus Leder, Amboss auf Klotz"""
    with k.at(p): lat(k, [(.32, 0), (.3, .22), (.24, .26)], FELS2, 9, cap=0x2a1e16); k.box(EMBER, (0, .26, 0), (.3, .03, .3), (0, .4, 0), b=0, m='g'); [(k.blob(0x7a4a30, (g * .3, .1, -.3), (.12, .1, .15), 0, .06), k.rod(HOLZ2, (g * .3, .18, -.35), (g * .3, .34, -.4), .018, 3)) for g in (1, -1)]; k.mark('fire', (0, .3, 0)); k.mark('smoke', (0, .5, 0))
def wissen(k):
    """Gelehrtenplatz: niedrige Tische mit Schriftrollen, Sutrenkiste, Gebetsfahnen"""
    for x, z in ((.25, .75), (-.45, .95)): k.box(ORANGE, (x, 0, z), (.55, .22, .3), b=0); k.box(BLAU, (x, .22, z), (.6, .03, .34), b=0); [k.cyl(0xf2e6c8, (x - .18 + j * .12, .27, z), .025, .22, 5, 1, (PI / 2, 0, 0)) for j in range(3)]
    truhe(k, (.95, 0, .35), -.5); [k.rod(HOLZ3, (x, 0, 1.25), (x, 1.15, 1.25), .025, 4) for x in (-1.2, 1.1)]; P = [(-1.2 + 2.3 * t, 1.1 - .18 * math.sin(t * PI), 1.25) for t in [i / 8 for i in range(9)]]; ropeline(k, P, .006, SEIL)
    [fq(k, [(P[i][0] - .1, P[i][1] - .02, 1.255), (P[i][0] + .1, P[i][1] - .02, 1.255), (P[i][0] + .1, P[i][1] - .2, 1.255), (P[i][0] - .1, P[i][1] - .2, 1.255)], (0, 0, 1), (BLAU, 0xf6f1e6, ROT, 0x3a9a5a, 0xe8c040)[i % 5]) for i in range(1, 8)]
def karren(k, p, ry=0, load='kiste', s=1., c=HOLZ):
    """Steppenkarren mit zwei großen Rädern, Deichsel nach vorn (+z)"""
    with k.at(p, ry, s):
        k.box(c, (0, .3, -.05), (.62, .05, .9), b=0); [k.box(HOLZ3, (g * .3, .35, -.05), (.03, .12, .9), b=0) for g in (1, -1)]; [k.rod(HOLZ3, (g * .12, .32, .4), (g * .05, .16, 1.05), .02, 4) for g in (1, -1)]
        for g in (1, -1):
            with k.at((g * .36, .3, -.1)): k.cyl(HOLZ3, (0, -.0, 0), .3, .04, 10, 1, (0, 0, PI / 2), sq=1); k.cyl(HOLZ2, (-.005 * g, 0, 0), .24, .05, 10, 1, (0, 0, PI / 2)); k.cyl(HOLZ3, (-.03 * g, 0, 0), .06, .1, 6, 1, (0, 0, PI / 2))
        if load == 'kiste': truhe(k, (0, .35, -.25), 0, 1.3); truhe(k, (0, .35, .2), 0, 1.0); k.box(FILZ2, (0, .64, -.25), (.5, .05, .32), b=0)
        elif load == 'filz': [rolle(k, (0, .35 + .2 * (j // 2), -.3 + (j % 2) * .4), 0, (FILZ2, FILZ3)[j % 2], 1.2) for j in range(3)]
        elif load == 'jurte': k.box(0x9a6a3e, (0, .35, -.05), (.5, .25, .7), b=0); [k.rod(HOLZ2, (-.24 + i * .06, .62, -.42), (-.24 + i * .06, .62, .32), .012, 3) for i in range(9)]; jurte(k, (0, .62, -.05), .32, .18, .2, 0, 0, False, 10, False)
def speicher(k): karren(k, (-1.25, 0, -.4), .1, 'kiste'); karren(k, (-.1, 0, -.45), -.05, 'filz'); karren(k, (1.15, 0, -.4), .12, 'kiste'); [sack(k, (x, 0, z), 0xd8c8a0, 1.05) for x, z in ((.65, .75), (.9, .95), (1.2, .8))]; rolle(k, (-1.3, 0, .9), .3); truhe(k, (-.8, 0, .95), -.2)
D.K[F] = sys.modules[__name__]
# ---------- Kleinzeug ----------
def ovoo(k, p, s=1., pole=True):
    """Steinhügel mit Stange und Tüchern in Blau und Spielerfarbe"""
    with k.at(p, 0, s):
        [k.rock(mix(FELS, FELS2, k.R()), (math.cos(a) * r, y, math.sin(a) * r), (.16 - y * .2, .12, .16 - y * .2), 8) for y, r, m in ((0, .32, 8), (.13, .2, 6), (.25, .08, 3)) for a in [i / m * TAU + y * 5 for i in range(m)]]
        if pole: k.rod(HOLZ3, (0, .2, 0), (0, 1.3, 0), .03, 4); [k.tube(c, [(0, 1.15 - i * .12, 0), (.12 * math.cos(i * 2.1), .95 - i * .12, .12 * math.sin(i * 2.1)), (.22 * math.cos(i * 2.1), .7 - i * .1, .22 * math.sin(i * 2.1))], .025, 3, m=mt(c)) for i, c in enumerate((BLAU, T, 0x5aa0d8, T))]
def pfosten(k, p, h=.75):
    """Pferdepfosten mit blauem Tuch"""
    x, y, z = p; k.rod(HOLZ3, p, (x, y + h, z), .035, 5, .8); k.cone(HOLZ2, (x, y + h, z), .036, .08, 5); k.tube(BLAU, [(x, y + h * .8, z), (x + .06, y + h * .7, z + .04), (x + .08, y + h * .5, z + .06)], .015, 3)
def leine(k, a, b, h=.6, n=3, i0=0):
    """Pferdeleine zwischen zwei Pfosten, Pferde daran"""
    pfosten(k, (a[0], 0, a[1]), h + .1); pfosten(k, (b[0], 0, b[1]), h + .1); ropeline(k, [(a[0], h, a[1]), ((a[0] + b[0]) / 2, h - .06, (a[1] + b[1]) / 2), (b[0], h, b[1])], .008, SEIL)
    for i in range(n): t = (i + .5) / n; ross(k, (a[0] + (b[0] - a[0]) * t, 0, a[1] + (b[1] - a[1]) * t + .3), PI + k.R(-.2, .2), i0 + i, .95)
def schaf(k, p, ry=0, c=0xece4d4):
    with k.at(p, ry): [k.rod(0x3a3430, (x, 0, z), (x, .14, z), .015, 4) for x in (.05, -.05) for z in (.08, -.08)]; k.blob(c, (0, .2, 0), (.1, .09, .15), 1, .12); k.blob(0x3a3430 if c != 0x3a3430 else 0xe8e0d0, (0, .24, .16), (.04, .045, .065), 0, 0)
def ziege(k, p, ry=0, c=0x8a7a6a): schaf(k, p, ry, c)
def gestell(k, p, ry=0, w=.9):
    """Trockengestell mit Fleischstreifen"""
    with k.at(p, ry): [k.rod(HOLZ3, (g * w / 2, 0, 0), (g * w / 2, .75, 0), .025, 4) for g in (1, -1)]; k.rod(HOLZ3, (-w / 2, .72, 0), (w / 2, .72, 0), .02, 4); [k.box((0x8a3a2a, 0xa04a32)[i % 2], (-w / 2 + .1 + i * (w - .2) / 5, .48, 0), (.05, .24, .015), b=0) for i in range(6)]
def kuh(k, p, ry=0, c=0x3a2a22, s=1., parts=False, z0=0.):
    """Yak: zottiges Fell bis fast zum Boden, Hörner, Joch-Decke in Spielerfarbe"""
    with k.at(p, ry, s):
        for i, (x, z) in enumerate(((.075, .2 + z0), (-.075, .2 + z0), (.075, -.18 + z0), (-.075, -.18 + z0))):
            with (k.part(f'leg{i}', (x, .26, z)) if parts else k.at((x, .26, z))): k.rod(tint(c, .85), (0, .02, 0), (0, -.24, 0), .036, 4, .8); k.box(0x1c1512, (0, -.26, .004), (.05, .04, .05), b=0)
        with k.at((0, 0, z0)):
            k.blob(c, (0, .38, 0), (.15, .15, .3), 1, .06); k.blob(c, (0, .47, .1), (.13, .1, .14), 0, .05); [k.add([(g * .15, .4, z), (g * .155, .2, z + .02), (g * .15, .2, z + .12), (g * .14, .4, z + .1)], [(0, 1, 2, 3)[::g]], tint(c, .9), jit=.05) for g in (1, -1) for z in (-.25, -.1, .05, .15)]
            k.rod(c, (0, .42, .22), (0, .38, .36), .08, 5, .8); k.blob(tint(c, 1.1), (0, .36, .42), (.06, .07, .09), 0, 0); [k.tube(0xe8dcc0, [(g * .05, .42, .38), (g * .13, .46, .38), (g * .14, .53, .35)], [.018, .014, .008], 4) for g in (1, -1)]
            k.box(T, (0, .5, .02), (.26, .03, .3), b=0, m='t'); [k.box(GOLD, (g * .13, .42, .02), (.01, .1, .3), b=0) for g in (1, -1)]
def wagenjurte(k, p, ry=0, s=1., zug=2):
    """Große Jurte des Khans auf einem Plattformwagen mit sechs Rädern, Yaks davor"""
    with k.at(p, ry, s):
        k.box(HOLZ3, (0, .38, -.3), (1.5, .08, 1.7), b=0); [k.box(HOLZ, (0, .46, -.3 + z), (1.5, .03, .26), b=0) for z in (-.6, -.3, 0, .3, .6)]
        for x in (-.82, .82):
            for z in (-.85, -.3, .25):
                with k.at((x, .32, z)): k.cyl(HOLZ3, (0, 0, 0), .3, .05, 12, 1, (0, 0, PI / 2)); k.cyl(HOLZ2, (-.006 * (x > 0) + .006 * (x < 0), 0, 0), .22, .06, 10, 1, (0, 0, PI / 2)); k.cyl(IRON, (0, 0, 0), .06, .12, 6, 1, (0, 0, PI / 2))
        jurte(k, (0, .49, -.35), .66, .45, .42, 0, 1); [k.rod(HOLZ3, (g * .1, .4, .5), (g * .08, .2, 1.4), .025, 4) for g in (1, -1)]
        for i in range(zug): kuh(k, ((i % 2 - .5) * .42, 0, 1.25 + (i // 2) * .7), 0, (0x3a2a22, 0x5a4434, 0xe8e0d0)[i % 3], .95)
# ---------- Haupthallen ----------
def hall_0(k):                                                          # Lager: große Jurte, zwei kleine, Kessel, Pferdeleine, Karren, Standarten
    yard(k, 5.8, 5.8, GND15); jurte(k, (0, 0, -.55), 1.2, .68, .62, 0, 0); jurte(k, (-1.95, 0, -1.55), .62); jurte(k, (1.95, 0, -1.55), .62, ry=-.3)
    kessel(k, (-.4, 0, 1.15), 1.4); [truhe(k, (x, 0, z), r) for x, z, r in ((.45, 1.0, .3), (-1.3, .45, -.5))]; rolle(k, (-1.05, 0, .85), .8); leine(k, (1.0, 1.95), (2.4, .6), .6, 2)
    karren(k, (-2.0, 0, .9), -.4, 'filz'); [fahne(k, (g * 1.1, 0, 2.3), 2.0, .46, .9) for g in (1, -1)]; ovoo(k, (2.1, 0, -.3), .7); k.mark('spots', (0, 0, 2.45), PI)
def hall_1(k):                                                          # Häuptlingslager: große Jurte mit Filzvorbau, vier Jurten, Zaun, Wagen, Herde
    yard(k, 5.85, 5.85, GND15); jurte(k, (0, 0, -.6), 1.3, .74, .68, 0, 1); dach(k, 0, (0, 0, 1.0), 1.1, .7, .82)
    for x, z, r in ((-2.05, -1.65, .58), (2.05, -1.65, .58), (-2.1, .1, .55), (2.1, .1, .55)): jurte(k, (x, 0, z), r, ry=-x * .15)
    zaun(k, [(-2.75, 1.2), (-2.75, 2.65), (-1.3, 2.65)]); zaun(k, [(1.3, 2.65), (2.75, 2.65), (2.75, 1.2)]); [fahne(k, (g * .95, 0, 2.3), 2.2, .5, 1.0) for g in (1, -1)]; [licht(k, (g * .75, 0, 1.6), .95) for g in (1, -1)]
    karren(k, (-1.85, 0, 1.6), .3, 'kiste'); ross(k, (1.6, 0, 1.55), -.5, 0, 1.0); ross(k, (2.1, 0, 1.9), .4, 3, .95); schaf(k, (-.9, 0, 2.3), .4); schaf(k, (-1.2, 0, 2.1), 1.4, 0x3a3430); tug(k, (0, 0, -2.4), 2.4, 0xf2ece0); k.mark('spots', (0, 0, 2.6), PI)
def hall_2(k):                                                          # Palastjurte des Khans auf Holzterrasse, Säulenvorbau, Torbogen, neun Standarten
    yard(k, 5.9, 5.9, GND15); k.box(HOLZ3, (0, 0, -.55), (4.3, .3, 3.3), b=0); [k.box(HOLZ2, (0, .3, -.55 + z * .33), (4.3, .02, .3), b=0) for z in range(-4, 5)]; k.box(ROT, (0, .1, 1.11), (4.3, .1, .02), b=0); steps(k, (0, 0, 1.25), 1.2, 2, HOLZ2, 0, .14, .15)
    jurte(k, (0, .32, -.75), 1.45, .85, .8, 0, 1)
    with k.at((0, .32, .75)):
        [k.cyl(ROT, (g * .55, 0, .1), .05, .95, 8) for g in (1, -1)]; [k.cyl(GOLD, (g * .55, .95, .1), .07, .06, 8) for g in (1, -1)]; k.box(BLAU, (0, 1.0, .0), (1.4, .1, .4), b=0); k.box(T, (0, 1.1, .0), (1.5, .14, .5), b=0, m='t'); [k.add([(x - .06, 1.1, .251), (x + .06, 1.1, .251), (x, 1.0, .251)], [(0, 1, 2)], GOLD, jit=0) for x in (-.6, -.3, 0, .3, .6)]
    for g in (1, -1): jurte(k, (g * 1.75, .32, -1.3), .62, ry=-g * .4, reich=1); jurte(k, (g * 2.15, 0, 1.05), .55, ry=-g * 1.2); licht(k, (g * .95, .32, .7), 1.0)
    with k.at((0, 0, 2.45)): [k.cyl(ROT, (g * .7, 0, 0), .06, 1.4, 8) for g in (1, -1)]; k.box(HOLZ3, (0, 1.35, 0), (1.8, .12, .2), b=0); k.box(BLAU, (0, 1.47, 0), (2.0, .1, .26), b=0); k.box(T, (0, 1.57, 0), (2.1, .06, .3), b=0, m='t'); k.box(GOLD, (0, 1.25, .11), (.5, .14, .01), b=0)
    for i in range(9): x = -2.4 + i * .6; tug(k, (x, 0, -2.55), 2.2 + .5 * (i == 4), 0xf2ece0)
    k.mark('spots', (0, 0, 2.8), PI)
# ---------- Wohnhäuser ----------
def home_0a(k):                                                         # kleine Jurte, Truhe, Kochstelle
    yard(k, 2.8, 2.8, GND15, 13); jurte(k, (0, 0, -.3), .72); kessel(k, (.85, 0, .85), .95); truhe(k, (-.85, 0, .85), .3); rolle(k, (-.4, 0, 1.05), -.2, FILZ3, .8)
def home_0b(k):                                                         # Filzzelt auf Stangen, Sattelbock, Kochfeuer
    yard(k, 2.8, 2.8, GND15, 13); zeltdach(k, (0, 0, -.25), 1.3, 1.25, .85, FILZ2, T, PI / 2); hearth(k, (.75, 0, .85), .7)
    k.box(HOLZ3, (-.8, .3, .9), (.5, .06, .14), b=0); [k.rod(HOLZ3, (-.8 + g * .2, 0, .9 + e * .05), (-.8 + g * .2, .3, .9), .02, 3) for g in (1, -1) for e in (1, -1)]; k.box(0x7a4a2a, (-.8, .36, .9), (.32, .1, .3), b=0); k.box(T, (-.8, .34, .9), (.4, .04, .32), b=0, m='t'); bogen(k, (-.1, .4, .95), .4, .8)
def home_0c(k):                                                         # Jurte mit Karren voller Filzrollen, Pferdepfosten
    yard(k, 2.8, 2.8, GND15, 13); jurte(k, (-.25, 0, -.3), .68); karren(k, (.95, 0, -.1), -.25, 'filz', .9); pfosten(k, (-.95, 0, .85)); ross(k, (-.55, 0, 1.05), 1.4, 1, .9)
def home_1a(k):                                                         # Jurte mit Holzzaun im Winkel, Kessel, Ziegen
    yard(k, 2.85, 2.85, GND15, 13); jurte(k, (-.15, 0, -.35), .85, reich=0); zaun(k, [(-1.35, .5), (-1.35, 1.3), (-.15, 1.3)]); kessel(k, (.75, 0, .75), 1.0); ziege(k, (-.95, 0, .85), .4); ziege(k, (-.65, 0, 1.05), 2.0, 0xe8e0d0); truhe(k, (.95, 0, -.2), -.6)
def home_1b(k):                                                         # zwei Jurten, Pferdepfosten
    yard(k, 2.85, 2.85, GND15, 13); jurte(k, (-.45, 0, -.45), .72); jurte(k, (.8, 0, -.65), .48, ry=-.5); pfosten(k, (.85, 0, .75)); ross(k, (.45, 0, .95), 1.6, 2, .9); rolle(k, (-.85, 0, .85), .2); vorrat(k, (.0, 0, .85), 1)
def home_1c(k):                                                         # Jurte, Schafpferch, Trockengestell
    yard(k, 2.85, 2.85, GND15, 13); jurte(k, (.25, 0, -.4), .8); zaun(k, [(-1.35, -.1), (-1.35, 1.25), (-.35, 1.25), (-.35, -.1)], .34); schaf(k, (-.9, 0, .3), .3); schaf(k, (-.75, 0, .8), 2.4); schaf(k, (-1.05, 0, .9), 1.0, 0x3a3430); gestell(k, (.6, 0, .9), 0, .8)
def home_2a(k):                                                         # reiche Jurte mit Spielerfarbe-Dachband, Holzkasten, Zaun, Standarte
    yard(k, 2.9, 2.9, GND15, 13); jurte(k, (0, 0, -.35), .95, reich=1); zaun(k, [(-1.4, .4), (-1.4, 1.35), (1.4, 1.35), (1.4, .4)]); tug(k, (1.15, 0, -1.15), 1.6); truhe(k, (-.85, 0, .85), .2); kessel(k, (.75, 0, .9), .95)
def home_2b(k):                                                         # Jurte und Blockhaus mit flachem Dach, Pferdepfosten
    yard(k, 2.9, 2.9, GND15, 13); jurte(k, (-.45, 0, -.35), .85, reich=1)
    with k.at((.85, 0, -.55)): [k.cyl(mix(HOLZ, HOLZ2, k.R()), (-.32, .06 + i * .1, 0), .05, .64, 5, 1, (0, 0, -PI / 2)) for i in range(6)]; [k.cyl(mix(HOLZ, HOLZ2, k.R()), (0, .06 + i * .1, -.36), .05, .72, 5, 1, (PI / 2, 0, 0)) for i in range(6)]; k.box(HOLZ3, (0, .64, 0), (.78, .06, .86), (.08, 0, 0), b=0); k.box(SOD if False else 0x8a9a5a, (0, .7, 0), (.72, .04, .8), (.08, 0, 0), b=0); k.box(ORANGE, (0, 0, .37), (.26, .45, .02), b=0); k.box(T, (0, .46, .37), (.34, .05, .03), b=0, m='t')
    pfosten(k, (.6, 0, .8)); ross(k, (.25, 0, 1.0), 1.5, 4, .9); truhe(k, (-1.0, 0, .85), .3)
def home_2c(k):                                                         # große und kleine Jurte, Filzgang dazwischen, Standarte, Karren
    yard(k, 2.9, 2.9, GND15, 13); jurte(k, (-.35, 0, -.45), .9, reich=1); jurte(k, (.95, 0, -.85), .45, ry=-.8)
    with k.at((.55, 0, -.55), -.5): k.box(FILZ2, (0, 0, 0), (.4, .34, .3), b=0); k.box(T, (0, .34, 0), (.42, .04, .32), b=0, m='t')
    karren(k, (.9, 0, .55), -.3, 'kiste', .85); tug(k, (-1.15, 0, .85), 1.7); ziege(k, (-.4, 0, 1.0), 1.0)
# ---------- Ordu ----------
def uniq(k):                                                            # Ordu: Prunkjurte auf dem Wagen, Yakgespann, Ring aus Standarten, Wachjurten, Feuer
    base(k); wagenjurte(k, (0, 0, -.55), 0, 1.0, 4)
    for i in range(7): a = PI * .62 + i / 6 * PI * .76; tug(k, (math.sin(a) * 1.95, 0, math.cos(a) * 1.95), 1.9, 0xf2ece0 if i % 2 else 0x1e1a18)
    for g in (1, -1): jurte(k, (g * 1.7, 0, .75), .45, ry=-g * 1.0); licht(k, (g * .95, 0, 1.75), 1.0); fahne(k, (g * 1.55, 0, 1.85), 1.9)
    k.mark('spots', (0, 0, 2.05), PI)
# ---------- eigene Bauten ----------
def stupa(k, p, s=1.):
    """Weiße Stupa: Stufensockel, Glockenkuppel, goldene Spitze mit Ringen"""
    with k.at(p, 0, s):
        [k.box(0xf4efe4, (0, i * .1, 0), (.62 - i * .1, .1, .62 - i * .1), b=0) for i in range(3)]; lat(k, [(.22, .3), (.25, .4), (.24, .55), (.15, .68), (.06, .72)], 0xf8f4ea, 10); k.box(0xf4efe4, (0, .72, 0), (.16, .08, .16), b=0)
        lat(k, [(.07, .8), (.05, 1.1), (.02, 1.18)], [GOLD, GOLD], 6); [k.cyl(GOLD, (0, .84 + i * .06, 0), .075 - i * .008, .02, 6) for i in range(4)]; k.cone(GOLD, (0, 1.17, 0), .03, .1, 5); k.box(T, (0, .35, .25), (.18, .14, .02), b=0, m='t')
def b_temple(k, l):                                                     # Stufe 0: großer Ovoo mit Gebetsfahnen und Opferstein; Stufe 1: Tempeljurte mit goldener Krone, zwei Stupas
    base(k)
    if l: jurte(k, (0, 0, -.85), 1.1, .7, .75, 0, 1); k.cone(GOLD, (0, 1.6, -.85), .12, .35, 6); [stupa(k, (g * 1.55, 0, -1.2), 1.1) for g in (1, -1)]
    else: ovoo(k, (0, 0, -1.0), 1.6); [ovoo(k, (g * 1.3, 0, -1.4), .7, False) for g in (1, -1)]
    k.box(FELS2, (0, 0, .5), (.8, .3, .45), b=.03); [k.box(c, (-.2 + i * .2, .3, .5), (.12, .05, .12), b=0) for i, c in enumerate((0xf0ece0, 0xe8c040, 0xc0392b))]; [licht(k, (g * .7, 0, .9), .9) for g in (1, -1)]
    for g in (1, -1): k.rod(HOLZ3, (g * 1.9, 0, -.3), (g * 1.9, 1.6, -.3), .03, 4)
    P = [(-1.9 + 3.8 * t, 1.55 - .3 * math.sin(t * PI), -.3) for t in [i / 10 for i in range(11)]]; ropeline(k, P, .006, SEIL); [fq(k, [(P[i][0] - .12, P[i][1] - .02, -.295), (P[i][0] + .12, P[i][1] - .02, -.295), (P[i][0] + .12, P[i][1] - .24, -.295), (P[i][0] - .12, P[i][1] - .24, -.295)], (0, 0, 1), (BLAU, 0xf6f1e6, ROT, 0x3a9a5a, 0xe8c040)[i % 5]) for i in range(1, 10)]
    [fahne(k, (g * 1.95, 0, 1.95), 1.9 + .2 * l) for g in (1, -1)]; k.mark('spots', (0, 0, 1.45), PI)
def b_tower(k, l):                                                      # Wachgerüst mit Filzdach und Trommel; Stufe 1 auf Lehmsockel mit Signalfeuer
    base(k, 2.85, 2.85, 10); h = 2.2 if l else 1.6; y0 = .5 if l else 0
    if l: k.box(0xc9a878, (0, 0, -.1), (1.35, .5, 1.35), b=.04); [k.box(0xb8966a, (0, y, -.1), (1.36, .03, 1.36), b=0) for y in (.15, .32)]
    with k.at((0, y0, -.1)):
        H = h - y0; [k.rod(HOLZ3, (g * .55, 0, e * .55), (g * .45, H, e * .45), .05, 5, .85) for g in (1, -1) for e in (1, -1)]; [k.beam(HOLZ2, (-.55, H * .2, e * .56), (.5, H * .7, e * .5), .04, .03) for e in (1, -1)]
        k.box(HOLZ2, (0, H - .05, 0), (1.15, .07, 1.15), b=0); [k.box(FILZ2, (0, H, g * .55), (1.1, .3, .04), b=0) for g in (1, -1)]; [k.box(FILZ2, (g * .55, H, 0), (.04, .3, 1.1), b=0) for g in (1, -1)]; [k.box(T, (0, H + .22, g * .57), (1.1, .06, .02), b=0, m='t') for g in (1, -1)]
        [k.rod(HOLZ3, (g * .5, H, e * .5), (g * .5, H + .65, e * .5), .025, 4) for g in (1, -1) for e in (1, -1)]; lat(k, [(.75, H + .6), (.2, H + .95), (.05, H + 1.0)], [FILZ2, FILZ3], 8, ph=PI / 8, cap=False); lat(k, [(.76, H + .58), (.6, H + .68)], T, 8, ph=PI / 8, cap=False); k.cone(GOLD, (0, H + .98, 0), .04, .15, 5)
        k.cyl(ROT, (.25, H + .02, .2), .12, .16, 8); k.cyl(FILZ, (.25, H + .18, .2), .12, .01, 8); ladder(k, (0, -y0, .9), (0, H, .55), .24)
    l and licht(k, (-.95, 0, 1.0), 1.0); fahne(k, (1.15, 0, .95), 1.5 + .2 * l, .38, .75); vorrat(k, (-1.0, 0, .9) if not l else (1.0, 0, -1.0), 2, .9); k.mark('spots', (0, h + .05, -.1), 0)
def lehm(k, a, b, h=.7, t=.4, top=True):
    """Stampflehmwand von a nach b (x, z), oben Pfähle und Tuchband"""
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
        k.box(0xc9a878, (0, 0, 0), (L + t * .5, h, t), b=0); [k.box(0xb8966a, (0, y, 0), (L + t * .5 + .01, .03, t + .01), b=0) for y in (h * .3, h * .62)]
        if top: n = max(2, round(L / .2)); [k.rod(mix(HOLZ, HOLZ3, k.R()), (-L / 2 + L * (i + .5) / n, h - .02, 0), (-L / 2 + L * (i + .5) / n, h + .36, 0), .05, 4, .5) for i in range(n)]; [k.box(T, (0, h + .05, g * (t / 2 + .005)), (L, .07, .01), b=0, m='t') for g in (1, -1)]
def b_castle(k, l=0):                                                   # Lehmburg: Stampflehmwälle mit Pfählen, Torbau, Ecktürme, Palastjurte, Wachjurten
    base(k, 5.8, 5.8, 16); Z = 2.45
    lehm(k, (-Z, -Z), (Z, -Z)); lehm(k, (-Z, -Z), (-Z, Z)); lehm(k, (Z, -Z), (Z, Z)); lehm(k, (-Z, Z), (-.7, Z)); lehm(k, (.7, Z), (Z, Z))
    for a in (1, -1):
        for b in (1, -1):
            with k.at((a * Z, 0, b * Z)): k.box(0xc9a878, (0, 0, 0), (.75, 1.0, .75), b=.03); [k.rod(HOLZ3, (g * .3, 1.0, e * .3), (g * .3, 1.5, e * .3), .03, 4) for g in (1, -1) for e in (1, -1)]; lat(k, [(.55, 1.45), (.12, 1.75)], FILZ2, 8, ph=PI / 8, cap=False); lat(k, [(.56, 1.43), (.45, 1.52)], T, 8, ph=PI / 8, cap=False)
    with k.at((0, 0, Z)):
        for g in (1, -1): k.box(0xc9a878, (g * .75, 0, 0), (.5, 1.25, .6), b=.03)
        k.box(HOLZ3, (0, 1.25, 0), (2.0, .12, .7), b=0); k.box(ROT, (0, 1.37, 0), (1.9, .5, .6), b=0); k.box(BLAU, (0, 1.87, 0), (2.1, .06, .8), b=0); lat(k, [(.9, 1.9), (.3, 2.25)], [T], 4, ph=PI / 4, cap=False, s=1.0); k.cone(GOLD, (0, 2.22, 0), .05, .2, 5)
        [k.box(c, (0, 0, .0), (1.0, 1.2, .1), b=0) for c in ()]; [tug(k, (g * .75, 1.25, .2), 1.3) for g in (1, -1)]
    jurte(k, (0, 0, -.5), 1.15, .7, .68, 0, 1)
    for x, z in ((-1.6, -1.5), (1.6, -1.5), (-1.6, .9), (1.6, .9)): jurte(k, (x, 0, z), .5, ry=-x * .2)
    [licht(k, (g * .8, 0, 1.35), 1.0) for g in (1, -1)]; karren(k, (-.85, 0, 1.75), .4, 'kiste'); ross(k, (.95, 0, 1.85), -.6, 2, 1.0); k.mark('spots', (0, 0, 2.95), PI)
def b_harbor(k, l=0):                                                   # Flusslände: Holzsteg, Flöße mit Segel, Lederboote, Jurte der Fährleute, Trockengestelle
    seewasser(k, F)
    with k.at((0, 0, -1.5)): base(k, 4.42, 2.95, 16)
    plankway(k, -2.2, .42, -.42, .62, .22, HOLZ2, False); plankway(k, 1.5, 2.2, -.42, .62, .22, HOLZ2, False); [k.rod(HOLZ3, (x, -1.4, .52), (x, .2, .52), .07, 5) for x in (-2.1, -.9, .34, 2.12)]; jetty(k, -2.2, -1.42, .62, 2.98, 0, poles=2); jetty(k, 1.54, 2.2, .62, 2.98, 0, poles=2)
    jurte(k, (-1.15, 0, -1.75), .8); slipway(k, 1.05, -2.6, .95, .95, False); floss(k, (1.05, .27, -1.4), 0); floss(k, (-.95, -.12, 1.8), .05, True)
    gestell(k, (1.85, .22, 1.6), PI / 2, .9); [sack(k, (x, .22, z), 0xd8c8a0, .9) for x, z in ((1.75, .15), (2.0, .3))]; truhe(k, (1.85, .22, -.15), PI / 2); [fahne(k, (x, 0, z), 1.8, .44, .88) for x, z in ((-.02, -.8), (2.06, -.82))]; licht(k, (1.87, .22, 2.75), .7); k.mark('spots', (-.6, .22, .3), 0)
def floss(k, p, ry=0, mast_=False):
    """Floß aus Stämmen, Ladung, kleines Filzsegel"""
    with k.at(p, ry):
        [k.cyl(mix(HOLZ, HOLZ2, k.R()), (-.3 + i * .12, 0, -.6), .06, 1.2, 6, 1, (PI / 2, 0, 0)) for i in range(6)]; [k.box(HOLZ3, (0, .05, z), (.75, .03, .06), b=0) for z in (-.45, .45)]; truhe(k, (0, .06, -.15), .2, .9); rolle(k, (0, .06, .25), 0, FILZ3, .8)
        if mast_: k.rod(HOLZ3, (0, .05, .05), (0, 1.0, .05), .02, 4); k.rod(HOLZ2, (-.3, .9, .08), (.3, .9, .08), .015, 3); [fq(k, [(-.28, .88, .09), (.28, .88, .09), (.26, .45, .14), (-.26, .45, .14)], (0, 0, e), T if e > 0 else FILZ2, 't' if e > 0 else 'v') for e in (1, -1)]
# ---------- Mauern und Tor ----------
def walls_c(k):
    k.ao = .6; k.box(0xc9a878, (0, 0, 0), (.6, .8, .6), b=.03); [k.box(0xb8966a, (0, y, 0), (.61, .03, .61), b=0) for y in (.25, .52)]; k.box(HOLZ3, (0, .8, 0), (.66, .06, .66), b=0); [k.rod(HOLZ3, (g * .22, .86, e * .22), (g * .22, 1.05, e * .22), .03, 4) for g in (1, -1) for e in (1, -1)]
    lat(k, [(.38, 1.02), (.08, 1.25)], [T], 8, ph=PI / 8, cap=False); k.cone(GOLD, (0, 1.22, 0), .03, .12, 5)
def walls_a(k, x0=0., w=.75):
    k.ao = .6
    with k.at((x0 + w / 2, 0, 0)):
        k.box(0xc9a878, (0, 0, 0), (w, .62, .42), b=0); [k.box(0xb8966a, (0, y, 0), (w + .005, .03, .43), b=0) for y in (.2, .42)]; n = max(2, round(w / .16)); [k.rod(mix(HOLZ, HOLZ3, k.R()), (-w / 2 + w * (i + .5) / n, .6, 0), (-w / 2 + w * (i + .5) / n, .92 + .04 * (i % 2), 0), .05, 4, .5) for i in range(n)]
        [k.box(T, (0, .66, g * .215), (w, .07, .01), b=0, m='t') for g in (1, -1)]
def gates(k):
    base(k, 4.4, 1.4, 11); k.ao = .9
    for s in (1, -1):
        with k.at((s * 1.955, 0, 0)): walls_a(k, -.295, .59)
    for s in (1, -1):
        with k.at((s * 1.22, 0, 0)):
            k.box(0xc9a878, (0, 0, 0), (.8, 1.3, 1.05), b=.04); [k.box(0xb8966a, (0, y, 0), (.81, .03, 1.06), b=0) for y in (.4, .85)]; k.box(HOLZ3, (0, 1.3, 0), (.9, .08, 1.15), b=0)
            [k.rod(HOLZ3, (g * .38, 1.38, e * .5), (g * .38, 1.85, e * .5), .03, 4) for g in (1, -1) for e in (1, -1)]; lat(k, [(.78, 1.8), (.15, 2.2)], [FILZ2], 8, ph=PI / 8, cap=False); lat(k, [(.8, 1.78), (.62, 1.9)], [T], 8, ph=PI / 8, cap=False); k.cone(GOLD, (0, 2.18, 0), .04, .15, 5); [schild(k, (0, .95, g * .54), .16, 0 if g > 0 else PI) for g in (1, -1)]
    for z in (.42, -.42): k.box(HOLZ3, (0, 1.4, z), (1.8, .14, .16), b=0); k.box(ROT, (0, 1.54, z), (1.7, .12, .14), b=0); k.box(T, (0, 1.66, z), (1.7, .05, .14), b=0, m='t')
    k.box(BLAU, (0, 1.6, .5), (.5, .2, .02), b=0); k.add([(0, 1.66, .515), (.08, 1.7, .515), (0, 1.74, .515), (-.08, 1.7, .515)], [(0, 1, 2, 3)], GOLD, jit=0)
    with k.part('door', (0, 0, 0)):
        for g in (1, -1):
            with k.at((g * .38, 0, 0)): k.box(ORANGE, (0, 0, 0), (.74, 1.3, .08), b=0); [k.box(BLAU, (0, y, .045), (.66, .05, .01), b=0) for y in (.15, .65, 1.15)]; [k.box(BLAU, (x, .15, .045), (.05, 1.0, .01), b=0) for x in (-.31, .31)]; k.add([(0, .55, .052), (.12, .7, .052), (0, .85, .052), (-.12, .7, .052)], [(0, 1, 2, 3)], GOLD, jit=0)
# ---------- Jurtenkarren (Einheit, Maße und Teile wie u_wagon) ----------
def u_yurtcart(k):                                                      # Yak vor einem Karren mit zusammengepackter Jurte: Gitterwände, Filzrollen, Dachstangen, Tür, Truhe
    k.ao = .25; kuh(k, (0, 0, .5), 0, 0x3a2a22, 1.0, True); [k.rod(HOLZ3, (g * .13, .32, .48), (g * .17, .32, -.16), .016, 4) for g in (1, -1)]; k.rod(HOLZ2, (-.16, .46, .62), (.16, .46, .62), .014, 4)
    BED = .32; k.box(HOLZ2, (0, .26, -.56), (.5, .06, .84), b=0); [k.box(HOLZ3, (s * .245, .29, -.56), (.03, .1, .84), b=0) for s in (1, -1)]
    [k.box(mix(HOLZ, HOLZ2, i * .3), (0, BED + i * .045, -.56), (.44, .04, .74), b=0) for i in range(2)]
    for i in range(3): k.cyl((FILZ, FILZ2, FILZ3)[i], (-.2, BED + .16 + (i == 2) * .17, -.8 + (i % 2) * .26 + (i == 2) * .13), .085, .4, 8, 1, (0, 0, -PI / 2)); [k.cyl(SEIL, (x, BED + .16 + (i == 2) * .17, -.8 + (i % 2) * .26 + (i == 2) * .13), .089, .025, 8, 1, (0, 0, -PI / 2)) for x in (-.12, .1)]
    with k.at((0, BED + .1, -.3), .0, 1, -.0):
        for i in range(7): k.rod(HOLZ2, (-.2 + i * .066, 0, -.12), (-.2 + i * .066 + .04, .3, .12), .008, 3); k.rod(HOLZ2, (-.2 + i * .066 + .04, 0, -.12), (-.2 + i * .066, .3, .12), .008, 3)
    [k.rod(ORANGE, (-.18 + i * .045, BED + .4, -.95), (-.18 + i * .045, BED + .42, -.2), .009, 3) for i in range(9)]; k.cyl(GOLD, (.12, BED + .1, -.12), .09, .05, 8)
    k.box(ORANGE, (.14, BED + .1, -.5), (.08, .32, .26), (0, 0, -.25), b=0); k.box(BLAU, (.14, BED + .1, -.5), (.09, .04, .27), (0, 0, -.25), b=0); truhe(k, (-.12, BED + .05, -.2), 0, .55)
    k.box(T, (0, BED + .28, -.56), (.52, .03, .1), b=0, m='t'); [k.box(T, (s * .26, BED - .02, -.56), (.01, .12, .1), b=0, m='t') for s in (1, -1)]
    k.rod(HOLZ3, (-.23, .4, -.16), (-.23, 1.0, -.16), .011, 4); k.cyl(GOLD, (-.23, .99, -.16), .03, .02, 6); k.cone(0x1e1a18, (-.23, 1.0, -.16), .04, -.14, 6)
    [uwheel(k, i, (s * .3, .25, -.56), .25, .05, 10) for i, s in enumerate((1, -1))]
D.K[F] = sys.modules[__name__]
ALL = D.alle(F, globals()) | {'u_yurtcart': u_yurtcart}
