# Volk 65 Nubier (Reich von Kusch), frei nach der Geschichte: steile, schmale Pyramiden mit kleinem Torvorbau wie in Meroe, Lehmhäuser mit runden Ecken, Hornzinnen und bemalten Dreiecksbändern,
# Pylontore und Säulenhallen aus rötlichem Sandstein, runde Hütten mit glattem Strohhelm, Hochöfen der Eisenschmelzer mit Schlackehügeln, Wasserbecken (Hafir) mit Löwen, Dumpalmen mit gegabeltem Stamm,
# rot-schwarze Kerma-Becher. Keine Götterbilder, keine Schrift. Spielerfarbe in den Dreiecksbändern, auf Pyramidengurten, Vorhängen, Wandtüchern und Fahnen.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Volksbau Pyramidenfeld, alle Bauten, Mauern, Tor.
from contextlib import contextmanager
from imm import *
from schlank import kiste, schlauch, stange, perle
from berber import pol, rau, seite
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
LE, LE2, LE3, LE4 = 0xc67c50, 0xa45f3c, 0x7a432c, 0xe0a578                # rötlicher Lehm, dunkler, Sockel, hell
SA, SA2, SA3, SA4 = 0xcf9562, 0xb0764a, 0x80523a, 0xe9c08e                # Sandstein
KA, ROT, OCK, SCHW = 0xf7eedb, 0xa6382a, 0xe2a23a, 0x33241f                # Malfarben: Kalkweiß, Rot, Ocker, Ruß
HO, HO2, HOD = 0x9a6a40, 0x6e4a2e, 0x44291c                             # Palm- und Akazienholz
ST, ST2, ST3 = 0xd6b56a, 0xb48f4c, 0xe8cf90                             # Stroh
GND, GND2, WEG = 0xd9ae78, 0xc08f5c, 0xe8c896                           # Wüstensand
GR, GR2, GR3 = 0x7f9c48, 0x5f8038, 0xa3b65c                             # Dumpalme, Akazie
DUNK, EISEN, SCHL = 0x2c1a14, 0x5a5f66, 0x3b3330                         # Öffnung, Eisen, Schlacke
HAUT = (0x5a3826, 0x6e4630, 0x482c20, 0x80533a)
GEW = (0xf4e6c8, 0xb23c30, 0xe0a23c, 0x2f6d6a, 0x7a3a5a)                   # gewebte Gewänder
# ====================================================================== Grundformen
def ring(w, d, r, y):
    """Rechteck mit runden Ecken (12 Punkte)"""
    P = []
    for i in range(4):
        cx, cz = ((1, 1), (1, -1), (-1, -1), (-1, 1))[i]; cx *= w / 2 - r; cz *= d / 2 - r
        for j in range(3): a = i * PI / 2 + j * PI / 4; P.append((cx + math.sin(a) * r, y, cz + math.cos(a) * r))
    return P
def huelle(k, R, C, deckel=None, jit=.04):
    """Wände aus gerundeten Rechtecken R = [(w, d, r, y), …], je Lage eine Farbe"""
    P = [ring(*q) for q in R]
    for j in range(len(R) - 1): c = C[min(j, len(C) - 1)] if isinstance(C, list) else C; k.add(P[j] + P[j + 1], [(i, (i + 1) % 12, 12 + (i + 1) % 12, 12 + i) for i in range(12)], c, mt(c), jit=jit)
    if deckel: k.add(P[-1], [tuple(range(12))], deckel, mt(deckel), jit=.02)
def dreiecke(k, w, y, h, n=None, z=.008, c=T, c2=ROT, grund=KA):
    """Gemaltes Band: weißer Streifen, stehende Dreiecke in c, hängende kleine in c2"""
    n = n or max(2, round(w / (h * 1.15))); q = w / n; pol(k, grund, [(-w / 2, y - h * .14), (w / 2, y - h * .14), (w / 2, y + h * 1.14), (-w / 2, y + h * 1.14)], z)
    for i in range(n): x = -w / 2 + q * (i + .5); pol(k, c, [(x - q * .44, y), (x + q * .44, y), (x, y + h)], z + .007)
    if c2: [pol(k, c2, [(-w / 2 + q * i - q * .26, y + h), (-w / 2 + q * i, y + h * .4), (-w / 2 + q * i + q * .26, y + h)], z + .007) for i in range(1, n)]
def rauten(k, x, y0, h, n=3, w=.045, z=.02, C=(ROT, OCK)): [rau(k, C[i % len(C)], x, y0 + h * (i + .5) / n, w, h / n * .42, z) for i in range(n)]
def horn_(k, p, h=.24, r=.07, c=LE4, n=6): x, y, z = p; lat(k, [(r, 0), (r * .8, h * .45), (r * .3, h * .86), (0, h)], [c, c, KA], n, p, k.R())      # Hornzinne aus Lehm
def bogenbild(k, s=.2, c=KA, z=.012, c2=GOLD):
    """Zeichen des Volkes: gespannter langer Bogen mit Pfeil nach oben (Ta-Seti, Land des Bogens), Blick +z"""
    n = 6; A = [math.radians(18 + 144 * i / n) for i in range(n + 1)]; q = lambda a, r: (math.cos(a) * s * r, (math.sin(a) * .8 - .3) * s * r - .05 * s * (r - 1)); y = q(A[0], 1.)[1]
    [pol(k, c, [q(A[i], 1.), q(A[i + 1], 1.), q(A[i + 1], .84), q(A[i], .84)], z) for i in range(n)]; pol(k, c, [(-s * .95, y - .035 * s), (s * .95, y - .035 * s), (s * .95, y + .035 * s), (-s * .95, y + .035 * s)], z)
    pol(k, c2, [(-.05 * s, -s * .75), (.05 * s, -s * .75), (.05 * s, s * .62), (-.05 * s, s * .62)], z + .005); pol(k, c2, [(-.17 * s, s * .6), (.17 * s, s * .6), (0, s * .98)], z + .005)
def behang(k, p, w=.5, h=.8, ry=0, bild=True, rx=0.):
    """Wandtuch in Spielerfarbe mit Bogenzeichen, Webborten und Zackensaum"""
    with k.at(p, ry, 1, rx):
        pol(k, T, [(-w / 2, -h), (w / 2, -h), (w / 2, 0), (-w / 2, 0)], .022); [pol(k, c, [(-w / 2, y * h), (w / 2, y * h), (w / 2, y * h + .035), (-w / 2, y * h + .035)], .029) for y, c in ((-.98, GOLD), (-.88, KA), (-.1, GOLD))]
        [pol(k, T if i % 2 else GOLD, [(-w / 2 + w * i / 4, -h), (-w / 2 + w * (i + .5) / 4, -h - .09), (-w / 2 + w * (i + 1) / 4, -h)], .022) for i in range(4)]; k.rod(HO2, (-w / 2 - .05, 0, .03), (w / 2 + .05, 0, .03), .02, 4)
        if bild:
            with k.at((0, -h * .46, .02)): bogenbild(k, w * .36)
def fen(k, p, w=.13, h=.2, ry=0, licht=True, gem=True):
    """Kleines Fenster mit weiß gemaltem Rahmen und rotem Giebeldreieck"""
    with k.at(p, ry):
        if gem: pol(k, KA, [(-w * .95, -.05), (w * .95, -.05), (w * .95, h + .05), (0, h + .17), (-w * .95, h + .05)], .008); pol(k, ROT, [(-w * .5, h + .05), (w * .5, h + .05), (0, h + .13)], .014)
        bx(k, HO2, (0, -.03, .012), (w + .06, .035, .035), ohne=(0, 3)); bx(k, HO2, (0, h - .005, .012), (w + .06, .035, .035), ohne=(3,)); pol(k, GLOW if licht else DUNK, [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)], .015, 'g' if licht else None); pol(k, HOD, [(-.008, 0), (.008, 0), (.008, h), (-.008, h)], .021)
def tuer(k, p, w=.32, h=.6, ry=0, gem=True, vorhang=T, c=HO):
    """Tür mit breiter Bemalung: weiße Fläche mit Stufengiebel, Rauten an den Pfosten, Dreiecke darüber; halber Vorhang in Spielerfarbe"""
    with k.at(p, ry):
        a = w / 2 + .055
        if gem:
            b = a + .13; pol(k, KA, [(-b, .03), (b, .03), (b, h + .09)] + ([(b * .66, h + .09), (b * .66, h + .19), (b * .3, h + .19), (b * .3, h + .28), (-b * .3, h + .28), (-b * .3, h + .19), (-b * .66, h + .19), (-b * .66, h + .09)] if h > .605 else []) + [(-b, h + .09)], .008)
            [rauten(k, e * (a + .065), .06, h * .98, 4, .042, .015) for e in (1, -1)]; h > .605 and [pol(k, cc, [(x - .06, h + .085), (x + .06, h + .085), (x, h + .175)], .015) for x, cc in ((-w * .36, ROT), (0, OCK), (w * .36, ROT))]
        [bx(k, HO2, (e * (w / 2 + .025), 0, .02), (.055, h, .055)) for e in (1, -1)]; bx(k, HO2, (0, h, .022), (w + .16, .055, .065), ohne=()); pol(k, c, [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)], .02)
        if vorhang: q = h * .97; k.add([(-w * .47, q, .03), (-w * .02, q, .03), (-w * .2, h * .36, .045), (-w * .43, h * .28, .045)], [(3, 2, 1, 0)], vorhang, mt(vorhang), jit=.02); k.add([(w * .02, q, .03), (w * .47, q, .03), (w * .43, h * .28, .045), (w * .2, h * .36, .045)], [(3, 2, 1, 0)], vorhang, mt(vorhang), jit=.02)
        bx(k, SA4, (0, 0, .11), (w + .22, .05, .18))
def lehm(k, p, w, h, d, ry=0, c=LE, r=.13, zug=.05, vorn=None, hinten=2, seit=1, band=True, zinnen=True, bh=.13, fy=.48, fw=.12, zm=0, rechts=None, links=None):
    """Lehmhaus: runde Ecken, leicht geböscht, dicke Brüstung, bemaltes Dreiecksband an der Dachkante, Hornzinnen; vorn/rechts/links malen in die geneigte Wandebene"""
    w1, d1 = w - 2 * zug, d - 2 * zug; frei = h - (bh * 1.35 if band else .02); ym = min(h * fy, frei - .36); gm = ym > .17; ym = ym if gm else min(h * fy, frei - .24)      # Fenster samt Giebel bleiben unter dem Band
    with k.at(p, ry):
        huelle(k, [(w + .07, d + .07, r + .02, 0), (w + .05, d + .05, r + .02, .1), (w - .01, d - .01, r, .13), (w1, d1, r, h), (w1 + .05, d1 + .05, r + .02, h + .02), (w1 + .05, d1 + .05, r + .02, h + .08), (w1 - .17, d1 - .17, r * .6, h + .08), (w1 - .19, d1 - .19, r * .6, h + .01)], [LE3, LE3, c, LE4, LE4, LE4, LE2], tint(c, 1.1))
        for q, L in (('v', w), ('h', w), ('r', d), ('l', d)):
            with seite(k, q, w, d, w1, d1, h):
                if band: dreiecke(k, L - 2 * r - 2 * zug, h - bh * 1.35, bh)
                if q == 'h': [fen(k, ((-L / 2 + r + (L - 2 * r) * (i + .5) / hinten), ym, .004), fw, .17, gem=gm) for i in range(hinten)]
                elif q in 'rl':
                    f = rechts if q == 'r' else links
                    if f: f(k)
                    else: [fen(k, ((-L / 2 + r + (L - 2 * r) * (i + .5) / seit), ym, .004), fw, .17, gem=gm) for i in range(seit)]
                elif vorn: vorn(k)
        if zinnen:
            X, Z = w1 / 2 - .03, d1 / 2 - .03; [horn_(k, (a * X, h + .06, b * Z)) for a in (1, -1) for b in (1, -1)]
            for i in range(zm): x = -X + 2 * X * (i + 1) / (zm + 1); [horn_(k, (x, h + .06, e * Z), .18, .055) for e in (1, -1)]
def stufen(k, p, n=5, b=.34, t=.13, h=.15, ry=0, c=LE4):
    """Lehmtreppe an der Wand, steigt nach −z"""
    with k.at(p, ry): [bx(k, tint(c, 1 - .05 * (i % 2)), (0, 0, -t * i), (b, h * (i + 1), t)) for i in range(n)]
def rundhuette(k, p, r=.6, h=.7, dach=.75, tw=.28, th=.52, ry=0, fenster=(1.6, -1.6, PI), n=12, c=LE, ueber=.18):
    """Runde Hütte: Lehmtrommel mit gemaltem Band, glatter Strohhelm mit Bastringen, gebundene Spitze mit Tuch in Spielerfarbe"""
    with k.at(p, ry):
        ph = -PI / n; lat(k, [(r * 1.07, 0), (r * 1.05, .1), (r, .12), (r * .95, h)], [LE3, LE3, c], n, (0, 0, 0), ph, False); f = 2 * r * math.sin(PI / n)
        for i in range(n):
            with k.at((0, 0, 0), i * TAU / n), k.at((0, 0, (r + .006 * r / (h - .12)) * math.cos(PI / n) + .003), 0, 1, -math.atan2(r * .05, h - .12)):
                if i: pol(k, KA, [(-f * .485, h * .5), (f * .485, h * .5), (f * .47, h * .5 + .19), (-f * .47, h * .5 + .19)], .006); pol(k, T if i % 2 else ROT, [(-f * .38, h * .5 + .02), (f * .38, h * .5 + .02), (0, h * .5 + .17)], .013)
                if i == 0: tuer(k, (0, 0, .0), tw, th, gem=False)
        for a in fenster:
            with k.at((0, 0, 0), round(a / (TAU / n)) * TAU / n), k.at((0, 0, r * math.cos(PI / n) - .005)): fen(k, (0, h * .5, .012), .11, .16, gem=False)
        R = r + ueber; y = h - .07; q = [(1., 0), (.93, .18), (.78, .4), (.55, .63), (.28, .84), (.1, .97)]; lat(k, [(r * .7, y + .06), (R, y - .02)], ST2, n, ph=ph, cap=False); lat(k, [(R * a, y + dach * b) for a, b in q], [ST2, ST, ST3, ST, ST3], n, (0, 0, 0), ph)
        for a, b in ((.955, .125), (.69, .51)): lat(k, [(R * a + .014, y + dach * b - .02), (R * a - .002, y + dach * b + .03)], ST2, n, (0, 0, 0), ph, False)
        lat(k, [(R * .43 + .02, y + dach * .74 - .05), (R * .3 + .025, y + dach * .84)], T, n, (0, 0, 0), ph, False); lat(k, [(R * .12, y + dach * .95), (.03, y + dach + .06), (.07, y + dach + .2), (0, y + dach + .24)], [T, ST2, ST3], 6)
def saeule(k, p, h=1., r=.085, c=SA4, b=T, n=8):
    """Säule mit Rundsockel, bemalten Ringen und Kelchkapitell"""
    x, y, z = p; lat(k, [(r * 1.5, 0), (r * 1.4, .06), (r, .07), (r * .97, h * .2), (r * .96, h * .28), (r * .9, h - .24), (r * .9, h - .17), (r * 1.45, h - .05)], [SA2, SA2, c, ROT, c, b, SA4], n, p, PI / n, False); bx(k, SA2, (x, y + h - .05, z), (r * 3., .05, r * 3.), ohne=())
def sims(k, p, w, d, a=.07, h=.12, c=SA4, dach=SA, ry=0):
    """Hohlkehle: ausladendes Gesims mit Platte"""
    with k.at(p, ry): stumpf(k, c, (0, 0, 0), w, d, w + a * 2, d + a * 2, h); bx(k, SA2, (0, h, 0), (w + a * 2 + .02, .035, d + a * 2 + .02), ohne=()); bx(k, dach, (0, h + .035, 0), (w, .008, d))
def halle(k, p, w, d, h, nx, nz, ry=0, dach=True, tuecher=False, sockel=.12, r=.08):
    """Offene Säulenhalle: Stufe, Säulen am Rand, Architrav mit gemaltem Band, flaches Dach mit Hohlkehle"""
    with k.at(p, ry):
        bx(k, SA2, (0, 0, 0), (w + .3, sockel * .5, d + .3)); bx(k, SA4, (0, sockel * .5, 0), (w + .16, sockel * .5, d + .16)); X = [-w / 2 + .1 + (w - .2) * i / (nx - 1) for i in range(nx)]; Z = [-d / 2 + .1 + (d - .2) * i / max(1, nz - 1) for i in range(nz)]
        [saeule(k, (x, sockel, z), h, r) for i, x in enumerate(X) for j, z in enumerate(Z) if i in (0, nx - 1) or j in (0, nz - 1)]
        if dach:
            y = sockel + h; bx(k, SA, (0, y, 0), (w + .06, .19, d + .06), ohne=())
            for q, L in (('v', w), ('h', w), ('r', d), ('l', d)):
                with seite(k, q, w + .06, d + .06, w + .06, d + .06, .19): dreiecke(k, L + .02, y + .03, .13)
            sims(k, (0, y + .19, 0), w + .06, d + .06)
def pylon(k, p, w=1.9, h=1.6, d=.5, ow=.5, oh=.95, ry=0, masten=True, c=SA, tuch_=True, zu=False, zug=.12):
    """Pylontor: zwei geböschte Türme mit Hohlkehle, dazwischen das Tor mit Sturz; große Rautenbahnen, Wandtücher, Fahnenstangen"""
    b = (w - ow) / 2
    with k.at(p, ry):
        for s in (1, -1):
            x = s * (ow / 2 + b / 2)
            with k.at((x, 0, 0)):
                b1, d1 = b - zug * 1.1, d - zug; stumpf(k, SA3, (0, 0, 0), b + .06, d + .06, b + .04, d + .05, .1); stumpf(k, c, (0, 0, 0), b, d, b1, d1, h); sims(k, (0, h, 0), b1 - .01, d1 - .01, .06, .11); [horn_(k, (e * (b1 / 2 - .02), h + .14, 0), .22, .065, SA4) for e in (1, -1)]
                for q in 'vh':
                    with seite(k, q, b, d, b1, d1, h):
                        dreiecke(k, b1 - .02, h - .2, .13); dreiecke(k, b - .05, .16, .13, c=ROT, c2=None)
                        if tuch_ and q == 'v': behang(k, (0, h - .28, 0), b * .52, h * .42)
                        else: [rau(k, C, 0, h * (.42 + .22 * i), b * .24, h * .1, .008 + .006 * j) if j == 0 else rau(k, C, 0, h * (.42 + .22 * i), b * .13, h * .055, .014) for i in range(2) for j, C in enumerate((KA, (T, ROT)[i]))]
                for q in 'rl':
                    with seite(k, q, b, d, b1, d1, h): dreiecke(k, d1 - .03, h - .2, .13)
                if masten: mast(k, (-s * (b / 2 - .12), 0, d / 2 + .09), h + .75, .5, .34)
        bx(k, SA4, (0, oh, 0), (ow + .16, .16, d * .72), ohne=()); sims(k, (0, oh + .16, 0), ow + .1, d * .72, .05, .09)
        with k.at((0, oh, d * .36)): dreiecke(k, ow * .98, .025, .11, 4)
        if zu: tuer(k, (0, 0, -d * .1), ow - .08, oh - .06, gem=False)
def pyr(k, p, w=.9, h=2.2, ry=0, c=SA, stumpf_=False, vorbau=True, gurt=.56, n=7, vs=1.):
    """Steile, schmale Pyramide wie in Meroe: Steinlagen, glatte Eckrippen, weißer Fuß mit gemalten Dreiecken, Gurt in Spielerfarbe, Knauf oder abgebrochene Spitze; vorn kleiner Torvorbau"""
    q = .3 if stumpf_ else .1; H = h * (.8 if stumpf_ else 1.); B = lambda y: w + (w * q - w) * y / H
    with k.at(p, ry):
        bx(k, SA3, (0, 0, 0), (w + .16, .07, w + .16)); bx(k, SA2, (0, .07, 0), (w + .07, .06, w + .07))
        with k.at((0, .13, 0)):
            for i in range(n): a, b = H * i / n, H * (i + 1) / n; e = .02; stumpf(k, (c, tint(c, .93), tint(c, 1.05))[i % 3], (0, a, 0), B(a), B(a), B(b) + e, B(b) + e, b - a, unten=False)
            for x in (1, -1):
                for z in (1, -1): k.beam(SA4, (x * (B(0) / 2 - .012), 0, z * (B(0) / 2 - .012)), (x * (B(H) / 2 + .002), H, z * (B(H) / 2 + .002)), .06, .06, 0)
            for s in 'vhrl':
                with seite(k, s, w, w, B(H), B(H), H):
                    a, u, v = gurt * H, B(gurt * H) / 2 - .02, B((gurt + .13) * H) / 2 - .02; pol(k, KA, [(-u - .006, a - .035), (u + .006, a - .035), (v - .004, gurt * H + .13 * H + .03), (-v + .004, gurt * H + .13 * H + .03)], .024); pol(k, T, [(-u, a), (u, a), (v, a + .13 * H), (-v, a + .13 * H)], .031)
                    if s != 'v' or not vorbau: m = B(.12) - .1; dreiecke(k, m, .05, .15, z=.022, c=ROT, c2=OCK)
                    for i, (y, x) in enumerate(((.3, .2), (.42, -.22), (.8, .1))): g = B(y * H); pol(k, tint(c, .84), [(x * g - g * .13, y * H), (x * g + g * .13, y * H), (x * g + g * .13, y * H + .05), (x * g - g * .13, y * H + .05)], .022)
            if stumpf_: bx(k, SA2, (0, H, 0), (B(H) - .03, .05, B(H) - .04), (0, .12, 0)); k.rock(SA3, (w * .02, H + .03, 0), (B(H) * .3, .1, B(H) * .26), 9)
            else: lat(k, [(w * .075, H), (w * .085, H + .05), (w * .03, H + .12), (0, H + .2)], GOLD, 6)
        if vorbau:                                                      # kleiner Torvorbau: zwei Pylontürmchen, dahinter die Kammer bis zur Pyramide
            t = .34 * vs; z = w / 2 + .02; bx(k, SA, (0, .05, z - .02), (.34 * vs, .5 * vs, t)); bx(k, SA2, (0, .05 + .5 * vs, z - .02), (.38 * vs, .04, t + .03), ohne=())
            for e in (1, -1):
                with k.at((e * .19 * vs, .04, z + t * .5)): stumpf(k, SA4, (0, 0, 0), .2 * vs, .17 * vs, .15 * vs, .12 * vs, .62 * vs); stumpf(k, SA2, (0, .62 * vs, 0), .15 * vs, .12 * vs, .22 * vs, .18 * vs, .06); pol(k, ROT, [(-.07 * vs, .42 * vs), (.07 * vs, .42 * vs), (0, .56 * vs)], .085 * vs + .002)
            z += t * .5 + .02; pol(k, DUNK, [(-.09 * vs, .05), (.09 * vs, .05), (.09 * vs, .4 * vs), (-.09 * vs, .4 * vs)], z); bx(k, T, (0, .4 * vs, z - .01), (.2 * vs, .12 * vs, .05), ohne=()); bx(k, SA4, (0, .0, z + .08), (.26 * vs, .06, .16))
def mauer(k, a, b, h=.5, d=.2, zi=True, mal=True, c=LE):
    """Hofmauer aus Lehm, geböscht, runde Krone, gemalte Dreiecke, kleine Hornzinnen"""
    L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0]); q = .006 if abs(b[0] - a[0]) > abs(b[1] - a[1]) else 0; h += q
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
        stumpf(k, LE3, (0, 0, 0), L + .04, d + .08, L + .03, d + .06, .09 + q); stumpf(k, c, (0, 0, 0), L + .02, d + .03, L, d * .8, h); stumpf(k, LE4, (0, h, 0), L + .03, d * .95, L - .03, d * .45, .065)
        if mal:
            for s in 'vh':
                with seite(k, s, L + .02, d + .03, L, d * .8, h): dreiecke(k, L * .95, h * .42, h * .32, c=T if h > .4 else ROT, c2=None)
        if zi: n = max(2, round(L / .5)); [horn_(k, (-L / 2 + L * (i + .5) / n, h + .04, 0), .16 + .1 * min(.6, h - .3), .05) for i in range(n)]
def ofen(k, p, s=1., ry=0, balg=True):
    """Hochofen der Eisenschmelzer: hoher Lehmschacht mit Wülsten, Feuerloch, Tondüsen, zwei Schalenblasebälge"""
    with k.at(p, ry, s):
        lat(k, [(.36, 0), (.34, .12), (.29, .4), (.235, .75), (.2, 1.08), (.235, 1.14), (.215, 1.2), (.15, 1.2), (.13, 1.12)], [LE3, LE, LE2, LE, SCHW, SCHW, SCHW, SCHW], 10, cap=EMBER); [lat(k, [(r + .022, y), (r + .02, y + .05)], LE4, 10, cap=True) for r, y in ((.305, .28), (.25, .62))]; lat(k, [(.245, .8), (.225, .93)], T, 10, cap=False)
        with k.at((0, 0, .29)): bx(k, SCHW, (0, .05, .015), (.27, .26, .1), ohne=(0, 3)); pol(k, EMBER, [(-.09, .06), (.09, .06), (.09, .2), (0, .27), (-.09, .2)], .072, 'g')
        k.mark('fire', (0, .15, .42)); k.mark('smoke', (0, 1.3, 0)); schlauch(k, SCHL, [(0, .05, .4), (.03, .055, .56), (.1, .05, .68)], [.07, .06, .02], 5)
        if balg:
            for e in (1, -1): stange(k, LE4, (e * .22, .12, .18), (e * .48, .14, .34), .035, 5); lat(k, [(.13, 0), (.15, .1), (.14, .16), (.05, .23), (0, .24)], [LE2, LE2, (0x8a5a38, 0xa9784c)[e > 0], 0x7a4a2e], 8, (e * .56, .03, .4)); k.rod(HO2, (e * .56, .24, .4), (e * .56, .55, .36), .014, 4)
def schlacke(k, p, s=1.):
    x, y, z = p; [k.rock(mix(SCHL, 0x6a4a3c, k.R(0, .5)), (x + a * s, y, z + b * s), (r * s, h * s, r * .9 * s), 9) for a, b, r, h in ((0, 0, .22, .24), (.2, .08, .15, .14), (-.18, .1, .16, .15), (.04, -.16, .15, .13))]; k.ball(EMBER, (x + .05 * s, y + .06, z + .2 * s), (.05, .03, .04), 0, .1, m='g')
def barren(k, p, n=3, ry=0):
    """Eisenbarren, kreuzweise gestapelt"""
    with k.at(p, ry): [bx(k, (EISEN, 0x747a82)[(i + j) % 2], ((i - .5) * .14 if j % 2 == 0 else 0, .055 * j, 0 if j % 2 == 0 else (i - .5) * .14), (.1, .05, .3) if j % 2 == 0 else (.3, .05, .1), ohne=()) for j in range(n) for i in range(2)]
# ---------- Pflanzen ----------
def dum(k, p, s=1., ry=None):
    """Dumpalme: der Stamm gabelt sich zweimal, vier runde Schöpfe aus steifen Fächerblättern, orangebraune Früchte"""
    with k.at(p, k.R(0, 6) if ry is None else ry, s):
        R1, R2 = 0x8a6c50, 0x74583f; stange(k, R1, (0, -.03, 0), (.02, .5, 0), .075, 6, .8); K = []
        for e in (1, -1):
            a = (e * .25, .95, e * .06); stange(k, R1, (.02, .44, 0), a, .056, 5, .8)
            for f, (dx, dy, dz) in enumerate(((.25, .28, -.12), (-.08, .72, .16))): b = (a[0] + e * dx, a[1] + dy, a[2] + dz); stange(k, R2, (a[0], a[1] - .03, a[2]), b, .045, 5, .8); K.append(b)
        for j, (x, y, z) in enumerate(K):
            for i in range(6):
                with k.at((x, y, z), i * TAU / 6 + j, 1, (-.75, .05)[i % 2]):      # steifer Fächer am Stiel, abwechselnd hoch und waagerecht
                    A = [math.radians(q) for q in (-80, -48, -16, 16, 48, 80)]; F = [(0, 0, .1)] + [(math.sin(q) * r, abs(q) * -.03 + .02, .1 + math.cos(q) * r) for q, r in zip(A, (.19, .26, .24, .26, .24, .19))]; f = [(0, n, n + 1) for n in range(1, 6)]
                    k.add(F, f, (GR, GR2, GR3)[(i + j) % 3], jit=.1); k.add(F, [q[::-1] for q in f], GR2, jit=.06); k.beam(GR3, (0, 0, 0), (0, 0, .13), .022, .022, 0)
            k.ball(GR2, (x, y + .02, z), (.06, .08, .06), 0, .1); [perle(k, 0xc9702c, (x + math.sin(q + j) * .09, y - .05, z + math.cos(q + j) * .09), .04) for q in (0, 2.1, 4.2)]
def akazie(k, p, s=1.):
    """Dornakazie der Savanne: schräger Stamm, zwei flache Schirme"""
    with k.at(p, k.R(0, 6), s):
        k.tube(0x6f5038, [(0, -.03, 0), (.06, .35, 0), (.0, .62, .02)], [.07, .05, .04], 5)
        for x, z, y, r in ((.24, .06, .92, .36), (-.22, -.05, .82, .32)): stange(k, 0x6f5038, (.0, .58, .02), (x, y, z), .03, 4, .6); lat(k, [(r * .4, -.05), (r, .0), (r * .7, .09), (0, .13)], [GR2, GR, GR3], 8, (x, y, z), x, False, jit=.1)
def busch_(k, p, s=1., c=GR2): x, y, z = p; [k.ball((c, GR3)[i % 2], (x + a * s, y + r * .7 * s, z + b * s), (r * s, r * .85 * s, r * s), 0, .15) for i, (a, b, r) in enumerate(((0, 0, .13), (.13, .05, .09), (-.08, .1, .1)))]
def hirse(k, p, w, d, ry=0, n=4):
    """Hirsefeld: Bewässerungsrinnen, Halme mit rotbraunen Rispen"""
    with k.at(p, ry):
        bx(k, 0x8a5c3c, (0, 0, 0), (w - .02, .078, d - .02)); [bx(k, LE4, (0, 0, e * d / 2), (w + .1, .11, .07)) for e in (1, -1)]; [bx(k, LE4, (e * w / 2, 0, 0), (.07, .105, d)) for e in (1, -1)]
        for i in range(n):
            for j in range(2): x, z = -w / 2 + w * (i + .5) / n, (j - .5) * d * .48; k.cone(GR, (x, .07, z), .06, .3, 4); k.cone(GR3, (x + .03, .07, z + .02), .035, .36, 3); k.ball(0xb0582e, (x, .4, z), (.035, .075, .035), 0)
# ---------- Leute, Tiere, Beiwerk ----------
def nu(k, p, ry=0, c=None, s=1., haut=None, kopf=0, sitz=False, kr=True):
    """Zierfigur: gewebtes Gewand bis zur Schulter mit Mittelbahn in Spielerfarbe, breiter Goldkragen; kopf 0 kurzes Haar mit Goldreif, 1 Straußenfeder, 2 Kopftuch, 3 Goldkappe"""
    x, y, z = p; h = haut or k.pick(HAUT); c = c if c is not None else k.pick(GEW)
    with k.at(p, ry, s):
        if sitz: lat(k, [(.12, 0), (.125, .08), (.085, .14), (.06, .27)], [c, c, T if c != T else KA], 7); y0 = -.09
        else: lat(k, [(.088, 0), (.092, .07), (.09, .19), (.06, .34)], [T if c != T else KA, c, c], 7); y0 = 0; pol(k, T if c != T else KA, [(-.026, .07), (.026, .07), (.024, .27), (-.024, .27)], .094)
        if kr: lat(k, [(.082, .295), (.076, .32), (.034, .365)], [ROT, GOLD], 7, (0, y0, 0), cap=False)
        k.ball(h, (0, .4 + y0, .005), .054, 0)
        if kopf == 2: lat(k, [(.075, .33), (.064, .42), (.04, .465)], [c if c != T else KA, T], 7, (0, y0, -.012))
        elif kopf == 3: lat(k, [(.058, .405), (.056, .44), (0, .47)], GOLD, 7, (0, y0, -.004))
        else:
            k.ball(0x1c1310, (0, .425 + y0, -.012), (.057, .042, .055), 0)
            if kopf == 1: lat(k, [(.008, .44), (.03, .52), (.022, .58), (0, .61)], KA, 4, (.02, y0, -.02))
def kerma(k, p, s=1.): lat(k, [(.05, 0), (.085, .06), (.1, .17), (.125, .26), (.105, .26)], [0xb04a30, 0xb04a30, SCHW, SCHW], 8, p, s=s, cap=0x1a1210)      # roter Tulpenbecher mit schwarzem Rand
def krug(k, p, s=1.): lat(k, [(.05, 0), (.12, .11), (.115, .19), (.1, .24), (.045, .3), (.06, .34)], [LE2, KA, ROT, LE2, LE2], 8, p, s=s, cap=0x1a1210)      # bemalter Krug
def fahne(k, p, h=1.6): mast(k, p, h, .6, .42)
def loewe(k, p, ry=0, s=1., c=SA4, sockel=True):
    """Liegender Löwe aus Sandstein auf Sockel"""
    with k.at(p, ry, s):
        sockel and (bx(k, SA3, (0, 0, 0), (.36, .1, .78)), bx(k, SA2, (0, .1, 0), (.3, .08, .7))); y = .18 if sockel else 0
        from units import loft
        loft(k, c, [(0, y + .12, -.3, .09, .11), (0, y + .13, -.15, .12, .13), (0, y + .14, .1, .1, .13), (0, y + .2, .2, .09, .13)], 7); [bx(k, c, (e * .085, y, .24), (.07, .075, .26), ohne=()) for e in (1, -1)]; [k.ball(c, (e * .105, y + .09, -.2), (.06, .09, .12), 0) for e in (1, -1)]
        lat(k, [(.09, -.09), (.155, -.02), (.15, .05), (.08, .09)], [OCK, SA2, OCK], 9, (0, y + .3, .17), rx=PI / 2 - .15, cap=False); k.ball(c, (0, y + .32, .25), (.095, .1, .085), 0); bx(k, c, (0, y + .25, .31), (.09, .08, .09), ohne=()); bx(k, SCHW, (0, y + .305, .345), (.04, .025, .025), ohne=()); [k.cone(c, (e * .07, y + .38, .2), .03, .06, 4) for e in (1, -1)]; schlauch(k, c, [(0, y + .1, -.38), (.12, y + .05, -.36), (.16, y + .06, -.18)], [.025, .02, .03], 4, ende=True)
def elefant(k, p, ry=0, s=1., c=SA):
    """Elefantenfigur aus Sandstein wie an den Rampen von Musawwarat, mit Rückendecke"""
    with k.at(p, ry, s):
        from units import loft
        bx(k, SA3, (0, 0, 0), (.62, .09, 1.05)); [stange(k, c, (x * .15, .08, z), (x * .15, .4, z), .075, 6) for x in (1, -1) for z in (.2, -.28)]; loft(k, c, [(0, .55, -.42, .1, .12), (0, .56, -.3, .22, .22), (0, .58, 0, .24, .24), (0, .6, .24, .19, .2)], 8); k.ball(c, (0, .68, .36), (.17, .18, .16), 0)
        schlauch(k, c, [(0, .64, .46), (0, .46, .58), (0, .22, .6), (0, .12, .68)], [.075, .06, .045, .035], 6, ende=True); [k.add([(e * .13, .8, .34), (e * .34, .78, .26), (e * .36, .55, .24), (e * .16, .52, .32)], [(0, 1, 2, 3), (3, 2, 1, 0)], tint(c, .9)) for e in (1, -1)]; [k.cone(KA, (e * .08, .53, .47), .025, .2, 4, (2.0, 0, 0)) for e in (1, -1)]
        k.add([(-.255, .46, -.18), (.255, .46, -.18), (.255, .46, .14), (-.255, .46, .14), (-.17, .81, -.18), (.17, .81, -.18), (.17, .82, .14), (-.17, .82, .14)], [(4, 7, 6, 5), (5, 6, 2, 1), (7, 4, 0, 3)], T, 't'); [k.beam(GOLD, (e * .26, .46, -.18), (e * .26, .46, .14), .03, .03, 0) for e in (1, -1)]
def rind(k, p, ry=0, c=0x3a2a24, s=1., f=KA):
    """Kerma-Rind: geschecktes Langhornrind mit weit ausladenden Hörnern"""
    with k.at(p, ry, s):
        [stange(k, (c, f)[i % 2], (x, 0, z), (x * .9, .3, z), .028, 5, 1.3) for i, (x, z) in enumerate(((.08, .2), (-.08, .2), (.08, -.2), (-.08, -.2)))]; from units import loft
        loft(k, f, [(0, .38, -.32, .06, .08), (0, .37, -.22, .13, .13), (0, .37, -.02, .132, .14)], 7, caps=(True, False)); loft(k, c, [(0, .37, -.02, .132, .14), (0, .42, .22, .1, .13), (0, .46, .34, .05, .07)], 7, caps=(False, True)); k.rod(c, (0, .47, .28), (0, .44, .54), .062, 6, .6); k.ball(f, (0, .435, .53), (.035, .03, .03), 0); [schlauch(k, 0xf0e6d0, [(q * .04, .52, .36), (q * .2, .58, .36), (q * .27, .72, .34), (q * .24, .84, .32)], [.022, .02, .015, .004], 4) for q in (1, -1)]; k.tube(c, [(0, .42, -.32), (0, .2, -.38)], [.014, .02], 4)
def ross(k, p, ry=0, c=0x5a3a2a, s=1.):
    """Pferd aus Dongola mit Straußenfeder"""
    nag(k, p, ry, c, s, True)
    with k.at(p, ry, s): lat(k, [(.01, 0), (.045, .09), (.03, .16), (0, .2)], KA, 5, (0, .82, .36))
def sack(k, p, n=3, c=0xd8c08c): x, y, z = p; [sck(k, (x + u, y + v, z + w), .95, c) for u, v, w in ((0, 0, 0), (.2, 0, .05), (.09, 0, .2), (.1, .17, .06))[:n]]
def hafir(k, p, r=.5, s=8):
    """Wasserbecken mit runder Steinkante"""
    x, y, z = p; lat(k, [(r + .14, 0), (r + .1, .13), (r, .13), (r - .02, .08)], [SA2, SA4, SA2], 14, p, cap=0x4f9fb4); flach(k, 0x86cbd8, [(x + math.cos(a) * r * .55, z + math.sin(a) * r * .4) for a in [-i * TAU / 8 for i in range(8)]][::-1], y + .085)
def pflaster(k, p, w, d): pfl(k, p, w, d, SA4, 0xd9ab78, .4)
def schild_(k, p, ry=0, s=1., rx=-.16, c=T):
    """Hoher schmaler Fellschild, angelehnt"""
    with k.at(p, ry, s, rx): P = [(-.1, 0), (.1, 0), (.115, .2), (.1, .42), (.05, .52), (-.05, .52), (-.1, .42), (-.115, .2)]; pol(k, c, P, .02); k.add([(x, y, 0) for x, y in P], [tuple(range(8))[::-1]], HO2); k.add([(x, y, .02) for x, y in P] + [(x * 1.08, y * 1.02 - .004, .008) for x, y in P], [(i, 8 + i, 8 + (i + 1) % 8, (i + 1) % 8) for i in range(8)], GOLD); [k.ball(0x4c3428, (x, y, .025), (.035, .045, .012), 0) for x, y in ((.03, .13), (-.04, .27), (.03, .38))]
def bogenstaender(k, p, ry=0, n=4, w=1.):
    """Ständer mit mannshohen einfachen Bogen und Köchern"""
    with k.at(p, ry):
        [stange(k, HO2, (e * w / 2, 0, 0), (e * w / 2, .74, 0), .028, 5) for e in (1, -1)]; [k.rod(HO, (-w / 2 - .05, y, 0), (w / 2 + .05, y, 0), .022, 5) for y in (.3, .7)]
        for i in range(n): x = -w / 2 + w * (i + .5) / n; schlauch(k, 0x7a4a2c, [(x, .06, .1), (x + .02, .34, .03 + .1), (x + .02, .72, .13), (x, 1.0, .05)], [.01, .016, .016, .008], 4); k.rod(KA, (x, .07, .1), (x, .99, .05), .005, 3); k.cyl(GOLD, (x + .02, .5, .135), .021, .07, 5)
        lat(k, [(.05, .02), (.06, .32)], [0x8a5a38], 6, (w / 2 + .15, 0, .04), cap=DUNK); [k.rod(KA, (w / 2 + .15 + u, .3, .04 + v), (w / 2 + .15 + u * 1.4, .43, .04 + v), .01, 3) for u, v in ((.02, 0), (-.02, .02), (0, -.025))]
def stand65(k, p, art=0, ry=0):
    """Marktstand unter gewebtem Tuch: Gold, Töpfe, Hirse und Datteln, Stoffe"""
    with k.at(p, ry):
        [stange(k, HO, (x * .46, 0, z), (x * .46, .98 - (.12 if z > 0 else 0), z), .024, 5) for x in (1, -1) for z in (-.32, .34)]; awn(k, (0, 1.0, -.37), 1.05, .8, .2, 5, T, OCK); bx(k, LE4, (0, 0, .14), (.92, .28, .36)); bx(k, HO, (0, .28, .14), (.98, .04, .42), ohne=())
        with k.at((0, 0, .32)): dreiecke(k, .86, .07, .13, 5, c=ROT, c2=None)
        if art == 0: [lat(k, [(.075, .32), (.07, .34), (.03, .37)], [ROT, GOLD], 8, (x, 0, .13), cap=False) for x in (-.3, -.1)]; [lat(k, [(.04, .32), (.04, .37)], GOLD, 7, (x, 0, z), cap=DUNK) for x, z in ((.08, .08), (.18, .2))]; bx(k, HO2, (.34, .32, .13), (.17, .09, .15), ohne=()); bx(k, GOLD, (.34, .41, .13), (.13, .025, .11), ohne=())
        elif art == 1: [kerma(k, (x, .32, z), .8) for x, z in ((-.33, .12), (-.1, .18))]; krug(k, (.12, .32, .12), .75); kerma(k, (.33, .32, .16), .9)
        elif art == 2: [(lat(k, [(.08, .32), (.095, .36)], ST2, 7, (x, 0, .14), cap=c), k.cone(c, (x, .36, .14), .08, .08, 7)) for x, c in ((-.32, 0xc9883c), (-.1, 0x6a3a22), (.12, 0xe0c070), (.34, 0xb0582e))]
        else: [bx(k, c, (x, .32 + .06 * j, .14), (.2, .055, .26), ohne=()) for i, x in enumerate((-.3, -.05, .2)) for j, c in enumerate(((T, KA), (ROT, OCK), (0x2f6d6a, T))[i])]
        nu(k, (.05, 0, -.14), 0, GEW[(art * 2) % 5], .95, None, (3, 2, 0, 2)[art])
def webstuhl(k, p, ry=0):
    """Stehender Webstuhl mit halbfertigem Tuch"""
    with k.at(p, ry): [stange(k, HO2, (e * .3, 0, 0), (e * .3, .8, -.06), .026, 5) for e in (1, -1)]; [k.rod(HO, (-.36, y, z), (.36, y, z), .02, 4) for y, z in ((.14, .0), (.74, -.05))]; k.add([(-.24, .74, -.03), (.24, .74, -.03), (.24, .15, .02), (-.24, .15, .02)], [(3, 2, 1, 0), (0, 1, 2, 3)], KA); [k.add([(-.24, y + .1, z + .006 - .004), (.24, y + .1, z + .006 - .004), (.24, y, z + .012), (-.24, y, z + .012)], [(3, 2, 1, 0)], c, mt(c)) for y, z, c in ((.17, .02, T), (.28, .01, ROT), (.39, .0, T))]
def speicher(k, p, s=1.):
    """Kornspeicher: bauchiges Lehmgefäß auf Steinfüßen mit Strohdeckel und gemaltem Band"""
    with k.at(p, 0, s): [bx(k, SA3, (math.cos(a) * .24, 0, math.sin(a) * .24), (.13, .16, .13), (0, a, 0)) for a in (.8, 2.4, 3.9, 5.5)]; lat(k, [(.0, .149), (.3, .15), (.4, .42), (.37, .66), (.24, .86)], [LE3, LE, KA, LE], 10, cap=False); lat(k, [(.408, .45), (.392, .56)], T, 10, cap=False); lat(k, [(.36, .8), (.27, .95), (.1, 1.08), (0, 1.12)], [ST2, ST, ST3], 10); pol(k, HOD, [(-.08, .68), (.08, .68), (.07, .82), (-.07, .82)], .365)
def sonnendach(k, p, w=1., d=.7, h=.85, ry=0, matte=True):
    """Schattendach auf Pfosten: Strohmatte mit Tuchbahn in Spielerfarbe"""
    with k.at(p, ry): [stange(k, HO2, (x * w * .46, 0, z * d * .44), (x * w * .46, h + (.08 if z < 0 else 0), z * d * .44), .026, 5) for x in (1, -1) for z in (1, -1)]; a = (h, h + .08); k.add([(-w / 2, a[1], -d / 2), (w / 2, a[1], -d / 2), (w / 2, a[0], d / 2), (-w / 2, a[0], d / 2)] + [(-w / 2, a[1] + .06, -d / 2), (w / 2, a[1] + .06, -d / 2), (w / 2, a[0] + .06, d / 2), (-w / 2, a[0] + .06, d / 2)], [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7), (1, 0, 4, 5), (2, 1, 5, 6), (0, 3, 7, 4)], ST); k.add([(-w * .22, a[1] + .066, -d / 2), (w * .22, a[1] + .066, -d / 2), (w * .22, a[0] + .066, d / 2 + .01), (-w * .22, a[0] + .066, d / 2 + .01), (-w * .22, a[0] - .14, d / 2 + .012), (w * .22, a[0] - .14, d / 2 + .012)], [(3, 2, 1, 0), (4, 5, 2, 3), (3, 2, 5, 4)], T, 't')
# ====================================================================== Haupthallen (4 × 4)
def hall_0_65(k):                                                       # Fürstenhof von Kerma: massiger Lehmbau mit Aufsatz, große Rundhütte, Rinder, erste kleine Pyramide
    bod(k, 5.85, 5.85, GND); lehm(k, (.45, 0, -1.25), 2.5, 1.3, 1.7, zug=.08, hinten=3, bh=.17, zm=2, vorn=lambda k: (tuer(k, (0, 0, .01), .42, .76), [fen(k, (e * .78, .5, .004), .15, .22) for e in (1, -1)])); lehm(k, (.45, 1.28, -1.4), 1.3, .72, .9, hinten=2, vorn=lambda k: [fen(k, (e * .28, .2, .004), .14, .2) for e in (1, -1)])
    rundhuette(k, (-1.75, 0, -.55), .82, .82, .95, .36, .62, .5, n=14); rundhuette(k, (-1.55, 0, -2.2), .5, .6, .62, ry=.4, fenster=(PI,)); pyr(k, (2.3, 0, -.75), .72, 1.75, vs=.85);
    [mauer(k, a, b, .42, .2) for a, b in (((-2.62, .45), (-2.62, 1.95)), ((-2.5, 2.35), (-.8, 2.5)), ((.8, 2.5), (2.5, 2.35)), ((2.62, 1.95), (2.62, .45)))]; [loewe(k, (e * .62, 0, .35), 0, .85) for e in (1,)]; sonnendach(k, (1.65, 0, 1.25), 1.1, .8, .85); nu(k, (1.65, .05, 1.1), 0, ROT, 1., None, 3, True); [krug(k, (1.2 + .22 * i, 0, 1.45), .9) for i in range(2)]
    rind(k, (-1.7, 0, .95), .8); rind(k, (-1.0, 0, 1.35), -.5, 0x7a3f2c, .9); dum(k, (2.35, 0, 1.95), .95); dum(k, (-2.45, 0, -1.3), .9); nu(k, (-.45, 0, .55), .3, None, 1.05, None, 1); nu(k, (.1, 0, 1.0), -.4, None, 1.05, None, 2); [behang(k, (.45 + e * .42, 1.12, -.37), .3, .55, rx=-.09) for e in ()]; [fahne(k, (e * .98, 0, 2.15), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.4), PI)
def hall_1_65(k):                                                       # Palast von Napata: Pylontor, Säulenhalle, Lehmpalast, zwei Pyramiden
    bod(k, 5.85, 5.85, GND); pflaster(k, (0, 0, 1.75), 1.5, 1.9); lehm(k, (0, 0, -1.75), 3.2, 1.55, 1.5, zug=.07, hinten=4, bh=.18, zm=2, vorn=lambda k: (tuer(k, (0, .1, .01), .44, .8), [fen(k, (x, .85, .004), .15, .24) for x in (-1.1, 1.1)])); lehm(k, (0, 1.53, -1.85), 1.7, .75, .95, hinten=3, vorn=lambda k: [fen(k, (x, .22, .004), .14, .2) for x in (-.48, 0, .48)])
    halle(k, (0, 0, -.35), 2.6, 1.0, .98, 5, 2); pylon(k, (0, 0, .95), 2.7, 1.6, .5, .62, .98)
    [pyr(k, (e * 2.3, 0, -1.75), .86, 2.5) for e in (1, -1)]; [loewe(k, (e * .72, 0, 1.95), 0, .95) for e in (1, -1)]; [dum(k, (e * 2.35, 0, .15), .95) for e in (1, -1)]; hafir(k, (2.05, 0, 1.65), .42); [mauer(k, a, b, .4, .18) for a, b in (((-2.6, 2.45), (-1.25, 2.55)), ((1.25, 2.55), (2.6, 2.45)))]; rundhuette(k, (-2.05, 0, 1.45), .44, .56, .58, ry=.7, fenster=())
    nu(k, (.0, 0, 1.75), 0, KA, 1.1, None, 3); nu(k, (-.4, 0, 2.05), .3, None, 1.05, None, 1); nu(k, (1.45, 0, 2.0), 1.2, None, 1., None, 2); [fahne(k, (e * 1.2, 0, 2.2), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
def hall_2_65(k):                                                       # Königsstadt Meroe: Lehmpalast mit Säulenhalle auf dem Dach, großer Pylon, vier Pyramiden, Elefanten und Löwen
    bod(k, 5.95, 5.95, GND, 22); pflaster(k, (0, 0, 1.95), 1.6, 1.8); lehm(k, (0, 0, -1.4), 3.25, 1.5, 2.1, zug=.07, hinten=4, seit=2, bh=.18, zm=2, vorn=lambda k: (tuer(k, (0, .08, .01), .5, .88), [fen(k, (x, .8, .004), .16, .26) for x in (-1.15, 1.15)]))
    halle(k, (0, 1.5, -1.45), 2.35, 1.3, .72, 5, 3, sockel=.1); lehm(k, (0, 1.6, -1.45), 1.75, .72, .72, band=False, zinnen=False, hinten=3, vorn=lambda k: tuer(k, (0, 0, .01), .3, .54, gem=False)); lehm(k, (0, 2.67, -1.45), 1.25, .62, .7, hinten=2, vorn=lambda k: [fen(k, (x, .16, .004), .13, .18) for x in (-.3, .3)])
    pylon(k, (0, 0, .75), 3.0, 1.95, .58, .74, 1.15); [pyr(k, (e * 2.33, 0, -2.05), .9, 3.3) for e in (1, -1)]; [pyr(k, (e * 2.36, 0, -.42), .78, 2.3, vs=.9) for e in (1, -1)]
    [elefant(k, (e * 1.2, 0, 1.85), 0, .8) for e in (1, -1)]; [loewe(k, (e * .62, 0, 2.35), 0, .8) for e in (1, -1)]; [dum(k, (e * 2.4, 0, 1.45), 1.) for e in (1, -1)]; [busch_(k, (e * 2.45, 0, .75), 1.2) for e in (1, -1)]; [mauer(k, (e * 1.6, 2.65), (e * 2.65, 2.55), .4, .18) for e in (1, -1)]
    nu(k, (0, 0, 1.7), 0, KA, 1.15, None, 3); nu(k, (-.32, 0, 1.95), .3, None, 1.05, None, 1); nu(k, (.32, 0, 2.0), -.3, None, 1.05, None, 2); [fahne(k, (e * 1.75, 0, 2.2), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def fhome_65_0(k):                                                      # a: Rundhütte mit Hirsefeld
    bod(k, 2.85, 2.85, GND); rundhuette(k, (-.35, 0, -.45), .7, .7, .85, ry=.2); hirse(k, (.85, 0, .55), .75, 1.0); dum(k, (1.0, 0, -.8), .82); mauer(k, (-1.25, .95), (-.5, 1.25), .24, .15, mal=False); [krug(k, (x, 0, z), .9) for x, z in ((.3, .15), (.22, .38))]; nu(k, (-.75, 0, .6), .8, None, .95, None, 2); fahne(k, (-1.22, 0, .3), 1.25)
def fhome_65_0_b(k):                                                    # b: Hütte und Kornspeicher
    bod(k, 2.85, 2.85, GND); rundhuette(k, (.4, 0, -.5), .66, .66, .8, ry=-.15); speicher(k, (-.85, 0, -.7), .95); lat(k, [(.13, 0), (.15, .16), (.11, .16)], HO2, 8, (-.5, 0, .5), cap=0xc9883c); k.rod(HO, (-.47, .1, .5), (-.36, .62, .42), .022, 5); nu(k, (-.75, 0, .35), .9, None, .95, None, 2); akazie(k, (-1.0, 0, 1.0), .7); sack(k, (.55, 0, .75), 4); [kerma(k, (x, 0, z), 1.) for x, z in ((.1, 1.05), (.28, 1.15))]; fahne(k, (1.22, 0, .15), 1.25)
def fhome_65_0_c(k):                                                    # c: Hirtenhof: Lehmkate, Dornhecke, Langhornrinder
    bod(k, 2.85, 2.85, GND); lehm(k, (-.4, 0, -.7), 1.35, .72, .95, hinten=1, vorn=lambda k: (tuer(k, (.12, 0, .01), .27, .5), fen(k, (-.35, .28, .004), .11, .15, gem=False))); rind(k, (.6, 0, .4), .7, 0x7a3f2c, .95); rind(k, (.85, 0, -.55), -.4, 0x3a2a24, .75); trough(k, (-.1, 0, .95), .15, .55, LE2, .22); [busch_(k, (x, 0, z), .75, 0x8a8a4a) for x, z in ((1.2, 1.1), (.85, 1.2), (.45, 1.25), (1.27, .1))]; nu(k, (-.15, 0, .4), .7, None, .95); fahne(k, (-1.2, 0, .35), 1.25)
def fhome_65_1(k):                                                      # a: Lehmhaus mit runder Küche
    bod(k, 2.9, 2.9, GND); lehm(k, (-.3, 0, -.65), 1.7, .95, 1.15, hinten=2, vorn=lambda k: (tuer(k, (.1, 0, .01), .3, .58), fen(k, (-.5, .4, .004)), fen(k, (.6, .4, .004), .11))); rundhuette(k, (.95, 0, .35), .38, .5, .5, .22, .4, ry=-.6, fenster=(), ueber=.14, n=10); dum(k, (1.05, 0, -.95), .75); sonnendach(k, (-.75, 0, .5), .85, .6, .62); nu(k, (-.75, .04, .45), .3, None, .95, None, 2, True); [krug(k, (x, 0, 1.05), .9) for x in (.15, .35)]; mauer(k, (-1.2, 1.25), (-.35, 1.28), .24, .15, mal=False); fahne(k, (.65, 0, 1.15), 1.4)
def fhome_65_1_b(k):                                                    # b: Haus der Weberin: Webstuhl im Hof, bunte Tücher
    bod(k, 2.9, 2.9, GND); lehm(k, (.2, 0, -.7), 1.75, 1.0, 1.05, hinten=2, vorn=lambda k: (tuer(k, (-.3, 0, .01), .3, .58), [fen(k, (x, .42, .004)) for x in (.2, .55)])); webstuhl(k, (-.7, 0, .75), .25); nu(k, (-.62, 0, 1.12), PI + .2, ROT, .95, None, 2); [stange(k, HO, (x, 0, .6), (x, .72, .6), .022, 4) for x in (.15, 1.2)]; k.rod(ROPE, (.15, .7, .6), (1.2, .7, .6), .01, 3); [tuch(k, (.38 + i * .3, .7, .6), .26, .46, 0, c) for i, c in enumerate((T, OCK, T))]; korb(k, (.25, 0, 1.0), .9, T); korb(k, (.5, 0, 1.08), .8, ROT); dum(k, (-1.08, 0, -.85), .75); fahne(k, (1.22, 0, 1.05), 1.4)
def fhome_65_1_c(k):                                                    # c: Haus der Töpferin: Brennofen, rot-schwarze Becher
    bod(k, 2.9, 2.9, GND); lehm(k, (-.35, 0, -.7), 1.5, .95, 1.05, hinten=2, vorn=lambda k: (tuer(k, (0, 0, .01), .3, .58), [fen(k, (e * .45, .4, .004), .11) for e in (1, -1)])); lat(k, [(.36, 0), (.35, .2), (.27, .42), (.12, .55)], [LE3, LE2, LE], 10, (.92, 0, -.55), cap=SCHW)
    with k.at((.92, 0, -.21)): bx(k, SCHW, (0, 0, 0), (.24, .24, .08)); pol(k, EMBER, [(-.08, .02), (.08, .02), (.08, .14), (0, .2), (-.08, .14)], .045, 'g')
    k.mark('smoke', (.92, .6, -.55)); [bx(k, HO, (.75, .16 + .3 * i, .62), (.95, .04, .28), ohne=()) for i in range(2)]; [stange(k, HO2, (.75 + x, 0, .62 + z), (.75 + x, .5, .62 + z), .022, 4) for x in (-.44, .44) for z in (-.1, .1)]; [kerma(k, (.42 + .22 * i, .2 + .3 * j, .62), .72 - .1 * (j == 0)) for i in range(4) for j in range(2)]; [krug(k, (x, 0, z), 1.) for x, z in ((-.9, .3), (-1.1, .5))]; lat(k, [(.14, .12), (.15, .16)], HO, 9, (-.35, 0, .75)); k.rod(HO2, (-.35, 0, .75), (-.35, .14, .75), .03, 5); lat(k, [(.05, 0), (.08, .08), (.07, .13)], 0xb04a30, 7, (-.35, .16, .75), cap=DUNK); nu(k, (-.35, 0, 1.08), PI, OCK, .95, None, 0); fahne(k, (1.22, 0, 1.15), 1.4)
def fhome_65_2(k):                                                      # a: zweistöckiges Lehmhaus mit Dachterrasse und Außentreppe
    bod(k, 2.95, 2.95, GND); lehm(k, (-.15, 0, -.6), 2.0, 1.0, 1.35, hinten=3, vorn=lambda k: (tuer(k, (-.35, 0, .01), .32, .6), [fen(k, (x, .42, .004)) for x in (.2, .62)])); lehm(k, (-.5, .98, -.75), 1.15, .78, .95, hinten=2, vorn=lambda k: (tuer(k, (.2, .02, .01), .24, .46, gem=False), fen(k, (-.22, .28, .004), .12, .16))); sonnendach(k, (.45, 1.0, -.6), .62, .8, .58); krug(k, (.55, 1.0, -.75), .7)
    stufen(k, (1.13, 0, .45), 7, .32, .15, .145); hirse(k, (-.75, 0, .85), .9, .6, 0, 5); [krug(k, (.35 + .22 * i, 0, .4), 1.) for i in range(2)]; nu(k, (.15, 0, .7), .2, None, 1., None, 1); nu(k, (.45, 0, 1.0), -1.2, None, .95, None, 2); fahne(k, (1.2, 0, 1.15), 1.6)
def fhome_65_2_b(k):                                                    # b: Hofhaus eines Händlers: Säulenlaube vor dem Lehmhaus, Wasserbecken
    bod(k, 2.95, 2.95, GND); lehm(k, (0, 0, -.85), 2.4, 1.2, .95, hinten=3, zm=1, vorn=lambda k: (tuer(k, (0, .06, .01), .34, .64), [fen(k, (e * .72, .5, .004), .14, .22) for e in (1, -1)])); halle(k, (0, 0, -.02), 1.5, .5, .78, 4, 1, sockel=.08, r=.065); hafir(k, (.75, 0, .95), .26); dum(k, (-1.05, 0, .55), .85); sack(k, (-.55, 0, .85), 4); ballen(k, (-.2, 0, 1.1), 1., OCK); nu(k, (.15, 0, .7), .3, None, 1., None, 3); busch_(k, (1.2, 0, .45), .9); fahne(k, (1.22, 0, 1.2), 1.6)
def fhome_65_2_c(k):                                                    # c: Haus einer Adelsfamilie mit eigener kleiner Pyramide
    bod(k, 2.95, 2.95, GND); lehm(k, (-.45, 0, -.65), 1.7, 1.15, 1.25, hinten=2, vorn=lambda k: (tuer(k, (.1, 0, .01), .34, .64), fen(k, (-.5, .5, .004), .13, .2))); lehm(k, (-.7, 1.13, -.75), .95, .62, .8, hinten=1, vorn=lambda k: [fen(k, (x, .2, .004), .12, .16, gem=False) for x in (-.18, .18)]); pyr(k, (.98, 0, -.75), .66, 1.95, vs=.8); loewe(k, (.95, 0, .75), 0, .62); pflaster(k, (-.2, 0, .75), 1.1, .9); [busch_(k, (x, 0, .95), .8) for x in (-1.15,)]; ross(k, (.35, 0, .75), -.5, 0x5a3a2a, .72); nu(k, (-.35, 0, .55), .2, KA, 1., None, 3); fahne(k, (-1.2, 0, .45), 1.6)
# ====================================================================== Volksbau: Pyramidenfeld von Meroe
def uniq_65(k):                                                         # Sieben steile Pyramiden eng versetzt auf einer Sanddüne, jede mit Torvorbau, zwei abgetragen; Akazie, Löwen, Festzug
    bod(k, 4.45, 4.45, GND, 22)
    for x, z, w, d in ((-.2, -1.3, 1.7, 1.0), (.55, .35, 1.6, .8), (-1.3, .8, .95, .75)): lat(k, [(1., 0), (.8, .09), (.45, .13)], [GND, 0xe2ba86], 12, (x, .04, z), 0, 0xe8c48e, s=(w * .62, 1, d * .75))
    for x, z, w, h, st, r in ((-1.62, -1.55, .84, 2.5, False, .05), (-.35, -1.6, .98, 3.6, False, 0), (1.0, -1.62, .86, 2.9, True, -.04), (-1.0, -.12, .84, 2.3, True, .06), (.32, -.1, .9, 3.0, False, 0), (1.6, -.2, .8, 2.2, False, -.06), (-1.66, 1.05, .72, 1.75, False, .1)): pyr(k, (x, .06, z), w, h, r, stumpf_=st, vs=.88)
    [loewe(k, (x, 0, 1.55), 0, .8) for x in (-.62, 1.3)]; pflaster(k, (.33, 0, 1.55), .95, 1.1); akazie(k, (1.9, 0, 1.0), .85); [k.rock(mix(SA, SA2, k.R()), p, s, 9) for p, s in (((-.55, 0, .95), (.13, .1, .11)), ((-.85, 0, .85), (.09, .08, .1)), ((1.98, 0, -1.2), (.14, .16, .13)), ((1.0, 0, 1.05), (.1, .09, .1)), ((1.85, 0, 1.75), (.12, .1, .1)))]
    [nu(k, (x, 0, z), r, c, 1.05, None, q) for x, z, r, c, q in ((.33, 1.3, PI, KA, 3), (.1, 1.65, PI, ROT, 1), (.56, 1.7, PI, OCK, 2))]; [fahne(k, (.33 + e * .66, 0, 1.95), 1.5) for e in (1, -1)]; k.mark('spots', (.3, 0, 2.0), PI)
# ====================================================================== Höfe (3 × 3)
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .4, 0), .035, 5); lat(k, [(.08, .28), (.13, .42), (.1, .56), (.05, .6)], [ST, ST2, ST], 7); k.ball(ST, (0, .67, 0), .07, 0); schild_(k, (0, .16, .14), 0, .8, 0)
def gestell(k, p, ry=0, n=4, w=1.):
    """Speere und hohe Fellschilde an der Stange"""
    with k.at(p, ry): [stange(k, HO2, (e * w / 2, 0, 0), (e * w / 2, .6, 0), .028, 5) for e in (1, -1)]; k.rod(HO, (-w / 2 - .05, .56, 0), (w / 2 + .05, .56, 0), .024, 5); [(k.rod(HO, (-w / 2 + w * (i + .5) / n, .04, -.12), (-w / 2 + w * (i + .5) / n, 1.02, .05), .013, 4), k.cone(STEEL, (-w / 2 + w * (i + .5) / n, 1.0, .046), .034, .17, 4, (.17, 0, 0))) for i in range(n)]; [schild_(k, (-w / 2 + w * (i + .5) / 3, 0, .16), 0, .95) for i in range(3)]
def n65_barracks_0(k):                                                  # Aufgebot: zwei Rundhütten, Schildreihe, Übungsplatz
    bod(k, 4.45, 4.45, GND); rundhuette(k, (-1.1, 0, -1.15), .84, .85, 1., .32, .6, .2, n=14); rundhuette(k, (.95, 0, -1.4), .62, .7, .78, ry=-.2); sand(k, (0, 0, .85), 2.9, 1.5, WEG); gestell(k, (1.75, 0, -.2), -.9, 4, 1.); [puppe(k, (x, 0, .8), r) for x, r in ((-.75, .3), (.75, -.3))]; [nu(k, (x, 0, 1.35), PI, c, 1., None, q) for x, c, q in ((-.8, ROT, 1), (.7, KA, 0))]; [mauer(k, a, b, .42, .18) for a, b in (((-2.05, -.1), (-2.05, 1.7)), ((2.05, 1.8), (2.05, .4)))]; dum(k, (-1.75, 0, .35), .85); [fahne(k, (e * 1.6, 0, 1.95), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.6), PI)
def n65_barracks_1(k):                                                  # Haus der Garde: Pylontor vor dem Lehmbau, zwei Ecktürme
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.4), 3.0, 1.2, 1.2, hinten=4, zm=2, vorn=lambda k: (tuer(k, (0, 0, .01), .4, .72), [fen(k, (e * x, .5, .004), .13, .2) for e in (1, -1) for x in (.55, .95)])); [lehm(k, (e * 1.68, 0, -1.3), .85, 1.85, 1.05, zug=.08, hinten=1, bh=.16, vorn=lambda k: (behang(k, (0, 1.45, 0), .38, .75), )) for e in (1, -1)]; pylon(k, (0, 0, -.38), 1.7, 1.25, .34, .5, .8, masten=False, tuch_=False)
    sand(k, (0, 0, .95), 2.4, 1.4, WEG); gestell(k, (-1.75, 0, .6), PI / 2, 4, 1.); bogenstaender(k, (1.75, 0, .6), -PI / 2, 4, .95); [nu(k, (x, 0, z), r, c, 1., None, q) for x, z, r, c, q in ((-.55, .75, .5, KA, 3), (0, 1.0, 0, ROT, 1), (.55, .75, -.5, OCK, 3))]; [loewe(k, (e * .78, 0, 1.72), 0, .72) for e in (1, -1)]; [fahne(k, (e * 1.9, 0, 1.75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n65_range_0(k):                                                     # Schießplatz von Ta-Seti: Scheiben vor der Lehmmauer, lange Bogen, Schattendach
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.05, -1.9), (.55, -1.9), .8, .24); [target(k, (x, 0, -1.45), 0, 1.) for x in (-1.6, -.8, 0)]; rundhuette(k, (1.35, 0, -1.2), .64, .72, .8, ry=-.4, fenster=(1.6, PI)); [nu(k, (x, 0, .2), PI, c, 1., None, 1) for x, c in ((-1.2, ROT), (-.3, KA))]; bogenstaender(k, (1.75, 0, .4), -PI / 2, 4, 1.); sonnendach(k, (-1.15, 0, 1.1), 1.5, .85, .9); [krug(k, (-1.5 + .22 * i, 0, 1.1), 1.) for i in range(3)]; nu(k, (-.75, .04, 1.1), 0, OCK, 1., None, 2, True); akazie(k, (1.65, 0, 1.45), .85); fahne(k, (.4, 0, 1.75), 1.5); k.mark('spots', (0, 0, 1.75), PI)
def n65_range_1(k):                                                     # Haus der Bogenschützen: Schützenturm, Säulenlaube, Scheibenwand
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.05, -1.9), (.5, -1.9), .95, .26); [target(k, (x, 0, -1.45), 0, 1.05) for x in (-1.65, -.9, -.15)]; lehm(k, (1.35, 0, -1.25), 1.35, 1.25, 1.35, hinten=2, vorn=lambda k: (tuer(k, (.1, 0, .01), .32, .62), fen(k, (-.4, .5, .004), .12, .2))); lehm(k, (1.35, 1.23, -1.3), .9, .95, .9, hinten=1, vorn=lambda k: behang(k, (0, .68, 0), .4, .5)); halle(k, (-.75, 0, .75), 2.3, .8, .88, 4, 2, r=.07); [nu(k, (x, .12, .7), PI, c, 1., None, 1) for x, c in ((-1.45, ROT), (-.75, KA), (-.05, OCK))]
    bogenstaender(k, (1.75, 0, .35), -PI / 2, 4, 1.); dum(k, (1.35, 0, 1.5), .8); [fahne(k, (e * 1.95, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n65_stable_0(k):                                                    # Koppel: Lehmmauer, Schattendach, Pferde aus Dongola und Rinder
    bod(k, 4.45, 4.45, GND); rundhuette(k, (-1.25, 0, -1.25), .72, .75, .85, ry=.4, fenster=(1.9, PI)); sonnendach(k, (.95, 0, -1.35), 2.0, 1.15, .95); [ross(k, (x, 0, -1.3), r, c, .95) for x, r, c in ((.5, .1, 0x5a3426), (1.45, -.1, 0xb9a48c))]; [mauer(k, a, b, .42, .18) for a, b in (((-2.05, -.3), (-2.05, 1.8)), ((2.05, 1.8), (2.05, -.4)), ((-1.95, 1.98), (-.65, 1.98)), ((.65, 1.98), (1.95, 1.98)))]
    ross(k, (.95, 0, .7), -.7, 0x7a4630); rind(k, (-1.1, 0, .75), .7); rind(k, (-.3, 0, .3), -.4, 0x7a3f2c, .72); trough(k, (.4, 0, 1.35), .1, .9, LE2); nu(k, (1.4, 0, 1.3), -.8, None, 1., None, 2); hayb(k, (-1.65, 0, 1.45), .2); dum(k, (-.2, 0, -1.75), .8); [fahne(k, (e * 1.8, 0, 1.55), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def box_(k, x, c):
    """Boxentor mit Pferdekopf in der Lehmwand"""
    pol(k, KA, [(x - .28, 0), (x + .28, 0), (x + .28, .72), (x, .88), (x - .28, .72)], .008); pol(k, DUNK, [(x - .2, 0), (x + .2, 0), (x + .2, .7), (x - .2, .7)], .014); bx(k, HO, (x, 0, .03), (.4, .3, .04)); bx(k, HO2, (x, .3, .035), (.44, .04, .05)); k.rod(c, (x, .3, -.02), (x, .56, .06), .07, 6, .75); k.rod(c, (x, .57, .05), (x, .46, .23), .05, 6, .7); [k.cone(c, (x + e * .03, .59, .05), .017, .06, 4) for e in (1, -1)]; bx(k, T, (x, .5, .13), (.1, .03, .06), (.5, 0, 0)); lat(k, [(.008, 0), (.03, .06), (0, .14)], KA, 4, (x, .62, .06))
def n65_stable_1(k):                                                    # Marstall von Dongola: Boxen unter bemalter Dachkante, Elefantenfigur, Koppel mit Kamel
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.5), 4.0, 1.12, 1.15, hinten=5, zm=3, vorn=lambda k: (tuer(k, (0, 0, .01), .42, .7), [box_(k, e * x, c) for e in (1, -1) for x, c in ((.72, 0x5a3426), (1.4, 0x9a6a48))])); lehm(k, (0, 1.1, -1.55), 1.2, .7, .8, hinten=2, vorn=lambda k: behang(k, (0, .5, 0), .6, .36, bild=False)); elefant(k, (-1.55, 0, .95), .5, .85); ross(k, (-.45, 0, .5), .6, 0x7a4630, 1.05); ross(k, (.55, 0, .85), -.7, 0xe2d6c4, 1.05); nag(k, (1.5, 0, .55), -.5, 0xcfa56a, .95, True, kind='camel'); trough(k, (.4, 0, -.25), 0, .9, SA2); nu(k, (.05, 0, .95), -.8, None, 1., None, 3)
    [mauer(k, a, b, .42, .18) for a, b in (((-2.05, -.7), (-2.05, .4)), ((2.05, 1.7), (2.05, -.7)), ((.65, 1.95), (1.95, 1.95)))]; hayb(k, (1.6, 0, 1.45), .2); [fahne(k, (e * .72, 0, 1.6), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def n65_market_0(k):                                                    # Wochenmarkt: Stände, Becher, Rinder
    bod(k, 4.45, 4.45, GND); rundhuette(k, (0, 0, -1.4), .72, .75, .88, ry=0); [stand65(k, (e * 1.5, 0, -1.0), a, -e * .15) for e, a in ((-1, 0), (1, 2))]; stand65(k, (-1.55, 0, .7), 1, PI / 2); nag(k, (1.45, 0, .5), -.6, 0xcfa56a, .85, True, kind='camel'); sack(k, (.75, 0, .5), 4); [kerma(k, (-.55 + i * .22, 0, .3 + .12 * (i % 2)), 1.1) for i in range(4)]; [krug(k, (x, 0, z), 1.1) for x, z in ((.2, 1.0), (.42, 1.15))]; [nu(k, (x, 0, z), r, None, 1., None, q) for x, z, r, q in ((-.6, .85, 2., 2), (.35, -.45, PI, 1), (1.2, 1.35, .5, 0))]; dum(k, (-1.85, 0, 1.7), .75); korb(k, (1.75, 0, 1.3), 1.2, 0xb0582e); [fahne(k, (e * .9, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n65_market_1(k):                                                    # Karawanenmarkt: Säulenhalle vor dem Lehmspeicher, Goldwaage, vier Stände
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.65), 3.8, 1.35, .9, hinten=5, zm=3, vorn=lambda k: (tuer(k, (0, .05, .01), .4, .74), [fen(k, (x, .6, .004), .14, .24) for x in (-1.3, -.7, .7, 1.3)])); halle(k, (0, 0, -.82), 3.2, .55, .85, 6, 1, sockel=.08, r=.07); [stand65(k, (x, 0, z), a, r) for x, z, a, r in ((-1.6, .25, 0, .7), (1.6, .25, 3, -.7), (-1.55, 1.4, 2, .9), (1.55, 1.4, 1, -.9))]
    bx(k, HO, (0, .26, .55), (.6, .045, .34), ohne=()); [bx(k, HO2, (x, 0, .55), (.05, .26, .28)) for x in (-.24, .24)]; k.rod(GOLD, (0, .3, .55), (0, .62, .55), .012, 4); k.rod(GOLD, (-.2, .6, .55), (.2, .6, .55), .01, 4); [(k.rod(ROPE, (x, .6, .55), (x, .44, .55), .005, 3), lat(k, [(.02, .4), (.07, .44)], GOLD, 7, (x, 0, .55), cap=c)) for x, c in ((-.19, GOLD), (.19, EISEN))]; nu(k, (0, 0, .2), 0, KA, 1., None, 3); nu(k, (.1, 0, 1.0), PI, None, 1., None, 2); nu(k, (-.6, 0, 1.2), 1.2, None, 1., None, 1); sack(k, (.55, 0, 1.55), 4); barren(k, (-.55, .0, 1.65), 3); [krug(k, (x, 0, -.35), 1.) for x in (-.85, .85)]; [fahne(k, (e * 2.05, 0, .85), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n65_temple_0(k):                                                    # Haus der Heilerin: kleiner Pylon, Rundhütte, Kräuterbeete
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.35), 1.9, 1.05, 1.2, hinten=2, vorn=lambda k: tuer(k, (0, 0, .01), .34, .64)); pylon(k, (0, 0, -.45), 1.7, 1.3, .36, .5, .84, masten=False); heil(k, (0, 1.12, -.2), .13); [beet(k, (e * 1.35, 0, z), 1.0, .5, 4, 0, (0x8e6bd8, GR, OCK, GR2), LE4) for e in (1, -1) for z in (.55, 1.35)]; kessel(k, (.42, 0, .45), 1.05); rundhuette(k, (-1.6, 0, -1.35), .42, .55, .6, ry=.5, fenster=()); pyr(k, (1.65, 0, -1.45), .62, 1.55, vs=.8); nu(k, (.5, 0, .95), -2.6, KA, 1., None, 2); nu(k, (-.4, 0, .75), .4, None, 1., None, 0); [krug(k, (-1.0, 0, -.35), .9)]; [fahne(k, (e * 1.95, 0, 1.9), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def n65_temple_1(k):                                                    # Großes Heilerhaus: Pylon, Säulenhof, zwei Pyramiden, Wasserbecken
    bod(k, 4.45, 4.45, GND); lehm(k, (0, 0, -1.65), 2.2, 1.3, .95, hinten=3, zm=1, vorn=lambda k: tuer(k, (0, .06, .01), .36, .68)); halle(k, (0, 0, -.75), 2.0, .85, .9, 4, 2, r=.07); pylon(k, (0, 0, .1), 2.4, 1.55, .42, .58, .95); heil(k, (0, 1.24, .36), .14); [pyr(k, (e * 1.75, 0, -1.55), .72, 2.1, vs=.85) for e in (1, -1)]
    hafir(k, (0, 0, 1.2), .36); [beet(k, (e * 1.35, 0, 1.35), 1.0, .5, 4, 0, (0x8e6bd8, GR, OCK, GR2), LE4) for e in (1, -1)]; [dum(k, (e * 1.85, 0, .35), .75) for e in (1, -1)]; nu(k, (.55, 0, .8), -.6, KA, 1., None, 2); nu(k, (-.55, 0, .8), .4, None, 1., None, 0); [fahne(k, (e * .75, 0, 1.95), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.9), PI)
def n65_siege_0(k):                                                     # Werkhof: Hochöfen der Eisenschmelzer, Schleuder in Arbeit, Kanonenrohr
    bod(k, 4.45, 4.45, GND); mauer(k, (-1.95, -2.0), (1.95, -2.0), .7, .22); [ofen(k, (x, 0, -1.25), 1.15, 0) for x in (-1.45, -.35)]; schlacke(k, (-.95, 0, -.45), 1.1); sonnendach(k, (1.25, 0, -1.25), 1.5, 1.05, 1.0); brt(k, (1.2, 0, -1.3), 4, .5, 1.0, 0, CUT, HO); onager(k, (-.75, 0, .85), .3, .85)
    with k.at((1.25, 0, .45), -.4): [bx(k, HO2, (0, 0, z), (.5, .16, .12)) for z in (-.3, .3)]; lat(k, [(.15, 0), (.12, .06), (.11, .5), (.085, .88), (.115, .92), (.115, .98)], [BRONZE, BRONZE, BRONZE, GOLD, BRONZE], 9, (0, .27, -.48), rx=PI / 2, cap=DUNK)
    barren(k, (.35, 0, -.2), 4); [k.rock(SA2, (x, 0, z), .13, 9) for x, z in ((.35, .4), (.5, .55), (.3, .65))]; nu(k, (.35, 0, 1.2), -.5, 0x7a5a3a, 1.); nu(k, (-.05, 0, -.55), PI, 0x7a5a3a, 1., None, 2); nu(k, (1.75, 0, 1.05), -1.2, None, 1., None, 2); [bx(k, (HO, CUT)[i], (1.75, .2 * i, -.25 + .03 * i), (.44 - .1 * i, .2, .34 - .06 * i)) for i in range(2)]; bx(k, T, (1.75, .4, -.22), (.38, .03, .32), ohne=()); [fahne(k, (e * 1.95, 0, 1.8), 1.6) for e in (1, -1)]; k.mark('spots', (.3, 0, 1.6), PI)
# ====================================================================== kleine Bauten
def n65_tower_0(k):                                                     # Wachturm: gerundeter Lehmturm mit Schattendach
    bod(k, 2.85, 2.85, GND); lehm(k, (0, 0, -.2), 1.35, 1.75, 1.3, zug=.13, hinten=1, fy=.55, bh=.17, vorn=lambda k: (tuer(k, (0, 0, .01), .28, .54), fen(k, (0, 1.05, .004), .13, .2))); sonnendach(k, (0, 1.76, -.2), .82, .78, .68); nu(k, (.05, 1.76, -.1), .2, ROT, 1., None, 1); schild_(k, (.62, 0, .62), .2); mauer(k, (-1.25, .85), (-.6, 1.2), .3, .16, mal=False); busch_(k, (-1.05, 0, .3), .9); [krug(k, (x, 0, z), .9) for x, z in ((1.0, .15), (1.12, .35))]; fahne(k, (1.15, 0, .95), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n65_tower_1(k):                                                     # Turm der Garde: Sandsteinpylon mit Hohlkehle und Hornzinnen
    bod(k, 2.85, 2.85, GND)
    with k.at((0, 0, -.2)):
        stumpf(k, SA3, (0, 0, 0), 1.66, 1.56, 1.6, 1.5, .16); stumpf(k, SA, (0, 0, 0), 1.55, 1.45, 1.1, 1.02, 2.3); sims(k, (0, 2.3, 0), 1.08, 1.0, .13, .2); [bx(k, SA4, (0, 2.535, e * .57), (1.36, .16, .12), ohne=()) for e in (1, -1)]; [bx(k, SA4, (e * .62, 2.535, 0), (.12, .16, 1.02), ohne=()) for e in (1, -1)]; [horn_(k, (x * .6, 2.68, z * .56), .3, .075, SA4) for x in (1, -1) for z in (1, -1)]
        for q, L in (('v', 1.55), ('h', 1.55), ('r', 1.45), ('l', 1.45)):
            with seite(k, q, 1.55, 1.45, 1.1, 1.02, 2.3):
                dreiecke(k, L * .7, 1.98, .19); dreiecke(k, L * .92, .24, .17, c=ROT, c2=None)
                if q == 'v': tuer(k, (0, 0, .02), .32, .6); behang(k, (0, 1.88, 0), .5, .72)
                else: fen(k, (0, 1.3, .004), .14, .24); fen(k, (0, .62, .004), .14, .24)
    [fahne(k, (e * 1.12, 0, .95), 1.5) for e in (1, -1)]; nu(k, (-.7, 0, .95), .2, KA, 1., None, 3); schild_(k, (.62, 0, .8), .1); dum(k, (1.08, 0, -1.05), .62); k.mark('spots', (0, 0, 1.25), PI)
def n65_arms_0(k):                                                      # Schmiede: Hochofen, Amboss unterm Schattendach, Eisenbarren, Speere
    bod(k, 2.85, 2.85, GND); ofen(k, (-.7, 0, -.7), 1.3, .15); schlacke(k, (-1.05, 0, .35), .8); sonnendach(k, (.65, 0, -.6), 1.2, 1.2, .95); bx(k, BARK, (.3, 0, -.45), (.22, .24, .22)); bx(k, IRON, (.3, .24, -.45), (.34, .08, .14)); k.cone(IRON, (.47, .28, -.45), .045, .14, 5, (0, 0, -PI / 2)); nu(k, (.65, 0, -.5), -1.4, 0x7a5a3a, 1., None, 2); barren(k, (1.0, 0, -.85), 4); lat(k, [(.14, 0), (.16, .22)], HO2, 8, (.95, 0, -.3), cap=0x3f7f9a); gestell(k, (.55, 0, .75), -.2, 3, .85); nu(k, (-.35, 0, .55), .5, None, 1., None, 1); fahne(k, (1.2, 0, .3), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n65_know_0(k):                                                      # Haus der Gelehrten: Sternwarte auf dem Lehmhaus, Pyramidenmodell, Schriftrollen
    bod(k, 2.85, 2.85, GND); lehm(k, (-.4, 0, -.65), 1.6, 1.0, 1.15, hinten=2, vorn=lambda k: (tuer(k, (.05, 0, .01), .3, .58), [fen(k, (e * .5 + .02, .42, .004), .12, .18) for e in (1, -1)])); lat(k, [(.42, .98), (.4, 1.16), (.44, 1.18), (.44, 1.24)], [LE, LE4], 10, (-.4, 0, -.65), cap=LE2); lat(k, [(.43, 1.03), (.42, 1.12)], T, 10, (-.4, 0, -.65), cap=False); [k.tube(GOLD, [(-.4 + math.cos(a) * .24 * (q == 0), 1.5 + math.sin(a) * .24, -.65 + math.cos(a) * .24 * (q == 1)) for a in [i * TAU / 10 for i in range(11)]], .014, 4) for q in (0, 1)]; k.rod(GOLD, (-.4, 1.22, -.65), (-.4, 1.3, -.65), .03, 5); k.ball(OCK, (-.4, 1.5, -.65), .06, 0)
    pyr(k, (.95, 0, -.7), .7, 2.2, vs=.8); bx(k, SA, (.7, 0, .75), (.5, .26, .34)); stumpf(k, SA4, (.6, .26, .75), .14, .14, .02, .02, .26); stumpf(k, T, (.78, .26, .7), .1, .1, .02, .02, .17, m='t'); bx(k, HO, (-.6, .3, .6), (.5, .045, .32), (.25, 0, 0)); bx(k, HO2, (-.6, 0, .58), (.07, .3, .07)); bx(k, KA, (-.6, .345, .6), (.38, .02, .24), (.25, 0, 0)); lat(k, [(.1, 0), (.12, .16)], ST2, 7, (-.05, 0, .4), cap=DUNK); [k.rod(KA, (-.05 + u, .08, .4 + v), (-.05 + u * 1.5, .36, .4 + v * 1.4), .026, 5) for u, v in ((.05, 0), (-.05, .03), (0, -.05))]; nu(k, (-.6, 0, .98), PI, KA, 1., None, 3); nu(k, (.3, .04, .95), -1.4, None, .9, None, 0, True); fahne(k, (-1.18, 0, .35), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n65_castle_0(k):                                                    # Festung am Katarakt: dicke Lehmmauern mit Hornzinnen, Pylontor, Hauptbau mit Säulenaufsatz, Pyramide
    bod(k, 6.0, 6.0, GND, 24); W = 2.4
    for a, b in (((W, -W), (-W, -W)), ((-W, -W), (-W, W)), ((W, W), (W, -W)), ((-W, W), (-1.1, W)), ((1.1, W), (W, W))): mauer(k, a, b, 1.05, .34)
    [lehm(k, (x * W, 0, z * W), 1.02, 1.9 if z < 0 else 1.65, 1.02, zug=.1, hinten=1 if z < 0 else 1, bh=.17, vorn=lambda k: fen(k, (0, .85, .004), .13, .2)) for x in (1, -1) for z in (1, -1)]; pylon(k, (0, 0, W), 2.3, 1.75, .6, .72, 1.12)
    lehm(k, (0, 0, -1.05), 2.5, 1.45, 1.55, zug=.07, hinten=3, bh=.18, zm=1, vorn=lambda k: (tuer(k, (0, 0, .01), .46, .82), [fen(k, (e * .8, .65, .004), .16, .26) for e in (1, -1)])); halle(k, (0, 1.45, -1.1), 1.7, .95, .66, 4, 2, sockel=.1, r=.07); lehm(k, (0, 1.55, -1.1), 1.2, .66, .45, band=False, zinnen=False, hinten=2, vorn=lambda k: None); lehm(k, (0, 2.57, -1.1), .8, .5, .55, hinten=1, vorn=lambda k: fen(k, (0, .1, .004), .13, .16))
    sand(k, (0, 0, .95), 1.9, 1.5, WEG); pyr(k, (-1.62, 0, .35), .66, 1.7, vs=.8); gestell(k, (1.78, 0, .9), -PI / 2, 4, 1.); ross(k, (1.0, 0, .55), -.6, 0x5a3426, .9); [nu(k, (e * .5, 0, 1.65), 0, c, 1., None, 3) for e, c in ((1, KA), (-1, ROT))]; dum(k, (1.7, 0, -.35), .7); [fahne(k, (e * 1.5, 0, 2.78), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def n65_store_0(k):                                                     # Vorratshof: drei bauchige Kornspeicher, Lehmhaus, Krüge
    bod(k, 4.4, 2.9, GND); [speicher(k, (x, 0, z), s) for x, z, s in ((-1.6, -.65, 1.1), (-.65, -.8, 1.), (-1.05, .2, .85))]; lehm(k, (1.05, 0, -.65), 1.75, 1.05, 1.1, hinten=2, vorn=lambda k: (tuer(k, (.15, 0, .01), .36, .62), fen(k, (-.5, .42, .004)))); [krug(k, (x, 0, z), 1.35) for x, z in ((-1.95, .45), (-1.75, .7), (-2.0, .85))]; sack(k, (-.35, 0, .55), 4); [korb(k, (x, 0, z), 1.3, c) for x, z, c in ((.2, .35, 0xb0582e), (.45, .5, 0x6a3a22))]; karre(k, (1.3, 0, .65), .2, (0xb0582e, OCK), HO2); nu(k, (-.55, 0, .95), PI, None, 1., None, 2); dum(k, (.15, 0, -1.05), .75); fahne(k, (2.0, 0, 1.05), 1.6); k.mark('spots', (0, 0, 1.15), PI)
def n65_wood_0(k):                                                      # Holzplatz: Palmstämme und Akazien, Sägebock, Bootsspanten
    bod(k, 4.4, 2.9, GND); sonnendach(k, (-1.15, 0, -.7), 1.7, 1.05, .95); brt(k, (-1.15, 0, -.75), 5, .5, 1.1, 0, 0xc98a5a, HO); stp(k, (.95, 0, -.85), 3, 4, 1.5, .115, 0, 0x7d6248, 0x9a7a58)
    with k.at((-.35, 0, .65)): [k.beam(HO2, (x + s * .14, 0, 0), (x - s * .12, .48, 0), .05, .05, 0) for x in (-.3, .3) for s in (1, -1)]; lg(k, (0, .32, 0), 1.0, .085, 0, HO)
    dum(k, (1.85, 0, .55), .9); akazie(k, (-1.85, 0, .75), .8); axe(k, (.55, .1, .75), .4, .3, .55); nu(k, (-.35, 0, .3), 0, 0x7a5a3a, 1.); nu(k, (.6, 0, .35), .6, None, 1., None, 2); rind(k, (-1.15, 0, .65), .5, 0x6a3f2c, .8); fahne(k, (1.15, 0, 1.15), 1.5); k.mark('spots', (.2, 0, 1.0), PI)
def n65_stone_0(k):                                                     # Steinbruch: Sandsteinwand in Stufen, halbfertige Löwenfigur, Goldwäsche
    bod(k, 4.4, 2.9, GND); [bx(k, (SA, SA2, SA4, SA)[i], (x, 0, z), (w, h, d)) for i, (x, z, w, h, d) in enumerate(((-1.5, -1.0, 1.1, 1.2, .65), (-.5, -1.08, .95, .85, .5), (.35, -1.1, .8, .5, .45), (-1.75, -.52, .63, .5, .35)))]; [bx(k, c, p, d) for c, p, d in ((SA4, (-1.72, 1.2, -1.05), (.5, .28, .42)), (SA2, (-.75, .85, -1.12), (.42, .2, .34)))]; [pol(k, SA3, [(x - .3, y), (x + .3, y), (x + .3, y + .018), (x - .3, y + .018)], z) for x, y, z in ((-1.3, .75, -.67), (-1.3, .97, -.67), (-.5, .35, -.825), (-.5, .58, -.825))]; [k.rock(mix(SA2, SA, k.R(.1, .5)), (x, 0, z), s, 10) for x, z, s in ((-2.0, -.95, (.22, .8, .28)), (.85, -1.15, (.3, .3, .22)), (0, -.6, (.16, .13, .15)))]
    [k.rod(HO, (x, .08, -.15), (x + .05, .08, .55), .075, 7) for x in (.55, .95, 1.35)]; bx(k, HO2, (.95, .155, .2), (1.15, .06, .5), ohne=()); loewe(k, (.95, .1, .2), PI / 2, 1.05, SA, False); [bx(k, T, (.95 + e * .26, .2, .2), (.07, .28, .34), ohne=()) for e in ()]; ladder(k, (-.55, 0, -.5), (-.55, .88, -.84)); [bx(k, SA4, (x, y, z), (.32, .2, .24), (0, r, 0)) for x, y, z, r in ((-.95, 0, .55, .1), (-.55, 0, .6, -.1), (-.75, .2, .57, .2))]; nu(k, (-1.1, 0, .0), PI, 0x7a5a3a, 1.); nu(k, (1.7, 0, .75), -2.6, None, 1., None, 2)
    lat(k, [(.1, 0), (.2, .07), (.21, .09)], HO2, 9, (.1, 0, .95), cap=GOLD); [k.ball(GOLD, (.1 + x, .1, .95 + z), .03, 0) for x, z in ((.05, .02), (-.06, .04), (0, -.06))]; karre(k, (-1.65, 0, .7), .3, (SA, SA4), HO2); fahne(k, (2.0, 0, 1.1), 1.6); k.mark('spots', (-.1, 0, 1.15), PI)
def nachen(k, p, ry=0, s=1.):
    """Nilnachen mit aufgebogenen Enden"""
    with k.at(p, ry, s): [schlauch(k, (HO, HO2, HO, HO2)[i], [(x * .2, .5, -1.0), (x * .7, .2, -.72), (x, .06, -.35), (x, .06, .35), (x * .7, .2, .72), (x * .2, .55, 1.05)], [.02, .055, .075, .075, .055, .02], 5, anfang=True) for i, x in enumerate((-.21, -.07, .07, .21))]; [bx(k, HO2, (0, .13, z), (.5, .025, .05), ohne=()) for z in (-.3, .3)]; bx(k, T, (0, .16, -.05), (.34, .1, .3))
def n65_harbor_0(k):                                                    # Nilhafen: Lehmspeicher, Feuerturm auf Pylon, Nachen, Granitblöcke am Kran
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, SA3, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, SA4, 0xd9ab78, .36, .205); [steg(k, x, .7, .25, 2.7, (HO, HO2), HOD) for x in (-1.45, .45)]; stu(k, (1.45, -.45, .27), .5, 5, .1, .13, SA4)
    lehm(k, (-.9, 0, -1.9), 2.2, 1.15, 1.05, hinten=3, zm=1, vorn=lambda k: (tuer(k, (0, 0, .01), .38, .68), [fen(k, (e * .65, .45, .004), .14, .22) for e in (1, -1)]))
    with k.at((1.35, 0, -1.8)):
        stumpf(k, SA, (0, 0, 0), 1.15, 1.05, .8, .72, 1.6); sims(k, (0, 1.6, 0), .79, .71, .1, .15)
        for q, L in (('v', 1.15), ('h', 1.15), ('r', 1.05), ('l', 1.05)):
            with seite(k, q, 1.15, 1.05, .8, .72, 1.6): dreiecke(k, L * .7, 1.36, .15); fen(k, (0, .6, .004), .15, .26)
        lat(k, [(.1, 1.79), (.24, 1.93), (.26, 1.98)], SA3, 9, cap=SCHW); lat(k, [(.17, 1.97), (.12, 2.12), (0, 2.34)], [EMBER, GLOW], 7, m='g'); k.mark('fire', (0, 2.05, 0))
    nachen(k, (-.5, -.1, 1.5), .05, 1.05); nachen(k, (1.4, -.1, 1.95), -.05, .95); [stange(k, HO, (1.75 + e * .22, .2, -.35), (1.6, 1.35, -.05), .035, 5) for e in (1, -1)]; k.rod(ROPE, (1.6, 1.33, -.05), (1.6, .52, .05), .012, 3); bx(k, SA2, (1.6, .3, .05), (.3, .22, .24), (0, .3, 0)); bx(k, SA3, (1.15, .2, -.4), (.36, .24, .28), (0, .15, 0)); sack(k, (-.6, .2, -.45), 4); [krug(k, (x, .2, z), 1.2) for x, z in ((.35, -.45), (.58, -.35))]; [mast(k, (x, .2, .1), 1.6, .62, .42) for x in (-2.0, 2.0)]; nu(k, (.45, .22, .3), 0, KA, 1., None, 3); nu(k, (-1.1, .22, -.1), .5, None, 1., None, 2); k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n65_walls_c(k):                                                     # Pfosten: gerundeter Lehmturm mit Hornspitze
    k.ao = .6; k.aos = .5; huelle(k, [(.72, .72, .2, 0), (.7, .7, .2, .12), (.64, .64, .18, .13), (.54, .54, .16, 1.02), (.62, .62, .18, 1.05), (.62, .62, .18, 1.13)], [LE3, LE3, LE, LE4, LE4], LE4)
    for q in 'vhrl':
        with seite(k, q, .66, .66, .53, .53, 1.03): dreiecke(k, .25, .76, .16, 1); pol(k, ROT, [(-.13, .22), (.13, .22), (0, .42)], .008)
    lat(k, [(.27, 1.13), (.2, 1.3), (.07, 1.5), (0, 1.6)], [LE4, T, KA], 8)
def n65_walls_a(k):                                                     # Mauerstück: dicker Lehm, gemalte Dreiecke, Kegelzinnen
    k.ao = .6; k.aos = .35; S = [(.26, 0), (.25, .12), (.2, .13), (.155, .84), (.19, .87), (.19, .94)]; C = [LE3, LE3, LE, LE4, LE4]
    for s in (1, -1):
        for i in range(5): (a, y), (b, z) = S[i], S[i + 1]; F = [(0, y, s * a), (.75, y, s * a), (.75, z, s * b), (0, z, s * b)]; k.add(F, [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], C[i], jit=.04)
        with k.at((.375, 0, 0), 0 if s > 0 else PI), k.at((0, .13, .2), 0, 1, -math.atan2(.045, .71)): dreiecke(k, .75, .44, .19, 3)
    k.add([(0, .94, .19), (.75, .94, .19), (.75, .94, -.19), (0, .94, -.19)], [(0, 1, 2, 3)], LE4); [lat(k, [(.1, .93), (.08, 1.02), (0, 1.2)], [LE4, LE4], 6, (.375 * (.5 + i), 0, 0), .3) for i in range(2)]
def n65_gates(k):                                                       # Stadttor: zwei wuchtige Lehmtürme als Pylon, bemalter Sturz
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 1.95 - .3, 0, 0)):
            S = [(.26, 0), (.25, .12), (.2, .13), (.155, .84), (.19, .87), (.19, .94)]; C = [LE3, LE3, LE, LE4, LE4]
            for q in (1, -1):
                for i in range(5): (a, y), (b, z) = S[i], S[i + 1]; F = [(0, y, q * a), (.6, y, q * a), (.6, z, q * b), (0, z, q * b)]; k.add(F, [(0, 1, 2, 3) if q > 0 else (3, 2, 1, 0)], C[i], jit=.04)
                with k.at((.3, 0, 0), 0 if q > 0 else PI), k.at((0, .13, .2), 0, 1, -math.atan2(.045, .71)): dreiecke(k, .6, .44, .19, 2)
            k.add([(0, .94, .19), (.6, .94, .19), (.6, .94, -.19), (0, .94, -.19)], [(0, 1, 2, 3)], LE4); [lat(k, [(.1, .93), (.08, 1.02), (0, 1.2)], [LE4, LE4], 6, (x, 0, 0), .3) for x in (.15, .45)]
        k.add([(s * 2.25, y, z) for y, z in ((0, .26), (.94, .19), (.94, -.19), (0, -.26))], [(0, 3, 2, 1) if s > 0 else (0, 1, 2, 3)], LE)
        with k.at((s * 1.22, 0, 0)):
            stumpf(k, LE3, (0, 0, 0), 1.0, .98, .97, .95, .14); stumpf(k, LE, (0, 0, 0), .92, .9, .72, .66, 1.75); sims(k, (0, 1.75, 0), .71, .65, .08, .13, LE4, LE4); [horn_(k, (x * .3, 1.92, z * .26), .26, .07) for x in (1, -1) for z in (1, -1)]
            for q, L in (('v', .92), ('h', .92), ('r', .9), ('l', .9)):
                with seite(k, q, .92, .9, .72, .66, 1.75):
                    dreiecke(k, L * .74, 1.48, .16); dreiecke(k, L * .9, .2, .15, c=ROT, c2=None)
                    if q in 'vh': behang(k, (0, 1.38, 0), .44, .78)
    bx(k, HO2, (0, 1.36, 0), (1.62, .1, .5), ohne=()); bx(k, LE, (0, 1.46, 0), (1.62, .2, .46), ohne=()); [bx(k, LE4, (0, 1.66, 0), (1.62, .06, .54), ohne=())]
    for e in (0, PI):
        with k.at((0, 1.46, 0), e), k.at((0, 0, .23)): dreiecke(k, 1.5, .03, .14, 8)
    with k.part('door', (0, 0, 0)): [bx(k, mix(HO, HO2, k.R()), (-.595 + i * .17, .04, 0), (.155, 1.08, .08), ohne=()) for i in range(8)]; [bx(k, BRONZE, (0, y, 0), (1.36, .06, .11), ohne=()) for y in (.22, .52)]; [k.ball(GOLD, (x, y, e * .06), .024, 0) for x in (-.42, -.14, .14, .42) for y in (.25, .55) for e in (1, -1)]; bx(k, T, (0, .74, 0), (1.32, .2, .1), ohne=())
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_65|fhome_65_\d(_[bc])?|uniq_65|n65_\w+)$', n)}
