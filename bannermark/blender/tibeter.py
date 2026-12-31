# Volk 66 Tibeter, frei nach der Geschichte: nach innen geneigte weiße Mauern aus Bruchstein, dunkelrotes Band unter dem flachen Dach, schwarze trapezförmige Fensterrahmen mit Stoffvolant, Brennholz auf der Brüstung,
# schwarze Zelte aus Yakhaar, Leinen mit einfarbigen bunten Tüchern, Wacholder, Gerste, zottige Yaks. Goldene Dachaufsätze nur an Haupthalle 2 und Klosterfestung. Keine Schrift, keine Götterbilder, keine Zeichen.
# Spielerfarbe in Fenstervolants, Türvorhängen, Wandtüchern, Dachbehängen und Fahnen; das Band ist ein tiefes Braunrot zwischen Weiß und Schwarz, damit es nie wie Spielerrot aussieht.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Volksbau Klosterfestung, alle Bauten, Mauern, Tor.
from contextlib import contextmanager
from imm import *
from nations import amb
from schlank import kiste, schlauch, stange, perle
from berber import pol, rau, seite
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
WE, WE2, WE3 = 0xf3ece0, 0xddd2c0, 0xfdf8ee                                # Kalkweiß, Schatten, hell
ATT, ATT2, SCHW, SCHW2 = 0x5a2724, 0x451d1c, 0x292425, 0x3a3334            # Braunrot des Bandes, dunkler, Rahmen schwarz
ST, ST2, ST3, ST4 = 0x9c9184, 0x7d736a, 0x635a54, 0xbab0a2                 # Bruchstein
FE, FE2, FE3 = 0x8a7a6c, 0x6f6157, 0xa89684                              # Fels
HO, HO2, HOD = 0x95643e, 0x6b452e, 0x40281c                              # Holz
DACH, DACH2 = 0xb09a7c, 0x9a8468                                         # gestampfte Erde
GND, GND2, WEG = 0xa39a74, 0x86805c, 0xc2b592                            # Hochlandgras, Weg
GER, GER2 = 0xdcbc5c, 0xb8953e                                           # Gerste
WAC, WAC2 = 0x3f6148, 0x537a56                                           # Wacholder
YAKH, YAKH2, YAKD = 0x463630, 0x67503f, 0x30241f
DUNK, EISEN = 0x231a18, 0x59606a
BUNT = (0x3f78c0, 0xf6f1e4, 0xc8492f, 0x4c9a5c, 0xe8b93c)                  # einfarbige Tücher
HAUT = (0xc08a5e, 0xa87048, 0xd3a077, 0x966040)
GEW = (0x7a4a34, 0x3f5f7a, 0xc89a3c, 0x5a3a4a, 0x55704a)                   # Mäntel
FELL = (0xeee4cc, 0xc87f3e, 0x57443e)
# ====================================================================== Grundformen
def rahmen(k, R, C, deckel=None, jit=.03):
    """Rechteckige Ringe R = [(w, d, y), …], je Lage eine Farbe"""
    E = [(-1, 1), (1, 1), (1, -1), (-1, -1)]
    for j in range(len(R) - 1): (a, b, y), (c, d, z) = R[j], R[j + 1]; q = C[min(j, len(C) - 1)]; k.add([(u * a / 2, y, v * b / 2) for u, v in E] + [(u * c / 2, z, v * d / 2) for u, v in E], [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], q, mt(q), jit=jit)
    if deckel: w, d, y = R[-1]; k.add([(u * w / 2, y, v * d / 2) for u, v in E], [(0, 1, 2, 3)], deckel, mt(deckel), jit=.02)
def berg(k, s=.15, c=WE3, c2=0xb9c6d6, z=0., c3=GOLD):
    """Zeichen des Volkes: drei Schneegipfel über einem goldenen Strich, Blick +z"""
    for x, w, h, d in ((-.56, .5, .72, 0), (.58, .46, .62, 0), (0, .66, 1.2, .005)): pol(k, c, [((x - w) * s, -.5 * s), (x * s, -.5 * s), (x * s, (h - .5) * s)], z + d); pol(k, c2, [(x * s, -.5 * s), ((x + w) * s, -.5 * s), (x * s, (h - .5) * s)], z + d)
    pol(k, c3, [(-1.05 * s, -.72 * s), (1.05 * s, -.72 * s), (1.05 * s, -.58 * s), (-1.05 * s, -.58 * s)], z)
def behang(k, p, w=.5, h=.8, ry=0, bild=True):
    """Großes Wandtuch in Spielerfarbe mit weißem Rand und Schneegipfeln, oben Holzstange"""
    with k.at(p, ry):
        pol(k, WE3, [(-w / 2 - .03, -h - .03), (w / 2 + .03, -h - .03), (w / 2 + .03, 0), (-w / 2 - .03, 0)], .016); pol(k, T, [(-w / 2, -h), (w / 2, -h), (w / 2, 0), (-w / 2, 0)], .024); [pol(k, GOLD, [(-w / 2, y * h), (w / 2, y * h), (w / 2, y * h + .03), (-w / 2, y * h + .03)], .031) for y in (-.93, -.12)]
        k.rod(HO2, (-w / 2 - .07, .005, .03), (w / 2 + .07, .005, .03), .02, 4)
        if bild:
            with k.at((0, -h * .5, .033)): berg(k, w * .32)
def volant(k, w, y, h=.1, vor=.07, c=T, c2=WE3):
    """Kurzer Stoffvolant über Fenster und Tür, unten weißer Saum"""
    P = [(-w / 2, y, .012), (w / 2, y, .012), (w / 2, y - h, vor), (-w / 2, y - h, vor), (w / 2, y - h - .035, vor + .002), (-w / 2, y - h - .035, vor + .002)]; k.add(P[:4], [(3, 2, 1, 0), (0, 1, 2, 3)], c, mt(c), jit=.02); k.add(P[2:4] + P[4:], [(1, 3, 2, 0), (0, 2, 3, 1)], c2, mt(c2), jit=.02)
def fen(k, p, w=.14, h=.22, ry=0, licht=True, tuch_=True):
    """Fenster: schwarzer Trapezrahmen, unten breiter, Holzkreuz, Volant in Spielerfarbe"""
    with k.at(p, ry):
        pol(k, SCHW, [(-w * 1.02, -.055), (w * 1.02, -.055), (w * .74, h + .06), (-w * .74, h + .06)], .009); pol(k, GLOW if licht else DUNK, [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)], .016, 'g' if licht else None); pol(k, HO2, [(-.009, 0), (.009, 0), (.009, h), (-.009, h)], .022); pol(k, HO2, [(-w / 2, h * .52), (w / 2, h * .52), (w / 2, h * .52 + .018), (-w / 2, h * .52 + .018)], .0225)
        bx(k, HO, (0, -.03, .014), (w + .05, .028, .03), ohne=(0, 3)); tuch_ and volant(k, w * 1.62, h + .075, .06, .06)
def tuer(k, p, w=.32, h=.6, ry=0, vorhang=T, dach=True, c=0x7c3f2c):
    """Tür: breiter schwarzer Trapezrahmen, zwei Flügel mit Messingringen, halber Vorhang, Volant, Steinschwelle"""
    with k.at(p, ry):
        pol(k, SCHW, [(-w * .5 - .15, .02), (w * .5 + .15, .02), (w * .5 + .075, h + .09), (-w * .5 - .075, h + .09)], .009); [bx(k, HO2, (e * (w / 2 + .022), 0, .016), (.045, h, .045)) for e in (1, -1)]; bx(k, HO, (0, h, .02), (w + .14, .045, .055), ohne=()); pol(k, c, [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)], .017); pol(k, HOD, [(-.007, 0), (.007, 0), (.007, h), (-.007, h)], .022); [perle(k, GOLD, (e * .045, h * .48, .028), .017) for e in (1, -1)]
        if vorhang: q = h * .97; k.add([(-w * .49, q, .032), (w * .02, q, .032), (-w * .16, h * .38, .046), (-w * .43, h * .3, .046)], [(3, 2, 1, 0)], vorhang, mt(vorhang), jit=.02)
        dach and volant(k, w + .3, h + .13, .09, .13); bx(k, ST4, (0, 0, .1), (w + .24, .05, .17))
def reisig(k, l, d=.12, h=.1, n=3):
    """Brennholzstapel auf der Brüstung, längs x, Ursprung Mitte unten"""
    m = max(3, round(l / .17)); q = l / m; [bx(k, (0x7a5a42, 0x5a4032, 0x957256, 0x6b4c38)[(i * 3 + j) % 4], (-l / 2 + q * (i + .5), h * .5 * j, (.012, -.012)[(i + j) % 2]), (q * (.94 - .1 * j), h * (.5 + .12 * ((i * 2 + j) % 3)), d * (1.05 - .3 * j)), ohne=(0,)) for j in range(2) for i in range(m)]; bx(k, YAKD, (0, 0, 0), (l * .98, h * .35, d * .8))
def zweig(k, p, s=1., C=BUNT):
    """Stange an der Dachecke mit fünf kleinen einfarbigen Tüchern untereinander"""
    x, y, z = p; stange(k, HO2, p, (x, y + .5 * s, z), .012 * s, 4, .7); e = 1 if x > 0 else -1
    for i, c in enumerate(C): t = y + s * (.47 - .075 * i); k.add([(x, t, z), (x, t - .066 * s, z), (x + e * .12 * s, t - .075 * s, z + .012), (x + e * .13 * s, t - .012, z + .012)], [(0, 1, 2, 3), (3, 2, 1, 0)], c, mt(c), jit=.02)
def leine(k, a, b, n=8, sag=.18, C=BUNT, g=.12):
    """Leine mit einfarbigen rechteckigen Tüchern"""
    a, b = V3(a), V3(b); P = [a.lerp(b, i / n) - V3((0, sag * math.sin(i / n * PI), 0)) for i in range(n + 1)]; [k.rod(ROPE, tuple(P[i]), tuple(P[i + 1]), .008, 3) for i in range(n)]
    for i in range(n): c = C[i % len(C)]; u, v = P[i].lerp(P[i + 1], .1), P[i].lerp(P[i + 1], .9); k.add([tuple(u), tuple(v), (v.x, v.y - g, v.z), (u.x, u.y - g, u.z)], [(0, 1, 2, 3), (3, 2, 1, 0)], c, mt(c), jit=.02)
def maste(k, a, b, n=7, C=BUNT, sag=.2): [stange(k, HO, (p[0], 0, p[2]), (p[0], p[1] + .06, p[2]), .026, 5) for p in (a, b)]; leine(k, a, b, n, sag, C)
def haus(k, p, w, h, d, ry=0, zug=.09, c=WE, bh=.16, vorn=None, hinten=2, seit=1, rechts=None, links=None, holz='hrl', zw=((1, -1), (-1, -1)), sockel=True, fw=.13, fh=.2, att=ATT, stein=True, luke=True, lin=True, zeug=True):
    """Tibetisches Haus: geböschte Mauer auf Bruchsteinsockel, braunrotes Band mit weißen Punkten zwischen weißem und schwarzem Strich, flaches Dach mit Brennholz auf der Brüstung und bunten Tüchern an den Ecken.
    vorn/rechts/links malen in die geneigte Wandebene; Dachfläche innen bei h + .05"""
    w1, d1 = w - 2 * zug, d - 2 * zug; R = [(w1, d1, h), (w1 + .07, d1 + .07, h), (w1 + .07, d1 + .07, h + .03), (w1 + .035, d1 + .035, h + .03), (w1 + .035, d1 + .035, h + bh), (w1 + .12, d1 + .12, h + bh), (w1 + .12, d1 + .12, h + bh + .04), (w1 - .12, d1 - .12, h + bh + .04), (w1 - .12, d1 - .12, h + .05)]; G = [WE2, WE3, WE3, att, SCHW2, SCHW, ST, WE2]
    with k.at(p, ry):
        S = [(w + .09, d + .09, 0), (w + .07, d + .07, .1), (w, d, .1)] if sockel else [(w, d, 0)]; f = lambda y: zug * 2 * y / h; S[-1] = (w - f(.1), d - f(.1), .1) if sockel else S[-1]
        rahmen(k, S + R, ([ST2, ST4] if sockel else []) + [c] + G, DACH)
        for q, L, L1 in (('v', w, w1), ('h', w, w1), ('r', d, d1), ('l', d, d1)):
            with seite(k, q, w, d, w1, d1, h):
                if stein: [pol(k, tint(c, .9), [(x - a, y), (x + a, y + .008), (x + a * .9, y + b), (x - a * .95, y + b)], .004) for x, y, a, b in ((-L * .4, h * .2, .06, .045), (L * .38, h * .82, .05, .04))]
                if q == 'h' or q in 'rl':
                    g = {'h': hinten if callable(hinten) else None, 'r': rechts, 'l': links}[q]; n = hinten if q == 'h' else seit
                    if g: g(k)
                    else:
                        Y = [h * .3, h * .66] if h > 1.25 else [min(h * .42, h - fh - .16)]
                        for y in Y: [fen(k, ((-L1 / 2 + L1 * (i + .5) / n), y, .003), fw, fh) for i in range(n)]
                elif vorn: vorn(k)
        o = h + .03
        for q, L in (('v', w1), ('h', w1), ('r', d1), ('l', d1)):
            r, a = {'v': (0, d1), 'h': (PI, d1), 'r': (PI / 2, w1), 'l': (-PI / 2, w1)}[q]
            with k.at((0, 0, 0), r), k.at((0, 0, a / 2 + .0175)): n = max(2, round(L / .2)); [rau(k, WE3, -L / 2 + L * (i + .5) / n, h + .03 + (bh - .03) / 2, .03, .03, .005) for i in range(n)] if lin else None
            if holz and q in holz:
                with k.at((0, 0, 0), r), k.at((0, h + bh + .04, a / 2 - .0)): reisig(k, L * .72, .11, .09)
        [zweig(k, (a * (w1 / 2 - .0), h + bh + .03, b * (d1 / 2 - .0)), .85) for a, b in zw or ()]
        if luke: bx(k, HO2, (w1 * .18, h + .05, -d1 * .1), (.2, .05, .2)); bx(k, DUNK, (w1 * .18, h + .101, -d1 * .1), (.14, .004, .14)); zeug and dachzeug(k, w1, d1, h + .05)
def dachzeug(k, w, d, y):
    """Auf dem flachen Dach: Gerste zum Trocknen auf einer Matte, Teppich in Spielerfarbe, Krug"""
    a, b = min(.34, w * .2), min(.22, d * .2); bx(k, 0xc9b48c, (-w * .2, y, -d * .08), (a * 1.25, .012, b * 1.5)); lat(k, [(1., 0), (.55, .035)], GER2, 7, (-w * .2, y + .012, -d * .08), cap=GER, s=(a * .5, 1, b * .6)); w > 1.3 and (bx(k, T, (w * .0 + .02, y, d * .18), (.3, .014, .2)), bx(k, WE3, (.02, y + .001, d * .18), (.34, .01, .14))); lat(k, [(.045, 0), (.08, .08), (.04, .17)], [0x7c4a34, T], 7, (w * .34, y, d * .2), cap=DUNK)
def stufen(k, p, n=5, b=.34, t=.13, h=.15, ry=0, c=ST4):
    """Steintreppe an der Wand, steigt nach −z"""
    with k.at(p, ry): [bx(k, tint(c, 1 - .05 * (i % 2)), (0, 0, -t * i), (b, h * (i + 1), t)) for i in range(n)]
def leiter(k, a, b, w=.16):
    """Kerbbaumleiter zum Dach"""
    a, b = V3(a), V3(b); [stange(k, HO2, tuple(a + V3((e * w / 2, 0, 0))), tuple(b + V3((e * w / 2, 0, 0))), .018, 4) for e in (1, -1)]; n = max(3, round((b - a).length / .14)); [k.beam(HO, tuple(a.lerp(b, (i + .5) / n) + V3((-w / 2, 0, 0))), tuple(a.lerp(b, (i + .5) / n) + V3((w / 2, 0, 0))), .026, .026, 0) for i in range(n)]
def mauer(k, a, b, h=.5, d=.2, c=WE, band=True):
    """Hofmauer: geböscht, weiß, mit braunrotem Streifen und Steinplatten"""
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): rahmen(k, [(L + .06, d + .1, 0), (L + .03, d + .05, .07), (L, d + .02, .07), (L - .05, d - .05, h)] + ([(L - .03, d - .02, h), (L - .03, d - .02, h + .07)] if band else []) + [(L + .03, d + .05, h + .07 * band), (L + .03, d + .05, h + .04 + .07 * band)], [ST2, ST2, c] + ([WE3, ATT] if band else []) + [SCHW2, SCHW2], ST)
def zelt(k, p, w=1.5, d=1.2, h=.85, ry=0, offen=True):
    """Schwarzes Zelt aus Yakhaar: eckig und niedrig, von außen mit Stangen und Seilen gespannt, Rauchschlitz im First, heller Vorhang, Tuchstreifen in Spielerfarbe"""
    with k.at(p, ry):
        o, F = .42, .22; A = [(-w / 2, .05, d / 2), (w / 2, .05, d / 2), (w / 2, .05, -d / 2), (-w / 2, .05, -d / 2)]; B = [(-w * .44, h * .55, d * .4), (w * .44, h * .55, d * .4), (w * .44, h * .55, -d * .4), (-w * .44, h * .55, -d * .4)]; C = [(-w * .2, h, .07), (w * .2, h, .07), (w * .2, h, -.07), (-w * .2, h, -.07)]
        for i in range(4):
            j = (i + 1) % 4
            for m in range(3): q = lambda P, t: tuple(V3(P[i]).lerp(V3(P[j]), t)); c = (YAKH, YAKD, YAKH)[m] if i % 2 == 0 else (YAKD, YAKH, YAKD)[m]; k.add([q(A, m / 3), q(A, (m + 1) / 3), q(B, (m + 1) / 3), q(B, m / 3)], [(0, 1, 2, 3)], c, jit=.03); k.add([q(B, m / 3), q(B, (m + 1) / 3), q(C, (m + 1) / 3), q(C, m / 3)], [(0, 1, 2, 3)], tint(c, 1.12), jit=.03)
        k.add([(-w * .2, h, .07), (w * .2, h, .07), (w * .2, h, -.07), (-w * .2, h, -.07)], [(0, 1, 2, 3)], DUNK); k.rod(HO, (-w * .26, h + .01, 0), (w * .26, h + .01, 0), .022, 5)
        with k.at((0, .05, d / 2 + .004), 0, 1, -math.atan2(d * .1, h * .55 - .05)):
            L = h * .55 - .05; pol(k, WE, [(-w * .15, 0), (w * .15, 0), (w * .12, L * .96), (-w * .12, L * .96)], .008); pol(k, DUNK, [(-w * .1, 0), (w * .1, 0), (w * .07, L * .86), (-w * .07, L * .86)], .014); pol(k, T, [(-w * .1, L * .86), (w * .0, L * .86), (-w * .05, L * .3), (-w * .1, L * .22)], .02); [pol(k, T, [(e * w * .19, L * .55), (e * w * .42, L * .55), (e * w * .42, L * .72), (e * w * .19, L * .72)], .009) for e in (1, -1)]
        for x, z in ((1, 1), (-1, 1), (1, -1), (-1, -1)): bx_ = (x * w * .44, h * .55, z * d * .4); s = (x * (w * .44 + F * .55), h * .62, z * (d * .4 + F * .55)); stange(k, HO, (s[0], 0, s[2]), s, .018, 4); k.rod(ROPE, bx_, s, .008, 3); k.rod(ROPE, s, (x * (w * .44 + F * 1.25), .02, z * (d * .4 + F * 1.25)), .008, 3)
        leine(k, (-w * .26, h + .02, 0), (-w * .44 - F * .55, h * .62, d * .4 + F * .55), 5, .03, g=.09)
def goldspitze(k, p, s=1.):
    """Dachaufsatz: getriebener Knauf aus vergoldetem Kupfer"""
    lat(k, [(.13, 0), (.14, .05), (.07, .09), (.1, .17), (.105, .24), (.05, .29), (.03, .36), (.045, .41), (0, .52)], [0xc08a2c, GOLD, 0xc08a2c, GOLD, GOLD, 0xc08a2c, GOLD, GOLD], 8, p, s=s)
def golddach(k, p, w, d, h=.42, ry=0):
    """Goldenes Walmdach auf roten Pfosten mit geschwungenen Ecken und Knäufen"""
    with k.at(p, ry):
        [bx(k, 0x7c3f2c, (a * w * .34, 0, b * d * .32), (.07, .2, .07)) for a in (1, -1) for b in (1, -1)]; bx(k, ATT2, (0, 0, 0), (w * .58, .2, d * .52)); y = .2; E = [(-w / 2, y + .07, d / 2), (0, y, d / 2 - .03), (w / 2, y + .07, d / 2), (w / 2 - .03, y, 0), (w / 2, y + .07, -d / 2), (0, y, -d / 2 + .03), (-w / 2, y + .07, -d / 2), (-w / 2 + .03, y, 0)]
        M = [(x * .6, y + h * .42, z * .58) for x, _, z in E]; r = w * .24; O = [(-r, y + h, 0), (0, y + h, 0), (r, y + h, 0), (r, y + h, 0), (r, y + h, 0), (0, y + h, 0), (-r, y + h, 0), (-r, y + h, 0)]
        for i in range(8): j = (i + 1) % 8; c = (GOLD, tint(GOLD, .86))[i % 2]; k.add([E[i], E[j], M[j], M[i]], [(0, 1, 2, 3)], c, jit=.02); k.add([M[i], M[j], O[j], O[i]], [(0, 1, 2)] if (V3(O[i]) - V3(O[j])).length < .01 else [(0, 1, 2, 3)], tint(c, 1.06), jit=.02)
        k.add(E, [tuple(range(8))[::-1]], ATT2); k.rod(0xc08a2c, (-r - .03, y + h, 0), (r + .03, y + h, 0), .03, 5); goldspitze(k, (0, y + h, 0), .62); [k.cone(GOLD, (e * r, y + h, 0), .035, .15, 5) for e in (1, -1)]
# ====================================================================== Pflanzen, Fels, Tiere, Leute
def wacholder(k, p, s=1.):
    x, y, z = p; k.rod(HOD, p, (x, y + .3 * s, z), .04 * s, 5, .8); [lat(k, [(.0, a * s), (r * s, (a + .06) * s), (r * .55 * s, (a + h * .6) * s), (0, (a + h) * s)], [YAKD, c, tint(c, 1.14)], 7, p, k.R(0, 2), jit=.12) for a, r, h, c in ((.16, .25, .5, WAC), (.42, .19, .46, WAC2), (.68, .12, .4, WAC))]
def pappel(k, p, s=1.):
    x, y, z = p; k.rod(0xb8ab94, p, (x, y + .45 * s, z), .035 * s, 5, .8); [k.ball(c, (x + a * s, y + b * s, z + q * s), (r * s, r * 1.7 * s, r * s), 0, .12) for a, b, q, r, c in ((0, .62, 0, .17, 0x86a04a), (.03, .95, .02, .15, 0x9db25a), (-.01, 1.24, 0, .1, 0x86a04a))]
def fels(k, p, s=(.2, .16, .18), c=None): k.rock(c or mix(FE, FE3, k.R()), p, s, 9)
def gerste(k, p, w, d, ry=0, n=4):
    """Gerstenfeld in Reihen"""
    with k.at(p, ry): bx(k, 0x7a6248, (0, 0, 0), (w, .05, d)); m = round(w / .13); [(bx(k, 0xa8a04e, (0, .05, -d / 2 + d * (i + .5) / n), (w * .92, .05, d / n * .42)), [k.cone((GER, GER2, 0xe8cf7c)[(i * 2 + j) % 3], (-w * .43 + w * .86 * j / (m - 1), .08, -d / 2 + d * (i + .5) / n + .02 * (j % 2)), .06, .2 + .05 * ((i + j) % 2), 4) for j in range(m)]) for i in range(n)]
def ti(k, p, ry=0, c=None, s=1., haut=None, kopf=0, sitz=False):
    """Zierfigur: dicker Mantel mit Fellsaum, Schärpe in Spielerfarbe; kopf 0 Fuchsfellmütze, 1 Helm mit Federbusch, 2 langes Haar mit Koralle, 3 Filzhut"""
    h = haut or k.pick(HAUT); c = c if c is not None else k.pick(GEW); f = k.pick(FELL)
    with k.at(p, ry, s):
        if sitz: lat(k, [(.13, 0), (.13, .08), (.08, .15), (.062, .27)], [c, c, T], 7); y0 = -.09
        else: lat(k, [(.094, 0), (.096, .05), (.09, .05), (.072, .19), (.076, .225), (.06, .345)], [f, f, c, T if c != T else WE3, c], 7); y0 = 0
        lat(k, [(.074, .305), (.034, .365)], f, 7, (0, y0, 0), cap=False); k.ball(h, (0, .4 + y0, .005), .054, 0)
        if kopf == 0: lat(k, [(.055, .415), (.085, .425), (.088, .465), (.05, .475)], 0xc87f3e, 8, (0, y0, -.004), cap=False); lat(k, [(.056, .465), (.045, .505), (0, .525)], T, 7, (0, y0, -.004))
        elif kopf == 1: lat(k, [(.062, .405), (.058, .45), (.018, .505), (.012, .53)], [EISEN, 0xa3acb4, GOLD], 7, (0, y0, -.004)); lat(k, [(.008, .53), (.028, .57), (0, .63)], T, 5, (0, y0, -.004))
        elif kopf == 3: lat(k, [(.105, .43), (.058, .435), (.055, .475), (.048, .5), (0, .508)], [0x5e4a3c, T, 0x6b5444], 8, (0, y0, -.004)); k.ball(0x1c1412, (0, .415 + y0, -.02), (.054, .034, .044), 0)
        else: k.ball(0x1c1412, (0, .425 + y0, -.012), (.058, .044, .056), 0); stange(k, 0x1c1412, (0, .42 + y0, -.05), (0, .24 + y0, -.085), .024, 4, .6); perle(k, 0xc8492f, (0, .468 + y0, .02), .018)
def yak(k, p, ry=0, c=0x463630, s=1., last=True):
    """Stehender Yak: Buckel, Zottelbehang fast bis zum Boden, breite Hörner; last = Packsättel mit Decke in Spielerfarbe"""
    c2 = tint(c, 1.45)
    with k.at(p, ry, s):
        [k.rod(YAKD, (a * .09, 0, b), (a * .09, .16, b), .036, 4) for a in (1, -1) for b in (.2, -.24)]; k.ball(c, (0, .36, -.05), (.17, .16, .33), 1, .06); k.ball(c, (0, .46, .13), (.115, .12, .17), 0, .06); n = 12; A = [i / n * TAU for i in range(n)]; f = lambda i, r, y, q: (math.sin(A[i % n]) * r, y, -.05 + math.cos(A[i % n]) * q)
        for i in range(n): lo = lambda j: .05 + .09 * (j % 2); k.add([f(i, .165, .36, .32), f(i + 1, .165, .36, .32), f(i + 1, .185, lo(i + 1), .34), f(i, .185, lo(i), .34)], [(3, 2, 1, 0), (0, 1, 2, 3)], (c2, c)[i % 2], jit=.05)
        k.rod(c, (0, .42, .22), (0, .33, .43), .085, 6, .7); k.ball(c2, (0, .3, .47), (.055, .06, .075), 0); [schlauch(k, [0x9a8a76, 0xe8dcc4, 0x3a302a], [(e * .03, .4, .4), (e * .15, .42, .41), (e * .19, .53, .41), (e * .15, .61, .38)], [.024, .02, .014, .002], 4) for e in (1, -1)]; schlauch(k, [c, 0xd8cbb8], [(0, .44, -.36), (0, .28, -.45), (0, .1, -.43)], [.03, .05, .02], 4, ende=True)
        if last: k.add([(-.2, .27, .1), (-.175, .5, .1), (.175, .5, .1), (.2, .27, .1), (-.2, .27, -.25), (-.175, .5, -.25), (.175, .5, -.25), (.2, .27, -.25)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 2, 1, 0), (4, 5, 6, 7)], T, 't'); [bx(k, 0xd2b98a, (e * .2, .3, -.08), (.11, .17, .24)) for e in (1, -1)]
def ross(k, p, ry=0, c=0x6a4632, s=1.): nag(k, p, ry, c, s, True, kind='pony')
def krug(k, p, s=1., c=0x7c4a34): lat(k, [(.06, 0), (.12, .1), (.11, .19), (.06, .24), (.075, .28)], [c, tint(c, 1.2), T, c], 8, p, k.R(), DUNK, s=s)
def butterfass(k, p, s=1.): lat(k, [(.075, 0), (.07, .1), (.068, .3), (.06, .42)], [GOLD, HO, HO2], 8, p, cap=DUNK, s=s); x, y, z = p; stange(k, HO, (x, y + .3 * s, z), (x, y + .66 * s, z), .016 * s, 4, ende=True)
def fahne(k, p, h=1.6): mast(k, p, h, .6, .42)
def sack(k, p, n=3, c=0xd8c6a0): x, y, z = p; [sck(k, (x + u, y + v, z + w), .95, c) for u, v, w in ((0, 0, 0), (.2, 0, .05), (.09, 0, .2), (.1, .17, .06))[:n]]
def pflaster(k, p, w, d): pfl(k, p, w, d, ST4, 0xa79c8e, .4)
def schild_(k, p, ry=0, s=1., rx=-.16):
    """Runder geflochtener Schild, angelehnt"""
    with k.at(p, ry, s, rx), k.at((0, .19, 0)): lat(k, [(.19, 0), (.185, .02), (.13, .035), (.05, .05), (0, .075)], [0xc9a468, T, WE3, GOLD], 10, rx=PI / 2)
def gestell(k, p, ry=0, n=4, w=1.):
    """Speere und runde Schilde an der Stange"""
    with k.at(p, ry): [stange(k, HO2, (e * w / 2, 0, 0), (e * w / 2, .6, 0), .028, 5) for e in (1, -1)]; k.rod(HO, (-w / 2 - .05, .56, 0), (w / 2 + .05, .56, 0), .024, 5); [(k.rod(HO, (-w / 2 + w * (i + .5) / n, .04, -.12), (-w / 2 + w * (i + .5) / n, 1.02, .05), .013, 4), k.cone(STEEL, (-w / 2 + w * (i + .5) / n, 1.0, .046), .034, .19, 4, (.17, 0, 0))) for i in range(n)]; [schild_(k, (-w / 2 + w * (i + .5) / 2, .0, .15), 0, .95) for i in range(2)]
def bogenstaender(k, p, ry=0, n=4, w=1.):
    """Ständer mit kurzen geschwungenen Hornbogen und Köcher"""
    with k.at(p, ry):
        [stange(k, HO2, (e * w / 2, 0, 0), (e * w / 2, .74, 0), .028, 5) for e in (1, -1)]; [k.rod(HO, (-w / 2 - .05, y, 0), (w / 2 + .05, y, 0), .022, 5) for y in (.26, .68)]
        for i in range(n): x = -w / 2 + w * (i + .5) / n; schlauch(k, 0x4a2f24, [(x, .12, .1), (x, .24, .05), (x, .46, .12), (x, .7, .05), (x, .82, .1)], [.008, .016, .018, .016, .008], 4); k.rod(WE3, (x, .12, .1), (x, .82, .1), .005, 3)
        lat(k, [(.05, .02), (.06, .32)], [T], 6, (w / 2 + .15, 0, .04), cap=DUNK); [k.rod(WE3, (w / 2 + .15 + u, .3, .04 + v), (w / 2 + .15 + u * 1.4, .43, .04 + v), .01, 3) for u, v in ((.02, 0), (-.02, .02), (0, -.025))]
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .4, 0), .035, 5); lat(k, [(.08, .26), (.13, .42), (.1, .56), (.05, .6)], [GER2, GER, GER2], 7); k.ball(GER, (0, .67, 0), .07, 0); schild_(k, (0, .22, .15), 0, .75, 0)
def dachl(k, p, w=1., d=.7, h=.85, ry=0, c=T):
    """Schattendach: Zelttuch auf Pfosten mit weißer Borte"""
    with k.at(p, ry):
        [stange(k, HO2, (x * w * .46, 0, z * d * .44), (x * w * .46, h + (.1 if z < 0 else 0), z * d * .44), .026, 5) for x in (1, -1) for z in (1, -1)]; a, b = h + .115, h - .005; Q = [(-w / 2, a, -d / 2), (w / 2, a, -d / 2), (w / 2, b, d / 2), (-w / 2, b, d / 2)]
        k.add([(x, y + .03, z) for x, y, z in Q] + Q, [(3, 2, 1, 0), (4, 5, 6, 7), (7, 6, 2, 3), (5, 4, 0, 1), (6, 5, 1, 2), (4, 7, 3, 0)], c, mt(c), jit=.02); k.add([(-w / 2, b, d / 2 + .004), (w / 2, b, d / 2 + .004), (w / 2, b - .09, d / 2 + .004), (-w / 2, b - .09, d / 2 + .004)], [(3, 2, 1, 0), (0, 1, 2, 3)], WE3 if c == T else T, mt(WE3 if c == T else T))
        [k.add([(x * w * .36 - .03, a + .033, -d / 2 + .02), (x * w * .36 + .03, a + .033, -d / 2 + .02), (x * w * .36 + .03, b + .033, d / 2 - .0), (x * w * .36 - .03, b + .033, d / 2 - .0)], [(3, 2, 1, 0)], WE3) for x in (1, -1)]
def stand66(k, p, art=0, ry=0):
    """Marktstand unter Zelttuch: Teeziegel, Salz, Butter und Käse, Türkis und Koralle, Teppiche"""
    with k.at(p, ry):
        [stange(k, HO, (x * .46, 0, z), (x * .46, .98 - (.12 if z > 0 else 0), z), .024, 5) for x in (1, -1) for z in (-.32, .34)]; awn(k, (0, 1.0, -.37), 1.05, .8, .2, 5, T, WE3); bx(k, HO2, (0, 0, .14), (.92, .28, .36)); bx(k, HO, (0, .28, .14), (.98, .04, .42), ohne=()); [pol(k, c, [(-.44 + .176 * i, .06), (-.28 + .176 * i, .06), (-.28 + .176 * i, .22), (-.44 + .176 * i, .22)], .325) for i, c in enumerate(BUNT)]
        if art == 0: [bx(k, (0x4f5a34, 0x6a5a3a)[(i + j) % 2], (-.32 + .13 * i, .32 + .06 * j, .12), (.12, .055, .2), ohne=()) for i in range(3) for j in range(3 - i)]; lat(k, [(.07, .32), (.08, .37), (.03, .44), (.035, .47)], [0xb8763a, GOLD, 0xb8763a], 7, (.28, 0, .14))
        elif art == 1: [(lat(k, [(.09, .32), (.105, .37)], WEI_, 7, (x, 0, .14), cap=c), k.cone(c, (x, .37, .14), .09, .1, 7)) for x, c in ((-.3, 0xfafafa), (0, 0xf0dcd2), (.3, 0xc8b48c))]
        elif art == 2: [lat(k, [(.08, 0), (.085, .06), (.05, .08)], 0xf2d472, 7, (x, .32 + y, .13)) for x, y in ((-.32, 0), (-.14, 0), (-.23, .08))]; [bx(k, 0xf6ecc8, (.1 + .13 * i, .32, .13), (.11, .06 + .03 * i, .18), ohne=()) for i in range(3)]
        else: [bx(k, c, (x, .32 + .06 * j, .14), (.2, .055, .26), ohne=()) for i, x in enumerate((-.32, -.08, .16)) for j, c in enumerate(((T, WE3), (0x3f5f7a, 0xc89a3c), (0x7a4a34, T))[i])]; [perle(k, c, (.35, .34 + .02 * i, .05 + .07 * i), .03) for i, c in enumerate((0x2f9c98, 0xc8492f, 0x2f9c98))]
        ti(k, (.05, 0, -.14), 0, GEW[(art * 2) % 5], .95, None, (3, 0, 2, 0)[art])
WEI_ = 0xc9a468
def webstuhl(k, p, ry=0):
    """Webrahmen mit halbfertigem Teppich"""
    with k.at(p, ry): [stange(k, HO2, (e * .32, 0, 0), (e * .32, .84, -.06), .028, 5) for e in (1, -1)]; [k.rod(HO, (-.38, y, z), (.38, y, z), .022, 4) for y, z in ((.12, .0), (.8, -.05))]; k.add([(-.26, .8, -.03), (.26, .8, -.03), (.26, .13, .02), (-.26, .13, .02)], [(3, 2, 1, 0), (0, 1, 2, 3)], WE); [k.add([(-.26, y + .1, z), (.26, y + .1, z), (.26, y, z + .007), (-.26, y, z + .007)], [(3, 2, 1, 0)], c, mt(c)) for y, z, c in ((.14, .03, T), (.24, .022, 0xc89a3c), (.34, .015, T))]
def trog(k, p, ry=0, l=.8): trough(k, p, ry, l, ST2)
# ====================================================================== Haupthallen (4 × 4)
keins = lambda k: None
def vorne(t, th, F, tx=0., gw=.14, gh=.22): return lambda k: (tuer(k, (tx, .0, .005), t, th), [fen(k, (x, y, .003), gw, gh) for x, y in F])
def hall_0_66(k):                                                       # Sippenhof im Yarlung-Tal: Steinhaus mit Wohnturm, Yakhaarzelt, Gerste, Yaks
    bod(k, 5.85, 5.85, GND); haus(k, (.35, 0, -1.15), 3.0, 1.35, 1.8, zug=.1, hinten=4, seit=2, holz='hr', zeug=False, vorn=vorne(.46, .78, ((-1.1, .5), (-.65, .5), (.65, .5), (1.1, .5)), gw=.15, gh=.26)); haus(k, (-.32, 1.4, -1.24), 1.15, .95, 1.15, sockel=False, hinten=2, vorn=lambda k: behang(k, (0, .82, 0), .55, .62)); dachl(k, (1.05, 1.4, -1.15), 1.05, .95, .62)
    zelt(k, (-1.75, 0, 1.15), 1.35, 1.1, .85, .55); gerste(k, (1.95, 0, 1.0), 1.0, 1.3, 0, 5); yak(k, (.5, 0, 1.05), -.6, s=1.15); yak(k, (1.0, 0, 2.05), 1.1, 0x7a6858, .95, False); wacholder(k, (-2.35, 0, -1.6), 1.25); wacholder(k, (2.45, 0, -1.7), 1.05); [mauer(k, a, b, .34, .18) for a, b in (((-2.55, -.7), (-1.55, -.65)), ((1.55, 2.5), (2.6, 2.4)))]; butterfass(k, (-.55, 0, .25), 1.2); ti(k, (-.78, 0, .32), 1.4, None, 1.05, None, 2); ti(k, (0, 0, .6), 0, None, 1.1, None, 0); ti(k, (-.35, 0, 1.9), -.4, None, 1.05, None, 3); [krug(k, (x, 0, z), 1.2) for x, z in ((1.75, -.0), (1.5, .05))]
    maste(k, (-2.5, 1.5, 2.45), (-.75, 1.5, 2.6), 8); fels(k, (-2.45, 0, -.2), (.28, .3, .24)); fels(k, (2.5, 0, -.5), (.25, .34, .22)); [fahne(k, (e * 1.1 + .1, 0, 2.5), 1.7) for e in (-.55, 1)]; k.mark('spots', (.3, 0, 2.6), PI)
def hall_1_66(k):                                                       # Bergburg über dem Tal: hoher Mittelbau auf Felssockel, zwei Flügel, Hof mit Freitreppe
    bod(k, 5.85, 5.85, GND); stumpf(k, FE2, (0, 0, -1.25), 4.7, 2.75, 4.3, 2.4, .4); [fels(k, p, s) for p, s in (((-2.35, 0, -.4), (.3, .35, .4)), ((2.4, 0, -.6), (.28, .42, .4)), ((-2.35, 0, -2.0), (.3, .4, .35)), ((2.35, 0, -2.1), (.3, .34, .32)), ((-1.5, 0, .1), (.3, .2, .2)), ((1.55, 0, .12), (.35, .22, .2)))]
    haus(k, (0, .4, -1.3), 2.0, 2.15, 1.9, zug=.13, bh=.2, sockel=False, hinten=3, rechts=lambda k: [fen(k, (z, 1.66, .003), .14, .22) for z in (-.4, .4)], links=lambda k: [fen(k, (z, 1.66, .003), .14, .22) for z in (-.4, .4)], vorn=lambda k: (tuer(k, (0, 0, .005), .48, .82), [fen(k, (x, y, .003), .16, .26) for x in (-.6, .6) for y in (.55,)], [fen(k, (x, 1.5, .003), .15, .24) for x in (-.6, .6)], behang(k, (0, 1.95, 0), .6, .72))); [haus(k, (e * 1.55, .4, -1.35), 1.2, 1.3, 1.6, zug=.09, sockel=False, hinten=2, seit=2, **{'links' if e > 0 else 'rechts': keins}, zw=((e, 1), (e, -1)), holz='h' + ('r' if e > 0 else 'l'), vorn=lambda k: [fen(k, (x, y, .003), .14, .22) for x in (-.24, .24) for y in (.3, .8)]) for e in (1, -1)]
    stu(k, (0, 0, .1), 1.3, 4, .2, .1, ST4); pflaster(k, (0, 0, 1.65), 1.7, 1.3); [haus(k, (e * 1.95, 0, 1.65), .95, .85, .95, ry=0, zug=.06, hinten=1, holz='', zw=((e, 1),), luke=False, vorn=lambda k: fen(k, (0, .34, .003))) for e in (1, -1)]; [mauer(k, a, b, .42, .2) for a, b in (((-2.55, .55), (-2.55, 1.1)), ((2.55, 1.1), (2.55, .55)), ((-1.4, 2.35), (-.85, 2.35)), ((.85, 2.35), (1.4, 2.35)))]
    leine(k, (-.95, 2.95, -.45), (-2.3, 1.05, 2.05), 10, .15); leine(k, (.95, 2.95, -.45), (2.3, 1.05, 2.05), 10, .15); [wacholder(k, (e * 2.55, 0, .15), .9) for e in (1, -1)]; yak(k, (-1.0, 0, 1.35), .7, s=1.05); ti(k, (.0, 0, 1.6), 0, 0x3f5f7a, 1.1, None, 0); ti(k, (.75, 0, 1.25), -.4, None, 1.05, None, 1); ti(k, (.45, 0, 2.2), 1., None, 1., None, 2); [fahne(k, (e * .72, 0, 2.55), 1.75) for e in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
def hall_2_66(k):                                                       # Palast am Berg: Freitreppe, drei Höhen, brauner Oberbau, goldene Dächer
    bod(k, 5.95, 5.95, GND, 22); stumpf(k, FE2, (0, 0, -1.1), 5.25, 2.85, 4.9, 2.55, .55); [fels(k, p, s) for p, s in (((-2.6, 0, -.1), (.25, .4, .4)), ((2.6, 0, -.3), (.25, .44, .4)), ((-2.6, 0, -1.7), (.25, .5, .45)), ((2.6, 0, -1.9), (.25, .46, .4)), ((-1.75, 0, .4), (.4, .25, .2)), ((1.8, 0, .4), (.35, .3, .2)))]
    haus(k, (0, .55, -1.3), 2.5, 2.1, 2.1, zug=.14, bh=.22, sockel=False, hinten=4, rechts=keins, links=keins, holz='h', vorn=lambda k: (tuer(k, (0, 0, .005), .56, .92), [fen(k, (x, y, .003), .17, .28) for x in (-.88, .88) for y in (.35, 1.0)], [fen(k, (x, 1.52, .003), .15, .24) for x in (-.88, .88)], behang(k, (0, 1.95, 0), .8, .85)))
    haus(k, (0, 2.7, -1.4), 1.65, .95, 1.35, zug=.07, c=0x8a3f34, bh=.17, sockel=False, hinten=2, seit=2, holz='', zw=None, stein=False, luke=False, lin=False, vorn=lambda k: [fen(k, (x, .3, .003), .16, .28) for x in (-.5, 0, .5)]); golddach(k, (0, 3.85, -1.4), 1.35, 1.1, .45); [goldspitze(k, (x * .7, 3.85, -1.4 + z * .55), .6) for x in (1, -1) for z in (1, -1)]
    for e in (1, -1):
        haus(k, (e * 1.78, .55, -1.35), 1.3, 1.5, 1.85, zug=.1, sockel=False, hinten=2, seit=2, **{'links' if e > 0 else 'rechts': keins}, holz='h' + ('r' if e > 0 else 'l'), zw=((e, -1),), vorn=lambda k: [fen(k, (x, y, .003), .15, .24) for x in (-.27, .27) for y in (.3, .92)]); goldspitze(k, (e * 2.3, 2.25, -.62), .8)
        haus(k, (e * 2.05, 0, 1.55), 1.0, 1.05, 1.0, zug=.07, hinten=1, holz='', zw=((e, 1),), luke=False, vorn=lambda k: behang(k, (0, .92, 0), .46, .62)); leine(k, (e * 1.12, 2.8, -.38), (e * 2.4, 1.25, 1.9), 11, .15); mauer(k, (e * 2.55, .45), (e * 2.55, .95), .45, .2); mauer(k, (e * .9, 2.45), (e * 1.5, 2.45), .42, .2)
    stu(k, (0, 0, .25), 1.5, 5, .2, .11, ST4); [stumpf(k, WE, (e * .85, 0, .75), .2, 1.05, .15, 1.0, .5) for e in (1, -1)]; [krug(k, (e * .85, .5, 1.12), .9) for e in (1, -1)]; pflaster(k, (0, 0, 2.0), 1.5, 1.4); yak(k, (-.75, 0, 1.75), .5, s=1.); ti(k, (0, 0, 1.75), 0, 0xc89a3c, 1.15, None, 0); ti(k, (.4, 0, 2.05), -.4, None, 1.05, None, 1); ti(k, (-.2, 0, 2.3), .5, None, 1.05, None, 2); [fahne(k, (e * .8, 0, 2.7), 1.85) for e in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def fhome_66_0(k):                                                      # a: niedrige Steinkate mit Gerstenfeld
    bod(k, 2.85, 2.85, GND); haus(k, (-.3, 0, -.6), 1.5, .78, 1.1, zug=.06, bh=.12, c=ST4, hinten=2, vorn=vorne(.27, .5, ((-.45, .3), (.45, .3)), gw=.11, gh=.17)); gerste(k, (.75, 0, .7), .95, .85); wacholder(k, (1.05, 0, -.75), .95); mauer(k, (-1.3, .95), (-.55, 1.2), .2, .14, ST4, False); ti(k, (-.4, 0, .5), .4, None, .95, None, 3); krug(k, (.2, 0, .12), .9); fahne(k, (-1.22, 0, .3), 1.25)
def fhome_66_0_b(k):                                                    # b: Kate mit Dreschplatz und Butterfass
    bod(k, 2.85, 2.85, GND); haus(k, (.35, 0, -.6), 1.35, .82, 1.1, zug=.06, bh=.12, hinten=2, vorn=vorne(.27, .5, ((.4, .32),), -.12, .12, .18)); dachl(k, (-.85, 0, -.65), .8, .85, .62, c=0xb9a27c); brt(k, (-.85, 0, -.7), 3, .3, .6, 0, 0x8a6a4c, HO2); lat(k, [(.42, .0), (.4, .05)], ST4, 10, (-.55, 0, .6), cap=GER); ti(k, (-.55, .05, .6), 0, None, .95, None, 0); butterfass(k, (.25, 0, .35), 1.); ti(k, (.45, 0, .4), -1.4, None, .92, None, 2); sack(k, (.7, 0, .9), 4); fels(k, (-1.15, 0, 1.1), (.16, .14, .14)); fahne(k, (1.22, 0, .2), 1.25)
def fhome_66_0_c(k):                                                    # c: Nomaden: schwarzes Yakhaarzelt, Yak mit Kalb
    bod(k, 2.85, 2.85, GND); zelt(k, (-.3, 0, -.55), 1.5, 1.15, .9, .12); yak(k, (.75, 0, .5), -.7, s=1.); yak(k, (.35, 0, 1.0), .9, 0x7a6858, .6, False); feuerstelle(k, (-.55, 0, .65), 1.1); ti(k, (-.95, 0, .75), 1.2, None, .95, None, 0, True); ti(k, (-.35, 0, 1.0), PI, None, .92, None, 2); hayb(k, (1.0, 0, -.35), .3); maste(k, (.7, 1.0, -1.15), (1.25, .9, -.75), 4, sag=.08); fahne(k, (-1.22, 0, .95), 1.25)
def fhome_66_1(k):                                                      # a: weißes Bauernhaus mit ummauertem Hof
    bod(k, 2.9, 2.9, GND); haus(k, (-.15, 0, -.65), 1.85, 1.0, 1.2, hinten=3, vorn=vorne(.31, .58, ((-.6, .42), (.6, .42)))); [mauer(k, a, b, .3, .16) for a, b in (((-1.28, .15), (-1.28, 1.2)), ((-1.2, 1.28), (-.45, 1.28)), ((1.28, 1.2), (1.28, .1)), ((.35, 1.28), (1.2, 1.28)))]; yak(k, (.7, 0, .6), -.5, s=.85); trog(k, (-.8, 0, .85), .1, .55); ti(k, (-.2, 0, .55), .2, None, .95, None, 2); krug(k, (-1.0, 0, .2), .9); wacholder(k, (1.12, 0, -1.0), .8); fahne(k, (-.05, 0, 1.28), 1.4)
def fhome_66_1_b(k):                                                    # b: Haus der Teppichweberin: Webrahmen, Wollkörbe, Wäscheleine
    bod(k, 2.9, 2.9, GND); haus(k, (.2, 0, -.7), 1.75, 1.02, 1.1, hinten=2, vorn=vorne(.31, .58, ((.2, .42), (.58, .42)), -.35)); webstuhl(k, (-.7, 0, .75), .25); ti(k, (-.62, 0, 1.12), PI + .2, None, .95, None, 2); [stange(k, HO, (x, 0, .62), (x, .78, .62), .022, 4) for x in (.15, 1.2)]; k.rod(ROPE, (.15, .75, .62), (1.2, .75, .62), .01, 3); [tuch(k, (.38 + i * .3, .75, .62), .26, .5, 0, c) for i, c in enumerate((T, 0xc89a3c, T))]; korb(k, (.25, 0, 1.0), .95, 0xf6f1e4); korb(k, (.52, 0, 1.08), .85, 0x3f5f7a); korb(k, (-.25, 0, 1.2), .8, T); wacholder(k, (-1.08, 0, -.85), .85); fahne(k, (1.22, 0, 1.05), 1.4)
def fhome_66_1_c(k):                                                    # c: Haus des Kupferschmieds: Esse im Hof, Kannen und Kessel
    bod(k, 2.9, 2.9, GND); haus(k, (-.35, 0, -.65), 1.55, 1.0, 1.15, hinten=2, vorn=vorne(.3, .58, ((-.48, .42), (.48, .42)), gw=.12)); lat(k, [(.32, 0), (.3, .22), (.2, .34), (.16, .8), (.18, .84)], [ST2, ST, ST2, ST3], 8, (.95, 0, -.6), cap=DUNK)
    with k.at((.95, 0, -.3)): bx(k, SCHW, (0, 0, -.02), (.26, .24, .06)); pol(k, EMBER, [(-.08, .03), (.08, .03), (.08, .17), (-.08, .17)], .02, 'g')
    k.mark('smoke', (.95, .92, -.6)); amb(k, (.45, 0, .35), .3, .9); ti(k, (.2, 0, .5), 1.8, 0x7a4a34, .95, None, 2); [bx(k, HO, (.75, .16 + .28 * i, .95), (.85, .035, .26), ohne=()) for i in range(2)]; [stange(k, HO2, (.75 + x, 0, .95 + z), (.75 + x, .46, .95 + z), .022, 4) for x in (-.4, .4) for z in (-.1, .1)]; [lat(k, [(.05, 0), (.075, .05), (.04, .12), (.045, .15)], [0xb8763a, GOLD if i % 2 else 0xb8763a], 7, (.44 + .2 * i, .195 + .28 * j, .95), cap=DUNK) for i in range(4) for j in range(2)]; [krug(k, (x, 0, z), .95) for x, z in ((-.95, .25), (-1.12, .45))]; fels(k, (-.9, 0, 1.05), (.15, .12, .14)); fahne(k, (-1.22, 0, 1.0), 1.4)
def fhome_66_2(k):                                                      # a: zweistöckiges Haus mit Dachterrasse und Außentreppe
    bod(k, 2.95, 2.95, GND); haus(k, (-.15, 0, -.6), 2.0, 1.0, 1.4, hinten=3, holz='', zw=((1, 1), (1, -1)), luke=False, vorn=vorne(.33, .6, ((.2, .42), (.65, .42)), -.4)); haus(k, (-.4, 1.03, -.65), 1.15, .85, .95, zug=.06, sockel=False, hinten=2, vorn=lambda k: (tuer(k, (.2, .02, .005), .24, .46, dach=False), fen(k, (-.25, .3, .003), .12, .18))); dachl(k, (.42, 1.05, -.7), .55, .75, .5)
    stufen(k, (1.1, 0, .42), 7, .3, .15, .15); gerste(k, (-.7, 0, .9), .9, .6, 0, 3); [krug(k, (.28 + .22 * i, 0, .32), 1.) for i in range(2)]; ti(k, (.2, 0, .75), .2, None, 1., None, 0); ti(k, (.5, 0, 1.05), -1.2, None, .95, None, 2); fahne(k, (1.2, 0, 1.15), 1.6)
def fhome_66_2_b(k):                                                    # b: Hofhaus eines Teehändlers: Vorlaube, Teeziegel, Packyak
    bod(k, 2.95, 2.95, GND); haus(k, (0, 0, -.8), 2.45, 1.3, 1.05, hinten=3, vorn=vorne(.36, .66, ((-.82, .25), (.82, .25), (-.82, .8), (0, .92), (.82, .8)))); [stange(k, 0x7c3f2c, (x, 0, .0), (x, .68, .0), .034, 6) for x in (-.6, -.3, .3, .6)]; bx(k, HO2, (0, .68, .0), (1.42, .05, .1), ohne=()); k.add([(-.75, .9, -.22), (.75, .9, -.22), (.75, .74, .12), (-.75, .74, .12)], [(3, 2, 1, 0), (0, 1, 2, 3)], T, 't'); yak(k, (.75, 0, .75), -.9, s=.9); [bx(k, (0x4f5a34, 0x6a5a3a)[(i + j) % 2], (-.95 + .2 * i + .05 * (j % 2), .1 * j, .6), (.18, .09, .26), ohne=()) for j in range(3) for i in range(3 - j)]; ballen(k, (-.5, 0, 1.05), 1.); ti(k, (.0, 0, .7), .3, None, 1., None, 3); ti(k, (-.95, 0, 1.0), .8, None, .95, None, 0); leine(k, (-1.1, 1.5, -.4), (-1.25, .95, 1.2), 7, .1); fahne(k, (-1.25, 0, 1.2), 1.5)
def fhome_66_2_c(k):                                                    # c: Adelshaus mit hohem Wohnturm und kleinem Garten
    bod(k, 2.95, 2.95, GND); haus(k, (-.65, 0, -.65), 1.2, 1.95, 1.2, zug=.09, bh=.18, hinten=2, vorn=lambda k: (fen(k, (0, .35, .003), .14, .24), behang(k, (0, 1.72, 0), .46, .7))); haus(k, (.6, 0, -.7), 1.35, 1.0, 1.05, hinten=2, holz='hr', zw=((1, -1),), vorn=vorne(.32, .6, ((.45, .42),), -.12)); pflaster(k, (.25, 0, .55), 1.3, .9); [mauer(k, a, b, .28, .16) for a, b in (((-1.3, .3), (-1.3, 1.2)), ((-1.2, 1.28), (-.45, 1.28)))]; wacholder(k, (-.9, 0, .7), .75); ross(k, (.85, 0, .65), -.5, 0xc9a878, .8); ti(k, (.25, 0, .5), .2, 0xc89a3c, 1., None, 0); ti(k, (-.1, 0, .95), .8, None, .95, None, 2); fahne(k, (1.24, 0, 1.2), 1.6)
# ====================================================================== Volksbau: Klosterfestung am Hang
def rampe(k, x0, x1, z0, z1, y0, y1, n, grund=0.):
    """Breite Treppe quer zum Hang: Stufen von x0 nach x1, vorn weiße Stützmauer mit schräger Krone"""
    s = 1 if x1 > x0 else -1; q = (x1 - x0) / n; h = (y1 - y0) / n; zm, d = (z0 + z1) / 2, abs(z1 - z0)
    [bx(k, tint(ST4, 1 - .06 * (i % 2)), (x0 + q * (i + .5), grund, zm), (abs(q), y0 + h * (i + 1) - grund, d)) for i in range(n)]; zf = max(z0, z1); a, b, t = y0 + .1, y1 + .16, .1; P = [(x0, grund), (x1, grund), (x1, b), (x0, a)]; F = [(x, y, zf + t) for x, y in P] + [(x, y, zf) for x, y in P]; V = [(0, 1, 2, 3), (7, 6, 5, 4), (1, 0, 4, 5), (2, 1, 5, 6), (3, 2, 6, 7), (0, 3, 7, 4)]
    k.add(F, V if s > 0 else [v[::-1] for v in V], WE, jit=.03); w = .05; G = [(x, y + o, z) for z in (zf + t + .015, zf - .015) for x, y, o in ((x0, a, 0), (x1, b, 0), (x1, b, w), (x0, a, w))]; k.add(G, V if s > 0 else [v[::-1] for v in V], ATT, jit=.02)
def uniq_66(k):                                                         # Drei gestaffelte Baukörper auf eigenem Fels, Zickzacktreppe, goldene Dächer, Tuchleinen vom Dach zu den Ecken
    bod(k, 4.45, 4.45, GND, 22); stumpf(k, FE2, (0, 0, -.5), 4.1, 3.1, 3.65, 2.5, .8); stumpf(k, FE, (.15, .78, -.9), 3.3, 1.66, 3.2, 1.44, .72)
    [fels(k, p, s, c) for p, s, c in (((-1.95, 0, -1.3), (.22, .6, .4), FE), ((1.95, 0, -1.2), (.22, .7, .45), FE3), ((-1.9, 0, .3), (.25, .45, .4), FE3), ((1.98, 0, .2), (.18, .5, .35), FE), ((-1.55, .75, -1.35), (.2, .55, .4), FE2), ((1.7, .75, -1.3), (.18, .5, .35), FE2), ((-1.25, 0, -1.95), (.4, .42, .18), FE), ((-.55, 0, -1.98), (.3, .28, .15), FE3), ((.45, 0, -1.95), (.45, .5, .18), FE), ((1.2, 0, -1.98), (.34, .32, .15), FE3), ((-.7, .75, -1.62), (.45, .4, .14), FE2), ((.6, .75, -1.62), (.5, .3, .14), FE3), ((-1.95, 0, 1.0), (.17, .2, .16), FE3), ((1.35, .75, -.05), (.24, .2, .15), FE3), ((-.6, 0, .85), (.5, .55, .16), FE), ((.35, 0, .82), (.42, .7, .14), FE3), ((-1.35, 0, .9), (.3, .35, .16), FE2), ((.3, .75, -.1), (.35, .4, .12), FE2), ((.95, .75, -.12), (.3, .6, .12), FE), ((1.62, .75, .3), (.12, .2, .2), FE))]; wacholder(k, (1.42, .78, .28), .62); wacholder(k, (-1.78, 0, .85), .55); wacholder(k, (1.92, 0, .85), .7)
    rampe(k, -1.35, .95, .98, 1.4, 0, .8, 9); bx(k, ST4, (1.25, 0, 1.0), (.62, .815, .8)); bx(k, WE, (1.25, 0, 1.462), (.72, .96, .1)); bx(k, WE, (1.622, 0, 1.03), (.1, .955, .9)); bx(k, ATT, (1.25, .96, 1.462), (.75, .05, .13), ohne=()); bx(k, ATT, (1.622, .955, 1.0), (.13, .045, .8), ohne=())
    rampe(k, .95, -.45, .12, .5, .8, 1.5, 7, .78); bx(k, ST4, (-.68, .78, .1), (.46, .735, .8)); bx(k, WE, (-.7, .78, .55), (.5, .9, .1)); bx(k, ATT, (-.7, 1.68, .55), (.53, .05, .13), ohne=())
    haus(k, (-1.32, .78, .13), .95, 1.25, .98, zug=.07, bh=.15, sockel=False, hinten=1, holz='l', zw=((-1, 1),), vorn=lambda k: [fen(k, (x, y, .003), .13, .2) for x in (-.2, .2) for y in (.25, .75)])
    haus(k, (-.1, 1.48, -.9), 2.3, 1.35, 1.3, zug=.1, bh=.18, sockel=False, hinten=4, seit=2, holz='l', luke=False, zw=((-1, 1),), vorn=lambda k: (tuer(k, (-.45, 0, .005), .34, .62), [fen(k, (x, .28, .003), .14, .22) for x in (0, .4, .8)], [fen(k, (x, .86, .003), .14, .22) for x in (-.86, .8)], behang(k, (.12, 1.28, 0), .74, .58)))
    haus(k, (1.32, 1.48, -.95), .8, .95, 1.15, zug=.06, bh=.15, sockel=False, hinten=1, holz='r', zw=((1, 1),), vorn=lambda k: [fen(k, (x, .4, .003), .13, .2) for x in (-.16, .16)])
    haus(k, (.05, 2.88, -.88), 1.4, .9, .95, zug=.06, c=0x8a3f34, bh=.16, sockel=False, hinten=2, holz='', zw=None, stein=False, luke=False, lin=False, vorn=lambda k: [fen(k, (x, .3, .003), .15, .25) for x in (-.42, 0, .42)]); golddach(k, (.05, 3.92, -.88), 1.15, .85, .42); [goldspitze(k, (.05 + x * .62, 3.96, -.88 + z * .4), .5) for x in (1, -1) for z in (1, -1)]; goldspitze(k, (-1.0, 3.0, -.5), .6)
    for x, z, a in ((-2.02, 1.95, (-.6, 3.95, -.55)), (2.02, 1.95, (.7, 3.95, -.55)), (2.05, -1.9, (.72, 3.95, -1.25)), (-2.05, -1.9, (-.62, 3.95, -1.25))): stange(k, HO, (x, 0, z), (x, .62, z), .03, 5); leine(k, a, (x, .6, z), 15 if z > 0 else 10, .12, g=.13)
    yak(k, (-1.35, 0, 1.75), 1.9, s=.72); ti(k, (.35, 0, 1.75), PI, 0xc89a3c, 1., None, 0); ti(k, (.0, 0, 1.95), 2.6, None, .95, None, 2); ti(k, (-.68, 1.5, .25), 0, 0x3f5f7a, .9, None, 1); [fahne(k, (e * .85 + .1, 0, 2.02), 1.3) for e in (1, -1)]; k.mark('spots', (0, 0, 2.05), PI)
# ====================================================================== Höfe (3 × 3)
def n66_barracks_0(k):                                                  # Aufgebot der Täler: Steinhaus, Yakhaarzelt, Speergestell, Übungsplatz
    bod(k, 4.45, 4.45, GND); haus(k, (-.85, 0, -1.3), 2.1, 1.0, 1.2, hinten=3, c=ST4, vorn=vorne(.36, .62, ((-.65, .42), (.65, .42)))); zelt(k, (1.22, 0, -1.2), 1.0, 1.0, .8, -.3); sand(k, (0, 0, .85), 2.9, 1.5, WEG); gestell(k, (1.8, 0, .4), -PI / 2, 4, 1.); [puppe(k, (x, 0, .8), r) for x, r in ((-.75, .3), (.75, -.3))]; [ti(k, (x, 0, 1.35), PI, c, 1., None, q) for x, c, q in ((-.8, GEW[0], 1), (.7, GEW[1], 0))]; mauer(k, (-2.05, -.3), (-2.05, 1.7), .4, .18); fels(k, (2.0, 0, -.3), (.18, .25, .2)); [fahne(k, (e * 1.6, 0, 1.95), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.6), PI)
def n66_barracks_1(k):                                                  # Burg der Lamellenkrieger: Hauptbau zwischen zwei Türmen, Rüstungsständer
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.35), 2.5, 1.3, 1.3, hinten=3, rechts=keins, links=keins, holz='h', zw=None, vorn=vorne(.42, .74, ((-.85, .3), (-.85, .85), (.85, .3), (.85, .85), (0, .98)))); [haus(k, (e * 1.62, 0, -1.25), .98, 2.0, 1.2, zug=.1, bh=.18, hinten=1, holz='h', zw=((e, 1),), **{'links' if e > 0 else 'rechts': lambda k: fen(k, (.2, 1.5, .003), .13, .2)}, vorn=lambda k: (fen(k, (0, .3, .003), .13, .22), behang(k, (0, 1.75, 0), .42, .85))) for e in (1, -1)]
    sand(k, (0, 0, .95), 2.4, 1.4, WEG); gestell(k, (-1.75, 0, .6), PI / 2, 4, 1.); bogenstaender(k, (1.75, 0, .5), -PI / 2, 4, .95); [ti(k, (x, 0, z), r, c, 1., None, 1) for x, z, r, c in ((-.55, .75, .5, GEW[0]), (0, 1.0, 0, GEW[3]), (.55, .75, -.5, GEW[1]))]; [mauer(k, (e * 1.05, 2.0), (e * 1.75, 2.0), .36, .18) for e in (1, -1)]; [fahne(k, (e * 1.98, 0, 1.75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n66_range_0(k):                                                     # Bogenplatz von Kongpo: Scheiben vor der Hofmauer, Zelt, Zuschauer
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.05, -1.9), (.45, -1.9), .72, .24); [target(k, (x, 0, -1.45), 0, 1.) for x in (-1.6, -.8, 0)]; haus(k, (1.4, 0, -1.3), 1.3, .95, 1.2, hinten=1, vorn=vorne(.3, .56, ((.36, .4),), -.12)); [ti(k, (x, 0, .2), PI, c, 1., None, q) for x, c, q in ((-1.2, GEW[0], 0), (-.3, GEW[1], 2))]; bogenstaender(k, (1.85, 0, .4), -PI / 2, 4, 1.); dachl(k, (-1.15, 0, 1.2), 1.5, .85, .85); [krug(k, (-1.5 + .22 * i, 0, 1.15), 1.) for i in range(3)]; ti(k, (-.75, .02, 1.2), 0, None, 1., None, 3, True); wacholder(k, (1.65, 0, 1.45), .95); maste(k, (.35, 1.3, 1.95), (1.35, 1.3, 2.05), 5); fahne(k, (-.1, 0, 1.85), 1.5); k.mark('spots', (0, 0, 1.75), PI)
def n66_range_1(k):                                                     # Haus der Bogenschützen: Schützenturm, Schießlaube, Scheibenwand
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.05, -1.9), (.45, -1.9), .85, .26); [target(k, (x, 0, -1.45), 0, 1.05) for x in (-1.65, -.9, -.15)]; haus(k, (1.35, 0, -1.2), 1.4, 1.3, 1.4, hinten=2, luke=False, vorn=vorne(.32, .62, ((-.42, .3), (-.42, .85), (.42, .85)), .1)); haus(k, (1.4, 1.35, -1.24), .95, 1.0, .95, zug=.06, sockel=False, hinten=1, holz='', vorn=lambda k: behang(k, (0, .88, 0), .46, .62)); dachl(k, (-.75, 0, .75), 2.3, .85, .95); bx(k, ST4, (-.75, 0, .75), (2.3, .07, .85)); [ti(k, (x, .07, .75), PI, c, 1., None, q) for x, c, q in ((-1.45, GEW[0], 0), (-.75, GEW[1], 1), (-.05, GEW[2], 2))]
    bogenstaender(k, (1.85, 0, .35), -PI / 2, 4, 1.); wacholder(k, (1.35, 0, 1.45), .95); leine(k, (.75, 2.3, -.85), (.45, .95, 1.1), 8, .12); [fahne(k, (e * 1.95, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def koppel(k, L): [mauer(k, a, b, .34, .18) for a, b in L]
def n66_stable_0(k):                                                    # Weide: Yakhaarzelt der Hirten, Schattendach, Ponys und Yaks
    bod(k, 4.45, 4.45, GND); zelt(k, (-1.2, 0, -1.25), 1.35, 1.1, .85, .15); dachl(k, (.95, 0, -1.35), 2.0, 1.15, .95, c=0xb9a27c); [ross(k, (x, 0, -1.3), r, c, .98) for x, r, c in ((.5, .1, 0x5a3426), (1.45, -.1, 0xb9a48c))]; koppel(k, (((-2.05, -.2), (-2.05, 1.8)), ((2.05, 1.8), (2.05, -.4)), ((-1.95, 1.98), (-.65, 1.98)), ((.65, 1.98), (1.95, 1.98)))); ross(k, (.95, 0, .7), -.7, 0xc9a878); yak(k, (-1.1, 0, .75), .7, s=1.1); yak(k, (-.2, 0, .35), -.4, 0x7a6858, .9, False); trog(k, (.4, 0, 1.4), .1, .9); ti(k, (1.4, 0, 1.3), -.8, None, 1., None, 0); hayb(k, (-1.65, 0, 1.5), .2); [fahne(k, (e * 1.8, 0, 1.55), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def box_(k, x, c):
    """Boxentor mit Ponykopf in der Hauswand"""
    pol(k, SCHW, [(x - .3, 0), (x + .3, 0), (x + .25, .78), (x - .25, .78)], .008); pol(k, DUNK, [(x - .2, 0), (x + .2, 0), (x + .2, .7), (x - .2, .7)], .014); bx(k, HO, (x, 0, .03), (.4, .3, .04)); bx(k, HO2, (x, .3, .035), (.44, .04, .05)); k.rod(c, (x, .3, -.02), (x, .56, .06), .07, 6, .75); k.rod(c, (x, .57, .05), (x, .46, .23), .05, 6, .7); [k.cone(c, (x + e * .03, .59, .05), .017, .06, 4) for e in (1, -1)]; bx(k, T, (x, .5, .13), (.1, .03, .06), (.5, 0, 0)); k.cone(YAKD, (x, .57, .1), .035, -.12, 4)
    with k.at((x, 0, 0)): volant(k, .56, .86, .07, .08)
def n66_stable_1(k):                                                    # Marstall von Amdo: Boxen im weißen Langhaus, Heuboden, Koppel mit Yak
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.45), 4.0, 1.12, 1.25, hinten=5, vorn=lambda k: (tuer(k, (0, 0, .005), .42, .7), [box_(k, e * x, c) for e in (1, -1) for x, c in ((.78, 0x5a3426), (1.45, 0x9a6a48))])); haus(k, (0, 1.17, -1.47), 1.3, .75, .85, zug=.06, sockel=False, hinten=2, holz='', luke=False, vorn=lambda k: behang(k, (0, .66, 0), .66, .44, bild=False)); yak(k, (-1.4, 0, .75), .6, s=1.15); ross(k, (-.45, 0, .5), .6, 0x7a4630, 1.08); ross(k, (.55, 0, .85), -.7, 0xe2d6c4, 1.08); ross(k, (1.45, 0, .5), -.4, 0x4a342a, 1.); trog(k, (.4, 0, -.25), 0, .9); ti(k, (.05, 0, .95), -.8, None, 1., None, 0)
    koppel(k, (((-2.05, -.5), (-2.05, 1.4)), ((2.05, 1.7), (2.05, -.5)), ((.65, 1.95), (1.95, 1.95)), ((-1.95, 1.95), (-.65, 1.95)))); hayb(k, (1.6, 0, 1.45), .2); [fahne(k, (e * .72, 0, 1.6), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def n66_market_0(k):                                                    # Passmarkt: Stände, Salz, Packyak
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.45), 1.45, 1.0, 1.1, hinten=2, vorn=vorne(.34, .6, ((-.45, .42), (.45, .42)))); [stand66(k, (e * 1.5, 0, -1.0), a, -e * .15) for e, a in ((-1, 0), (1, 2))]; stand66(k, (-1.55, 0, .7), 1, PI / 2); yak(k, (1.4, 0, .5), -.6, s=1.05); sack(k, (.7, 0, .55), 4); [bx(k, (0x4f5a34, 0x6a5a3a)[(i + j) % 2], (-.35 + .2 * i + .08 * j, .1 * j, .25), (.18, .09, .26), ohne=()) for j in range(2) for i in range(3 - j)]; [krug(k, (x, 0, z), 1.1) for x, z in ((.2, 1.0), (.42, 1.15))]; [ti(k, (x, 0, z), r, None, 1., None, q) for x, z, r, q in ((-.6, .85, 2., 2), (.35, -.45, PI, 1), (1.2, 1.35, .5, 0))]; wacholder(k, (-1.85, 0, 1.75), .8); korb(k, (1.75, 0, 1.3), 1.2, 0x4f5a34); [fahne(k, (e * .9, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n66_market_1(k):                                                    # Karawanenhof an der Teestraße: Lagerhaus mit Laube, Salzwaage, vier Stände
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.55), 3.8, 1.35, 1.0, hinten=5, vorn=lambda k: (tuer(k, (0, .0, .005), .42, .74), [fen(k, (x, y, .003), .14, .22) for x in (-1.45, -.95, .95, 1.45) for y in (.32, .88)], fen(k, (0, .98, .003), .15, .2))); [stand66(k, (x, 0, z), a, r) for x, z, a, r in ((-1.6, .2, 0, .7), (1.6, .2, 3, -.7), (-1.55, 1.35, 2, .9), (1.55, 1.35, 1, -.9))]
    [stange(k, 0x7c3f2c, (x, 0, -.62), (x, .8, -.62), .036, 6) for x in (-.7, -.35, .35, .7)]; bx(k, HO2, (0, .8, -.62), (1.62, .06, .12), ohne=()); k.add([(-.85, 1.06, -.98), (.85, 1.06, -.98), (.85, .87, -.5), (-.85, .87, -.5)], [(3, 2, 1, 0), (0, 1, 2, 3)], T, 't')
    [stange(k, HO2, (x, 0, .5), (0, .82, .5), .024, 4) for x in (-.2, .2)]; k.rod(GOLD, (-.26, .72, .5), (.26, .72, .5), .012, 4); [(k.rod(ROPE, (x, .72, .5), (x, .46, .5), .005, 3), lat(k, [(.03, .42), (.09, .46)], GOLD, 7, (x, 0, .5), cap=c)) for x, c in ((-.25, 0xfafafa), (.25, EISEN))]; ti(k, (0, 0, .15), 0, GEW[2], 1., None, 0); ti(k, (.1, 0, 1.0), PI, None, 1., None, 2); ti(k, (-.55, 0, 1.45), 1.2, None, 1., None, 3); sack(k, (.5, 0, 1.6), 4); leine(k, (-1.72, 1.55, -1.1), (-2.02, 1.65, .8), 7, .1); leine(k, (1.72, 1.55, -1.1), (2.02, 1.65, .8), 7, .1); [fahne(k, (e * 2.05, 0, .82), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
KRAUT = (0x8e6bd8, WAC2, 0xe8b93c, WAC)
def n66_temple_0(k):                                                    # Haus der Heilkundigen: weißes Haus, Kräuterbeete, Kessel
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.2), 2.1, 1.15, 1.35, hinten=3, vorn=lambda k: (tuer(k, (0, 0, .005), .36, .64), [fen(k, (e * .7, .45, .003)) for e in (1, -1)], heil(k, (0, .97, .05), .1))); [beet(k, (e * 1.35, 0, z), 1.0, .5, 4, 0, KRAUT, ST4) for e in (1, -1) for z in (.45, 1.3)]; kessel(k, (.42, 0, .45), 1.05); haus(k, (-1.65, 0, -1.45), .8, .75, .9, zug=.05, bh=.12, hinten=1, holz='', zw=None, luke=False, c=ST4, vorn=lambda k: fen(k, (0, .28, .003), .11, .16)); wacholder(k, (1.65, 0, -1.4), 1.15); dachl(k, (1.45, 0, -.65), .8, .55, .62); [k.rod(WAC2, (1.2 + .13 * i, .62, -.42), (1.2 + .13 * i, .42, -.42), .035, 4, .4) for i in range(5)]; ti(k, (.5, 0, .95), -2.6, WE, 1., None, 2); ti(k, (-.4, 0, .75), .4, None, 1., None, 0); krug(k, (-1.0, 0, -.2), .9); [fahne(k, (e * 1.95, 0, 1.9), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def n66_temple_1(k):                                                    # Heilkundeschule auf dem Eisenberg: zwei Stufen am Fels, Kräutergärten, Tuchleinen
    bod(k, 4.45, 4.45, GND); stumpf(k, FE2, (0, 0, -1.2), 3.9, 1.9, 3.65, 1.7, .4); [fels(k, p, s) for p, s in (((-1.9, 0, -1.2), (.2, .4, .4)), ((1.9, 0, -1.1), (.2, .45, .4)), ((-1.3, 0, -.2), (.28, .22, .16)), ((1.3, 0, -.2), (.28, .22, .16)))]; haus(k, (0, .4, -1.2), 2.3, 1.3, 1.4, sockel=False, hinten=4, rechts=keins, links=keins, vorn=lambda k: (tuer(k, (0, 0, .005), .38, .66), [fen(k, (e * .78, y, .003)) for e in (1, -1) for y in (.28, .84)], heil(k, (0, 1.05, .05), .12))); haus(k, (0, 1.75, -1.25), 1.35, .85, .95, zug=.06, sockel=False, hinten=2, vorn=lambda k: [fen(k, (x, .3, .003), .14, .22) for x in (-.35, 0, .35)]); [haus(k, (e * 1.42, .4, -1.3), .75, .85, 1.0, zug=.05, sockel=False, hinten=1, holz='h', zw=((e, 1),), **{'links' if e > 0 else 'rechts': keins}, vorn=lambda k: fen(k, (0, .34, .003))) for e in (1, -1)]
    stu(k, (0, 0, -.28), 1.0, 4, .17, .1, ST4); lat(k, [(.42, 0), (.38, .16), (.3, .16), (.28, .1)], [ST2, ST4, ST2], 12, (0, 0, 1.15), cap=0x4f9fb4); [beet(k, (e * 1.35, 0, 1.35), 1.0, .5, 4, 0, KRAUT, ST4) for e in (1, -1)]; [beet(k, (e * 1.35, 0, .55), 1.0, .45, 4, 0, KRAUT[1:] + KRAUT[:1], ST4) for e in (1, -1)]; [leine(k, (e * .65, 2.75, -.85), (e * 2.0, 1.35, 1.6), 10, .12) for e in (1, -1)]; ti(k, (.55, 0, .72), -.6, WE, 1., None, 2); ti(k, (-.55, 0, .75), .4, None, 1., None, 0); [fahne(k, (e * 2.0, 0, 1.62), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.9), PI)
def esse(k, p, s=1.):
    """Gemauerte Esse mit Glut und Blasebalg"""
    with k.at(p, 0, s): rahmen(k, [(.72, .6, 0), (.68, .56, .34), (.74, .62, .34), (.74, .62, .4), (.44, .38, .62), (.3, .28, 1.15), (.36, .34, 1.15), (.36, .34, 1.22)], [ST, ST4, ST2, ST, ST, ST3, ST3], DUNK); bx(k, SCHW, (0, .06, .27), (.38, .24, .04)); pol(k, EMBER, [(-.13, .1), (.13, .1), (.13, .25), (-.13, .25)], .295, 'g'); k.mark('smoke', (0, 1.3, 0)); k.ball(HO2, (.55, .18, .1), (.16, .1, .12), 0, .05); k.rod(EISEN, (.42, .16, .1), (.32, .16, .1), .025, 4); bx(k, HO, (.55, .26, .1), (.26, .03, .2), ohne=())
def rohr(k, p, ry=0, s=1.):
    """Bronzerohr auf Holzböcken"""
    with k.at(p, ry, s): [bx(k, HO2, (0, 0, z), (.5, .16, .12)) for z in (-.3, .3)]; lat(k, [(.15, 0), (.12, .06), (.11, .5), (.085, .88), (.115, .92), (.115, .98)], [BRONZE, BRONZE, BRONZE, GOLD, BRONZE], 9, (0, .27, -.48), rx=PI / 2, cap=DUNK)
def steine(k, p, n=6): x, y, z = p; [k.rock(mix(ST, ST2, k.R()), (x + a, y + b, z + c), .13, 9) for a, b, c in ((0, 0, 0), (.22, 0, .04), (.1, 0, .2), (.1, .16, .08), (-.18, 0, .14), (-.05, .15, .12))[:n]]
def n66_siege_0(k):                                                     # Werkhof: Essen, Schleuder in Arbeit, Lawinensteine, Bronzerohr
    bod(k, 4.45, 4.45, GND); mauer(k, (-1.95, -2.0), (1.95, -2.0), .62, .22); [esse(k, (x, 0, -1.4), 1.1) for x in (-1.5, -.4)]; dachl(k, (1.25, 0, -1.25), 1.5, 1.05, 1.0); brt(k, (1.2, 0, -1.3), 4, .5, 1.0, 0, CUT, HO); onager(k, (-.75, 0, .85), .3, .85); rohr(k, (1.25, 0, .4), -.4); steine(k, (.3, 0, .35)); ti(k, (.35, 0, 1.2), -.5, 0x7a5a3a, 1., None, 3); ti(k, (-.1, 0, -.6), PI, 0x7a5a3a, 1., None, 2); ti(k, (1.75, 0, 1.05), -1.2, None, 1., None, 2); yak(k, (-1.75, 0, 1.5), .4, s=.85); bx(k, HO2, (.35, 0, -.35), (.4, .1, .3)); [stange(k, EISEN, (.2, .13 + .05 * i, -.42 + .07 * i), (.52, .13 + .05 * i, -.42 + .07 * i), .025, 4, ende=True, anfang=True) for i in range(3)]; [fahne(k, (e * 1.95, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (.3, 0, 1.6), PI)
# ====================================================================== kleine Bauten
def n66_tower_0(k):                                                     # Wachturm am Pass
    bod(k, 2.85, 2.85, GND); haus(k, (0, 0, -.25), 1.4, 1.8, 1.35, zug=.14, bh=.18, hinten=1, holz='h', luke=False, vorn=lambda k: (tuer(k, (0, 0, .005), .28, .54), fen(k, (0, 1.05, .003), .14, .24))); ti(k, (.1, 1.85, -.2), .2, GEW[0], 1., None, 1); schild_(k, (.6, 0, .6), .2); mauer(k, (-1.25, .85), (-.6, 1.2), .24, .15, ST4, False); wacholder(k, (-1.05, 0, .2), .7); [fels(k, p, s) for p, s in (((1.1, 0, -.7), (.2, .24, .2)), ((-1.1, 0, -.9), (.18, .3, .2)))]; leine(k, (.5, 2.0, .3), (1.15, .95, .9), 6, .06); fahne(k, (1.15, 0, .95), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n66_tower_1(k):                                                     # Wehrturm von Kham: hoher Steinturm mit Wehrgang und Wandtuch
    bod(k, 2.85, 2.85, GND); haus(k, (0, 0, -.25), 1.65, 2.45, 1.55, zug=.2, bh=.22, holz='', hinten=1, zw=((1, 1), (-1, 1), (1, -1), (-1, -1)), luke=False, rechts=lambda k: [fen(k, (0, y, .003), .13, .22) for y in (.5, 1.2, 1.8)], links=lambda k: [fen(k, (0, y, .003), .13, .22) for y in (.5, 1.2, 1.8)], vorn=lambda k: (tuer(k, (0, 0, .005), .32, .6), [fen(k, (e * .42, 1.05, .003), .12, .2) for e in (1, -1)], behang(k, (0, 2.25, 0), .56, .98)))
    [ti(k, (x, 2.5, z), r, c, 1., None, q) for x, z, r, c, q in ((.28, .05, .3, GEW[1], 1), (-.25, -.35, PI, GEW[0], 0))]; [fels(k, p, s) for p, s in (((1.1, 0, -.85), (.2, .34, .24)), ((-1.12, 0, -.8), (.2, .4, .24)), ((-1.1, 0, .35), (.15, .16, .15)))]; [schild_(k, (e * .72, 0, .68), e * .2) for e in (1, -1)]; mauer(k, (-1.25, 1.1), (-.55, 1.25), .24, .15, ST4, False); fahne(k, (1.18, 0, .9), 1.6); k.mark('spots', (0, 0, 1.2), PI)
def n66_arms_0(k):                                                      # Schmiede: Esse, Amboss unter Zelttuch, Klingen, Lamellen
    bod(k, 2.85, 2.85, GND); esse(k, (-.75, 0, -.75), 1.25); dachl(k, (.65, 0, -.6), 1.2, 1.2, .95); amb(k, (.45, 0, -.5), .2); ti(k, (.75, 0, -.55), -1.4, 0x7a5a3a, 1., None, 2); lat(k, [(.14, 0), (.16, .22)], HO2, 8, (1.0, 0, -.2), cap=0x3f7f9a); gestell(k, (.55, 0, .75), -.2, 3, .85)
    with k.at((-.85, 0, .55), .5): k.rod(HO2, (0, 0, 0), (0, .62, 0), .025, 5); k.rod(HO, (-.17, .5, 0), (.17, .5, 0), .02, 4); lat(k, [(.13, .16), (.12, .24), (.125, .24), (.11, .33), (.115, .33), (.1, .42), (.105, .42), (.09, .53), (.04, .57)], [0x6c757e, 0xa3acb4, 0xa3acb4, 0x6c757e, 0x6c757e, 0xa3acb4, 0xa3acb4, T], 8, s=(1, 1, .75)); lat(k, [(.075, .6), (.07, .68), (.02, .76)], [0xa3acb4, GOLD], 7)
    ti(k, (-.35, 0, .85), .5, None, 1., None, 1); krug(k, (-1.15, 0, -.05), .9); fahne(k, (1.2, 0, .35), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n66_know_0(k):                                                      # Haus der Gelehrten: Bücherhaus, Sternenbeobachter auf dem Dach, Lesepult
    bod(k, 2.85, 2.85, GND); haus(k, (-.35, 0, -.65), 1.75, 1.05, 1.2, hinten=2, holz='h', luke=False, vorn=vorne(.31, .58, ((-.58, .42), (.58, .42)), gw=.12)); [k.tube(GOLD, [(-.5 + math.cos(a) * .22 * (q == 0), 1.62 + math.sin(a) * .22, -.7 + math.cos(a) * .22 * (q == 1)) for a in [i * TAU / 10 for i in range(11)]], .014, 4) for q in (0, 1)]; lat(k, [(.12, 1.09), (.05, 1.16), (.03, 1.42)], HO2, 7, (-.5, 0, -.7)); k.ball(0x3f78c0, (-.5, 1.62, -.7), .07, 0); ti(k, (-.12, 1.1, -.6), -1.6, GEW[1], .95, None, 0)
    haus(k, (1.0, 0, -.75), .8, 1.55, .85, zug=.07, hinten=1, holz='', zw=((1, 1),), vorn=lambda k: (fen(k, (0, .4, .003), .13, .2), fen(k, (0, 1.0, .003), .13, .2))); bx(k, HO, (-.6, .3, .6), (.5, .045, .32), (.25, 0, 0)); bx(k, HO2, (-.6, 0, .58), (.07, .3, .07)); bx(k, WE3, (-.6, .345, .6), (.38, .02, .24), (.25, 0, 0)); [bx(k, HO, (.7, y, .55), (.62, .035, .26), ohne=()) for y in (.12, .36)]; [stange(k, HO2, (.7 + x, 0, .55 + z), (.7 + x, .4, .55 + z), .02, 4) for x in (-.28, .28) for z in (-.1, .1)]; [bx(k, c, (.48 + .15 * i, y, .55), (.13, .07, .2), ohne=()) for i, (c, y) in enumerate(((T, .155), (0xc89a3c, .155), (0x3f5f7a, .155), (T, .155)))]; [bx(k, c, (.52 + .18 * i, .395, .55), (.15, .06, .2), ohne=()) for i, c in enumerate((0xc89a3c, T, 0x7a4a34))]
    ti(k, (-.6, 0, .98), PI, WE, 1., None, 2); ti(k, (.2, 0, .95), -1.4, None, .9, None, 0, True); leine(k, (.62, 1.75, -.35), (-1.1, 1.2, .35), 8, .1); stange(k, HO, (-1.1, 0, .35), (-1.1, 1.25, .35), .024, 4); fahne(k, (1.2, 0, 1.05), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def ecke(frei, z): return lambda k: [fen(k, (0, y, .003), .14, .22) for y in ((.5, 1.1) if frei else (1.18 if z > 0 else 1.45,))]      # Turmseite: an der Ringmauer nur ein Fenster über der Krone
def torsturz(k, W):
    with k.at((0, 0, W)): rahmen(k, [(1.1, .5, 1.22), (1.1, .5, 1.42), (1.16, .56, 1.42), (1.16, .56, 1.47)], [ATT, SCHW2, SCHW], ST); [rau(k, WE3, -.36 + .18 * i, 1.32, .03, .03, .256) for i in range(5)]
def n66_castle_0(k):                                                    # Bergfestung: Ringmauer mit Türmen, Torhaus, gestufter Hauptbau auf Fels
    bod(k, 6.0, 6.0, GND, 24); W = 2.4
    for a, b in (((W, -W), (-W, -W)), ((-W, -W), (-W, W)), ((W, W), (W, -W)), ((-W, W), (-1.0, W)), ((1.0, W), (W, W))): mauer(k, a, b, 1.0, .34)
    [haus(k, (x * W, 0, z * W), 1.02, 1.95 if z < 0 else 1.65, 1.02, zug=.12, bh=.18, holz='', luke=False, zw=((x, z),), vorn=ecke(z > 0, z), hinten=ecke(z < 0, z), rechts=ecke(x > 0, z), links=ecke(x < 0, z)) for x in (1, -1) for z in (1, -1)]
    [haus(k, (e * .82, 0, W), .72, 1.55, .85, zug=.07, hinten=1, rechts=keins, links=keins, holz='', luke=False, zw=((e, 1),), vorn=lambda k: behang(k, (0, 1.4, 0), .38, .85)) for e in (1, -1)]; bx(k, HO2, (0, 1.12, W), (1.1, .1, .6), ohne=()); torsturz(k, W); bx(k, HO, (0, 0, W - .1), (.92, 1.12, .08)); [bx(k, BRONZE, (0, y, W - .1), (.93, .05, .1), ohne=()) for y in (.25, .7)]; [pol(k, SCHW2, [(-.01, .02), (.01, .02), (.01, 1.1), (-.01, 1.1)], W - .055) for _ in (0,)]
    stumpf(k, FE2, (0, 0, -1.0), 3.0, 2.0, 2.75, 1.75, .4); [fels(k, p, s) for p, s in (((-1.5, 0, -.6), (.2, .35, .3)), ((1.5, 0, -.8), (.2, .4, .3)))]; haus(k, (0, .4, -1.0), 2.4, 1.5, 1.5, zug=.1, bh=.18, sockel=False, hinten=3, seit=2, vorn=lambda k: (tuer(k, (0, 0, .005), .44, .78), [fen(k, (e * .8, y, .003), .15, .25) for e in (1, -1) for y in (.35, .98)], fen(k, (0, 1.08, .003), .15, .22))); haus(k, (0, 1.95, -1.04), 1.4, 1.05, 1.05, zug=.07, sockel=False, hinten=2, vorn=lambda k: behang(k, (0, .92, 0), .72, .68)); stu(k, (0, 0, -.15), .9, 4, .17, .1, ST4); [leine(k, (e * .62, 3.15, -.65), (e * 2.05, 1.85, 2.05), 12, .15) for e in (1, -1)]
    gestell(k, (-1.75, 0, .2), PI / 2, 4, 1.); steine(k, (1.55, 0, .6)); wacholder(k, (1.75, 0, -.2), .9); ti(k, (.4, 0, .9), .3, None, 1.05, None, 1); ti(k, (-.4, 0, .9), -.3, None, 1.05, None, 1); ti(k, (-1.0, 0, 1.45), .8, None, 1., None, 0); [fahne(k, (e * 1.38, 0, 2.82), 2.3) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
# ====================================================================== Lager (3 × 2) und Hafen
def n66_store_0(k):                                                     # Vorratshaus: Gerste, Teeziegel, Buttersäcke
    bod(k, 4.4, 2.9, GND); haus(k, (-.85, 0, -.55), 2.4, 1.15, 1.3, hinten=3, vorn=vorne(.42, .66, ((-.8, .5), (.8, .5)))); dachl(k, (1.25, 0, -.6), 1.5, 1.2, .95); [bx(k, (0x4f5a34, 0x6a5a3a)[(i + j) % 2], (.85 + .26 * i + .06 * (j % 2), .13 * j, -.7), (.24, .12, .4), ohne=()) for j in range(3) for i in range(3 - (j == 2))]; sack(k, (1.55, 0, -.25), 4); gerste_garben(k, (.35, 0, .75)); [krug(k, (x, 0, z), 1.3) for x, z in ((-1.95, .45), (-1.75, .7))]; yak(k, (1.35, 0, .75), -1.1, s=.95); ti(k, (-.35, 0, .85), PI, None, 1., None, 0); [korb(k, (x, 0, z), 1.3, c) for x, z, c in ((-1.15, .65, GER), (-.95, .95, 0xf6ecc8))]; fahne(k, (2.0, 0, 1.1), 1.6); k.mark('spots', (0, 0, 1.15), PI)
def gerste_garben(k, p): x, y, z = p; [(lat(k, [(.1, 0), (.045, .2), (.11, .38)], [GER2, GER], 7, (x + a, y, z + b), cap=GER), lat(k, [(.055, .17), (.055, .22)], T, 7, (x + a, y, z + b), cap=False)) for a, b in ((0, 0), (.24, .05), (.1, .22))]
def n66_wood_0(k):                                                      # Holzplatz: Kiefernstämme aus Kongpo, Sägebock, Wacholder
    bod(k, 4.4, 2.9, GND); dachl(k, (-1.15, 0, -.7), 1.7, 1.05, .95, c=0xb9a27c); brt(k, (-1.15, 0, -.75), 5, .5, 1.1, 0, 0xc98a5a, HO); stp(k, (.95, 0, -.85), 3, 4, 1.5, .115, 0, 0x7a5a42, 0xc09468)
    with k.at((-.35, 0, .65)): [k.beam(HO2, (x + s * .14, 0, 0), (x - s * .12, .48, 0), .05, .05, 0) for x in (-.3, .3) for s in (1, -1)]; lg(k, (0, .32, 0), 1.0, .085, 0, HO)
    wacholder(k, (1.85, 0, .55), 1.05); wacholder(k, (-1.85, 0, .75), .85); axe(k, (.55, .1, .75), .4, .3, .55); ti(k, (-.35, 0, .3), 0, 0x7a5a3a, 1., None, 3); ti(k, (.6, 0, .35), .6, None, 1., None, 2); yak(k, (-1.15, 0, .65), .5, s=.9); [pol(k, T, [(-.5, .0), (.5, .0), (.5, .16), (-.5, .16)], .0) for _ in ()]; fahne(k, (1.15, 0, 1.15), 1.5); k.mark('spots', (.2, 0, 1.0), PI)
def n66_stone_0(k):                                                     # Steinbruch: Felswand, Quader, Türkisader
    bod(k, 4.4, 2.9, GND); [bx(k, (FE, FE2, FE3, FE)[i], (x, 0, z), (w, h, d)) for i, (x, z, w, h, d) in enumerate(((-1.5, -1.0, 1.1, 1.25, .65), (-.5, -1.08, .95, .85, .5), (.35, -1.1, .8, .5, .45), (-1.75, -.52, .63, .5, .35)))]; [bx(k, c, p, d) for c, p, d in ((FE3, (-1.72, 1.25, -1.05), (.5, .28, .42)), (FE2, (-.75, .85, -1.12), (.42, .2, .34)))]; [k.rock(0x2f9c98, (x, y, z), .06, 6) for x, y, z in ((-1.35, .7, -.68), (-1.2, .85, -.68), (-1.05, .72, -.68), (-.5, .4, -.83), (-.35, .5, -.83))]; [fels(k, p, s) for p, s in (((-2.0, 0, -.95), (.22, .8, .28)), ((.85, 0, -1.15), (.3, .3, .22)), ((0, 0, -.6), (.16, .13, .15)))]
    [bx(k, ST4, (x, y, z), (.36, .22, .26), (0, r, 0)) for x, y, z, r in ((.9, 0, .1, .1), (1.32, 0, .05, -.1), (1.1, .22, .08, .2), (-.95, 0, .55, .1))]; leiter(k, (-.55, 0, -.5), (-.55, .9, -.84)); yak(k, (1.6, 0, .75), -.5, s=.95); ti(k, (-1.1, 0, .0), PI, 0x7a5a3a, 1., None, 3); ti(k, (.55, 0, .55), .6, None, 1., None, 2); lat(k, [(.1, 0), (.17, .1), (.18, .13)], WEI_, 9, (.05, 0, .95), cap=0x2f9c98); [perle(k, 0x58c0ba, (.05 + x, .15, .95 + z), .03) for x, z in ((.05, .02), (-.06, .04), (0, -.06))]; karre(k, (-1.65, 0, .7), .3, (ST, ST4), HO2); fahne(k, (2.0, 0, 1.15), 1.6); k.mark('spots', (-.1, 0, 1.15), PI)
def hautboot(k, p, ry=0, s=1., kiel=False):
    """Kleines Boot aus Yakhaut über Weidengestell; kiel = umgedreht zum Trocknen"""
    with k.at(p, ry, s):
        if kiel: rahmen(k, [(.74, 1.12, 0), (.7, 1.06, .16), (.5, .8, .3)], [0x5c3f2e, 0x6e4c36], 0x7a563c); [bx(k, WEI_, (0, .3, z), (.52, .015, .03), ohne=()) for z in (-.25, .25)]
        else: rahmen(k, [(.46, .74, -.1), (.66, 1.02, .05), (.74, 1.12, .22), (.78, 1.16, .22), (.78, 1.16, .26), (.68, 1.06, .26), (.6, .92, .05)], [0x5c3f2e, 0x6e4c36, WEI_, WEI_, WEI_, 0x4a3226], 0x7a5a42); [bx(k, HO, (0, .16, z), (.68, .03, .1), ohne=()) for z in (-.22, .2)]; k.rod(HO, (.3, .27, .4), (-.45, .3, -.2), .014, 4)
def n66_harbor_0(k):                                                    # Fähre am Tsangpo: Lagerhaus, Leuchtturm, Hautboote am Kai und zum Trocknen
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, ST2, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, ST4, 0xa79c8e, .36, .205); [steg(k, x, .7, .25, 2.7, (HO, HO2), HOD) for x in (-1.45, .45)]; stu(k, (1.45, -.45, .27), .5, 5, .1, .13, ST4); haus(k, (-.85, 0, -1.9), 2.3, 1.2, 1.1, hinten=3, vorn=vorne(.4, .7, ((-.7, .5), (.7, .5))))
    haus(k, (1.35, 0, -1.8), 1.15, 1.75, 1.1, zug=.14, bh=.18, hinten=1, holz='', luke=False, zw=None, vorn=lambda k: (fen(k, (0, .35, .003), .14, .24), behang(k, (0, 1.58, 0), .44, .72))); lat(k, [(.1, 1.8), (.16, 2.0), (.27, 2.06), (.28, 2.12)], [SCHW, SCHW2, SCHW], 9, (1.35, 0, -1.8), cap=SCHW); lat(k, [(.18, 2.1), (.13, 2.25), (0, 2.46)], [EMBER, GLOW], 7, (1.35, 0, -1.8), m='g'); k.mark('fire', (1.35, 2.18, -1.8))
    hautboot(k, (-.5, -.05, 1.35), .05, 1.05); hautboot(k, (1.4, -.05, 1.95), -.15, 1.); hautboot(k, (-1.0, .2, -.42), PI / 2 + .1, .62, True); sack(k, (-.25, .2, -.5), 4); [krug(k, (x, .2, z), 1.1) for x, z in ((.55, -.55), (.78, -.45))]; bx(k, HO, (1.15, .2, -.5), (.36, .26, .3)); bx(k, T, (1.15, .455, -.5), (.38, .03, .32), ohne=()); [mast(k, (x, .2, .1), 1.6, .62, .42) for x in (-2.0, 2.0)]; ti(k, (.45, .22, .3), 0, GEW[1], 1., None, 3); ti(k, (-1.55, .22, -.05), .5, None, 1., None, 0); leine(k, (-1.98, 1.2, .1), (-1.9, 1.3, -1.35), 6, .1); k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def tuerfl(k, L, y, h): [pol(k, c, [(x0, y), (x1, y), (x1, y + h), (x0, y + h)], .008) for x0, x1, c in L]
def n66_walls_c(k):                                                     # Pfosten: weißer Steinturm mit braunrotem Band, Wandtuch und Tuchzweig
    k.ao = .6; k.aos = .5; rahmen(k, [(.72, .72, 0), (.7, .7, .12), (.65, .65, .12), (.52, .52, 1.06), (.6, .6, 1.06), (.6, .6, 1.1), (.56, .56, 1.1), (.56, .56, 1.25), (.64, .64, 1.25), (.64, .64, 1.3), (.4, .4, 1.3), (.4, .4, 1.22)], [ST2, ST4, WE, WE2, WE3, WE3, ATT, SCHW2, SCHW, ST, WE2], DACH)
    for q in 'vhrl':
        with seite(k, q, .67, .67, .52, .52, 1.06): pol(k, T, [(-.13, .42), (.13, .42), (.13, .98), (-.13, .98)], .012); pol(k, GOLD, [(-.13, .46), (.13, .46), (.13, .49), (-.13, .49)], .018)
    stange(k, HO2, (0, 1.22, 0), (0, 1.75, 0), .022, 5); [k.add([(0, y, 0), (0, y - .09, 0), (e * .2, y - .1, .02), (e * .21, y - .015, .02)], [(0, 1, 2, 3), (3, 2, 1, 0)], c, mt(c)) for y, e, c in ((1.74, 1, T), (1.63, -1, WE3), (1.52, 1, 0xe8b93c))]; perle(k, GOLD, (0, 1.77, 0), .035)
def lauf(k, x0, x1, B=2):
    """Mauerstück entlang x: weiße Böschung auf Bruchstein, weißer Strich, braunrotes Band, Steinplatten"""
    S = [(.26, 0), (.25, .12), (.21, .12), (.155, .74), (.19, .74), (.19, .77), (.17, .77), (.17, .9), (.215, .9), (.215, .95)]; C = [ST2, ST4, WE, WE2, WE3, WE3, ATT, SCHW2, SCHW2]; m = (x0 + x1) / 2
    for s in (1, -1):
        for i in range(len(S) - 1): (a, y), (b, z) = S[i], S[i + 1]; F = [(x0, y, s * a), (x1, y, s * a), (x1, z, s * b), (x0, z, s * b)]; k.add(F, [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], C[i], jit=.04)
        with k.at((m, 0, 0), 0 if s > 0 else PI):
            [pol(k, (T, WE3)[i % 2], [(x - .035, .795), (x + .035, .795), (x + .035, .875), (x - .035, .875)], .176) for i in range(4) for x in [(x1 - x0) * ((i + .5) / 4 - .5)]]
            with k.at((0, .12, .21), 0, 1, -math.atan2(.055, .62)): [pol(k, SCHW, [(x - .07, .2), (x + .07, .2), (x + .05, .42), (x - .05, .42)], .006) for x in [(x1 - x0) * ((i + .5) / B - .5) for i in range(B)]]; [pol(k, DUNK, [(x - .025, .23), (x + .025, .23), (x + .025, .38), (x - .025, .38)], .011) for x in [(x1 - x0) * ((i + .5) / B - .5) for i in range(B)]]; pol(k, tint(WE, .9), [(-.06, .08), (.05, .085), (.045, .125), (-.055, .125)], .004)
    k.add([(x0, .95, .215), (x1, .95, .215), (x1, .95, -.215), (x0, .95, -.215)], [(0, 1, 2, 3)], ST)
def n66_walls_a(k):                                                     # Mauerstück mit Brennholz auf der Krone
    k.ao = .6; k.aos = .35; lauf(k, 0, .75)
    with k.at((.375, .95, 0)): reisig(k, .5, .2, .1)
def n66_gates(k):                                                       # Stadttor: zwei weiße Türme, braunroter Sturz, Tuchleinen
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        lauf(k, *sorted((s * 1.65, s * 2.25)), 1); k.add([(s * 2.25, y, z) for y, z in ((0, .26), (.95, .19), (.95, -.19), (0, -.26))], [(0, 3, 2, 1) if s > 0 else (0, 1, 2, 3)], WE)
        haus(k, (s * 1.22, 0, 0), .98, 1.7, .98, zug=.12, bh=.2, holz='', luke=False, zw=((s, 1), (s, -1)), hinten=1, rechts=lambda k: None, links=lambda k: None, vorn=lambda k: behang(k, (0, 1.52, 0), .46, .82))
    bx(k, HO2, (0, 1.3, 0), (1.62, .1, .5), ohne=()); rahmen(k, [(1.6, .46, 1.4), (1.6, .46, 1.43), (1.6, .42, 1.43), (1.6, .42, 1.6), (1.62, .52, 1.6), (1.62, .52, 1.65)], [WE3, WE3, ATT, SCHW2, SCHW], ST)
    for e in (0, PI):
        with k.at((0, 0, 0), e): [rau(k, WE3, -.6 + .2 * i, 1.515, .035, .035, .216) for i in range(7)]; k.add([(-.68, 1.3, .252), (.68, 1.3, .252), (.68, 1.14, .3), (-.68, 1.14, .3)], [(3, 2, 1, 0), (0, 1, 2, 3)], T, 't')
        leine(k, (-.72, 1.95, .36 * (1 if e == 0 else -1)), (.72, 1.95, .36 * (1 if e == 0 else -1)), 8, .1)
    with k.part('door', (0, 0, 0)): [bx(k, mix(0x7c3f2c, 0x693424, k.R()), (-.595 + i * .17, .04, 0), (.155, 1.05, .08), ohne=()) for i in range(8)]; [bx(k, BRONZE, (0, y, 0), (1.36, .06, .11), ohne=()) for y in (.22, .52)]; [k.ball(GOLD, (x, y, e * .06), .024, 0) for x in (-.42, -.14, .14, .42) for y in (.25, .55) for e in (1, -1)]; bx(k, T, (0, .74, 0), (1.32, .2, .1), ohne=())
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_66|fhome_66_\d(_[bc])?|uniq_66|n66_\w+)$', n)}
