# Volk 37 Inder (Mogulreich), frei nach der Geschichte: roter Sandstein mit weißem Marmor, Zwiebelkuppeln auf Trommeln, Chhatri-Pavillons auf den Dächern, breite schräge Traufen (Chajja),
# Zackenbögen, Gitterfenster (Jali), Erker auf Konsolen (Jharokha), geschwungene Bangla-Dächer, Gärten mit Wasserläufen, Stufen am Fluss. Frühe Zeit: Lehmhäuser mit geschwungenem Strohdach und bemaltem Sockel.
# Nur Ornamente (Lotos, Rauten, Ranken), keine Schrift und keine religiösen Zeichen. Spielerfarbe in Lotoskränzen und Trommeln der Kuppeln, Sonnensegeln, Traufbändern, Behängen, Teppichen, Decken der Elefanten und Fahnen.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Volksbau Marmorpalast, alle Bauten, Mauern, Tor.
from imm import *
from schlank import kiste, schlauch
from araber import bild, kielP, bogenwand
from mathutils import Matrix
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
RS, RS2, RS3 = 0xc2603f, 0xa04a31, 0x7c3827                             # roter Sandstein, Lage, Sockel
MA, MA2, MA3 = 0xf3eee3, 0xdfd6c6, 0xc6bba8                             # Marmor, Schatten, Fuge
PZ, PZ2 = 0xf0c884, 0xd9a65c                                            # Kalkputz ockergelb
LE, LE2, LE3 = 0xc98d5b, 0xb07547, 0x8c5835                             # Lehm
HO, HO2, HOD = 0x94592f, 0x6b3d21, 0x43271a                             # Holz (Teak)
ST, ST2 = 0xdcb968, 0xb8944e                                            # Stroh
GR, GR2 = 0x3f8a68, 0x2b6650                                            # Einlegearbeit grün
SAF, PIN, IND, ROT = 0xf0982a, 0xcf4a7c, 0x3a4a8c, 0xa8332c             # Safran, Rosa, Indigo, Krapp
DUNK, HAUT, GND, WA, WA2 = 0x2c1a14, 0x8f5d3a, 0xcda472, 0x3f98b4, 0x86cfdd
EL, EL2, IVO = 0x8f8781, 0x746b66, 0xf6eedb                             # Elefant
# ====================================================================== Grundformen
def inder(k, p, ry=0, c=T, s=1., tb=0xf8f3e8):
    """Zierfigur mit Turban"""
    leute(k, p, ry, c, HAUT, s); lat(k, [(.045, .42), (.076, .442), (.07, .48), (.03, .505)], tb, 7, p, s=s, m=mt(tb))
def frau(k, p, ry=0, c=PIN, krug_=True):
    """Zierfigur mit Schleier und Wasserkrug auf dem Kopf"""
    leute(k, p, ry, c, HAUT); x, y, z = p
    with k.at(p, ry): lat(k, [(.085, .27), (.066, .42), (.03, .465)], T, 7, (0, 0, -.018), m='t'); krug_ and lat(k, [(.03, .455), (.07, .5), (.03, .56), (.045, .58)], 0xc4703c, 6, cap=DUNK)
def zackP(w, h, H=None):
    """Umriss Zackenbogen (drei Pässe je Seite) von links unten nach rechts unten"""
    r = w / 2; H = H or min(w * .56, h * .7); y = h - H; L = [(-r, 0), (-r, y)]
    for i in range(1, 6): a = i / 6 * PI / 2; q = 1. if i % 2 else .82; L.append((-math.cos(a) * r * q, y + math.sin(a) * H * .9 * q))
    return L + [(0, h)] + [(-a, b) for a, b in reversed(L)]
KZ = [(.84, 0), (1.0, .1), (1.1, .27), (1.1, .44), (.97, .64), (.72, .82), (.42, .97), (.2, 1.07), (.08, 1.17)]
KZ_ = [(.88, 0), (1.09, .22), (1.06, .48), (.72, .8), (.26, 1.02), (.08, 1.15)]
def kalasch(k, p, s=.1):
    """Vergoldete Kuppelspitze aus Kugeln"""
    x, y, z = p; k.rod(GOLD, (x, y - s * .3, z), (x, y + s * 2.9, z), s * .16, 4, .3); lat(k, [(s * .1, s * .1), (s * .55, s * .55), (s * .1, s * 1.0), (s * .36, s * 1.35), (s * .08, s * 1.7)], GOLD, 6, p, cap=False)
def zwiebel(k, p, r, h=None, c=MA, n=14, tromm=.3, farb=T, fein=True, kranz=None, kopf=None):
    """Zwiebelkuppel auf Trommel: Farbband, Lotoskranz am Fuß, Lotoshaube und goldene Spitze; fein=False für die kleinen Dachkuppeln"""
    h = h or r * 1.15; x, y, z = p
    if tromm and fein: t = tromm; lat(k, [(r * .98, 0), (r * .98, t * .2), (r * .9, t * .2), (r * .9, t * .76), (r * 1.0, t * .82), (r * 1.0, t)], [MA2, MA2, farb, MA, MA], n, p, cap=MA2); y += t
    elif tromm: lat(k, [(r * .95, 0), (r * .95, tromm)], farb, n, p, cap=False); y += tromm
    if not fein: lat(k, [(a * r, b * h) for a, b in KZ_], c, n, (x, y, z), m=mt(c), jit=.02); lat(k, [(r * .13, h * 1.08), (r * .2, h * 1.2), (0, h * 1.5)], GOLD, 5, (x, y, z), cap=False); return
    lat(k, [(a * r, b * h) for a, b in KZ], c, n, (x, y, z), m=mt(c), jit=.02); kr = kranz or T; kopf = kopf or kr
    R = lambda b: [(u[0] + (v[0] - u[0]) * (b - u[1]) / (v[1] - u[1])) for u, v in zip(KZ, KZ[1:]) if u[1] <= b <= v[1]][0] * r
    def g(i, e, b, o=.014): q = R(b) + o; a0, a1 = i / n * TAU, (i + 1) / n * TAU; return (x + (math.sin(a0) * (1 - e) + math.sin(a1) * e) * q, y + b * h, z + (math.cos(a0) * (1 - e) + math.cos(a1) * e) * q)
    for i in range(n):
        k.add([g(i, .05, .0), g(i, .95, .0), g(i, .95, .1), g(i, .05, .1), g(i, .88, .27), g(i, .12, .27), g(i, .5, .44)], [(0, 1, 2, 3), (3, 2, 4, 5), (5, 4, 6)], kr, mt(kr), jit=.02)
        if i % 2 == 0 or n < 12: k.add([g(i, .5, .82), g(i, .95, .97), g(i, .95, 1.07), g(i, .05, 1.07), g(i, .05, .97)], [(0, 1, 4), (4, 1, 2, 3)], kopf, mt(kopf), jit=.02)
    kalasch(k, (x, y + h * 1.14, z), max(.035, r * .15))
def traufe(k, w, d, y, t=.16, c=MA, unter=None, steil=.09):
    """Breite, schräge Steintraufe rundum (Chajja)"""
    A = [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]; q = lambda e, yy: [(a + math.copysign(e, a), yy, b + math.copysign(e, b)) for a, b in A]; V = q(-.01, y - .02) + q(t, y - steil) + q(t, y - steil + .03) + q(-.02, y + .035)
    for j, cc in enumerate((unter or tint(c if c != T else MA, .78), c, c)): k.add(V, [(j * 4 + i, (j + 1) * 4 + i, (j + 1) * 4 + (i + 1) % 4, j * 4 + (i + 1) % 4) for i in range(4)], cc, mt(cc), jit=.03)
def zinnen(k, w, d, y, c=RS, s=.2, seiten='vhlr', rand=None):
    """Runde, spitz zulaufende Zinnen (Kanjura)"""
    P = [(-.5, 0), (.5, 0), (.52, .55), (0, 1.12), (-.52, .55)]; q = s * .26; V = [(x * s, yy * s, z) for z in (q, -q) for x, yy in P]; F = [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)] + [(i, 5 + i, 5 + (i + 1) % 5, (i + 1) % 5) for i in range(1, 5)]
    for o, L, b, r in (('v', w, d / 2, 0), ('h', w, d / 2, PI), ('r', d, w / 2, PI / 2), ('l', d, w / 2, -PI / 2)):
        if o in seiten:
            n = max(2, round(L / (s * 1.6)))
            with k.at((0, y, 0), r):
                for i in range(n):
                    with k.at((-L / 2 + L * (i + .5) / n, 0, b - q - .01)): k.add(V, F, c, mt(c), jit=.05)
def rosette(k, p, r, c=SAF, c2=None, n=8):
    """Lotosrosette, Blick +z"""
    x, y, z = p; V = [(x, y, z + .004)] + [(x + math.sin(i / (2 * n) * TAU) * r * (1 if i % 2 else .62), y + math.cos(i / (2 * n) * TAU) * r * (1 if i % 2 else .62), z) for i in range(2 * n)]; k.add(V, [(0, 1 + (i + 1) % (2 * n), 1 + i) for i in range(2 * n)], c, mt(c), jit=.02); c2 and disc(k, c2, (x, y, z + .008), r * .36, 6)
def jali(k, w, h, z, c=MA, st=.085, b=.013):
    """Diagonales Steingitter im Rechteck w × h ab y 0"""
    for e in (1, -1):
        s = -h + st * .5
        while s < w:
            x0, x1 = max(0, s), min(w, s + h)
            if x1 - x0 > .02: y0, y1 = x0 - s, x1 - s; X = lambda q: (q - w / 2) * e; V = [(X(x0), y0, z), (X(x0 + b * 2), y0, z), (X(x1), y1, z), (X(x1 - b * 2), y1, z)] if x1 - x0 > b * 4 else [(X(x0), y0, z), (X(x1), y0, z), (X(x1), y1, z)]; F = tuple(range(len(V))); k.add(V, [F if e > 0 else F[::-1]], c, jit=0)
            s += st * 1.4142
def fen(k, p, w=.17, h=.32, ry=0, rahm=MA, art=kielP, gitter=True):
    """Bogenfenster mit Marmorrahmen und Gitter vor warmem Licht"""
    with k.at(p, ry): bild(k, rahm, art(w + .09, h + .07), .012); bild(k, GLOW, art(w, h), .02, 'g'); gitter and jali(k, w * .97, h * .56, .027, rahm if rahm != T else MA, w * .36, .009); qd(k, rahm, (0, h * .54, .029), (w, .022)); bx(k, rahm, (0, -.045, .03), (w + .14, .04, .06))
def spitzP(w, h): r = w / 2; y = h - w * .8; return [(-r, 0), (-r, y), (-r * .8, y + w * .36), (0, h), (r * .8, y + w * .36), (r, y), (r, 0)]
def nische(k, p, w=.3, h=.5, ry=0, c=MA, innen=RS2, art=spitzP, ros=False):
    with k.at(p, ry): bild(k, c, art(w + .07, h + .05), .011); bild(k, innen, art(w, h), .018); ros and rosette(k, (0, h * .4, .024), w * .28, c)
def tor(k, p, w=.34, h=.62, ry=0, c=HO2, rahm=T, feld=MA):
    """Tür im Zackenbogen mit Marmorrahmen, Einlegearbeit und Beschlägen"""
    with k.at(p, ry):
        bx(k, feld, (0, 0, .015), (w + .26, h + .19, .05)); qd(k, GR, (0, h + .1, .043), (w + .2, .045)); [rosette(k, (e * (w / 2 + .055), h + .02, .046), .04, SAF, None, 6) for e in (1, -1)]; bild(k, rahm, zackP(w + .09, h + .05), .045); bild(k, c, zackP(w, h), .055); qd(k, HOD, (0, 0, .061), (.014, h * .93)); [qd(k, GOLD, (e * w * .22, h * y, .061), (w * .3, .02)) for e in (1, -1) for y in (.2, .5)]; bx(k, MA2, (0, 0, .13), (w + .2, .05, .2))
def portal(k, p, w=1.2, h=1.5, d=.4, ow=.62, oh=1.02, ry=0, c=RS, rahm=MA, tuer=True, tief=True, spitzen=True):
    """Hoher Torbau (Pischtak): Zackenbogen, Marmorrahmen, Rosetten in den Zwickeln, schlanke Eckspitzen"""
    with k.at(p, ry):
        bogenwand(k, (0, 0, 0), w, h, d, zackP(ow, oh, ow * .72), c, rand=T, hinten=not tief); z = d / 2
        [bx(k, rahm, (e * (w / 2 - .035), 0, z), (.05, h - .05, .02), ohne=(0, 3)) for e in (1, -1)]; bx(k, rahm, (0, h - .1, z), (w - .02, .05, .02), ohne=(3,)); bx(k, GR if c == MA else rahm, (0, oh + .09, z), (w - .12, .025, .012), ohne=(3,)); [rosette(k, (e * ow * .4, oh * .98, z + .012), min(.075, w * .06), SAF, rahm) for e in (1, -1)]
        [bx(k, RS3 if c == RS else MA2, (e * (w + ow) / 4, 0, 0), ((w - ow) / 2 + .05, .1, d + .06)) for e in (1, -1)]; m = (w - ow) / 4; [nische(k, (e * (ow / 2 + m + .01), .18 + j * oh * .46, z), m * .85, oh * .34, 0, rahm, T if j else (RS2 if c == RS else MA2)) for e in (1, -1) for j in (0, 1)]
        bx(k, rahm, (0, h, 0), (w + .06, .04, d + .06)); zinnen(k, w - .12, d, h + .04, c, .13, 'v' if tief else 'vh')
        if spitzen: [(lat(k, [(.045, h * .0), (.04, h + .18), (.06, h + .2), (.05, h + .27), (0, h + .36)], [c, rahm, rahm, T], 6, (e * (w / 2 + .005), 0, z - .02), cap=False)) for e in (1, -1)]
        if not tief:                                                     # Rückseite ebenso geschmückt
            with k.at((0, 0, 0), PI): bx(k, rahm, (0, h - .1, z), (w - .02, .05, .02), ohne=(3,)); bx(k, rahm, (0, oh + .09, z), (w - .12, .025, .012), ohne=(3,)); [rosette(k, (e * ow * .4, oh * .98, z + .012), min(.075, w * .06), SAF, rahm) for e in (1, -1)]; [bx(k, rahm, (e * (w / 2 - .035), 0, z), (.05, h - .05, .02), ohne=(0, 3)) for e in (1, -1)]
        if tief: bild(k, DUNK, zackP(ow, oh, ow * .72), -z + .03); tuer and tor(k, (0, 0, -z + .03), ow * .5, oh * .56)
def arkade(k, p, w, h, d, n, o=.76, oh=.84, c=RS, ry=0, rand=MA, hinten=True):
    """Reihe von n Zackenbögen, Säulenfüße"""
    q = w / n
    with k.at(p, ry): [bogenwand(k, (-w / 2 + q * (i + .5), 0, 0), q, h, d, zackP(q * o, h * oh), c, 0, ((-1,) if i == 0 else ()) + ((1,) if i == n - 1 else ()), True, rand, hinten) for i in range(n)]; [bx(k, MA2 if c != MA else MA3, (-w / 2 + q * i + (q * (1 - o) * .25 if i == 0 else -q * (1 - o) * .25 if i == n else 0), 0, 0), (q * (1 - o) * (.5 if i in (0, n) else 1) + .035, .08, d + .04)) for i in range(n + 1)]
def chhatri(k, p, w=.5, h=.42, n=4, c=RS, kup=MA, farb=T, fuss=.06, traufe_=MA, art='zwiebel'):
    """Kleiner Pavillon: Sockel, schlanke Pfeiler, schräge Traufe, Zwiebelkuppel oder geschwungenes Dach"""
    with k.at(p):
        R = w / 2 / math.cos(PI / n); ph = PI / n; fuss and lat(k, [(R * 1.08, 0), (R * 1.08, fuss)], MA2, n, ph=ph); [k.rod(c, (math.sin(ph + i / n * TAU) * R * .88, fuss, math.cos(ph + i / n * TAU) * R * .88), (math.sin(ph + i / n * TAU) * R * .88, h, math.cos(ph + i / n * TAU) * R * .88), .055 * w ** .6, 4) for i in range(n)]
        lat(k, [(R * .72, h - .01), (R * 1.36, h - .055), (R * 1.36, h - .03), (R * .8, h + .07)], [tint(MA, .74), traufe_, traufe_], n, ph=ph, cap=traufe_)
        if art == 'bangla': bangla(k, (0, h + .03, 0), w * 1.12, w * .9, w * .5, kup, farb, 4, 3, .1)
        else: zwiebel(k, (0, h + .06, 0), w * .42, w * .46, kup, 8 if n < 8 else 9, .07, farb, False)
def bangla(k, p, w, d, h, c=ST, saum=T, nx=8, nz=3, tief=.2, ry=0, unter=None, first=None):
    """Geschwungenes Dach aus Bengalen: First und Traufe biegen sich zu den Ecken hinab. p = Mitte auf Traufhöhe; w, d = Ausmaß der Traufe"""
    with k.at(p, ry):
        Y = lambda u, v: h * (1 - abs(v) ** 1.55) - tief * w * .5 * u * u * (1 - .15 * abs(v)); X = [i / nx * 2 - 1 for i in range(nx + 1)]; Vz = [j / nz for j in range(nz + 1)]; pt = lambda u, v, o=0: (u * w / 2 * (1 - .06 * (1 - abs(v))), Y(u, v) + o, v * d / 2); m = mt(c)
        for e in (1, -1):
            for j in range(nz):
                for i in range(nx):
                    q = [pt(X[i], e * Vz[j]), pt(X[i], e * Vz[j + 1]), pt(X[i + 1], e * Vz[j + 1]), pt(X[i + 1], e * Vz[j])]; cc = saum if saum and j == nz - 1 else c; k.add(q, [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], cc if cc != c or (i + j) % 2 else tint(c, .95), mt(cc), jit=.04)
            q = [pt(x, e) for x in X]; k.add(q + [(x, y - .05, z) for x, y, z in q], [((i, nx + 1 + i, nx + 2 + i, i + 1) if e > 0 else (i + 1, nx + 2 + i, nx + 1 + i, i)) for i in range(nx)], tint(c, .8) if c != T else MA)
        for e in (1, -1):                                                # Giebelfläche und Unterseite
            G = [pt(e, v / nz) for v in range(-nz, nz + 1)]; k.add(G, [tuple(range(len(G))) if e < 0 else tuple(range(len(G)))[::-1]], unter or tint(c, .7), jit=.02)
        [k.add([pt(X[i], -1, -.05), pt(X[i + 1], -1, -.05), pt(X[i + 1], 1, -.05), pt(X[i], 1, -.05)], [(0, 1, 2, 3)], unter or tint(c, .5), jit=0) for i in range(nx)]
        fc = first or (GOLD if c in (MA, RS) else ST2); schlauch(k, fc, [pt(u, 0, .015) for u in X[::2]], [.03 + .012 * w] * len(X[::2]), 5, anfang=True, ende=True); [kalasch(k, pt(u, 0, .04), .035 + .012 * w) for u in ((-.5, 0, .5) if w > 1.2 and c in (MA, RS) else (0,))] if c in (MA, RS) else None
def erker(k, p, w=.5, h=.5, t=.2, ry=0, c=RS, dach='bangla'):
    """Jharokha: Erker auf gestuften Konsolen mit drei Bogenfenstern, Traufe und kleinem Bangla-Dach"""
    with k.at(p, ry):
        for j, (q, y) in enumerate(((.35, -.2), (.66, -.12), (1., -.05))): bx(k, (MA2, c, MA)[j], (0, y, t * q / 2), (w * (.5 + .5 * q), .09, t * q + .01), ohne=(3,))
        bx(k, c, (0, .03, t / 2), (w, h - .06, t), ohne=(0, 3)); bx(k, T, (0, .05, t / 2), (w + .015, h * .22, t + .008), ohne=(0, 1, 3)); n = 2 if w > .42 else 1; q = w / n
        for i in range(n): x = -w / 2 + q * (i + .5); bild(k, MA, [(x + a, h * .33 + b) for a, b in zackP(q * .82, h * .5)], t + .005); bild(k, GLOW, [(x + a, h * .33 + b) for a, b in kielP(q * .6, h * .43)], t + .011, 'g')
        for e in (1, -1):
            with k.at((e * w / 2, h * .33, t / 2), e * PI / 2): bild(k, MA, kielP(t * .72, h * .48), .005); bild(k, GLOW, kielP(t * .46, h * .4), .01, 'g')
        V = [(-w / 2 - .09, h - .06, t + .1), (w / 2 + .09, h - .06, t + .1), (w / 2 + .02, h + .05, .0), (-w / 2 - .02, h + .05, .0), (w / 2 + .09, h - .06, 0), (-w / 2 - .09, h - .06, 0)]; k.add(V, [(0, 1, 2, 3), (1, 4, 2), (0, 3, 5)], MA); k.add(V, [(5, 4, 1, 0)], MA3)
        if dach == 'bangla': bangla(k, (0, h + .03, t * .45), w * .94, t * 1.1, .15, c if c == MA else MA, T, 4, 2, .14)
def kasten(k, w, d, h, c=RS, brust=.1, rand=MA):
    """Flachdach mit Estrich, Brüstung und Marmorleiste"""
    bx(k, PZ, (0, h - .01, 0), (w - .06, .03, d - .06)); [bx(k, c, (0, h, e * (d / 2 - .035)), (w, brust, .07)) for e in (1, -1)]; [bx(k, c, (e * (w / 2 - .035), h, 0), (.07, brust, d - .14)) for e in (1, -1)]; [bx(k, rand, (0, h + brust, e * (d / 2 - .035)), (w + .03, .025, .1)) for e in (1, -1)]; [bx(k, rand, (e * (w / 2 - .035), h + brust, 0), (.1, .025, d - .1)) for e in (1, -1)]
def bau(k, p, w, h, d, ry=0, c=RS, f=(), tx=None, dach='zinnen', stock=False, felder=(), hf=.3, hinten=True, t=.15, fw=.17, fh=None):
    """Bau aus Sandstein, Marmor oder Kalkputz. f = Fenster vorn, felder = Blendnischen vorn, tx = Lage der Tür; dach = zinnen | flach | None. Seiten und Rückwand bekommen Fenster und Nischen"""
    S3, S2 = {RS: (RS3, RS2), MA: (MA3, MA2), PZ: (PZ2, PZ2)}.get(c, (LE3, LE2)); z = d / 2; fh = fh or (h * (.26 if stock else .36))
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d)); bx(k, S3, (0, 0, 0), (w + .07, .1, d + .07)); bx(k, S2, (0, .1, 0), (w + .03, .04, d + .03)); E = ((h * .16, h * .62) if stock else (h * hf,))
        stock and (bx(k, MA if c != MA else GR, (0, h * .5, 0), (w + .03, .035, d + .03), ohne=()),)
        [fen(k, (x, y, z), fw, fh) for x in f for y in E]; [nische(k, (x, y, z), .2, fh * 1.2, 0, MA if c != MA else GR, S2) for x in felder for y in E]
        if hinten:
            n = max(1, round(w / .75)); [(fen if i % 2 == 0 else nische)(k, (-w / 2 + w * (i + .5) / n, y, -z), .17 if i % 2 == 0 else .2, fh, PI) for i in range(n) for y in E]
        m = 2 if d > 1.25 else 1; [fen(k, (e * w / 2, E[-1], -d / 2 + d * (i + .5) / m), .16, fh, e * PI / 2) for e in (1, -1) for i in range(m)]
        tx is not None and tor(k, (tx, 0, z), .3, min(.56, h * (.42 if stock else .62)))
        if dach: traufe(k, w, d, h - .05, t); bx(k, T, (0, h - .035, 0), (w + .012, .05, d + .012), ohne=(0, 1)); kasten(k, w, d, h, c, .09 if dach == 'zinnen' else .12)
        if dach == 'zinnen': zinnen(k, w, d, h + .115, c, .17)
def turm8(k, p, r, h, c=RS, kr=True, baender=2, n=8, s=.17, kappe=True):
    """Achteckiger Turm mit Marmorbändern, Blendnischen und Zinnenkranz"""
    with k.at(p):
        S3 = RS3 if c == RS else MA3; ph = PI / n; lat(k, [(r * 1.1, 0), (r * 1.08, .13), (r, .13), (r * .95, h)], [S3, S3, c], n, ph=ph, cap=PZ); q = lambda y: r * (1 - .05 * y / h)
        for i in range(baender): y = h * (i + 1) / (baender + 1); lat(k, [(q(y) + .012, y - .025), (q(y) + .012, y + .025)], MA if c == RS else GR, n, ph=ph, cap=False)
        lat(k, [(q(h - .22) + .008, h - .24), (q(h - .1) + .008, h - .12)], T, n, ph=ph, cap=False)
        for i in range(n):
            for j in range(baender + 1):
                y = h * j / (baender + 1); hh = h / (baender + 1) - .16
                if hh > .16 and (i + j) % 2 == 0 and not (j == baender):
                    with k.at((0, y + (.17 if j == 0 else .07), 0), i / n * TAU): nische(k, (0, 0, q(y + hh * .6) * math.cos(PI / n) + .012), min(.17, r * .42), hh * .82 - (.06 if j == 0 else 0), 0, MA if c == RS else GR, RS2 if c == RS else MA2)
        lat(k, [(r * .95, h - .06), (r * 1.14, h), (r * 1.14, h + .05)], [MA, MA], n, ph=ph, cap=PZ)
        if kr:
            for i in range(n):
                with k.at((0, h + .05, 0), i / n * TAU): b = 2 * r * 1.12 * math.sin(PI / n); zinnen(k, b, 2 * r * 1.12 * math.cos(PI / n), 0, c, min(s, b * .5), 'v')
def minar(k, p, r=.13, h=2.2, c=MA):
    """Schlanker, sich verjüngender Rundturm mit zwei Umgängen und Kuppelpavillon"""
    with k.at(p):
        lat(k, [(r * 1.5, 0), (r * 1.4, .1), (r, .1), (r * .72, h * .8)], [MA3, MA2, c], 10, cap=False); q = lambda y: r * (1 - .28 * y / (h * .8))
        for y in (.36, .6): lat(k, [(q(h * y), h * y - .05), (r * 1.45, h * y), (r * 1.45, h * y + .05), (q(h * y), h * y + .05)], [MA2, T, MA2], 10, cap=False)
        [lat(k, [(q(h * y) + .006, h * y), (q(h * y) + .006, h * y + .018)], GR, 10, cap=False) for y in (.16, .26, .48, .7)]; chhatri(k, (0, h * .8, 0), r * 2., h * .13, 6, c, MA, T, .03)
def hang_(k, p, w=.26, h=.6, ry=0): hang(k, p, w, h, ry, tail=1)
def segel(k, p, w=1., d=.8, h=.85, ry=0, n=7, c2=0xf8f0dc):
    """Prunkzelt (Schamiana) auf vier Stangen: gestreiftes Dach, Zackenborte, goldene Knäufe"""
    with k.at(p, ry):
        [(k.rod(HO, (x * w / 2, 0, z * d / 2), (x * w / 2, h, z * d / 2), .024, 4), k.ball(GOLD, (x * w / 2, h + .03, z * d / 2), .035, 0)) for x in (1, -1) for z in (1, -1)]; X = [-w * .54 + w * 1.08 * i / n for i in range(n + 1)]
        for i in range(n):
            c = T if i % 2 == 0 else c2; Y = lambda x: h - .03 + .1 * (1 - (2 * x / w) ** 2 * .7); a, b = X[i], X[i + 1]; V = [(a, Y(a) - .06, d * .56), (b, Y(b) - .06, d * .56), (b, Y(b) + .06, 0), (a, Y(a) + .06, 0), (b, Y(b) - .06, -d * .56), (a, Y(a) - .06, -d * .56)]; F = [(0, 1, 2, 3), (3, 2, 4, 5)]; k.add(V, F + [f[::-1] for f in F], c, mt(c), jit=.02)
            for e, u, v in ((1, 0, 1), (-1, 5, 4)): A, B = V[u], V[v]; m = ((A[0] + B[0]) / 2, A[1] - .11, A[2]); two_(k, [A, m, B], SAF if c == T else ROT)
def two_(k, V, c, m=None): n = tuple(range(len(V))); k.add(V, [n, n[::-1]], c, m or mt(c), jit=.02)
def teppich(k, p, w=.8, d=.5, ry=0, c=T):
    """Teppich mit Bordüre und Blütenfeldern"""
    with k.at(p, ry):
        y = .062; bx(k, ROT if c == T else SAF, (0, y, 0), (w, .012, d)); bx(k, c, (0, y + .008, 0), (w * .87, .01, d * .8)); [bx(k, MA, (e * w * .52, y, 0), (.03, .008, d * .92)) for e in (1, -1)]
        for i, u in enumerate((-.27, 0, .27)): q = .065; k.add([(w * u + a * q, y + .021, b * q) for a, b in ((0, 1), (.8, 0), (0, -1), (-.8, 0))], [(0, 1, 2, 3)], (SAF, MA, SAF)[i])
def lotos(k, p, r=.09, c=PIN):
    """Schwimmende Lotosblüte mit Blättern"""
    x, y, z = p; k.add([(x + math.sin(i / 7 * TAU) * r * 1.5 + r * .8, y + .003, z + math.cos(i / 7 * TAU) * r * 1.5) for i in range(7)], [tuple(range(7))], 0x5d9a4c); [k.add([(x, y + .01, z), (x + math.sin(a - .4) * r * .7, y + r * .5, z + math.cos(a - .4) * r * .7), (x + math.sin(a) * r * 1.1, y + r * .95, z + math.cos(a) * r * 1.1), (x + math.sin(a + .4) * r * .7, y + r * .5, z + math.cos(a + .4) * r * .7)], [(0, 1, 2, 3), (3, 2, 1, 0)], c if i % 2 else tint(c, 1.3)) for i, a in enumerate([i / 6 * TAU for i in range(6)])]; k.ball(SAF, (x, y + r * .4, z), r * .3, 0)
def rinne(k, a, b, w=.16, c=MA):
    """Wasserlauf in Marmoreinfassung"""
    L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): bx(k, WA, (0, .04, 0), (L, .045, w)); bx(k, WA2, (0, .05, 0), (L * .92, .038, w * .3)); [bx(k, c, (0, 0, e * (w / 2 + .035)), (L, .11, .07)) for e in (1, -1)]
def becken(k, p, r=.42, c=MA, strahl=True, blume=False):
    """Achteckiges Becken mit Lotosschale und Wasserstrahl"""
    with k.at(p): lat(k, [(r * 1.22, 0), (r * 1.2, .14), (r, .14), (r, .1)], [MA2 if c == MA else RS3, c, WA], 8, ph=PI / 8, cap=WA); lat(k, [(r * .7, .105), (r * .5, .106)], WA2, 8, ph=PI / 8, cap=0x5fb8cc); strahl and (lat(k, [(.05, .1), (.035, .25), (.13, .33), (.1, .335)], MA, 8, cap=WA2), k.cone(0xd2f3f5, (0, .33, 0), .035, .2, 5)); blume and [lotos(k, (x * r, .11, z * r), .07) for x, z in ((-.5, .2), (.35, -.4))]
def garten(k, p, w=1., d=.6, ry=0, cs=(SAF, 0x7fae4a, PIN, 0x6a9a44, 0xf4d03a)): x, y, z = p; bx(k, MA3, p, (w + .07, .06, d + .05), (0, ry, 0)); beet(k, (x, y + .045, z), w, d, max(3, round(w / .22)), ry, cs, MA2)      # hebt das Beet über die Pflasterplatten
def zypresse(k, p, s=1.):
    with k.at(p, k.R(0, 3), s): k.rod(BARK, (0, 0, 0), (0, .2, 0), .035, 4); lat(k, [(.05, .12), (.15, .32), (.14, .62), (.07, .98), (0, 1.22)], [0x2f6a40, 0x3d7d48, 0x357343, 0x458a50], 7, jit=.1)
def banyan(k, p, s=1.):
    """Banyan: dicker Stamm, Luftwurzeln, breite flache Krone"""
    with k.at(p, k.R(0, 6), s):
        k.tube(0x8a6a4c, [(0, -.03, 0), (.03, .35, 0), (0, .8, .03)], [.19, .13, .13], 7); [k.rod(0x8a6a4c, (0, .62, 0), (math.cos(a) * .5, 1.05, math.sin(a) * .5), .06, 5, .6) for a in (.4, 2.4, 4.5)]; [k.rod(0xa08060, (math.cos(a) * r, 0, math.sin(a) * r), (math.cos(a) * r * .9, .98, math.sin(a) * r * .9), .022, 4) for a, r in ((.2, .5), (.9, .42), (2.2, .52), (3.3, .4), (4.3, .5), (5.2, .46))]
        [k.blob(mix(0x3f7a38, 0x6da24a, k.R()), (math.cos(a) * r, y, math.sin(a) * r), (.46, .27, .46), 1, .13) for a, r, y in ((0, .52, 1.12), (1.3, .56, 1.18), (2.6, .52, 1.1), (3.8, .56, 1.2), (5, .52, 1.12), (0, 0, 1.36))]
def mango(k, p, s=1.):
    with k.at(p, k.R(0, 6), s): k.rod(0x7a5638, (0, 0, 0), (.02, .5, 0), .06, 6, .8); [k.blob(mix(0x4c8a3c, 0x7cb04c, k.R()), q, (r, r * .85, r), 1, .12) for q, r in (((0, .74, 0), .34), ((.2, .62, .12), .22), ((-.2, .64, -.1), .23))]; [k.ball(SAF, (math.cos(a) * .33, y, math.sin(a) * .33), .035, 0) for a, y in ((.3, .62), (1.4, .72), (2.5, .58), (3.6, .74), (4.8, .62), (5.6, .8))]
def elefant(k, p, ry=0, s=1., c=EL, decke=True, last=False):
    """Zierelefant (steht still), Schulterhöhe rund 1,0"""
    with k.at(p, ry, s):
        [k.rod(tint(c, .92), (x, 0, z), (x, .5, z), .1, 6, 1.15) for x in (.17, -.17) for z in (.28, -.28)]; k.blob(c, (0, .7, 0), (.29, .3, .46), 1, .02); k.blob(c, (0, .88, .5), (.17, .2, .19), 1, .02); k.tube(c, [(0, .84, .62), (0, .6, .75), (0, .34, .76), (0, .2, .84)], [.1, .078, .055, .04], 6); k.rod(EL2, (0, .78, -.44), (0, .42, -.5), .022, 4)
        for e in (1, -1): two_(k, [(e * .13, 1.0, .46), (e * .36, 1.02, .4), (e * .4, .78, .34), (e * .28, .62, .38), (e * .14, .76, .46)], 0xa3928a); k.tube(IVO, [(e * .09, .76, .64), (e * .13, .64, .78), (e * .11, .66, .92)], [.03, .024, .006], 5); k.ball(DUNK, (e * .15, .92, .6), .018, 0)
        if decke:
            A = [(-.31, .5), (-.32, .72), (-.2, .96), (0, 1.03), (.2, .96), (.32, .72), (.31, .5)]; V = [(x, y, z) for z in (-.26, .22) for x, y in A]; F = [(i, 7 + i, 8 + i, i + 1) for i in range(6)]; k.add(V, F, T, 't', jit=.02); [k.add([(x * 1.03, y + (.012 if y > .9 else 0), z) for z in (z0, z0 + .05) for x, y in A], F, SAF, jit=0) for z0 in (-.27, .19)]; two_(k, [(-.09, 1.09, .52), (.09, 1.09, .52), (.0, .84, .7)], T)
        if last: [lg(k, (0, 1.07 + j * .1, (i - .5 + j * .5) * .13), .9, .06, .0, 0x9a7048) for j, i in ((0, 0), (0, 1), (1, 0))]
def rind(k, p, ry=0, c=0xf0e6d6, s=1.):
    """Zebu mit Buckel und Hörnern"""
    nag(k, p, ry, c, s, False, 0x5a4a40, 'pony')
    with k.at(p, ry, s): k.ball(c, (0, .55, .1), (.06, .08, .08), 0); [k.tube(0x5a4a40, [(e * .04, .63, .4), (e * .11, .7, .4), (e * .1, .8, .37)], [.016, .013, .005], 4) for e in (1, -1)]
def krug(k, p, s=1.): topf(k, p, s, 0xc4703c, T, 1)
def fahne(k, p, h=1.6): mast(k, p, h, .6, .42, 'swallow')
def lampe(k, p, h=.62):
    """Steinleuchte: Marmorpfosten mit durchbrochener Haube"""
    x, y, z = p; lat(k, [(.09, 0), (.08, .06), (.04, .08), (.035, h), (.08, h + .03)], [MA2, MA2, MA, MA], 6, p); lat(k, [(.06, h + .03), (.065, h + .15)], GLOW, 6, p, cap=False, m='g'); lat(k, [(.095, h + .14), (.07, h + .22), (0, h + .33)], T, 6, p, m='t')
def mauer(k, a, b, h=.6, d=.22, c=RS, kr=True, felder=True, s=.17):
    """Mauer mit Blendnischen beidseitig, Marmorleiste und Zinnen"""
    L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0]); S3 = {RS: RS3, LE: LE3}.get(c, MA3)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
        bx(k, S3, (0, 0, 0), (L + .03, .09, d + .07)); bx(k, c, (0, 0, 0), (L, h, d)); n = max(1, round(L / .42)); felder and [nische(k, (-L / 2 + L * (i + .5) / n, .15, e * d / 2), .2, h * .58, 0 if e > 0 else PI, MA if c == RS else tint(c, 1.15), RS2 if c == RS else tint(c, .85)) for i in range(n) for e in (1, -1)]; bx(k, MA if c != LE else tint(LE, 1.15), (0, h, 0), (L + .01, .035, d + .05)); kr and zinnen(k, L, d * .5, h + .035, c, s, 'v')
def malerei(k, w, z, y=.12, n=5):
    """Weiße Bemalung am Lehmsockel: Zackenband und Punkte"""
    q = w / n; [two1(k, [(-w / 2 + q * i + .02, y, z), (-w / 2 + q * (i + 1) - .02, y, z), (-w / 2 + q * (i + .5), y + .1, z)], MA) for i in range(n)]; qd(k, MA, (0, y - .035, z), (w, .018)); [disc(k, T if i % 2 else SAF, (-w / 2 + q * i, y + .1, z), .022, 5) for i in range(n + 1)]
def two1(k, V, c): k.add(V, [tuple(range(len(V)))], c, mt(c), jit=0)
def huette(k, p, w=1.4, h=.68, d=1., ry=0, c=LE, tx=0., f=(), saum=T, dach=.52, vor=.3, tuer=True):
    """Lehmhaus mit bemaltem Sockel, Vordach auf Holzsäulen und geschwungenem Strohdach"""
    with k.at(p, ry):
        bx(k, LE3, (0, 0, vor / 2), (w + .22, .09, d + vor + .16)); bx(k, c, (0, .09, 0), (w, h - .02, d), ohne=(0,)); bx(k, tint(LE2, .9), (0, .09, 0), (w + .02, .2, d + .02), ohne=(0,)); 
        with k.at((0, .09, 0)): [malerei(k, L * .94, o / 2 + .013, .06, max(3, round(L / .26))) if r == 0 else None for L, o, r in ((w, d, 0),)]
        for r in (PI, PI / 2, -PI / 2):
            L, o = (w, d) if r == PI else (d, w)
            with k.at((0, .09, 0), r): malerei(k, L * .92, o / 2 + .013, .06, max(3, round(L / .3))); qd(k, HO, (0, h * .46, o / 2 + .008), (.24, .24)); qd(k, DUNK, (0, h * .46 + .035, o / 2 + .014), (.17, .17)); qd(k, HO, (0, h * .46 + .035, o / 2 + .018), (.018, .17))
        if tuer: qd(k, HO, (tx, .09, d / 2 + .016), (.38, h * .8)); qd(k, DUNK, (tx, .09, d / 2 + .022), (.28, h * .72)); tuch(k, (tx - .06, .09 + h * .72, d / 2 + .01), .16, h * .55, 0, T, SAF, 2)
        [(qd(k, HO, (x, .09 + h * .42, d / 2 + .016), (.24, .24)), qd(k, DUNK, (x, .09 + h * .42 + .035, d / 2 + .022), (.17, .17))) for x in f]
        n = max(2, round(w / .62)) + 1; [(k.rod(HO, (-w * .49 + w * .98 * i / (n - 1), .09, d / 2 + vor), (-w * .49 + w * .98 * i / (n - 1), h + .04, d / 2 + vor), .034, 5), bx(k, HO2, (-w * .49 + w * .98 * i / (n - 1), h - .01, d / 2 + vor), (.12, .05, .08))) for i in range(n)]; bx(k, HO2, (0, h + .03, d / 2 + vor), (w + .12, .06, .07))
        bangla(k, (0, h + .1, vor / 2), w + .46, d + vor + .36, dach, ST, saum, 8 if w > 1.2 else 6, 3, .16)
def rundhuette(k, p, r=.5, h=.6, ry=0):
    """Runde Lehmhütte mit bemaltem Band und Kegeldach"""
    with k.at(p, ry):
        lat(k, [(r * 1.1, 0), (r * 1.08, .07), (r, .07), (r * .97, h)], [LE3, LE3, LE], 12, cap=False); lat(k, [(r * 1.004, .26), (r * .998, .36)], MA, 12, cap=False); lat(k, [(r * 1.012, .285), (r * 1.006, .335)], T, 12, cap=False); bild(k, HO, kielP(.34, .52), r * .985); bild(k, DUNK, kielP(.25, .45), r * .985 + .008)
        lat(k, [(r * .6, h - .02), (r * 1.4, h - .1), (r * 1.38, h - .04), (r * .8, h + .38), (r * .18, h + .74), (0, h + .8)], [ST2, ST2, ST, tint(ST, .93), ST2], 12, jit=.06); lat(k, [(r * .24, h + .69), (r * .1, h + .82), (0, h + .95)], T, 7, m='t')
def bett(k, p, ry=0, c=T):
    """Geflochtenes Bett (Charpai)"""
    with k.at(p, ry): [k.rod(HO2, (x, 0, z), (x, .2, z), .025, 4) for x in (.3, -.3) for z in (.16, -.16)]; bx(k, HO, (0, .15, 0), (.66, .035, .38), ohne=()); bx(k, c, (0, .185, 0), (.58, .015, .3)); bx(k, SAF, (.2, .2, 0), (.12, .05, .24))
def ziehbrunnen(k, p, s=1., c=LE2):
    with k.at(p, 0, s): lat(k, [(.4, 0), (.38, .24), (.28, .24), (.28, .14)], [c, MA2, LE3], 10, cap=WA); [k.beam(HO2, (e * .34, .2, 0), (e * .3, .92, 0), .06, .06, 0) for e in (1, -1)]; k.rod(HO, (-.36, .9, 0), (.36, .9, 0), .035, 5); k.rod(ROPE, (0, .9, 0), (0, .36, 0), .012, 3); lat(k, [(.05, .28), (.08, .4)], BRONZE, 6, cap=False)
def gewuerz(k, p, c, s=1.): x, y, z = p; lat(k, [(.08 * s, 0), (.1 * s, .07 * s)], 0xc9a45c, 7, p, cap=False); lat(k, [(.092 * s, .06 * s), (0, .19 * s)], c, 7, p)
def bude(k, p, art=0, ry=0):
    """Basarstand: Stoffe, Gewürzkegel, Messing, Früchte"""
    with k.at(p, ry):
        segel(k, (0, 0, 0), .95, .66, .9, 0, 5); bx(k, HO, (0, .26, .1), (.88, .05, .38), ohne=()); [bx(k, HO2, (x, 0, .1), (.05, .26, .32)) for x in (-.38, .38)]; tuch(k, (0, .29, .27), .86, .2, 0, T, SAF, 7)
        if art == 0: [k.rod(c, (x, .355, -.05), (x, .355, .26), .045, 7, m=mt(c)) for x, c in ((-.3, PIN), (-.18, SAF), (-.06, IND), (.06, T), (.18, GR))]; [k.rod(c, (x, .435, -.05), (x, .435, .26), .045, 7, m=mt(c)) for x, c in ((-.24, SAF), (-.12, T), (0, PIN))]
        elif art == 1: [gewuerz(k, (x, .31, z), c) for x, z, c in ((-.32, .02, 0xd9592a), (-.1, .02, 0xf2c02e), (.12, .02, ROT), (.33, .02, 0x7f9a4a), (-.21, .2, 0xe8a23a), (.01, .2, 0x9a5a2c), (.23, .2, 0xf0d070))]
        elif art == 2: [lat(k, [(.03, 0), (.08, .05), (.05, .12), (.02, .17), (.04, .19)], (GOLD, BRONZE)[i % 2], 7, (x, .31, .08), cap=DUNK) for i, x in enumerate((-.32, -.16, 0, .16, .32))]; [(k.rod(BRONZE, (x, .8, .2), (x, .7, .2), .006, 3), k.ball(GLOW, (x, .66, .2), .045, 0, m='g')) for x in (-.25, .25)]
        else: [korb(k, (x, .31, .1), .9, c) for x, c in ((-.28, SAF), (0, 0x9ac04a), (.28, 0xd2443a))]
        inder(k, (.05, 0, -.16), 0, (PIN, IND, SAF, GR)[art], .95, T)
def wagen(k, p, ry=0, c=T):
    """Ochsenkarren mit gewölbter Plane"""
    with k.at(p, ry):
        bx(k, HO, (0, .24, 0), (.5, .06, .8), ohne=()); [(rad(k, (e * .3, .24, 0), .24, PI / 2), None) for e in (1, -1)]; [bx(k, HO2, (e * .24, .3, 0), (.03, .1, .78)) for e in (1, -1)]; A = [(-math.cos(i / 5 * PI) * .27, .36 + math.sin(i / 5 * PI) * .3) for i in range(6)]
        for i in range(5): q = T if i % 2 == 0 else 0xf4ead2; two_(k, [(A[i][0], A[i][1], .34), (A[i + 1][0], A[i + 1][1], .34), (A[i + 1][0], A[i + 1][1], -.34), (A[i][0], A[i][1], -.34)], q)
        k.rod(HO2, (0, .26, .38), (0, .34, 1.15), .025, 4); k.rod(HO2, (-.3, .44, 1.0), (.3, .44, 1.0), .022, 4); [rind(k, (e * .2, 0, .9), 0, (0xf0e6d6, 0xd8c4a8)[e > 0], .85) for e in (1, -1)]
# ====================================================================== Haupthallen (4 × 4)
def hall_0_37(k):                                                       # Dorf am Banyan: großes Versammlungshaus mit geschwungenem Strohdach, Rundhütte, Brunnen, Zebus und Elefant
    bod(k, 5.85, 5.85, GND); huette(k, (-.2, 0, -1.45), 3.0, 1.0, 1.35, 0, LE, 0, (-1.05, 1.05), T, .85, .42); rundhuette(k, (2.05, 0, -1.6), .52, .66, -.35); huette(k, (-2.05, 0, .55), 1.05, .6, .8, PI / 2, LE2, 0, (), T, .42, .22)
    banyan(k, (1.8, .16, .55), 1.15); lat(k, [(.78, 0), (.75, .17)], [LE3], 12, (1.8, 0, .55), cap=LE); ziehbrunnen(k, (.35, 0, 1.05)); teppich(k, (-.55, 0, .6), .95, .6); bett(k, (1.2, 0, 1.75), .3)
    elefant(k, (-1.55, 0, 1.75), .5, .82); rind(k, (.7, 0, 2.15), -1.0); [krug(k, (x, 0, z), 1.) for x, z in ((.9, 1.05), (.98, 1.25))]; inder(k, (-.75, .04, .6), .3); inder(k, (-.35, .04, .55), -.4, SAF, 1., T); frau(k, (.1, 0, 1.7), -.5); feuerstelle(k, (-.65, 0, 1.3)); [hayb(k, (x, 0, -.45), .3) for x in (2.1, 2.42)]; ballen(k, (2.35, 0, -.35)); [zypresse(k, (x, 0, z), .9) for x, z in ((-2.4, -2.3), (2.55, -2.45))]
    [fahne(k, (e * 1.15, 0, 2.45), 1.9) for e in (1, -1)]; k.mark('smoke', (-.65, .4, 1.3)); k.mark('spots', (0, 0, 2.45), PI)
def hall_1_37(k):                                                       # Haveli des Radschas: zwei Geschosse aus rotem Sandstein, Marmorportal, Erker, Dachpavillons, Hofgarten mit Wasserkreuz
    bod(k, 5.85, 5.85, GND); bau(k, (0, 0, -1.6), 4.1, 1.4, 1.5, 0, RS, (-1.72, 1.72), None, 'zinnen', True, (-.82, .82)); portal(k, (0, 0, -.75), 1.15, 1.72, .4, .62, 1.12, 0, MA, RS); [erker(k, (e * 1.27, .74, -.85), .56, .46) for e in (1, -1)]
    [chhatri(k, (e * 1.65, 1.5, -1.6), .62, .46) for e in (1, -1)]; bx(k, RS, (0, 1.4, -1.65), (1.35, .42, .85)); [fen(k, (x, 1.47, -1.225), .15, .24) for x in (-.45, .45)]; 
    with k.at((0, 0, -1.65)): bangla(k, (0, 1.82, 0), 1.5, 1.0, .42, MA, T, 8, 3, .16)
    for e in (1, -1): arkade(k, (e * 2.2, 0, .35), 1.7, .78, .16, 3, c=RS, ry=-e * PI / 2); bx(k, PZ, (e * 2.42, .78, .35), (.6, .05, 1.76)); bx(k, T, (e * 2.42, .83, .35), (.34, .012, 1.4)); bx(k, RS, (e * 2.66, 0, .35), (.12, .78, 1.72)); [nische(k, (e * 2.72, .14, .35 + z), .24, .42, e * PI / 2) for z in (-.56, 0, .56)]
    pfl(k, (0, 0, .75), 3.6, 2.4, MA, MA2, .42); becken(k, (0, 0, .8), .4); [rinne(k, a, b) for a, b in (((0, -.45), (0, .32)), ((0, 1.28), (0, 1.9)), ((.48, .8), (1.75, .8)), ((-1.75, .8), (-.48, .8)))]; [garten(k, (e * 1.05, 0, z), 1.1, .5) for e in (1, -1) for z in (.3, 1.35)]
    [zypresse(k, (e * 1.85, 0, z), .95) for e in (1, -1) for z in (1.55,)]; [mango(k, (e * 2.4, 0, 1.75), 1.05) for e in (1, -1)]; elefant(k, (1.35, 0, 2.15), -.7, .78); segel(k, (-1.45, 0, 2.15), 1.0, .8, .9); teppich(k, (-1.45, 0, 2.15), .75, .5); inder(k, (-1.55, .06, 2.1), .4); inder(k, (.45, 0, 1.75), -.3, GR, 1., T)
    [fahne(k, (e * .72, 0, 2.55), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
def hall_2_37(k):                                                       # Rotes Schloss der Großmoguln: Marmor-Thronsaal mit drei Zwiebelkuppeln auf rotem Unterbau, Ecktürme mit Pavillons, Wassergarten, Torbau mit Kuppelreihe
    bod(k, 5.9, 5.9, GND, 22); pfl(k, (0, 0, .75), 4.6, 2.9, MA, MA2, .46); bx(k, RS3, (0, 0, -1.65), (4.85, .1, 2.0)); bx(k, RS, (0, .1, -1.65), (4.76, .4, 1.92)); bx(k, MA, (0, .5, -1.65), (4.86, .05, 2.02), ohne=())
    n = 11; [nische(k, (-2.38 + 4.76 * (i + .5) / n, .15, -.69), .24, .3) for i in range(n) if abs(i - 5) > 1]; [nische(k, (-2.38 + 4.76 * (i + .5) / n, .15, -2.61), .24, .3, PI) for i in range(n)]; [nische(k, (e * 2.38, .15, z), .24, .3, e * PI / 2) for e in (1, -1) for z in (-2.2, -1.65, -1.1)]; stu(k, (0, 0, -.68), 1.15, 5, .11, .11, MA); bx(k, T, (0, .551, -.83), (.9, .012, .26)); [teppich(k, (e * 1.3, .5, -.86), 1.0, .24) for e in (1, -1)]
    with k.at((0, .55, -1.75)):                                         # Thronsaal
        bx(k, MA, (0, 0, -.2), (3.3, 1.05, 1.15)); arkade(k, (0, 0, .62), 3.3, 1.05, .14, 5, c=MA, rand=GR); [bx(k, MA, (e * 1.59, 0, .46), (.12, 1.05, .26)) for e in (1, -1)]; bx(k, MA2, (0, 1.05, .1), (3.32, .05, 1.2)); bx(k, DUNK, (0, .02, .385), (3.06, .98, .02)); [bild(k, GLOW, [(x + a, .0 + b) for a, b in kielP(.36, .62)], .4, 'g') for x in (-1.32, -.66, 0, .66, 1.32)]
        traufe(k, 3.3, 1.55, 1.1, .2); 
        with k.at((0, 0, -.05)): bx(k, T, (0, 1.1, 0), (3.3, .1, 1.42), ohne=(0, 1)); bx(k, MA2, (0, 1.19, 0), (3.36, .03, 1.48), ohne=()); zinnen(k, 3.3, 1.42, 1.22, MA, .15)
        [fen(k, (x, .3, -.775), .22, .44, PI, GR2) for x in (-1.2, -.4, .4, 1.2)]; [fen(k, (e * 1.65, .3, -.2), .22, .44, e * PI / 2, GR2) for e in (1, -1)]
        bx(k, MA, (0, 1.2, -.12), (1.35, .38, 1.1)); [fen(k, (x, 1.25, .43), .15, .22, 0, GR2) for x in (-.42, 0, .42)]; bx(k, GR, (0, 1.53, -.12), (1.37, .03, 1.12)); zwiebel(k, (0, 1.58, -.12), .68, .86, MA, 16, .3); [zwiebel(k, (e * 1.13, 1.2, -.1), .4, .5, MA, 12, .2) for e in (1, -1)]
    [(turm8(k, (e * 2.38, 0, z), .36, h, kr=False), chhatri(k, (e * 2.38, h + .05, z), .56, .44, 8)) for e in (1, -1) for z, h in ((-2.5, 1.95), (-.8, 1.55))]
    for e in (1, -1):                                                   # Vorhof: Seitenmauern, Tor
        mauer(k, (e * 2.6, -.45), (e * 2.6, 2.25), .62, .2); mauer(k, (e * 2.5, 2.42), (e * 1.0, 2.42), .62, .2); turm8(k, (e * 2.6, 0, 2.42), .27, 1.0, kr=False, baender=1); chhatri(k, (e * 2.6, 1.05, 2.42), .4, .32, 6); turm8(k, (e * .78, 0, 2.42), .3, 1.3, kr=False); chhatri(k, (e * .78, 1.35, 2.42), .42, .34, 8)
    portal(k, (0, 0, 2.42), 1.2, 1.3, .32, .76, .98, tief=False, spitzen=False); [chhatri(k, (x, 1.48, 2.42), .19, .19, 4, MA, fuss=.02) for x in (-.4, -.13, .13, .4)]
    becken(k, (0, 0, .85), .4, blume=True); [rinne(k, a, b) for a, b in (((0, -.1), (0, .37)), ((0, 1.33), (0, 2.1)), ((.48, .85), (1.95, .85)), ((-1.95, .85), (-.48, .85)))]; [garten(k, (e * 1.2, 0, z), 1.25, .5) for e in (1, -1) for z in (.32, 1.4)]; [zypresse(k, (e * 2.15, 0, z), 1.) for e in (1, -1) for z in (.4, 1.3)]
    [hang_(k, (e * .78, 1.12, 2.74), .2, .55) for e in (1, -1)]; [inder(k, (e * .5, .06, .1), 0, T) for e in (1, -1)]; inder(k, (.62, .06, 1.75), -.6, SAF, 1., T); [fahne(k, (e * 1.62, 0, 2.72), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def fhome_37_0(k):                                                      # a: Lehmhaus mit geschwungenem Strohdach, Bett und Zebu
    bod(k, 2.85, 2.85, GND); huette(k, (-.15, 0, -.5), 1.6, .72, .95); bett(k, (-.65, 0, .85), .15); rind(k, (.75, 0, .8), -.8, s=.95); [krug(k, (x, 0, z), 1.) for x, z in ((1.0, -.1), (1.12, .1))]; mango(k, (1.1, 0, -.95), .95); fahne(k, (-1.2, 0, .35), 1.2)
def fhome_37_0_b(k):                                                    # b: Gehöft aus zwei Rundhütten hinter einer Lehmmauer
    bod(k, 2.85, 2.85, GND); rundhuette(k, (-.5, 0, -.45), .56, .62, .1); rundhuette(k, (.72, 0, -.6), .38, .5, -.3); mauer(k, (-1.25, .85), (-.35, .85), .32, .14, LE, False, False); mauer(k, (.45, .85), (1.2, .85), .32, .14, LE, False, False); feuerstelle(k, (.35, 0, .3)); frau(k, (.7, 0, .35), -.7); [hayb(k, (x, 0, .45), .2) for x in (-.95,)]; rind(k, (-.55, 0, 1.15), 1.2, 0x5a4a44, .85); zypresse(k, (1.2, 0, -1.1), .8); fahne(k, (.05, 0, 1.0), 1.2)
def fhome_37_0_c(k):                                                    # c: Haus des Töpfers: Winkelbau, Töpferscheibe, Ware
    bod(k, 2.85, 2.85, GND); huette(k, (-.55, 0, -.55), 1.1, .7, .9, 0, LE2, 0, (), T, .5, .24); huette(k, (.65, 0, -.6), .8, .52, .75, 0, LE, 0, (), T, .38, .2)
    lat(k, [(.05, 0), (.05, .14), (.2, .15), (.2, .19)], [HO2, HO2, HO], 9, (-.15, 0, .75)); topf(k, (-.15, .19, .75), .7, 0xb5633a, None, 0); inder(k, (-.15, 0, .45), 0, SAF, .85, T); [topf(k, (x, 0, z), s, c, T, a) for x, z, s, c, a in ((.35, .65, 1.1, 0xc4703c, 0), (.62, .72, 1.1, 0xb5633a, 1), (.88, .62, 1.2, 0xc4703c, 0), (.5, .95, 1., 0xd98a4c, 2), (.8, .98, 1.1, 0xb5633a, 1), (1.08, .85, .9, 0xc4703c, 1))]; banyan(k, (-1.0, 0, .75), .55); fahne(k, (1.25, 0, .25), 1.2)
def fhome_37_1(k):                                                      # a: Haveli: gelber Kalkputz, Erker, Dachpavillon
    bod(k, 2.9, 2.9, GND); bau(k, (-.1, 0, -.55), 1.8, 1.25, 1.2, 0, PZ, (), -.45, 'flach'); [fen(k, (-.45, .8, .05), .15, .24)]; erker(k, (.4, .52, .05), .58, .48); chhatri(k, (.4, 1.36, -.7), .52, .4); segel(k, (-.5, 1.27, -.6), .7, .6, .42, 0, 5); garten(k, (.4, 0, .75), .9, .42); mango(k, (1.12, 0, -.75), .85); krug(k, (-1.05, 0, .35), 1.1); inder(k, (-.45, 0, .75), .3); fahne(k, (1.2, 0, .45), 1.4)
def fhome_37_1_b(k):                                                    # b: Haus der Weber und Färber: Webstuhl unter dem Bogen, Farbbottiche, trocknende Stoffbahnen
    bod(k, 2.9, 2.9, GND); bau(k, (-.3, 0, -.7), 1.7, .95, .95, 0, PZ, (.15,), -.35, 'flach'); bangla(k, (-.3, 1.0, -.7), 1.05, .8, .4, MA, T, 6, 3, .16); [k.rod(HO2, (x, 0, z), (x, 1.05, z), .024, 4) for x in (.72, 1.36) for z in (-.62, .02)]; [k.rod(ROPE, (.72, 1.03, z), (1.36, 1.03, z), .01, 3) for z in (-.62, .02)]
    [two_(k, [(x, 1.03, z), (x + .28, 1.03, z), (x + .28, .28, z + .03), (x, .28, z + .03)], c) for x, z, c in ((.75, -.62, SAF), (1.05, -.62, T), (.75, .02, T), (1.05, .02, PIN))]; [lat(k, [(.17, 0), (.18, .22), (.15, .22), (.15, .18)], [LE3, LE2, c], 9, (x, 0, z), cap=c, m=None) for x, z, c in ((-.9, .55, IND), (-.5, .7, 0xd9702a), (-.1, .55, 0xb8305a))]; inder(k, (-.5, 0, 1.05), PI, MA, .95, T); frau(k, (.35, 0, .85), .4, SAF, False); [ballen(k, (x, 0, 1.0), .9) for x in (.75, 1.0)]; fahne(k, (-1.25, 0, .25), 1.4)
def fhome_37_1_c(k):                                                    # c: Hofhaus am Stufenbrunnen
    bod(k, 2.9, 2.9, GND); bau(k, (0, 0, -.85), 2.2, 1.0, .8, 0, RS, (-.75, .75), 0., 'zinnen'); chhatri(k, (-.75, 1.1, -.85), .46, .36); chhatri(k, (.75, 1.1, -.85), .46, .36)
    with k.at((.25, 0, .6)): [bx(k, q, (0, 0, 0), (w, h, d)) for q, w, h, d in ((RS3, 1.55, .1, 1.05),)]; [bx(k, RS2 if j % 2 else RS, (e * (.7 - j * .12), .1, 0), (.12, .16 - j * .04, .95 - j * .1)) for e in (1, -1) for j in range(3)]; [bx(k, RS2 if j % 2 else RS, (0, .1, -.46 + j * .1), (1.5 - j * .24, .16 - j * .04, .1)) for j in range(3)]; bx(k, WA, (0, .1, .1), (.82, .02, .62)); lotos(k, (-.18, .12, .15), .08); lotos(k, (.2, .12, -.02), .06, 0xf6e6ee)
    frau(k, (-.85, 0, .55), .8); garten(k, (-.95, 0, 1.05), .6, .35); mango(k, (1.2, 0, -.05), .7); fahne(k, (-1.25, 0, .1), 1.4)
def fhome_37_2(k):                                                      # a: Stadt-Haveli: zwei Geschosse Sandstein, Marmorportal, zwei Erker, zwei Dachpavillons
    bod(k, 2.95, 2.95, GND); bau(k, (0, 0, -.55), 2.1, 1.65, 1.3, 0, RS, (), None, 'zinnen', True); portal(k, (0, 0, .15), .8, 1.12, .22, .42, .78, 0, MA, RS, spitzen=False); [erker(k, (e * .72, .92, .1), .5, .46) for e in (1, -1)]; [fen(k, (e * .72, .24, .1), .16, .3) for e in (1, -1)]; [chhatri(k, (e * .72, 1.75, -.55), .46, .38) for e in (1, -1)]; zwiebel(k, (0, 1.67, -.6), .32, .4, MA, 10, .14, fein=False); pfl(k, (0, 0, .85), 2.0, .8, MA, MA2); [zypresse(k, (e * 1.15, 0, .6), .85) for e in (1, -1)]; becken(k, (.62, 0, .95), .24, MA, False, True); lampe(k, (-.45, 0, 1.15)); fahne(k, (1.28, 0, 1.1), 1.4)
def fhome_37_2_b(k):                                                    # b: Weißes Gartenhaus: Marmor, Zwiebelkuppel, Säulengang, Wasserlauf
    bod(k, 2.95, 2.95, GND); bau(k, (0, 0, -.7), 1.9, 1.05, 1.05, 0, MA, (-.7, .7), 0., 'zinnen'); zwiebel(k, (0, 1.07, -.7), .5, .62, MA, 12, .22); [chhatri(k, (e * .74, 1.15, -.42), .3, .26, 4, MA) for e in (1, -1)]; arkade(k, (0, 0, .2), 1.9, .78, .12, 3, c=MA, rand=GR); bx(k, MA2, (0, .78, .06), (1.96, .05, .44)); tuch(k, (0, .82, .265), 1.9, .12, 0, T, SAF, 11); rinne(k, (0, .42), (0, 1.25), .2); [garten(k, (e * .72, 0, .8), .85, .5) for e in (1, -1)]; [zypresse(k, (e * 1.25, 0, .25), .9) for e in (1, -1)]; fahne(k, (-1.28, 0, 1.1), 1.5)
def fhome_37_2_c(k):                                                    # c: Haus des Kaufherrn: Eckturm mit Pavillon, Dachlaube mit Bangla-Dach, Warenhof, Lastelefant
    bod(k, 2.95, 2.95, GND); bau(k, (.25, 0, -.65), 1.75, 1.35, 1.05, 0, PZ, (), .15, 'flach'); [fen(k, (.0 + x, .85, -.125), .14, .25) for x in (0, .3)]; erker(k, (.82, .66, -.125), .44, .46, .18, 0, RS); turm8(k, (-.85, 0, -.65), .4, 1.7, kr=False); chhatri(k, (-.85, 1.75, -.65), .6, .44, 8); chhatri(k, (.35, 1.49, -.65), .72, .4, 4, art='bangla'); elefant(k, (.65, 0, .75), -.8, .72); [ballen(k, (x, 0, z), 1.) for x, z in ((-.75, .55), (-.45, .7), (-.7, .8))]; [krug(k, (x, 0, z), 1.) for x, z in ((-1.1, .5), (-1.15, .75))]; inder(k, (0, 0, 1.0), .6); fahne(k, (-1.2, 0, 1.15), 1.5)
# ====================================================================== Volksbau: Marmorpalast
def achteck(k, c, p, w, d, h, f=.25):
    """Quader mit abgeschrägten Ecken"""
    a, b = w / 2, d / 2; P = [(-a + f, b), (a - f, b), (a, b - f), (a, -b + f), (a - f, -b), (-a + f, -b), (-a, -b + f), (-a, b - f)]
    with k.at(p): V = [(x, y, z) for y in (0, h) for x, z in P]; k.add(V, [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i) for i in range(8)] + [tuple(range(8, 16))], c, mt(c), jit=.02)
def uniq_37(k):                                                         # Marmorpalast: weißer Kuppelbau mit abgeschrägten Ecken auf hoher Terrasse, vier schlanke Türme, langes Spiegelbecken, Zypressen
    bod(k, 4.45, 4.45, GND, 22); bx(k, RS3, (0, 0, -.72), (4.12, .08, 2.86)); bx(k, RS, (0, .08, -.72), (4.06, .08, 2.8)); bx(k, MA2, (0, .16, -.72), (3.94, .2, 2.68)); bx(k, MA, (0, .36, -.72), (4.0, .04, 2.74), ohne=()); m = 13; [nische(k, (-1.97 + 3.94 * (i + .5) / m, .18, .62), .18, .15, 0, GR, MA) for i in range(m) if abs(i - 6) > 1]; [nische(k, (-1.97 + 3.94 * (i + .5) / m, .18, -2.06), .18, .15, PI, GR, MA) for i in range(m)]
    stu(k, (0, 0, .63), .8, 4, .1, .1, MA); [k.add([(x, .403, z) for x, z in ((a - .11, b), (a, b + .11), (a + .11, b), (a, b - .11))], [(0, 1, 2, 3)], RS if (i + j) % 2 else GR) for i, a in enumerate((-1.75, -1.4, 1.4, 1.75)) for j, b in enumerate((-1.6, -1.15, -.7, -.25, .2))]
    y = .4; z = -.82
    with k.at((0, y, z)):
        achteck(k, MA2, (0, 0, 0), 2.26, 2.06, .08, .33); achteck(k, MA, (0, .08, 0), 2.2, 2.0, 1.12, .33); achteck(k, GR, (0, .62, 0), 2.215, 2.015, .02, .33); achteck(k, MA2, (0, 1.2, 0), 2.28, 2.08, .05, .33)
        for r, o in ((0, 1.0), (PI, 1.0), (PI / 2, 1.1), (-PI / 2, 1.1)):
            with k.at((0, 0, 0), r): portal(k, (0, 0, o - .04), .84, 1.46, .22, .5, 1.05, 0, MA, GR, r == 0, True); [fen(k, (e * .6, yy, o), .2, .34, 0, GR2) for e in (1, -1) for yy in (.16, .74)]
        for e in (1, -1):
            for g in (1, -1): a = e * (PI / 4 if g > 0 else 3 * PI / 4); [fen(k, (e * .935, yy, g * .835), .2, .34, a, GR2) for yy in (.16, .74)]
        zwiebel(k, (0, 1.24, 0), .7, .98, MA, 18, .4); [chhatri(k, (e * .8, 1.25, g * .7), .36, .32, 8, MA) for e in (1, -1) for g in (1, -1)]
        [hang_(k, (e * .33, .96, 1.14), .12, .5) for e in (1, -1)]
    [minar(k, (e * 1.82, .4, zz), .13, 2.15) for e in (1, -1) for zz in (-1.9, .42)]
    pfl(k, (0, 0, 1.5), 3.3, 1.15, MA, MA2, .4); bx(k, MA, (0, 0, 1.5), (.78, .12, 1.12)); bx(k, WA, (0, .1, 1.5), (.62, .03, .98)); bx(k, WA2, (0, .128, 1.5), (.2, .006, .85)); [lotos(k, (x, .134, zz), .06, c) for x, zz, c in ((-.2, 1.2, PIN), (.2, 1.62, 0xf6e6ee), (-.18, 1.82, PIN))]; [(garten(k, (e * .95, 0, 1.5), .55, .95), [zypresse(k, (e * 1.45, 0, zz), .8) for zz in (1.15, 1.8)]) for e in (1, -1)]
    [lampe(k, (e * .55, 0, 2.02), .4) for e in (1, -1)]; [fahne(k, (e * 1.95, 0, 1.95), 1.8) for e in (1, -1)]; inder(k, (.32, .4, .4), .2); inder(k, (-.35, .4, .42), -.2, SAF, 1., T); k.mark('spots', (0, 0, 2.05), PI)
# ====================================================================== Höfe (3 × 3)
def rundschild(k, p, r=.17, ry=0, rx=0, c=T):
    """Dhal: gewölbter Rundschild mit vier Buckeln"""
    with k.at(p, ry, 1, rx): rng(k, GOLD, (0, 0, -.02), r, .025, 12); disc(k, c, (0, 0, .012), r * .88, 12); rosette(k, (0, 0, .016), r * .34, SAF); [k.ball(GOLD, (x * r * .5, y * r * .5, .02), r * .12, 0) for x in (1, -1) for y in (1, -1)]
def schilde(k, P, ry=0, rx=-.12): [rundschild(k, (x, y, z), .18, ry, rx, T if i % 2 == 0 else HOD) for i, (x, y, z) in enumerate(P)]
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .42, 0), .035, 5); lat(k, [(.08, .3), (.13, .42), (.1, .56), (.05, .6)], [ST, ST2, ST], 7); k.ball(ST, (0, .68, 0), .07, 0); lat(k, [(.05, .7), (.08, .72), (.03, .77)], T, 6, m='t'); rundschild(k, (.02, .44, .14), .13)
def keulen(k, p, ry=0, n=4):
    """Schwere Übungskeulen der Ringer im Ständer"""
    with k.at(p, ry): bx(k, HO2, (0, .3, 0), (n * .16 + .1, .04, .05), ohne=()); [k.rod(HO2, (e * n * .08, 0, 0), (e * n * .08, .32, 0), .03, 4) for e in (1, -1)]; [lat(k, [(.05, 0), (.07, .14), (.05, .28), (.02, .34), (.02, .5)], [HO, T, HO, HOD], 6, (-n * .08 + .16 * (i + .5), 0, .08)) for i in range(n)]
def ringplatz(k, p, w=1.8, d=1.4):
    with k.at(p): bx(k, RS2, (0, 0, 0), (w + .16, .1, d + .16)); bx(k, 0xb8784a, (0, .06, 0), (w, .055, d)); [k.rod(T, (x * (w / 2 + .04), 0, z * (d / 2 + .04)), (x * (w / 2 + .04), .36, z * (d / 2 + .04)), .03, 5, m='t') for x in (1, -1) for z in (1, -1)]
def n37_barracks_0(k):                                                  # Aufgebot: Langhaus mit Strohdach, Ringplatz, Keulen, Schilde
    bod(k, 4.45, 4.45, GND); huette(k, (-.35, 0, -1.4), 2.6, .8, 1.0, 0, LE, 0, (-.85, .85), T, .62, .3); ringplatz(k, (0, 0, .75), 1.9, 1.3); inder(k, (-.25, .1, .75), PI / 2, MA, 1., T); inder(k, (.2, .1, .75), -PI / 2, SAF, 1., T); keulen(k, (-1.65, 0, .5), PI / 2); stand_(k, (1.75, 0, .5), -PI / 2, .9, 'spear', 5, HO2); schilde(k, [(1.3 + i * .36, .2, -.95) for i in range(2)]); [puppe(k, (x, 0, -.45), r) for x, r in ((1.35, -.2), (1.8, .1))]; banyan(k, (1.6, 0, -1.55), .85); [fahne(k, (e * 1.6, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n37_barracks_1(k):                                                  # Kaserne: lange Sandsteinfront, Marmorportal mit Kuppel, Eckpavillons, Übungshof
    bod(k, 4.45, 4.45, GND); bau(k, (0, 0, -1.5), 3.8, 1.15, 1.0, 0, RS, (-1.55, -.85, .85, 1.55), None, 'zinnen', False, (-1.2, 1.2)); portal(k, (0, 0, -.95), 1.05, 1.6, .36, .56, 1.02, 0, RS); zwiebel(k, (0, 1.17, -1.55), .4, .5, MA, 12, .3); [chhatri(k, (e * 1.55, 1.25, -1.5), .55, .42) for e in (1, -1)]; ringplatz(k, (0, 0, .75), 1.8, 1.2); [inder(k, (x, .1, z), r, c, 1., tb) for x, z, r, c, tb in ((-.5, .7, .5, T, MA), (0, .9, 0, T, SAF), (.5, .7, -.5, T, MA))]; stand_(k, (-1.75, 0, .5), PI / 2, .9, 'spear', 5, HO2); keulen(k, (1.7, 0, .5), -PI / 2); schilde(k, [(e * x, .2, -.8) for e in (1, -1) for x in (.75, 1.1)]); [lampe(k, (e * .75, 0, -.35)) for e in (1, -1)]; [fahne(k, (e * 1.95, 0, 1.75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n37_range_0(k):                                                     # Bogenplatz vor der Lehmmauer mit Strohlaube
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.0, -1.8), (.7, -1.8), .9, .24, LE, False); [target(k, (x, 0, -1.4), 0, 1.) for x in (-1.5, -.7, .1)]; huette(k, (1.35, 0, -1.4), 1.0, .66, .8, 0, LE2, 0, (), T, .46, .2); [k.rod(HO, (-.95 + x * .65, 0, 1.0 + z * .4), (-.95 + x * .65, .82, 1.0 + z * .4), .035, 5) for x in (1, -1) for z in (1, -1)]; bangla(k, (-.95, .82, 1.0), 1.75, 1.2, .42, ST, T, 8, 3, .16); stand_(k, (1.65, 0, .2), -PI / 2, .9, 'bow', 4, HO2); [inder(k, (x, 0, .15), PI, c, 1., tb) for x, c, tb in ((-.7, T, MA), (.1, SAF, T))]; [krug(k, (x, 0, z), 1.) for x, z in ((1.2, .75), (1.4, .9))]; mango(k, (1.75, 0, 1.35), 1.05); fahne(k, (.4, 0, 1.75), 1.5); k.mark('spots', (.3, 0, 1.6), PI)
def n37_range_1(k):                                                     # Schießhof: Sandsteinmauer, offener Säulenpavillon mit Bangla-Dach, Eckturm
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.05, -1.85), (.85, -1.85), 1.0, .24); [target(k, (x, 0, -1.45), 0, 1.05) for x in (-1.6, -.85, -.1)]; turm8(k, (1.45, 0, -1.3), .55, 1.75, kr=False); chhatri(k, (1.45, 1.8, -1.3), .78, .5, 8); tor(k, (1.45, 0, -.78), .26, .5)
    with k.at((-.55, 0, .8)):
        bx(k, MA2, (0, 0, 0), (2.8, .1, 1.0)); [arkade(k, (0, .1, e * .42), 2.6, .74, .13, 4, c=RS, ry=0 if e > 0 else PI) for e in (1, -1)]; bx(k, RS, (0, .84, 0), (2.62, .08, .98), ohne=()); traufe(k, 2.62, .98, .92, .15); bangla(k, (0, .96, 0), 1.5, .95, .42, MA, T, 8, 3, .16); [chhatri(k, (e * 1.02, .92, 0), .36, .3) for e in (1, -1)]
    [inder(k, (x, 0, -.1), PI, c, 1., tb) for x, c, tb in ((-1.5, T, MA), (-.75, SAF, T), (0, T, MA))]; stand_(k, (1.75, 0, .35), -PI / 2, .8, 'bow', 4, HO2); mango(k, (1.75, 0, 1.3), .95); [fahne(k, (e * 1.95, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n37_stable_0(k):                                                    # Pferch: offenes Strohdach, Elefant, Pferde, Zebu
    bod(k, 4.45, 4.45, GND); bx(k, LE, (0, 0, -1.95), (3.5, .85, .18)); bx(k, LE3, (0, 0, -1.95), (3.56, .09, .25)); 
    with k.at((0, 0, -2.04), PI): malerei(k, 3.3, .006, .12, 11)
    [bx(k, LE, (e * 1.7, 0, -1.55), (.16, .85, .7)) for e in (1, -1)]; [k.rod(HO, (x, 0, -.85), (x, .95, -.85), .045, 6) for x in (-1.7, -.57, .57, 1.7)]; bx(k, HO2, (0, .92, -.85), (3.6, .07, .08)); bangla(k, (0, .98, -1.4), 4.1, 1.7, .62, ST, T, 10, 3, .1)
    nag(k, (-1.15, 0, -1.35), .1, 0x7a4a30); nag(k, (.0, 0, -1.35), -.1, 0xe8dcc8); nag(k, (1.15, 0, -1.35), .1, 0x3c2c28); [rail(k, a, b, HO2, .36) for a, b in (((-2.0, -.75), (-2.0, 1.85)), ((2.0, -.75), (2.0, 1.85)), ((-2.0, 1.85), (-.55, 1.85)), ((.55, 1.85), (2.0, 1.85)))]; elefant(k, (-.95, 0, .75), .7, .95); rind(k, (1.1, 0, .9), -.7); trough(k, (.4, 0, .05), 0, 1.0, HO2); [hayb(k, (x, 0, 1.45), .2) for x in (1.3, 1.65)]; inder(k, (.1, 0, 1.0), -1.); [fahne(k, (e * 2.0, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n37_stable_1(k):                                                    # Elefantenhaus: hohe Bogenkammern in einer Reihe, darüber abwechselnd Kuppeln und Bangla-Dächer
    bod(k, 4.45, 4.45, GND); w = 1.0; H = 1.35
    bx(k, RS, (0, 0, -2.02), (4.06, H, .14)); bx(k, RS3, (0, 0, -2.02), (4.12, .1, .2)); [(nische(k, (x, .2, -2.09), .42, .8, PI), fen(k, (x, .42, -2.115), .18, .36, PI)) for x in (-1.5, -.5, .5, 1.5)]; [bx(k, RS, (e * 1.96, 0, -1.5), (.14, H, .95)) for e in (1, -1)]; [nische(k, (e * 2.03, .2, -1.5), .42, .8, e * PI / 2) for e in (1, -1)]; [bx(k, RS2, (x, 0, -1.55), (.1, H, .9)) for x in (-1, 0, 1)]
    arkade(k, (0, 0, -1.0), 4.06, H, .2, 4, .76, .86, RS, rand=MA); bx(k, RS, (0, H, -1.5), (4.06, .08, 1.18), ohne=())
    with k.at((0, 0, -1.5)): traufe(k, 4.06, 1.18, H + .06, .17); bx(k, T, (0, H + .08, 0), (4.0, .07, 1.12), ohne=(0, 1)); bx(k, MA2, (0, H + .15, 0), (4.06, .03, 1.18), ohne=())
    [zwiebel(k, (x, H + .18, -1.5), .4, .46, (MA, PZ)[i % 2], 12, .16) if i % 2 == 0 else bangla(k, (x, H + .2, -1.5), .95, .92, .42, MA, T, 6, 3, .16) for i, x in enumerate((-1.5, -.5, .5, 1.5))]
    elefant(k, (-1.5, 0, -1.2), .0, .82); elefant(k, (.5, 0, -1.15), .0, .82, 0x857c77); nag(k, (-.5, 0, -1.2), .0, 0xe8dcc8, 1.); nag(k, (1.5, 0, -1.2), .0, 0x6e4128, 1.); becken(k, (.95, 0, .75), .5, RS, False, True); elefant(k, (-.75, 0, .65), .8, 1.); inder(k, (-.05, 0, 1.15), -1.); [hayb(k, (x, 0, z), r) for x, z, r in ((-1.8, .15, .2), (-1.7, .5, .4))]; inder(k, (1.7, 0, 1.35), -.6, SAF, 1., T); [fahne(k, (e * 2.0, 0, 1.75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def n37_market_0(k):                                                    # Dorfmarkt unter dem Banyan: Stände, Ochsenkarren, Teppiche
    bod(k, 4.45, 4.45, GND); banyan(k, (0, 0, -1.35), 1.15); [bude(k, (e * 1.45, 0, -1.2), a, -e * .15) for e, a in ((-1, 0), (1, 1))]; bude(k, (-1.55, 0, .45), 3, PI / 2); wagen(k, (1.35, 0, .45), .35); teppich(k, (-.35, 0, .3), .8, .5); teppich(k, (-.35, 0, 1.15), .8, .5, .1, IND); [gewuerz(k, (-.65 + i * .2, .08, 1.15), c, 1.1) for i, c in enumerate((0xf2c02e, 0xd9592a, 0x7f9a4a, ROT))]; [krug(k, (-.6 + i * .2, .07, .3), .85) for i in range(3)]; [inder(k, (x, 0, z), r, c, 1., tb) for x, z, r, c, tb in ((-.9, 0, 2., T, MA), (.35, -.45, PI, SAF, T))]; frau(k, (.35, 0, 1.45), .5); [fahne(k, (e * 1.9, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (.2, 0, 1.75), PI)
def n37_market_1(k):                                                    # Kaiserlicher Basar: Bogenhalle mit Mittelkuppel und Pavillons, Stände, Lastelefant
    bod(k, 4.45, 4.45, GND); bx(k, RS, (0, 0, -1.85), (3.9, 1.0, .5)); bx(k, RS3, (0, 0, -1.85), (3.96, .1, .56)); [(fen if i % 2 else nische)(k, (x, .28 if i % 2 else .16, -2.1), .18 if i % 2 else .3, .4 if i % 2 else .6, PI) for i, x in enumerate((-1.6, -.96, -.32, .32, .96, 1.6))]; arkade(k, (0, 0, -1.0), 3.9, 1.0, .18, 5, .78, .86, RS, rand=MA); bx(k, DUNK, (0, .02, -1.585), (3.78, .95, .02)); [bx(k, RS, (e * 1.89, 0, -1.35), (.12, 1.0, .6)) for e in (1, -1)]; [nische(k, (e * 1.95, .16, -1.5), .3, .6, e * PI / 2) for e in (1, -1)]; bx(k, RS, (0, 1.0, -1.5), (3.92, .06, 1.2), ohne=())
    with k.at((0, 0, -1.5)): traufe(k, 3.92, 1.2, 1.05, .18); bx(k, T, (0, 1.06, 0), (3.88, .1, 1.16), ohne=(0, 1)); bx(k, MA2, (0, 1.16, 0), (3.94, .03, 1.22), ohne=())
    zwiebel(k, (0, 1.19, -1.5), .5, .6, MA, 14, .22); [chhatri(k, (e * 1.55, 1.19, -1.5), .5, .4) for e in (1, -1)]; [zwiebel(k, (e * .85, 1.19, -1.5), .26, .32, MA, 9, .1, fein=False) for e in (1, -1)]; [bx(k, HO, (x, .24, -1.25), (.6, .05, .3), ohne=()) for x in (-1.56, -.78, .78, 1.56)]; [gewuerz(k, (x + q, .29, -1.22), c) for x, C in ((-1.56, (0xf2c02e, ROT)), (.78, (0xd9592a, 0x7f9a4a))) for q, c in zip((-.14, .14), C)]; [k.rod(c, (x + q, .33, -1.36), (x + q, .33, -1.12), .045, 6, m=mt(c)) for x in (-.78, 1.56) for q, c in ((-.15, PIN), (0, T), (.15, SAF))]
    pfl(k, (0, 0, .55), 3.4, 1.9, MA, MA2); [bude(k, (x, 0, z), a, r) for x, z, a, r in ((-1.5, .3, 2, .3), (-1.45, 1.35, 1, .5), (1.5, 1.4, 0, -.5))]; becken(k, (0, 0, .45), .36); elefant(k, (1.3, 0, .3), -.5, .78); [ballen(k, (x, 0, 1.5), 1.) for x in (.45, .7)]; [inder(k, (x, 0, z), r, c, 1., tb) for x, z, r, c, tb in ((.65, .95, 3., T, MA), (-.65, .0, 1., SAF, T))]; [fahne(k, (e * 2.08, 0, -.7), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def moerser(k, p, s=1.):
    """Reibschale der Heiler mit Kräutern"""
    with k.at(p, 0, s): lat(k, [(.08, 0), (.05, .06), (.14, .2), (.11, .2)], [MA2, MA, MA], 8, cap=0x7fae4a); k.rod(HO2, (.02, .16, 0), (.12, .4, .03), .02, 5, 1.3)
def n37_temple_0(k):                                                    # Heilgarten: Strohlaube, Kräuterbeete, Reibschalen
    bod(k, 4.45, 4.45, GND); huette(k, (.6, 0, -1.35), 2.1, .85, 1.0, 0, LE, 0, (-.65, .65), T, .6, .28); heil(k, (.6, .92, -.44), .13); banyan(k, (-1.35, 0, -1.2), .95); [garten(k, (e * 1.2, 0, z), 1.15, .5, 0, (0x7fae4a, SAF, 0x9ac45c, PIN, 0x5f9440)) for e in (1, -1) for z in (.35, 1.2)]; rinne(k, (0, -.35), (0, 1.55), .2, LE2); moerser(k, (-.75, 0, -.25), 1.2); inder(k, (-1.05, 0, -.3), .8, MA, 1., T); inder(k, (.42, 0, .78), -PI / 2, MA, 1., T); bett(k, (1.85, 0, -.2), PI / 2); [krug(k, (x, 0, -.5), .9) for x in (-.45, -.28)]; [fahne(k, (e * 1.95, 0, 1.85), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def n37_temple_1(k):                                                    # Heilhaus: achteckiger Marmorbau mit großer Kuppel, Bogengänge, Lotosteich
    bod(k, 4.45, 4.45, GND); bx(k, RS3, (0, 0, -1.2), (2.9, .08, 1.9)); bx(k, RS, (0, .08, -1.2), (2.84, .14, 1.84)); bx(k, MA, (0, .22, -1.2), (2.9, .03, 1.9), ohne=())
    with k.at((0, .25, -1.22)):
        r = .86; lat(k, [(r * 1.06, 0), (r * 1.05, .08), (r, .08), (r, 1.0)], [MA3, MA3, MA], 8, ph=PI / 8, cap=MA2); q = r * math.cos(PI / 8)
        for i in range(1, 8):
            with k.at((0, 0, 0), i * PI / 4): fen(k, (0, .28, q), .24, .48, 0, GR2)
        portal(k, (0, 0, q - .06), .66, 1.16, .2, .38, .78, 0, MA, GR); lat(k, [(r * .9, .97), (r * 1.26, .9), (r * 1.26, .93), (r * .98, 1.04)], [MA3, MA, MA], 8, ph=PI / 8, cap=False); lat(k, [(r * .99, 1.0), (r * .99, 1.08), (r * 1.03, 1.08), (r * 1.03, 1.11)], [T, MA, MA], 8, ph=PI / 8, cap=MA2); zwiebel(k, (0, 1.11, 0), .62, .78, MA, 16, .22); heil(k, (0, 1.02, q + .13), .12)
    stu(k, (0, 0, -.27), .8, 2, .13, .11, MA)
    for e in (1, -1): arkade(k, (e * 1.62, 0, .35), 1.6, .8, .14, 3, c=RS, ry=-e * PI / 2); bx(k, PZ, (e * 1.82, .8, .35), (.6, .05, 1.66)); bx(k, T, (e * 1.82, .85, .35), (.32, .012, 1.35)); bx(k, RS, (e * 2.06, 0, .35), (.12, .8, 1.6)); [nische(k, (e * 2.12, .14, .35 + z), .24, .46, e * PI / 2) for z in (-.52, 0, .52)]; [bett(k, (e * 1.85, 0, .35 + z), PI / 2, MA) for z in (-.4, .45)]; chhatri(k, (e * 1.82, .85, 1.05), .34, .3); zypresse(k, (e * 1.85, 0, -1.2), 1.)
    pfl(k, (0, 0, .85), 2.6, 1.6, MA, MA2, .4); becken(k, (0, 0, .75), .55, MA, False, True); lotos(k, (0, .12, .85), .09, 0xf6e6ee); moerser(k, (-.85, 0, 1.35), 1.2); inder(k, (-.6, 0, 1.45), -.6, MA, 1., T); inder(k, (.75, 0, 1.2), .5, MA, 1., T); [fahne(k, (e * 1.5, 0, 1.95), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.9), PI)
def kanone(k, p, ry=0, s=1.):
    """Bronzekanone mit Lotosmündung auf Lafette"""
    with k.at(p, ry, s):
        [rad(k, (e * .2, .2, 0), .2, PI / 2) for e in (1, -1)]; k.beam(HO, (0, .2, .1), (0, .06, -.62), .14, .1, 0); k.rod(HO2, (-.24, .2, 0), (.24, .2, 0), .03, 5)
        with k.at((0, .3, -.32), 0, 1, PI / 2 - .12): lat(k, [(.05, -.06), (.1, 0), (.095, .3), (.075, .62), (.11, .74), (.1, .76), (.05, .76)], [GOLD, BRONZE, BRONZE, GOLD, GOLD, DUNK], 9, cap=DUNK); [lat(k, [(.104, y), (.102, y + .04)], c, 9, cap=False, m=mt(c)) for y, c in ((.08, T), (.26, GOLD))]
def raketen(k, p, ry=0, n=4):
    """Raketengestell: Eisenrohre mit langen Leitstäben, schräg nach oben"""
    with k.at(p, ry):
        [k.beam(HO2, (e * .32, 0, .2), (e * .32, .52, 0), .05, .05, 0) for e in (1, -1)]; [k.beam(HO2, (e * .32, 0, -.4), (e * .32, .52, 0), .05, .05, 0) for e in (1, -1)]; bx(k, HO, (0, .48, 0), (.76, .05, .08), ohne=())
        for i in range(n): x = (i - (n - 1) / 2) * .16; k.rod(ST2, (x, .1, -.55), (x, .72, .27), .012, 4); k.rod(0x8d939a, (x + .03, .52, -.0), (x + .03, .74, .29), .034, 6); k.rod(T, (x + .03, .58, .08), (x + .03, .62, .13), .038, 6, m='t'); k.rod(IRON, (x + .03, .74, .29), (x + .03, .82, .4), .034, 6, .05)
def n37_siege_0(k):                                                     # Zeughaus: Bogenhalle, Bronzekanone, Raketengestelle, Mörserkugeln
    bod(k, 4.45, 4.45, GND); arkade(k, (0, 0, -.95), 3.8, 1.1, .18, 4, .78, .84, RS, rand=MA); bx(k, RS, (0, 0, -1.98), (3.8, 1.1, .16)); bx(k, RS3, (0, 0, -1.98), (3.86, .1, .22)); [(fen if i % 2 else nische)(k, (x, .34 if i % 2 else .16, -2.06), .18 if i % 2 else .32, .4 if i % 2 else .66, PI) for i, x in enumerate((-1.4, -.7, 0, .7, 1.4))]; [bx(k, RS, (e * 1.83, 0, -1.45), (.14, 1.1, .9)) for e in (1, -1)]; [nische(k, (e * 1.9, .16, -1.45), .32, .66, e * PI / 2) for e in (1, -1)]; bx(k, PZ, (0, 1.1, -1.47), (3.82, .06, 1.2), ohne=())
    with k.at((0, 0, -1.47)): traufe(k, 3.82, 1.2, 1.14, .17); zinnen(k, 3.82, 1.2, 1.16, RS, .17, 'vhlr')
    [bx(k, T, (x, 1.165, -1.47), (.5, .014, .95)) for x in (-1.25, 0, 1.25)]; [chhatri(k, (x, 1.17, -1.47), .4, .34) for x in (-.62, .62)]; brt(k, (-1.35, 0, -1.45), 5, .5, 1.0, 0, CUT, HO); [rad(k, (x, .26, -1.4), .26, PI / 2 + .1, .2, HOD) for x in (.4, .95)]; kanone(k, (-.85, 0, .55), .3, 1.35); [raketen(k, (x, 0, z), r) for x, z, r in ((.75, .25, -.15), (1.5, .75, -.35))]
    [k.ball(IRON, (-1.6 + x * .14, .07 + y, .95 + z * .13), .07, 0) for x, y, z in ((0, 0, 0), (1, 0, 0), (0, 0, 1), (1, 0, 1), (.5, .11, .5))]; [bar(k, (x, 0, z), .9, HO, T) for x, z in ((.1, .1), (.0, .4))]; inder(k, (-.3, 0, 1.15), -.7); inder(k, (.7, 0, 1.15), .4, SAF, 1., T); [fahne(k, (e * 1.95, 0, 1.75), 1.6) for e in (1, -1)]; k.mark('spots', (.2, 0, 1.6), PI)
# ====================================================================== kleine Bauten
def n37_tower_0(k):                                                     # Wachturm: Lehmsockel mit Bemalung, Holzgerüst, Strohhaube
    bod(k, 2.85, 2.85, GND); stumpf(k, LE, (0, 0, -.15), 1.25, 1.25, 1.02, 1.02, 1.15); bx(k, LE3, (0, 0, -.15), (1.31, .12, 1.31))
    for a in range(4):
        with k.at((0, 0, -.15), a * PI / 2): malerei(k, 1.0, .612, .16, 5) if a != 0 else None; qd(k, DUNK, (0, .72, .563), (.12, .2)); bx(k, T, (0, 1.02, .52), (1.08, .1, .06), ohne=(3,))
    qd(k, HO, (0, 0, .47), (.4, .62)); qd(k, DUNK, (0, 0, .478), (.3, .55)); [k.rod(HO, (x * .42, 1.12, -.15 + z * .42), (x * .4, 2.5, -.15 + z * .4), .045, 5) for x in (1, -1) for z in (1, -1)]; bx(k, HO, (0, 1.72, -.15), (1.12, .07, 1.12), ohne=()); [k.beam(HO2, (x * .42, 1.2, -.15 + z * .42), (-x * .41, 1.7, -.15 + z * .42), .04, .04, 0) for x, z in ((1, 1), (-1, -1))]
    for a in range(4):
        with k.at((0, 1.79, -.15), a * PI / 2): bx(k, HO2, (0, .26, .5), (1.05, .04, .04), ohne=()); tuch(k, (0, .27, .505), .98, .24, 0, T, SAF, 5)
    bangla(k, (0, 2.46, -.15), 1.5, 1.4, .55, ST, T, 6, 3, .18); inder(k, (.1, 1.79, -.1), .2); ladder(k, (.95, 0, .5), (.52, 1.75, .1)); [krug(k, (x, 0, z), 1.) for x, z in ((-.9, .6), (-.75, .8))]; mango(k, (-1.05, 0, -.95), .8); fahne(k, (-1.1, 0, 1.1), 1.4); k.mark('spots', (0, 0, 1.15), PI)
def n37_tower_1(k):                                                     # Siegesturm: hoher, gegliederter Sandsteinturm mit Umgängen und Kuppelpavillon
    bod(k, 2.85, 2.85, GND); bx(k, RS3, (0, 0, -.1), (1.9, .12, 1.9)); bx(k, RS, (0, .12, -.1), (1.8, .2, 1.8)); bx(k, MA, (0, .32, -.1), (1.86, .04, 1.86), ohne=()); stu(k, (0, 0, .82), .6, 3, .12, .12, MA)
    with k.at((0, .36, -.1)):
        n = 12
        for j, (y0, y1, r0, r1) in enumerate(((0, 1.05, .56, .48), (1.17, 2.0, .44, .38), (2.12, 2.72, .34, .3))):
            c = (RS, RS, MA)[j]; X = lambda i, r: (math.sin(i / 24 * TAU) * r * (1 if i % 2 else .9), math.cos(i / 24 * TAU) * r * (1 if i % 2 else .9)); V = [(X(i, r0)[0], y0, X(i, r0)[1]) for i in range(24)] + [(X(i, r1)[0], y1, X(i, r1)[1]) for i in range(24)]; [k.add(V, [(i, (i + 1) % 24, 24 + (i + 1) % 24, 24 + i) for i in range(e, 24, 2)], (c, tint(c, .88))[e], jit=.02) for e in (0, 1)]; [lat(k, [(r + .012, y), (r + .012, y + .05)], q, n, cap=False, ph=PI / n, m=mt(q)) for y, r, q in ((y0 + (y1 - y0) * .4, r0 + (r1 - r0) * .4, MA if j < 2 else GR), (y1 - .16, r1 + .006, T))]
            lat(k, [(r1 * .9, y1 - .06), (r1 * 1.45, y1), (r1 * 1.45, y1 + .1), (r1 * 1.36, y1 + .1), (r1 * 1.36, y1 + .03)], [MA2, MA, MA, MA], n, cap=PZ)
        chhatri(k, (0, 2.78, 0), .52, .4, 8, MA)
    tor(k, (0, .36, .46), .26, .5); [lampe(k, (e * .5, 0, 1.15)) for e in (1, -1)]; inder(k, (-.75, 0, 1.15), .2); [zypresse(k, (e * 1.15, 0, .3), .75) for e in (1, -1)]; [fahne(k, (e * 1.12, 0, 1.1), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.25), PI)
def talwar(k, p, L=.3):
    """Tulwar, flach liegend: gebogene Klinge, Scheibenknauf"""
    x, y, z = p; V = [(x - .012, y, z + .1), (x + .014, y, z + .1), (x + .02, y, z - L * .5), (x + .07, y, z - L), (x - .004, y, z - L * .5)]; k.add(V, [(0, 1, 2, 4), (4, 2, 3)], 0xdfe6ea); bx(k, GOLD, (x, y, z + .11), (.07, .015, .02)); bx(k, T, (x, y, z + .14), (.018, .015, .06)); bx(k, GOLD, (x, y, z + .18), (.05, .015, .02))
def n37_arms_0(k):                                                      # Klingenschmiede: Sandsteinhalle, Esse mit Zwiebelhaube, Amboss, Tulwars und Schilde
    bod(k, 2.85, 2.85, GND); bau(k, (-.4, 0, -.75), 1.5, .95, .95, 0, RS, (), None, 'zinnen'); [nische(k, (x, .0, -.275), .42, .66, 0, MA, DUNK, zackP) for x in (-.72, -.12)]; k.ball(EMBER, (-.72, .1, -.24), (.12, .06, .02), 0, .1, m='g')
    with k.at((.8, 0, -.65)): lat(k, [(.44, 0), (.42, .12), (.36, .12), (.34, .62), (.24, .95), (.17, 1.3), (.17, 1.55), (.23, 1.6), (.23, 1.68)], [RS3, RS3, RS, MA, RS, T, MA, MA], 8, ph=PI / 8, cap=DUNK); bild(k, MA, zackP(.32, .42), .345); bild(k, DUNK, zackP(.24, .34), .353); k.ball(EMBER, (0, .16, .34), .09, 0, .1, m='g'); k.mark('smoke', (0, 1.8, 0)); k.mark('fire', (0, .28, .4))
    bx(k, BARK, (.15, 0, .45), (.24, .24, .24)); bx(k, IRON, (.15, .24, .45), (.36, .08, .14)); k.cone(IRON, (.33, .28, .45), .045, .14, 5, (0, 0, -PI / 2)); bx(k, EMBER, (.1, .325, .45), (.3, .015, .04), m='g'); bx(k, HO, (-.8, .32, .65), (.8, .05, .34), ohne=()); [bx(k, HO2, (-.8 + x, 0, .65), (.05, .32, .26)) for x in (-.34, .34)]; [talwar(k, (-1.1 + i * .16, .375, .62), .28) for i in range(5)]; rundschild(k, (-1.2, .2, .92), .17, .2, -.2); rundschild(k, (-.85, .2, .96), .17, 0, -.2, HOD)
    lat(k, [(.15, 0), (.17, .22)], RS2, 8, (.6, 0, .75), cap=WA); inder(k, (.15, 0, .15), 0, HO2, 1., T); fahne(k, (1.2, 0, .55), 1.4); k.mark('spots', (0, 0, 1.15), PI)
def n37_know_0(k):                                                      # Sternwarte: große Sonnenuhr mit Treppenrampe und Bogenskalen, Gelehrtenpavillon, Himmelsschale
    bod(k, 2.85, 2.85, GND)
    with k.at((.25, 0, -.1)):                                           # Dreiecksrampe, steigt nach −z an
        w, L, H = .34, 2.1, 1.85; z0, z1 = 1.05, -1.05; V = [(x, y, z) for x in (-w / 2, w / 2) for y, z in ((0, z0), (0, z1), (H, z1))]; k.add(V, [(0, 2, 1), (3, 4, 5), (1, 2, 5, 4)], RS, jit=.02); n = 9
        for i in range(n): a, b = i / n, (i + 1) / n; bx(k, MA2 if i % 2 else MA, (0, H * a, z0 - L * (a + b) / 2), (w - .1, H / n + .0, L / n), ohne=(0, 3)); 
        with k.at((0, 0, z1), PI): [nische(k, (0, y, 0), .22, .5) for y in (.2, .95)]
        for e in (1, -1):
            k.beam(MA, (e * (w / 2 - .03), .06, z0 - .0), (e * (w / 2 - .03), H + .06, z1), .07, .09, 0); 
            for i, (z, h) in enumerate(((-.75, .95), (-.3, .6), (.12, .26))):
                with k.at((e * w / 2, .1, z), e * PI / 2): nische(k, (0, 0, .0), .26, h, 0, MA, DUNK if i < 2 else RS2)
            m = 9; R0, R1 = .98, .82; A = [i / m * PI * .5 for i in range(m + 1)]; q = lambda a, r, zz: (e * (w / 2 + math.sin(a) * r * .92), 1.02 - math.cos(a) * r + .02, zz)      # Viertelkreis-Skala
            for i in range(m):
                a, b = A[i], A[i + 1]; c = MA if i % 2 == 0 else T; k.add([q(a, R1, -.1), q(b, R1, -.1), q(b, R1, .22), q(a, R1, .22), q(a, R0, -.1), q(b, R0, -.1), q(b, R0, .22), q(a, R0, .22)], [f if e > 0 else f[::-1] for f in ((0, 3, 2, 1), (4, 5, 6, 7), (3, 7, 6, 2), (0, 1, 5, 4))], c, mt(c), jit=.02)
            bx(k, RS, (e * (w / 2 + .84), 0, .06), (.2, .98, .3)); bx(k, MA, (e * (w / 2 + .84), .98, .06), (.26, .04, .36), ohne=())
        chhatri(k, (0, H + .0, z1 + .12), .34, .36, 4, RS, fuss=.04)
    lat(k, [(.3, 0), (.29, .16), (.24, .16), (.12, .08)], [RS2, MA, MA2], 12, (-.95, 0, .75), cap=GR); k.rod(GOLD, (-.95, .1, .75), (-.87, .42, .68), .014, 4); segel(k, (-.98, 0, -.65), .62, .6, .78, 0, 5); teppich(k, (-.98, 0, -.65), .5, .4); inder(k, (-1.0, .06, -.65), .6); inder(k, (-.5, 0, .85), -.8, IND, 1., T); fahne(k, (1.2, 0, 1.1), 1.4); k.mark('spots', (-.4, 0, 1.2), PI)
def n37_castle_0(k):                                                    # Rote Festung: Mauergeviert mit runden Bastionen und Dachpavillons, Elefantentor, Palast mit Bangla-Dach und Kuppeln
    bod(k, 6.0, 6.0, GND, 24); W = 2.5
    for a, b in (((W, -W), (-W, -W)), ((-W, -W), (-W, W)), ((W, W), (W, -W)), ((-W, W), (-.8, W)), ((.8, W), (W, W))): mauer(k, a, b, 1.15, .34, RS, s=.21)
    [(turm8(k, (x * W, 0, z * W), .48, 1.65, n=10, baender=2), chhatri(k, (x * W, 1.7, z * W), .5, .44, 6)) for x in (1, -1) for z in (1, -1)]; [turm8(k, (x, 0, z), .3, 1.4, baender=1, s=.14) for x, z in ((-W, 0), (W, 0), (0, -W))]
    [(turm8(k, (e * .92, 0, W + .05), .38, 1.9, n=8, kr=False), chhatri(k, (e * .92, 1.95, W + .05), .5, .42, 8)) for e in (1, -1)]; portal(k, (0, 0, W), 1.25, 1.6, .42, .86, 1.18, tief=False, spitzen=False); [chhatri(k, (x, 1.78, W), .22, .22, 4, MA, fuss=.02) for x in (-.36, 0, .36)]; [hang_(k, (e * .92, 1.5, W + .46), .24, .62) for e in (1, -1)]
    bau(k, (0, 0, -1.1), 2.9, 1.5, 1.35, 0, RS, (-1.2, 1.2), None, 'zinnen', True, (-.82, .82)); portal(k, (0, 0, -.35), 1.05, 1.8, .36, .58, 1.12, 0, MA, RS); [zwiebel(k, (e * .98, 1.52, -1.15), .36, .45, MA, 12, .2) for e in (1, -1)]; bx(k, MA, (0, 1.5, -1.15), (1.1, .4, .8)); [fen(k, (x, 1.56, -.75), .14, .23, 0, GR2) for x in (-.36, .36)]; bangla(k, (0, 1.92, -1.15), 1.4, 1.1, .45, MA, T, 8, 3, .16)
    pfl(k, (0, 0, 1.15), 1.5, 1.9, MA, MA2); becken(k, (0, 0, .85), .34, RS); segel(k, (-1.5, 0, 1.2), 1.15, .9, .9); teppich(k, (-1.5, 0, 1.2), .85, .55); elefant(k, (1.45, 0, 1.1), -.6, .9); kanone(k, (1.7, 0, -.05), -.5, .95); stand_(k, (-1.95, 0, -.4), PI / 2, .8, 'spear', 5, HO2); [inder(k, (e * .5, 0, 1.75), 0) for e in (1, -1)]; [fahne(k, (e * .72, 0, .15), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
def n37_store_0(k):                                                     # Kornhaus: große Bienenkorbkuppel mit umlaufender Außentreppe, Reissäcke, Ölkrüge, Ochsenkarren
    bod(k, 4.4, 2.9, GND)
    with k.at((-.75, 0, -.45)):
        KU = [(.92, 0), (.9, .3), (.82, .68), (.66, 1.02), (.42, 1.28), (.16, 1.42)]; lat(k, [(.98, 0), (.97, .1), (.92, .1)] + KU[1:], [RS3, RS3, PZ, PZ, tint(PZ, .96), PZ, PZ2], 16, cap=DUNK); rr = lambda y: [(u[0] + (v[0] - u[0]) * (y - u[1]) / (v[1] - u[1])) for u, v in zip(KU, KU[1:]) if u[1] <= y <= v[1]][0]
        [lat(k, [(rr(y) + .012, y), (rr(y + .07) + .012, y + .07)], c, 16, cap=False, m=mt(c)) for y, c in ((.34, T), (.86, T))]
        for e in (1, -1):
            for i in range(11): y = .1 + i * .108; a = e * (.45 + i * .235); r = rr(min(1.4, y)); bx(k, MA if i % 2 else MA2, (math.sin(a) * (r + .06), max(0, y - .12), math.cos(a) * (r + .06)), (.25 - i * .009, .16, .2 - i * .007), (0, a, 0), ohne=())
        lat(k, [(.2, 1.4), (.2, 1.5)], MA, 8, cap=MA2); chhatri(k, (0, 1.48, 0), .3, .28, 4, RS, fuss=.02); tor(k, (0, 0, .91), .28, .5)
    bx(k, RS, (1.25, 0, -.85), (1.5, .75, .7)); bx(k, RS3, (1.25, 0, -.85), (1.56, .09, .76)); [nische(k, (1.25 + x, .1, -.5), .3, .46, 0, MA, DUNK) for x in (-.42, .42)]; [nische(k, (1.25 + x, .1, -1.2), .3, .46, PI) for x in (-.42, .42)]; bangla(k, (1.25, .78, -.85), 1.8, 1.05, .4, ST, T, 8, 3, .14)
    [sck(k, (x, 0, z), 1.1) for x, z in ((.32, -.12), (.52, -.02), (.32, .12), (.5, .2))]; [topf(k, (x, 0, z), 1.5, 0xc4703c, T, 0) for x, z in ((1.7, -.2), (1.95, -.1))]; wagen(k, (.72, 0, .72), PI / 2 + .05); [gewuerz(k, (x, 0, .85), c, 1.5) for x, c in ((-1.7, 0xf2c02e), (-1.4, 0xd9592a))]; inder(k, (-.1, 0, .9), .3); fahne(k, (-2.0, 0, 1.05), 1.6); k.mark('spots', (0, 0, 1.15), PI)
def n37_wood_0(k):                                                      # Holzplatz: Arbeitselefant mit Teakstämmen, Strohdach, Säge
    bod(k, 4.4, 2.9, GND); [k.rod(HO2, (-1.2 + x * .75, 0, -.75 + z * .4), (-1.2 + x * .75, .85, -.75 + z * .4), .045, 5) for x in (1, -1) for z in (1, -1)]; bangla(k, (-1.2, .86, -.75), 1.95, 1.2, .42, ST, T, 8, 3, .14); brt(k, (-1.3, 0, -.75), 5, .5, 1.0, 0, CUT, HO); stp(k, (1.35, 0, -.8), 3, 4, 1.4, .11, 0, 0x9a6a40, HO); elefant(k, (.35, 0, .1), .9, .92, EL, False)
    with k.at((.35, 0, .1), .9, .92): bx(k, T, (0, .98, -.02), (.34, .06, .42)); lg(k, (0, .28, .92), .95, .075, 0, 0x9a6a40)
    with k.at((-.95, 0, .7)): [k.beam(HO2, (x + s * .14, 0, 0), (x - s * .12, .48, 0), .05, .05, 0) for x in (-.3, .3) for s in (1, -1)]; lg(k, (0, .32, 0), 1.0, .085, 0, HO)
    axe(k, (-.3, .1, .85), .4, .3, .55); inder(k, (-.95, 0, .35), 0); inder(k, (-.05, 0, .75), 1., SAF, 1., T); mango(k, (1.95, 0, .35), 1.05); banyan(k, (-1.95, 0, .25), .6); fahne(k, (1.7, 0, 1.15), 1.5); k.mark('spots', (.6, 0, 1.1), PI)
def n37_stone_0(k):                                                     # Marmorbruch: weiße und rote Bänke, Hebebaum, Steinmetzplatz, Säulenrohlinge
    bod(k, 4.4, 2.9, GND)
    for x, z, w, h, d, c in ((-1.75, -1.0, .75, .7, .6, RS), (-1.15, -1.1, .7, 1.1, .5, MA2), (-.5, -1.1, .7, .8, .5, MA), (-1.3, -.6, .8, .4, .4, MA), (-.55, -.65, .6, .28, .4, MA2), (.05, -1.1, .5, .45, .45, RS2)): bx(k, c, (x, 0, z), (w, h, d), (0, k.R(-.08, .08), 0)); bx(k, tint(c, .85), (x, h * .5, z), (w + .012, .03, d + .012), (0, 0, 0), ohne=(0, 1))
    with k.at((.75, 0, -.75)): [k.beam(HO2, (e * .35, 0, .25), (0, 1.25, 0), .06, .06, 0) for e in (1, -1)]; k.beam(HO2, (0, 0, -.4), (0, 1.25, 0), .06, .06, 0); k.rod(ROPE, (0, 1.2, 0), (0, .62, 0), .014, 3); bx(k, MA, (0, .34, 0), (.34, .24, .28), ohne=()); bx(k, T, (0, .335, 0), (.06, .25, .29), ohne=()); k.ball(HO, (0, 1.24, 0), .06, 0)
    [bx(k, c, (x, y, z), (.36, .22, .28), (0, r, 0)) for x, y, z, r, c in ((1.45, 0, -.8, .1, MA), (1.85, 0, -.75, -.1, MA2), (1.65, .22, -.78, .05, MA), (1.6, 0, -.35, .2, RS))]; [k.rod(MA, (-.15 + i * .02, .09, .35 + i * .2), (.65 + i * .02, .09, .35 + i * .2), .085, 8) for i in range(2)]
    with k.at((-1.0, 0, .45), .15): bx(k, HO, (0, 0, 0), (.6, .22, .4)); bx(k, MA, (0, .22, 0), (.46, .2, .3)); 
    with k.at((-1.0, .24, .61), .15): rosette(k, (0, .08, .0), .07, T)
    inder(k, (-1.0, 0, .95), PI); inder(k, (.35, 0, -.05), .4, SAF, 1., T); [k.rock(MA2, (x, 0, z), .07, 6) for x, z in ((-.55, .2), (-1.5, .15), (-.4, .85))]; segel(k, (1.65, 0, .55), .8, .65, .8); fahne(k, (-1.95, 0, 1.05), 1.6); k.mark('spots', (-.1, 0, 1.1), PI)
def nachen(k, p, ry=0, s=1.):
    """Flusskahn mit geschwungenem Mattendach und Vogelbug"""
    with k.at(p, ry, s):
        U_ = [(-.5, .1, .24), (-.32, .75, .1), (0, 1., .07), (.32, .72, .1), (.5, .08, .3)]; w, L = .21, 1.4; V = []
        for z, b, y in U_: V += [(-w * b, y, z * L), (w * b, y, z * L), (-w * b * .5, -.03, z * L * .84), (w * b * .5, -.03, z * L * .84)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a + 4, a + 5, a + 1, a))], HO2, jit=.05); [k.tube(T, [(e * w * b, y + .008, z * L) for z, b, y in U_], .02, 4, 't') for e in (1, -1)]; A = [(-math.cos(i / 5 * PI) * .19, .07 + math.sin(i / 5 * PI) * .3) for i in range(6)]
        for i in range(5): q = T if i in (1, 3) else ST; two_(k, [(A[i][0], A[i][1], .1), (A[i + 1][0], A[i + 1][1], .1), (A[i + 1][0], A[i + 1][1], -.42), (A[i][0], A[i][1], -.42)], q)
        k.rod(HO, (.05, .05, .35), (.32, .75, .5), .012, 4); k.tube(HO2, [(0, .28, .66), (0, .4, .72), (0, .42, .82)], [.035, .03, .012], 5)
def n37_harbor_0(k):                                                    # Ghat: breite Stufen zum Wasser, Pavillons auf Bastionen, Zollhaus mit Kuppel, Flusskähne
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, RS3, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, MA, MA2, .36, .205); [bx(k, (RS, tint(RS, 1.1), RS2)[i % 3], (0, -.45, .35 + i * .16), (2.1, .6 - i * .1, .18)) for i in range(5)]; [steg(k, x, .62, .25, 2.7, (HO, HO2), HOD) for x in (-1.62, 1.62)]
    for e in (1, -1): lat(k, [(.34, -.5), (.33, .2), (.37, .2), (.37, .26)], [RS, MA, MA], 8, (e * 1.08, 0, .45), ph=PI / 8, cap=MA2); chhatri(k, (e * 1.08, .26, .45), .46, .44, 6, RS, fuss=.02)
    bau(k, (-.85, 0, -1.85), 2.3, 1.0, .85, 0, RS, (-.75, .75), 0., 'zinnen'); zwiebel(k, (-.85, 1.02, -1.85), .36, .45, MA, 12, .18); turm8(k, (1.3, 0, -1.75), .42, 1.6, kr=False); lat(k, [(.3, 1.66), (.3, 1.7)], MA, 8, (1.3, 0, -1.75)); chhatri(k, (1.3, 1.65, -1.75), .62, .48, 8, MA); k.ball(GLOW, (1.3, 1.95, -1.75), .1, 1, m='g'); k.mark('fire', (1.3, 1.95, -1.75)); tor(k, (1.3, 0, -1.36), .22, .44)
    nachen(k, (-.75, -.12, 1.95), .15, 1.05); nachen(k, (.65, -.12, 2.1), -.12, .95); [ballen(k, (x, .2, z), 1.) for x, z in ((-.35, -.4), (-.1, -.5), (-.25, -.2))]; [topf(k, (x, .2, z), 1.2, 0xc4703c, T, 1) for x, z in ((.55, -.5), (.75, -.4))]; [gewuerz(k, (x, .2, -.45), c, 1.3) for x, c in ((1.6, 0xf2c02e), (1.85, 0xd9592a))]; [mast(k, (x, .2, .1), 1.6, .62, .42) for x in (-2.02, 2.02)]; inder(k, (.2, .22, -.1), 0); frau(k, (.35, .17, .5), PI, SAF); k.mark('spots', (0, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n37_walls_c(k):                                                     # Pfosten: achteckige Sandsteinbastion mit Kuppelhaube
    k.ao = .6; k.aos = .5; turm8(k, (0, 0, 0), .34, 1.0, baender=1, kr=False); lat(k, [(.3, 1.05), (.3, 1.12)], MA, 8, ph=PI / 8, cap=MA2); zwiebel(k, (0, 1.1, 0), .24, .28, MA, 8, .07, fein=False)
def n37_walls_a(k):                                                     # Mauerstück: roter Sandstein, zwei Blendnischen, Marmorleiste, spitze Rundzinnen
    k.ao = .6; k.aos = .35; bx(k, RS3, (.375, 0, 0), (.75, .13, .48), ohne=(0, 4, 5)); bx(k, RS, (.375, .13, 0), (.75, .73, .36), ohne=(0, 1, 4, 5)); bx(k, MA, (.375, .7, 0), (.75, .035, .38), ohne=(4, 5)); bx(k, MA, (.375, .86, 0), (.75, .05, .46), ohne=(4, 5))
    for e in (1, -1):
        for x in (.19, .56):
            with k.at((x, .17, e * .186), 0 if e > 0 else PI): bild(k, MA, kielP(.27, .48), .006); bild(k, RS2, kielP(.19, .41), .013); rosette(k, (0, .18, .02), .05, MA, None, 5)
    with k.at((.375, .91, .12)): zinnen(k, .75, .1, 0, RS, .23, 'v')
def qz(k, x):
    with k.at((x, .91, .12)): zinnen(k, .6, .1, 0, RS, .2, 'v')
def n37_gates(k):                                                       # Elefantentor: zwei achteckige Türme mit Pavillons, hoher Zackenbogen, Reihe kleiner Kuppeln, stachelbesetzte Torflügel
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1): bx(k, RS3, (s * 1.95, 0, 0), (.6, .13, .48)); bx(k, RS, (s * 1.95, .13, 0), (.6, .73, .36)); bx(k, MA, (s * 1.95, .7, 0), (.6, .035, .38)); bx(k, MA, (s * 1.95, .86, 0), (.6, .05, .46)); [nische(k, (s * 1.95, .17, e * .18), .27, .46, 0 if e > 0 else PI) for e in (1, -1)]; qz(k, s * 1.95); turm8(k, (s * 1.22, 0, 0), .44, 1.95, kr=False); chhatri(k, (s * 1.22, 2.0, 0), .6, .46, 8); [hang_(k, (s * 1.22, 1.5, e * .47), .28, .62, 0 if e > 0 else PI) for e in (1, -1)]
    bogenwand(k, (0, 0, 0), 1.75, 1.7, .7, zackP(1.5, 1.42, .72), RS, 0, (), rand=T)
    for r in (0, PI):
        with k.at((0, 0, 0), r): [rosette(k, (e * .62, 1.42, .365), .09, SAF, MA) for e in (1, -1)]; bx(k, MA, (0, 1.58, .35), (1.66, .04, .02), ohne=(3,))
    bx(k, MA, (0, 1.7, 0), (1.72, .05, .78)); zinnen(k, 1.6, .74, 1.75, RS, .15, 'vh'); [chhatri(k, (x, 1.75, 0), .27, .24, 4, MA, fuss=.02) for x in (-.5, 0, .5)]
    with k.part('door', (0, 0, 0)): [bx(k, mix(HO, HO2, k.R()), (-.66 + i * .19, .04, 0), (.17, 1.0 + .2 * math.sin((i + .5) / 8 * PI), .08), ohne=()) for i in range(8)]; [bx(k, BRONZE, (0, y, 0), (1.5, .06, .11), ohne=()) for y in (.25, .62, .96)]; [k.cone(GOLD, (x, y, e * .05), .028, .09, 4, (e * PI / 2, 0, 0)) for x in (-.5, -.15, .15, .5) for y in (.44, .8) for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_37|fhome_37_\d(_[bc])?|uniq_37|n37_\w+)$', n)}
