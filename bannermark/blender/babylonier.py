# Volk 63 Babylonier, frei nach der Geschichte: Babylon zur Zeit Nebukadnezars. Heller, goldgelber Lehmziegel mit Wandvorlagen, die Schauseiten tiefblau glasiert mit gelben Linien, weißen Rosetten und schreitenden Löwen
# in der Art des Ischtar-Tors und der Prozessionsstraße, Stufenzinnen, gestufte Tempeltürme mit Rampen, Dachgärten, Dattelpalmen, Kanäle mit Schöpfwerken, Schilfhäuser der Marschen. Zeichen: achtstrahliger Stern und Löwe.
# Bewusst anders als Assyrer (rotbraun, nur schmale blaue Bänder, Mischwesen), Hethiter (Steinblöcke, runde Zinnen) und Perser (Kuppel, Säulen). Keine Götterbilder. Spielerfarbe: Dachrand, Türblätter, Teppiche, Sonnendächer, Banner.
from imm import *
from mathutils import Matrix
from schlank import kiste, stange, schlauch, rohr, perle
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
LZ, LZ2, LZ3, DA = 0xe2bd7c, 0xc79c5e, 0xf0d6a0, 0xd9b67e                     # Lehmziegel, Sockel, heller Putz, Lehmdach
GL, GL2, GL3, TK = 0x18448e, 0x12346e, 0x2558a8, 0x35a0b4                     # Glasur: tiefblau in drei Tönen, Türkis
GB, WS, BRZ, DU = 0xf2b632, 0xfaf3e0, 0xc98c3a, 0x241c1c                      # gelbe und weiße Glasur, Bronze, Dunkel
HO, HO2, HOH = 0x90623a, 0x5a3b26, 0xc09358                                   # Palmholz
SCH, SCH2, SCH3, PECH = 0xd8bd74, 0xb8994f, 0xe8d293, 0x3a312e                # Schilf, Erdpech
TON, TON2, ROT = 0xba6b42, 0x93502f, 0xa83a2c
GND, WEG, PFL, PFL2, ERD = 0xc4ad70, 0xdcc48e, 0xe4d2a4, 0xcdb682, 0x6b4a32
GR, GR2, GR3, GR4 = 0x3f8a3c, 0x62a844, 0x8cc04c, 0x2c6a3a                    # Grün: satt, hell, jung, dunkel
WA, WA2, WA3 = 0x3f9fc4, 0x86cfe4, 0xd8f2f6                                   # Wasser, heller, Schaum
BLU = (0xe8507a, 0xf6d04a, 0xf4f0ea, 0xb05cc0)
HAUT, HAUT2, HAUT3 = 0xc48a5c, 0xa26c44, 0xdcaa7c
EIS_ = 0x5c626c
RO = (0x7a4c30, 0xd8ccb8, 0x3a2a22, 0xb4814c, 0x9a5c38)
def fl(k, c, P, m=None): k.add(P, [tuple(range(len(P)))], c, m or mt(c), jit=.03)      # eine Seite, Punkte gegen den Uhrzeigersinn
def two_(k, c, P): n = tuple(range(len(P))); k.add(P, [n, n[::-1]], c, mt(c), jit=.03)
def flach(k, c, P, y, m=None):
    """Waagrechte Fläche in Höhe y, Blick nach oben; Umlaufsinn egal"""
    a = sum(x0 * z1 - x1 * z0 for (x0, z0), (x1, z1) in zip(P, P[1:] + P[:1])); fl(k, c, [(x, y, z) for x, z in (P if a < 0 else P[::-1])], m)
def eck(w, d, x=0, z=0): return [(x - w / 2, z + d / 2), (x + w / 2, z + d / 2), (x + w / 2, z - d / 2), (x - w / 2, z - d / 2)]
def qz_(k, c, p, d): flach(k, c, eck(*d, p[0], p[2]), p[1])
def bild(k, P, c, s, z=0.): a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1])); fl(k, c, [(x * s, y * s, z) for x, y in (P if a > 0 else P[::-1])])
# ---------- Zeichen (flach, Blick +z) ----------
def stern(k, p, r=.15, c=GB, ry=0, m2=WS):
    """Achtstrahliger Stern mit runder Mitte"""
    with k.at(p, ry): bild(k, [(math.sin(i * PI / 8) * (1 if i % 2 == 0 else .46), math.cos(i * PI / 8) * (1 if i % 2 == 0 else .46)) for i in range(16)], c, r); m2 and disc(k, m2, (0, 0, .005), r * .27, 8)
def rosette(k, x, y, z, r, c=WS, m2=GB): disc(k, c, (x, y, z), r, 8); disc(k, m2, (x, y, z + .005), r * .42, 4)
LK = [(-.62, .42), (-.7, .1), (-.52, -.1), (-.2, -.13), (.45, -.08), (.84, .0), (.96, .24), (.86, .43), (.4, .47)]
LB = [[(-.66, .06), (-.92, -.46), (-1.08, -.6), (-1.0, -.66), (-.76, -.66), (-.62, -.4), (-.34, -.1)], [(-.46, -.1), (-.34, -.38), (-.44, -.66), (-.14, -.66), (-.1, -.38), (-.06, -.12)], [(.34, -.05), (.32, -.34), (.12, -.66), (.42, -.66), (.56, -.34), (.76, 0)], [(.6, 0), (.88, -.3), (.9, -.66), (1.2, -.66), (1.08, -.3), (.95, .22)]]
LS = [(.88, .42), (1.16, .36), (1.4, .1), (1.5, -.18), (1.4, -.22), (1.26, .02), (1.06, .22), (.9, .26)]
LM = [(-.34, .46), (-.28, .76), (-.56, .98), (-.92, .86), (-.98, .5), (-.84, .22), (-.62, -.02), (-.4, .08)]
LH = [(-.74, .4), (-.76, .74), (-1.0, .84), (-1.24, .7), (-1.32, .56), (-1.1, .5), (-1.24, .38), (-1.1, .28), (-.9, .3)]
def loewe(k, p, s=.15, ry=0, um=False, c=GB, m=WS, h=None):
    """Schreitender Löwe der Prozessionsstraße, brüllend; um = nach rechts"""
    e = -1 if um else 1; q = lambda P: [(x * e, y) for x, y in P]
    with k.at(p, ry): [bild(k, q(P), c, s) for P in (LK, *LB, LS)]; bild(k, q([(1.38, -.14), (1.54, -.12), (1.6, -.36), (1.46, -.46), (1.34, -.34)]), m, s, .003); bild(k, q(LM), m, s, .005); bild(k, q(LH), h or c, s, .01)
# ---------- Glasur ----------
def kacheln(k, p, w, h, ry=0, cw=.36, ch=.17, C=(GL, GL, GL2, GL3)):
    """Wand aus glasierten Ziegeln im Verband (Blick +z, p = Mitte unten)"""
    nx, ny = max(1, round(w / cw)), max(1, round(h / ch))
    with k.at(p, ry):
        for j in range(ny):
            o = (j % 2) * .5; E = [0.] + [i + 1 - o for i in range(nx) if 0 < i + 1 - o < nx] + [float(nx)]
            for a, b in zip(E, E[1:]): x0, x1, y0, y1 = (a / nx - .5) * w, (b / nx - .5) * w, h * j / ny, h * (j + 1) / ny; fl(k, tint(C[int(k.R(0, len(C) - .01))], k.R(.94, 1.08)), [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)])
def borte(k, p, w, h=.13, ry=0, art='ros', c=GL2):
    """Schmuckband: ros = weiße Rosetten zwischen gelben Linien · zack = gelb-weiße Zacken · linie = gelber Streifen"""
    with k.at(p, ry):
        if art == 'linie': return qd(k, GB, (0, 0, 0), (w, h))
        qd(k, c, (0, 0, 0), (w, h)); [qd(k, GB, (0, y, .005), (w, h * .15)) for y in (0, h * .85)]
        if art == 'ros': n = max(1, round(w / (h * 1.45))); [rosette(k, -w / 2 + w * (i + .5) / n, h / 2, .008, h * .31) for i in range(n)]
        else: n = max(2, round(w / (h * .9))); [fl(k, (GB, WS)[i % 2], [(-w / 2 + w * i / n, h * .15, .006), (-w / 2 + w * (i + 1) / n, h * .15, .006), (-w / 2 + w * (i + .5) / n, h * .85, .006)]) for i in range(n)]
def zinne(k, p, w=.2, h=.2, t=.08, ry=0, c=GL, c2=GB):
    """Stufenzinne: zwei Stufen, die obere hell abgesetzt"""
    x, z = w / 2, t / 2
    with k.at(p, ry): bx(k, c, (0, 0, 0), (w, h * .55, t)); bx(k, c2 or c, (0, h * .55, 0), (w * .5, h * .45, t * .98))
def kranz(k, w, d, y, s=.36, zw=.2, zh=.2, seiten=(0, 1, 2, 3), p=(0, 0), c=GL, c2=GB, t=.08):
    """Stufenzinnen rund um ein Flachdach (Außenmaß w × d)"""
    for q in seiten:
        a = q * PI / 2; L, D = ((w, d), (d, w))[q % 2]; n = max(2, round(L / s)); D = D / 2 - t / 2
        for i in range(n):
            if q % 2 and i in (0, n - 1) and (0 in seiten or 2 in seiten): continue      # Ecken gehören Vorder- und Rückseite
            x = -L / 2 + zw / 2 + (L - zw) * i / (n - 1); cs, sn = math.cos(a), math.sin(a); zinne(k, (p[0] + x * cs + D * sn, y, p[1] - x * sn + D * cs), zw, zh, t, a, c, c2)
# ---------- Bögen und Öffnungen ----------
def bogen_(w, h, n=6): r = w / 2; return [(r, 0)] + [(r * math.cos(PI * i / n), h - r + r * math.sin(PI * i / n)) for i in range(n + 1)] + [(-r, 0)]      # rechts unten → links unten
def reif(k, w, h, b=.07, z=.0, t=.03, n=6, C=(GB, WS), beine=True):
    """Bogenrahmen aus abwechselnd gelben und weißen Ziegeln, um t erhaben"""
    P, O = bogen_(w, h, n), bogen_(w + 2 * b, h + b, n); O[0], O[-1] = (w / 2 + b, 0), (-w / 2 - b, 0); L = len(P)
    for i in range(L - 1):
        if not beine and i in (0, L - 2): continue
        a, b_, o, u = P[i], P[i + 1], O[i], O[i + 1]; k.add([(*a, z + t), (*o, z + t), (*u, z + t), (*b_, z + t), (*o, z), (*u, z), (*a, z), (*b_, z)], [(0, 1, 2, 3), (1, 4, 5, 2), (0, 3, 7, 6)], C[i % len(C)], jit=.03)
def btuer(k, p, w=.34, h=.6, ry=0, c=T, rahmen=True):
    """Bogentür: blau glasiertes Feld, Bogen in Gelb und Weiß, Blatt in Spielerfarbe mit Bronzebeschlag"""
    with k.at(p, ry):
        if rahmen: bx(k, GL, (0, 0, .015), (w + .24, h + .16, .04), ohne=(0, 3)); borte(k, (0, h + .09, .041), w + .24, .07, 0, 'linie')
        z = .036 if rahmen else .004; reif(k, w, h, .06, z, .035); fl(k, c, [(x, y, z + .008) for x, y in bogen_(w, h)]); qd(k, HO2, (0, 0, z + .012), (.018, h * .97)); [qd(k, BRZ, (0, h * u, z + .014), (w * .98, h * .055)) for u in (.16, .5)]; [perle(k, BRZ, (q * w * .16, h * .36, z + .02), .018) for q in (1, -1)]
def fen(k, p, w=.16, h=.26, ry=0, c=T, r=GB):
    """Schmales Fenster mit gelbem Glasurrahmen und Tuch in Spielerfarbe"""
    with k.at(p, ry): qd(k, r, (0, -.03, .004), (w + .07, h + .06)); qd(k, DU, (0, 0, .009), (w, h)); qd(k, HOH, (0, 0, .013), (.02, h)); c and bx(k, c, (0, -.015, .012), (w, h * .42, .012), ohne=(0, 3))
# ---------- Garten ----------
def strauch(k, p, s=1., c=None, blume=True):
    x, y, z = p; k.blob(c or k.pick((GR, GR2, GR2, GR3)), (x, y + .07 * s, z), (.12 * s, .11 * s, .12 * s), 0, .16)
    if blume: a = k.R(0, 6); b = k.pick(BLU); [perle(k, b, (x + math.sin(a + q) * .08 * s, y + .14 * s, z + math.cos(a + q) * .08 * s), .024 * s) for q in (0, 2.4)]
def ranken(k, p, w, l, ry=0, n=5, bl=True, leicht=False):
    """Herabhängende Ranken vor einer Wand: p = Mitte der Oberkante, Strähnen verschieden lang"""
    with k.at(p, ry):
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n; L = l * k.R(.5, 1.05); b = w / n * .62; z = k.R(.03, .06); R_ = [(0, 1., -.02), (.06, 1.1, z), (.5, .95, z + .02), (1, .12, z * .7)]
            V = [(x + q * b * f + k.R(-.02, .02), .05 - (L + .05) * t, zz + (.03 if q == 0 else 0)) for t, f, zz in R_ for q in (-1, 0, 1)]
            
            for j in range(3):
                c = mix(k.pick((GR, GR2, GR4)), GR3, k.R(0, .5))
                if leicht and j == 0: continue
                k.add(V[3 * j:3 * j + 6], [(3, 4, 1, 0), (4, 5, 2, 1)], c, jit=.1)
            if bl and i % 2 == 0: perle(k, BLU[int(k.R(0, 3.9))], (x, -L * .4, z + .025), .026)
def palme(k, p, s=1., n=9, datteln=True):
    """Dattelpalme: geringelter schlanker Stamm, dichte Krone aus gefalteten Wedeln, Dattelbüschel"""
    with k.at(p, k.R(0, 6), s):
        P = [(0, -.02, 0), (.02, .38, .01), (.055, .76, .02), (.11, 1.12, .02)]; schlauch(k, [0x9a7046, 0xa87e50, 0x9a7046], P, [.085, .062, .055, .05], 6, 'v'); [lat(k, [(r, 0), (r * 1.22, .05)], 0x7c5634, 6, (x, y, .01), cap=False) for x, y, r in ((.008, .16, .073), (.022, .4, .06), (.045, .64, .056), (.075, .88, .053))]; C = (.11, 1.12, .02)
        for i in range(n):
            a = i / n * TAU + .2 * (i % 2); hoch = .2 if i % 2 else .06; ca, sa = math.cos(a), math.sin(a); q = lambda t, y, b=0: (C[0] + ca * t - sa * b, C[1] + y, C[2] + sa * t + ca * b); c = mix(GR, GR3, k.R(.1, .8)); w = .085
            V = [q(.02, .02), q(.26, hoch + .1), q(.26, hoch + .04, w), q(.26, hoch + .04, -w), q(.5, hoch + .02), q(.5, hoch - .05, w * .9), q(.5, hoch - .05, -w * .9), q(.7, hoch - .24)]; F = [(0, 1, 2), (0, 3, 1), (1, 4, 5, 2), (3, 6, 4, 1), (4, 7, 5), (6, 7, 4)]; k.add(V, F + [f[::-1] for f in F], c, jit=.05)
        datteln and [k.blob(0xc8742a, (C[0] + math.cos(a) * .1, C[1] - .07, C[2] + math.sin(a) * .1), (.045, .07, .045), 0, .1) for a in (.4, 2.5, 4.6)]
def baum(k, p, s=1., art=0):
    """Gartenbäume: 0 Granatapfel (rund, rote Früchte) · 1 Zypresse · 2 Tamariske (luftig, rosa)"""
    with k.at(p, k.R(0, 6), s):
        if art == 1: stange(k, HO2, (0, -.02, 0), (0, .14, 0), .035, 5); lat(k, [(.06, .1), (.15, .28), (.12, .6), (0, 1.02)], [GR4, mix(GR4, GR, .5), GR], 7, jit=.09)
        else: schlauch(k, HO2, [(0, -.02, 0), (.02, .22, 0), (-.01, .42, .01)], [.045, .036, .025], 5, 'v'); c = (GR, GR2) if art == 0 else (0x7fae6a, 0xd88aa8); [k.blob(c[i % 2], q, d, 0, .14) for i, (q, d) in enumerate((((.02, .5, .02), (.22, .17, .21)), ((-.09, .62, -.05), (.17, .14, .17)), ((.09, .66, .04), (.14, .12, .14))))]; art == 0 and [perle(k, ROT, (math.cos(a) * .19, .5 + y, math.sin(a) * .19), .035) for a, y in ((.5, 0), (2.4, .04), (4.4, -.03), (5.6, .1))]
def gartenbeet(k, p, w, d, h=.09, n=5, baeume=(), hang=(), l=.3, leicht=False):
    """Beet mit Ziegelrand; hang = Seiten mit herabhängenden Ranken (0 vorn, 1 rechts, 2 hinten, 3 links)"""
    with k.at(p):
        bx(k, LZ2, (0, 0, 0), (w, h, d), ohne=(0, 1)); flach(k, LZ3, eck(w, d), h); flach(k, ERD, eck(w - .07, d - .07), h + .006)
        for i in range(n): strauch(k, (-w / 2 + w * (i + .5) / n, h, k.R(-.22, .22) * d), min(1.25, max(.6, d / .3)) * k.R(.8, 1.05), None, i % 2 == 0 and not leicht or i % 4 == 1)
        [(palme if a == 'p' else baum)(k, (x, h, z), s, *(() if a == 'p' else (a,))) for a, x, z, s in baeume]
        for q in hang: L, D = ((w, d), (d, w))[q % 2]; a = q * PI / 2; ranken(k, (math.sin(a) * D / 2, h, math.cos(a) * D / 2), L * .92, l, a, max(2, round(L / (.29 if leicht else .16))), not leicht or q == 0, leicht)
def rinne(k, a, b, w=.2, y=0.):
    """Bewässerungskanal am Boden von a nach b (x, z) mit Ziegelrand"""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); ry = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), ry): [bx(k, LZ2, (0, 0, e * (w / 2 + .03)), (L, .1, .06)) for e in (1, -1)]; qz_(k, WA, (0, .072, 0), (L, w)); qz_(k, WA2, (0, .076, 0), (L * .9, w * .3))
def teich(k, p, w, d, rand=PFL):
    with k.at(p): [bx(k, rand, (0, 0, e * (d / 2 + .05)), (w + .2, .14, .1)) for e in (1, -1)]; [bx(k, rand, (e * (w / 2 + .05), 0, 0), (.1, .14, d)) for e in (1, -1)]; qz_(k, WA, (0, .09, 0), (w, d)); qz_(k, WA2, (w * .1, .095, 0), (w * .45, d * .4))
def fall(k, x, y0, y1, z, w=.2, vor=.05):
    """Wasserfall von y1 hinab nach y0 vor einer Wand bei z"""
    P = [(y1, z - .06), (y1 - .02, z + vor), ((y0 + y1) / 2, z + vor + .035), (y0, z + vor + .02)]
    for (a, u), (b, v) in zip(P, P[1:]): fl(k, WA2, [(x - w / 2, b, v), (x + w / 2, b, v), (x + w / 2, a, u), (x - w / 2, a, u)]); [fl(k, WA3, [(x + q * w - w * .06, b + .006, v + .006), (x + q * w + w * .06, b + .006, v + .006), (x + q * w + w * .06, a + .006, u + .006), (x + q * w - w * .06, a + .006, u + .006)]) for q in (-.22, .16)]
    [fl(k, WA, [(x + e * w / 2, P[j][0], P[j][1]), (x + e * w / 2, P[j + 1][0], P[j + 1][1]), (x + e * w / 2, P[j + 1][0], z), (x + e * w / 2, P[j][0], z)][::-e]) for e in (1, -1) for j in (1, 2)]; [k.blob(WA3, (x + q * w, y0 + .015, z + vor + .04), (w * .26, .04, .06), 0, .2) for q in (-.3, .02, .32)]
# ---------- Haus ----------
def haus(k, p, w, d, h, ry=0, glas=(0,), tuer_=(0,), tw=.34, th=.58, fv=(), fh=(), fr=(), fl_=(), stock=False, fy=None, loew=(), ls=.15, ly=None, zs=.36, zk=(GL, GB), band=T, seiten=(0, 1, 2, 3), tep=None, garten=None, palmen=(), luke=None, ros=True):
    """Lehmziegelhaus: glas = Seiten mit blauer Glasur (0 vorn, 1 rechts, 2 hinten, 3 links), sonst Wandvorlagen; Dachrand in Spielerfarbe, Stufenzinnen, Dach bei h + .1.
    loew = x-Plätze schreitender Löwen vorn · tep = (x, z, b, t) · garten = (x, z, b, t, Bäume, Rankenseiten) · palmen = (x, z, s)"""
    with k.at(p, ry):
        bx(k, LZ2, (0, 0, 0), (w + .05, .14, d + .05), ohne=(0,)); bx(k, LZ, (0, .14, 0), (w, h - .14, d), ohne=(0, 1)); fy = fy or .3; Y = [fy] + ([h * .5 + .16] if stock else [])
        for s, F in enumerate((fv, fr, fh, fl_)):
            L, D = ((w, d), (d, w))[s % 2]
            with k.at((0, 0, 0), s * PI / 2):
                with k.at((0, 0, D / 2)):
                    if s in glas: kacheln(k, (0, .14, .012), L + .024, h - .14); borte(k, (0, .14, .018), L + .03, .05, 0, 'linie'); ros and borte(k, (0, h - .17, .02), L + .035, .14); stock and borte(k, (0, h * .5 - .02, .02), L + .035, .1, 0, 'zack')
                    else:
                        n = max(2, round(L / .42)); X = [-L / 2 + .05 + (L - .1) * i / n for i in range(n + 1)]; [bx(k, LZ3, (x, .14, .018), (.12, h - .26, .045), ohne=(0, 3)) for x in X if all(abs(x - f) > .19 for f in F) and not (s == 0 and any(abs(x - t) < tw / 2 + .22 for t in tuer_))]; bx(k, GL, (0, h - .12, .03), (L + .06, .12, .07), ohne=(0, 1, 3)); qd(k, GB, (0, h - .12, .068), (L + .06, .025))
                    [fen(k, (x, y, .02 if s in glas else 0), h=.26 if h > .8 else .2) for x in F for y in Y]
                    if s == 0: [btuer(k, (x, 0, .02), tw, th) for x in tuer_]; stock and [fen(k, (x, Y[1], .02)) for x in tuer_]; [loewe(k, (x, ly or .52, .024), ls, 0, x > 0) for x in loew]
        bx(k, band, (0, h, 0), (w + .09, .1, d + .09), ohne=(1,)); y = h + .1; flach(k, DA, eck(w + .09, d + .09), y); kranz(k, w + .09, d + .09, y, zs, seiten=seiten, c=zk[0], c2=zk[1])
        if tep: x, z, tw_, td, *c = tep; teppich(k, (x, y, z), tw_, td, 0, *(c or [T]))
        if garten: x, z, a, b, bm, ha = garten; gartenbeet(k, (x, y, z), a, b, .1, max(2, round(a / .28)), bm, ha, .34)
        for x, z, s in palmen: kuebel_(k, (x, y, z), s)
        if luke: x, z, r = luke; dachluke(k, (x, y, z), r)
def kuebel_(k, p, s=.6):
    """Palme im glasierten Kübel"""
    bx(k, GL, p, (.26, .16, .26)); bx(k, GB, (p[0], p[1] + .16, p[2]), (.29, .035, .29), ohne=()); palme(k, (p[0], p[1] + .18, p[2]), s, 8, False)
def teppich(k, p, w, d, ry=0, c=T):
    """Teppich mit Rautenreihe und Fransen"""
    with k.at(p, ry): c2 = WS if c == T else T; bx(k, c, (0, 0, 0), (w, .02, d)); [qz_(k, GB, (0, .023, e * d * .4), (w, d * .07)) for e in (1, -1)]; n = max(1, round(w / .26)); [flach(k, c2, [(-w / 2 + w * (i + .5) / n + a * w / n * .36, b * d * .22) for a, b in ((1, 0), (0, 1), (-1, 0), (0, -1))], .023) for i in range(n)]; [fl(k, WS, [(-w / 2, .014, e * d / 2), (w / 2, .014, e * d / 2), (w / 2, .006, e * (d / 2 + .05)), (-w / 2, .006, e * (d / 2 + .05))][::e]) for e in (1, -1)]
def dachluke(k, p, ry=0):
    with k.at(p, ry): bx(k, HO, (0, 0, 0), (.32, .06, .3)); qz_(k, DU, (0, .063, 0), (.22, .2)); [k.beam(HOH, (q * .07, .05, .05), (q * .07, .34, -.04), .028, .028, 0) for q in (1, -1)]; [k.beam(HOH, (-.07, y, .05 - (y - .05) * .3), (.07, y, .05 - (y - .05) * .3), .02, .02, 0) for y in (.14, .25)]
def leiter(k, a, b, n=5, w=.2):
    a, b = V3(a), V3(b); d = b - a; q = V3((d.z, 0, -d.x)); q = (q.normalized() if q.length > 1e-3 else V3((1, 0, 0))) * w / 2; [k.beam(HO, a + q * e, b + q * e, .035, .035, 0) for e in (1, -1)]; [k.beam(HOH, a + d * (i + .6) / (n + .4) - q, a + d * (i + .6) / (n + .4) + q, .024, .024, 0) for i in range(n)]
def markise(k, p, w, d, h, ry=0, n=5, drop=.14, c2=WS):
    """Sonnendach auf Palmholzpfosten, hinten h, vorn h − drop"""
    with k.at(p, ry): [stange(k, HO, (q * (w / 2 - .05), 0, z), (q * (w / 2 - .05), y, z), .032, 5) for q in (1, -1) for z, y in ((-d / 2 + .05, h), (d / 2 - .05, h - drop * .92))]; [k.beam(HO2, (-w / 2, y, z), (w / 2, y, z), .045, .045, 0) for z, y in ((-d / 2 + .05, h - .02), (d / 2 - .05, h - drop * .92 - .02))]; awn(k, (0, h + .03, -d / 2), w + .06, d, drop, n, T, c2)
def turm(k, p, w, h, ry=0, d=None, glas=(0, 1, 2, 3), tuer_=None, fe=(0, 2), loew=True, zs=.3, zb=.18, breite=False, sockel=.16):
    """Torturm: ringsum blau glasiert, Löwe und Rosettenbänder, vorkragender Zinnenkranz; Standfläche bei h + .12"""
    d = d or w
    with k.at(p, ry):
        bx(k, LZ2, (0, 0, 0), (w + .08, sockel, d + .08)); bx(k, LZ if len(glas) < 4 else GL2, (0, sockel, 0), (w, h - sockel, d), ohne=(0, 1))
        for q in range(4):
            L, E = ((w, d), (d, w))[q % 2]; H = h - sockel
            with k.at((0, 0, 0), q * PI / 2):
                with k.at((0, 0, E / 2)):
                    if q in glas:
                        kacheln(k, (0, sockel, .012), L + .024, H); borte(k, (0, sockel, .018), L + .03, .05, 0, 'linie'); borte(k, (0, h - .2, .02), L + .035, .15); H > 1.1 and borte(k, (0, sockel + H * .42, .02), L + .035, .11, 0, 'zack')
                        if loew and L > .55: loewe(k, (0, sockel + H * (.25 if H > 1.1 else .4), .026), min(.17, L * .19), 0, q in (1, 2))
                    else: [bx(k, LZ3, (x, sockel, .018), (.13, H - .1, .045), ohne=(0, 3)) for x in (-L / 2 + .07, 0, L / 2 - .07) if q not in fe or x]; bx(k, GL, (0, h - .12, .03), (L + .06, .12, .07), ohne=(0, 1, 3)); qd(k, GB, (0, h - .12, .068), (L + .06, .025))
                    q in fe and fen(k, (0, sockel + H * .6, .022), .14, .24)
        bx(k, T, (0, h, 0), (w + .14, .12, d + .14), ohne=(1,)); flach(k, DA, eck(w + .14, d + .14), h + .12); kranz(k, w + .14, d + .14, h + .12, zs, zb, .22); tuer_ and btuer(k, (0, 0, d / 2 + .02), *tuer_)
def torbau(k, w, h, W, H, d, n=8, seiten=True):
    """Freistehender blauer Torblock mit durchgehendem Rundbogen, Mitte unten im Ursprung"""
    A = bogen_(w, h, n)[1:-1]; z = d / 2; r = (W - w) / 2
    for e in (0, PI):
        with k.at((0, 0, 0), e):
            [kacheln(k, (q * (w / 2 + r / 2), 0, z), r, H, 0, .3, .17) for q in (1, -1)]
            for a, b in zip(A, A[1:]): fl(k, tint(GL, k.R(.94, 1.06)), [(b[0], b[1], z), (a[0], a[1], z), (a[0], H, z), (b[0], H, z)])
            reif(k, w, h, .1, z, .03, n)
    P = bogen_(w, h, n)
    for i, (a, b) in enumerate(zip(P, P[1:])): fl(k, (LZ, LZ2)[i % 2], [(*a, z), (*b, z), (*b, -z), (*a, -z)])
    if seiten: [kacheln(k, (q * W / 2, 0, 0), d, H, q * PI / 2) for q in (1, -1)]
def arkade(k, p, w, h, n, ry=0, tief=.3, c=LZ, bw=.72, hb=.8, glas=True, dunkel=0x4a3626, rf=True):
    """Bogenreihe in einer Terrassenwand: n Bögen, tief eingelassen; Zwickel blau glasiert"""
    with k.at(p, ry):
        b = w / n; q = b * bw; hh = h * hb; m = 6; A = bogen_(q, hh, m)
        for i in range(n):
            x = -w / 2 + b * (i + .5); r = (b - q) / 2; y0 = hh - q / 2
            for e in (1, -1): fl(k, tint(c, k.R(.95, 1.04)), [(x + e * q / 2, 0, 0), (x + e * (q / 2 + r), 0, 0), (x + e * (q / 2 + r), y0, 0), (x + e * q / 2, y0, 0)][::e]); fl(k, GL if glas else c, [(x + e * q / 2, y0, 0), (x + e * (q / 2 + r), y0, 0), (x + e * (q / 2 + r), h, 0), (x + e * q / 2, h, 0)][::e])
            for a, b_ in zip(A[1:-1], A[2:-1]): fl(k, tint(GL if glas else c, k.R(.94, 1.06)), [(x + b_[0], b_[1], 0), (x + a[0], a[1], 0), (x + a[0], h, 0), (x + b_[0], h, 0)])
            with k.at((x, 0, 0)):
                rf and reif(k, q, hh, min(.06, r * .8), .0, .025, m, beine=False); fl(k, dunkel, [(u, v, -tief) for u, v in A]); [fl(k, tint(LZ2, .85), [(*a, 0), (*b_, 0), (*b_, -tief), (*a, -tief)]) for a, b_ in zip(A, A[1:])]
def treppe(k, p, w, n, d, h, ry=0, c=PFL, wange=True):
    stu(k, p, w, n, d, h, c, ry)
    if wange:
        with k.at(p, ry): [k.add([(q * (w / 2 + e), y, z) for e in (0, .1) for y, z in ((0, n * d + .02), (h + .07, n * d + .02), (n * h + .07, 0), (0, 0))], [f[::-q] for f in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6))], GL, jit=.04) for q in (1, -1)]
def absatz(k, p, w, d, h, b=.08, glas=(), c=LZ, vorl=True, ry=0, rand=T):
    """Stufe eines Tempelturms: leicht geböscht, Wandvorlagen, oben Rand in Spielerfarbe"""
    with k.at(p, ry):
        stumpf(k, c, (0, 0, 0), w + 2 * b, d + 2 * b, w, d, h, jit=.04); t = math.atan2(b, h)
        for q in range(4):
            L, D = ((w, d), (d, w))[q % 2]
            with k.at((0, 0, 0), q * PI / 2):
                with k.at((0, 0, D / 2 + b), 0, 1, -t):
                    if q in glas: kacheln(k, (0, 0, .012), L + b * .9, h / math.cos(t)); borte(k, (0, h * .62, .018), L + b * .5, min(.15, h * .24))
                    elif vorl: n = max(2, round(L / .42)); [bx(k, LZ3, (-L / 2 + .05 + (L - .1) * i / n, 0, .018), (.13, h, .05), ohne=(0, 3)) for i in range(n + 1)]
        bx(k, rand, (0, h - .02, 0), (w + .07, .09, d + .07), ohne=(1,)); flach(k, DA, eck(w + .07, d + .07), h + .07)
# ---------- Kleinteile ----------
def krug(k, p, s=1., c=TON, fill=None):
    """Hoher Vorratskrug mit spitzem Fuß im Ring"""
    lat(k, [(.075, 0), (.085, .05)], LZ2, 7, p, cap=False, s=s); lat(k, [(.05, .03), (.105, .16), (.1, .27), (.05, .34), (.062, .38)], [c, tint(c, 1.12), c, tint(c, 1.1)], 7, p, k.R(), fill or DU, s=s)
def tafeln(k, p, ry=0, s=1.):
    """Regal voller Tontafeln"""
    with k.at(p, ry, s): [bx(k, HO, (q * .36, 0, 0), (.05, .66, .22)) for q in (1, -1)]; [bx(k, HOH, (0, y, 0), (.7, .035, .208), ohne=()) for y in (.05, .27, .49)]; bx(k, T, (0, .66, 0), (.84, .05, .28), ohne=()); [bx(k, (TON, LZ2, tint(TON, 1.25), LZ3)[(i + j) % 4], (-.26 + i * .13, y, .02), (.09, .13, .05), (-.12, 0, 0)) for i in range(5) for j, y in enumerate((.09, .31, .53))]
def ziegel(k, p, nx=3, ny=3, nz=2, ry=0, C=(GL, GL3, GL2), s=1.):
    """Stapel glasierter Ziegel im Verband"""
    with k.at(p, ry, s): [bx(k, C[(i + j + l) % len(C)], ((i - (nx - 1) / 2) * .17 + (.03 if j % 2 else 0), j * .08, (l - (nz - 1) / 2) * .13), (.155, .072, .115)) for i in range(nx) for j in range(ny) for l in range(nz) if j < ny - 1 or i < nx - 1]
def brennofen(k, p, ry=0, s=1.):
    """Ziegelofen: gewölbter Lehmbau mit glühendem Schürloch"""
    with k.at(p, ry, s): lat(k, [(.42, 0), (.44, .3), (.34, .6), (.17, .76), (.15, .92)], [LZ2, LZ, LZ, PECH], 10, cap=DU); bx(k, LZ2, (0, 0, .4), (.36, .36, .14)); fl(k, EMBER, [(x, y + .02, .474) for x, y in bogen_(.2, .25)], 'g'); k.mark('fire', (0, .14, .5)); k.mark('smoke', (0, .95, 0))
def schaduf(k, p, ry=0, s=1.):
    """Schöpfwerk: langer Hebel auf Lehmpfeiler, hinten Lehmgewicht, vorn Eimer am Seil"""
    with k.at(p, ry, s): [lat(k, [(.09, 0), (.065, .7)], LZ2, 6, (q * .14, 0, 0)) for q in (1, -1)]; stange(k, HO2, (-.2, .72, 0), (.2, .72, 0), .028, 5, anfang=True, ende=True); a, b = (0, .52, -.62), (0, 1.12, .95); stange(k, HOH, a, b, .032, 5, .6, ende=True); k.blob(LZ2, a, (.12, .11, .12), 0, .08); k.rod(ROPE, b, (0, .34, .93), .01, 3); lat(k, [(.05, .18), (.085, .34)], TON, 7, (0, 0, .93), cap=WA); stange(k, T, (0, .74, .06), (0, .9, .4), .043, 5, m='t')
def quffa(k, p, s=1., ry=0, last=None, w=False):
    """Rundes Korbboot aus Schilf und Pech"""
    with k.at(p, ry, s):
        lat(k, [(.26, 0), (.42, .1), (.46, .22), (.42, .3)], [PECH, SCH2, T], 12, cap=False); lat(k, [(.42, .3), (.385, .3), (.39, .1)], [T, SCH2], 12, cap=False); flach(k, SCH, [(.39 * math.cos(i * TAU / 12), .39 * math.sin(i * TAU / 12)) for i in range(12)], .1); [lat(k, [(.445 + q, y), (.45 + q, y + .02)], SCH3, 12, cap=False) for y, q in ((.13, 0.),)]
        if last == 'krug': [krug(k, (x, .1, z), .8, c) for x, z, c in ((-.13, 0, TON), (.12, .1, LZ2), (.08, -.14, TON))]
        elif last == 'korn': k.blob(0xe2c060, (0, .14, 0), (.27, .16, .27), 0, .08)
        elif last == 'ziegel': ziegel(k, (0, .1, 0), 3, 3, 2, .4, s=.8)
def esel(k, p, ry=0, s=1., last=True):
    """Packesel"""
    c = 0x8f8276
    with k.at(p, ry, s):
        [stange(k, 0x74685e, (x, 0, z), (x, .24, z), .028, 4, 1.2) for x in (.06, -.06) for z in (.13, -.14)]; k.blob(c, (0, .32, 0), (.1, .1, .23), 0, .04); stange(k, c, (0, .34, .15), (0, .5, .27), .06, 5, .75); stange(k, c, (0, .52, .24), (0, .43, .42), .05, 5, .65, anfang=True, ende=True); [k.cone(c, (q * .035, .53, .24), .02, .13, 3, (-.2, 0, -q * .25)) for q in (1, -1)]
        if last: bx(k, T, (0, .4, -.02), (.2, .035, .22)); [lat(k, [(.07, 0), (.1, .1), (.09, .2)], SCH2, 6, (q * .15, .2, -.02), cap=k.pick((0xe2c060, ROT, GR3))) for q in (1, -1)]
def rind(k, p, ry=0, s=1., c=0xb98a5a):
    """Zugrind mit weit geschwungenen Hörnern"""
    with k.at(p, ry, s): [stange(k, tint(c, .8), (x, 0, z), (x, .24, z), .032, 4, 1.3) for x in (.08, -.08) for z in (.17, -.18)]; k.blob(c, (0, .36, 0), (.14, .14, .29), 0, .04); stange(k, c, (0, .4, .2), (0, .42, .36), .09, 6, .75); stange(k, c, (0, .45, .33), (0, .34, .48), .065, 5, .7, anfang=True, ende=True); [schlauch(k, WS, [(q * .04, .49, .34), (q * .15, .53, .35), (q * .18, .63, .38)], [.02, .017, .004], 4, 'v') for q in (1, -1)]; stange(k, tint(c, .7), (0, .42, -.27), (0, .16, -.33), .014, 3, 1.5)
def dattelkorb(k, p, s=1.): korb(k, p, s, 0x9a4a22, SCH2)
def banner63(k, p, h=1.6, ry=0, art='stern', w=.42, l=.62):
    """Standarte: hängendes Tuch mit gelbem Saum, Stern oder Löwe auf beiden Seiten"""
    with k.at(p, ry):
        stange(k, HO, (0, 0, 0), (0, h, 0), .03, 6, .8); k.ball(GB, (0, h + .04, 0), .05, 0); stange(k, HO2, (-w / 2 - .05, h - .08, .035), (w / 2 + .05, h - .08, .035), .02, 5, anfang=True, ende=True); two_(k, T, [(-w / 2, h - .08 - l, .06), (0, h - .02 - l, .06), (w / 2, h - .08 - l, .06), (w / 2, h - .08, .04), (-w / 2, h - .08, .04)])
        for e in (1, -1):
            z = .05 + e * .014; [fl(k, GB, [(-w / 2, y, z - e * .004), (w / 2, y, z - e * .004), (w / 2, y + .035, z - e * .004), (-w / 2, y + .035, z - e * .004)][::e]) for y in (h - .13,)]
            stern(k, (0, h - .1 - l * .5, z), w * .36, WS, 0 if e > 0 else PI, GB) if art == 'stern' else loewe(k, (0, h - .1 - l * .5, z), w * .3, 0 if e > 0 else PI, False, WS, GB, WS)
def fahne(k, p, h=1.5): mast(k, p, h, .6, .42)
def lt(k, p, ry=0, c=T, art='helm', s=1., haut=HAUT):
    """Zierfigur: helm = Kegelhelm mit Bart · hut = hoher Zylinderhut · band = Stirnband · frau = langer Schleier · tuch = Wickeltuch"""
    with k.at(p, ry, s):
        g = GL if c != GL else WS; lat(k, [(.092, 0), (.094, .04), (.078, .2), (.058, .34)], [GB, c, c], 6, cap=False); lat(k, [(.081, .19), (.078, .215)], g, 6, cap=False); k.ball(haut, (0, .4, 0), .056, 0); [stange(k, c, (q * .06, .32, 0), (q * .1, .2, .03), .026, 4, .8, m=mt(c), ende=True) for q in (1, -1)]
        art not in ('frau',) and kiste(k, 0x231915, (0, .315, .048), (.06, .085, .03), ohne=(1,)); haar = lambda: k.ball(0x231915, (0, .41, -.02), (.062, .056, .055), 0, 0, (0, 0, 0))
        if art == 'helm': lat(k, [(.064, .415), (.052, .48), (0, .56)], [T, BRZ], 7)
        elif art == 'hut': lat(k, [(.058, .42), (.062, .55)], T if c != T else GL, 7, cap=GB)
        elif art == 'band': haar(); lat(k, [(.064, .425), (.063, .45)], GB, 7, cap=False)
        elif art == 'frau': haar(); d = T if c != T else WS; two_(k, d, [(-.045, .465, .01), (.045, .465, .01), (.08, .13, -.1), (-.08, .13, -.1)]); lat(k, [(.064, .43), (.062, .455)], GB, 7, cap=False)
        else: lat(k, [(.068, .42), (.07, .46), (0, .49)], WS if c != WS else T, 7)
def saeule(k, p, h=.9, r=.055, c=T):
    """Palmsäule: Fuß, Schaft unten in Farbe, oben Blattkapitell"""
    lat(k, [(r * 1.8, 0), (r * 1.7, .07), (r * 1.1, .07), (r, h * .5)], [LZ2, PFL, c], 7, p, cap=False); lat(k, [(r, h * .5), (r * .9, h - .16), (r * 2.1, h - .03), (r * 1.6, h)], [HOH, GR2, GB], 7, p, cap=False)
def laube(k, p, w, d, h, n=4, ry=0, tep=True, gruen=False):
    """Offene Halle: Säulen vorn, Rückwand mit Glasurband, Flachdach mit Zinnen oder Garten"""
    with k.at(p, ry):
        bx(k, PFL, (0, 0, 0), (w + .06, .07, d + .06)); bx(k, LZ, (0, .07, -d / 2 + .06), (w, h - .07, .12), ohne=(0, 1)); kacheln(k, (0, .3, -d / 2 + .125), w - .02, h - .34, 0, .4, .2); borte(k, (0, .3, -d / 2 + .13), w - .02, .05, 0, 'linie'); m = max(2, round(w / .5)); [bx(k, LZ3, (-w / 2 + .07 + (w - .14) * i / m, .07, -d / 2 - .02), (.13, h - .1, .04), ohne=(0, 2)) for i in range(m + 1)]; [fen(k, (-w / 2 + .07 + (w - .14) * (i + .5) / m, .36, -d / 2), .14, .22, PI) for i in range(m) if m < 4 or i % 2 == 0]
        [saeule(k, (-w / 2 + .1 + (w - .2) * i / (n - 1), .07, d / 2 - .1), h - .07) for i in range(n)]; bx(k, HO2, (0, h - .01, d / 2 - .1), (w + .04, .08, .13), ohne=()); m = max(3, round(w / .34)); [bx(k, HO, (-w / 2 + w * (i + .5) / m, h + .06, 0), (.06, .06, d + .12), ohne=()) for i in range(m)]; bx(k, T, (0, h + .12, 0), (w + .1, .09, d + .1), ohne=(1,)); y = h + .21; flach(k, DA, eck(w + .1, d + .1), y); kranz(k, w + .1, d + .1, y, .36, .18, .17)
        if gruen: gartenbeet(k, (0, y, 0), w * .7, d * .5, .09, max(3, round(w / .4)))
        elif tep: teppich(k, (0, y, 0), w * .5, d * .42)
def schilfhaus(k, p, w=1.4, l=1.8, h=1.1, ry=0, n=5, tuer_=True):
    """Schilfhaus der Marschen: gebogene Bündel als Rippen, Matten dazwischen, Gitter am Giebel; First entlang z, Tür nach +z"""
    with k.at(p, ry):
        m = 8; A = [(w / 2 * math.cos(PI * i / m), h * math.sin(PI * i / m) ** .75) for i in range(m + 1)]
        for j in range(n - 1):
            z0, z1 = -l / 2 + l * j / (n - 1), -l / 2 + l * (j + 1) / (n - 1)
            for i, (a, b) in enumerate(zip(A, A[1:])): c = T if i in (2, 5) else tint((SCH, SCH3)[(i + j) % 2], k.R(.95, 1.04)); k.add([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], [(0, 1, 2, 3)], c, mt(c), jit=.03)
        for j in range(n): z = -l / 2 + l * j / (n - 1); schlauch(k, SCH2, [(x * 1.03, y * 1.02, z) for x, y in A], [.07] + [.055] * (m - 1) + [.07], 5, 'v')
        for e in (1, -1):
            z = e * (l / 2 - .03); fl(k, SCH3, [(x, y, z) for x, y in A][::e]); [bx(k, SCH2, (x, 0, z + e * .02), (.045, h * (1 - (2 * x / w) ** 2) ** .42 - .02, .03), ohne=(0,)) for x in ([-w * .33, w * .33] if e > 0 and tuer_ else [-w * .33, -w * .11, w * .11, w * .33])]; bx(k, SCH2, (0, h * .62, z + e * .02), (w * .78, .045, .035), ohne=())
            if e > 0 and tuer_: qd(k, DU, (0, 0, z + .014), (w * .36, h * .56)); two_(k, T, [(-w * .18, h * .2, z + .03), (0, h * .13, z + .05), (0, h * .56, z + .03), (-w * .18, h * .56, z + .03)])
            else: e < 0 and qd_b(k, z - .012, w * .2, h * .3, h * .3)
def qd_b(k, z, w, h, y): fl(k, DU, [(w / 2, y, z), (-w / 2, y, z), (-w / 2, y + h, z), (w / 2, y + h, z)])
def mauer(k, a, b, h=1.05, t=.3, y=0., glas=(0,), loew=0):
    """Stadtmauer von a nach b (x, z): glasierte Schauseite, Farbband, Stufenzinnen auf beiden Kanten; glas 0 = Seite nach +z der Laufrichtung"""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); ry = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), ry):
        bx(k, LZ2, (0, 0, 0), (L, .14, t + .06), ohne=(0, 4, 5)); bx(k, LZ, (0, .14, 0), (L, h - .14, t), ohne=(0, 1))
        for q, e in ((0, 0), (1, PI)):
            with k.at((0, 0, 0), e):
                with k.at((0, 0, t / 2)):
                    if q in glas: kacheln(k, (0, .14, .012), L, h - .14); borte(k, (0, .14, .018), L, .05, 0, 'linie'); borte(k, (0, h - .15, .02), L, .13); [loewe(k, (-L / 2 + L * (i + .5) / loew, .14 + (h - .3) * .47, .025), min(.16, h * .15)) for i in range(loew)]
                    else: n = max(1, round(L / .42)); [bx(k, LZ3, (-L / 2 + L * (i + .5) / n, .14, .018), (.13, h - .2, .045), ohne=(0, 3)) for i in range(n)]; qd(k, GL, (0, h - .1, .01), (L, .09))
        bx(k, T, (0, h, 0), (L, .08, t + .05), ohne=(1,)); flach(k, DA, eck(L, t + .05), h + .08); n = max(1, round(L / .33)); [zinne(k, ((i + .5) / n * L - L / 2, h + .08, t / 2 - .02), .18, .18, .08) for i in range(n)]
def zaun(k, P, h=.3):
    """Niedrige Lehmziegelmauer mit heller Krone entlang P [(x, z), …]"""
    for i, (a, b) in enumerate(zip(P, P[1:])): L = math.hypot(b[0] - a[0], b[1] - a[1]); k.st.append(k.st[-1] @ Matrix.Translation(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2)) @ Matrix.Rotation(-math.atan2(b[1] - a[1], b[0] - a[0]), 4, 'Y')); bx(k, LZ, (0, 0, 0), (L + .12, h + .012 * (i % 2), .13), ohne=(0, 1)); bx(k, LZ3, (0, h + .012 * (i % 2), 0), (L + .15, .045, .17), ohne=()); k.st.pop()
def karren(k, p, ry=0, s=1., last='korn'):
    """Zweirädriger Lastkarren mit Scheibenrädern"""
    with k.at(p, ry, s):
        bx(k, HO, (0, .25, 0), (.5, .05, .7), ohne=()); [bx(k, HOH, (q * .25, .3, 0), (.035, .15, .7), ohne=(0,)) for q in (1, -1)]; [bx(k, HOH, (0, .3, e * .35), (.46, .15, .035), ohne=(0,)) for e in (1, -1)]; [k.beam(HO2, (q * .12, .27, .3), (q * .1, .05, .95), .04, .04, 0) for q in (1, -1)]; k.rod(HO2, (-.36, .23, 0), (.36, .23, 0), .025, 4)
        for q in (1, -1): lat(k, [(0, -.03), (.23, -.03), (.23, .03), (0, .03)], [HO, HO2, HO], 10, (q * .32, .23, 0), rz=PI / 2, cap=False)
        if last == 'korn': k.blob(0xe2c060, (0, .36, 0), (.21, .16, .3), 0, .08); bx(k, T, (0, .3, .0), (.47, .22, .1))
        elif last == 'ziegel': ziegel(k, (0, .3, 0), 2, 3, 4, s=1.05)
        elif last == 'kruege': [krug(k, (x, .3, z), .75, c) for x, z, c in ((-.11, -.2, TON), (.11, -.05, LZ2), (-.1, .14, TON))]
def platz(k, p, w, d): pfl(k, p, w, d, PFL, PFL2, .4)
def wegplatz(k, p, w, d): sand(k, p, w, d, WEG)
def sternbild(k, p, w=.7, h=.9, ry=0):
    """Himmelstafel: blaue Glasur mit gelben Sternen und Mondsichel, auf Holzgestell"""
    with k.at(p, ry): [k.beam(HO, (q * w * .42, 0, .06), (q * w * .34, h + .3, -.08), .045, .045, 0) for q in (1, -1)]; k.beam(HO, (0, 0, -.42), (0, h + .1, -.08), .04, .04, 0); k.st.append(k.st[-1] @ Matrix.Translation((0, .25, .055)) @ Matrix.Rotation(-.1, 4, 'X')); bx(k, GB, (0, 0, 0), (w + .08, h, .05), ohne=()); qd(k, GL2, (0, .04, .03), (w, h - .08)); [stern(k, (x * w, y * h, .036), r, GB, 0, None) for x, y, r in ((-.28, .72, .07), (.12, .8, .05), (-.05, .5, .1), (.3, .55, .05), (-.3, .3, .05), (.05, .22, .06), (.32, .25, .07))]; k.st.pop()
def visier(k, p, ry=0, s=1.):
    """Visierrohr auf Dreibein mit Gradbogen"""
    with k.at(p, ry, s): [k.beam(HO, (math.sin(a) * .24, 0, math.cos(a) * .24), (0, .56, 0), .035, .035, 0) for a in (0, 2.1, 4.2)]; stange(k, BRZ, (0, .5, -.3), (0, .82, .42), .05, 7, 1.15, anfang=True, ende=True); stange(k, T, (0, .575, -.13), (0, .665, .07), .062, 7, 1.05, m='t', anfang=True, ende=True); lat(k, [(.26, -.012), (.26, .012)], GB, 12, (.06, .58, 0), rz=PI / 2, cap=GB)
# ====================================================================== Haupthäuser
def hall_0_63(k):                                                       # Dorf am Kanal: Haus des Vorstehers mit blauer Schauseite und Dachgarten, Schilfhaus, Schöpfwerk, Palmenhain
    bod(k, 5.85, 5.85, GND); wegplatz(k, (0, 0, .85), 1.7, 3.0)
    haus(k, (.1, 0, -1.5), 3.0, 1.5, 1.3, 0, (0,), (0,), .46, .78, (-1.0, 1.0), (-.95, 0, .95), (0,), (0,), loew=(-.58, .58), ls=.13, ly=.6, tep=(.95, .1, .85, .8), garten=(-.62, -.05, 1.4, .8, ((0, -.35, 0, .75), (1, .4, 0, .62)), (0, 3)))
    schilfhaus(k, (-2.0, 0, .55), 1.25, 1.7, 1.05, PI / 2); markise(k, (2.0, 0, -.1), 1.2, 1.05, .84, -PI / 2); krug(k, (2.2, 0, -.35)); krug(k, (2.25, 0, .1), .9, LZ2); dattelkorb(k, (1.85, 0, .2), 1.1)
    rinne(k, (.95, 1.75), (2.75, 1.75), .24); schaduf(k, (2.2, 0, 1.0), .12, .85); [gartenbeet(k, (1.55 + i * .62, 0, 2.28), .5, .5, .08, 2) for i in range(2)]
    for P in (((-2.7, 1.6), (-2.7, 2.6), (-.75, 2.6)), ((.75, 2.6), (1.2, 2.6))): zaun(k, P, .3)
    [(bx(k, GL, (q * .8, 0, 2.6), (.3, .8, .3)), borte(k, (q * .8, .6, 2.756), .3, .13), zinne(k, (q * .8, .8, 2.6), .24, .2, .24)) for q in (1, -1)]
    [palme(k, p, s) for p, s in (((-2.35, 0, -1.6), 1.45), ((2.4, 0, -1.9), 1.35), ((-1.75, 0, 2.15), 1.05))]; brennofen(k, (-1.0, 0, 1.75), .5, .62)
    lt(k, (-.35, 0, .1), .3, T, 'helm'); lt(k, (.5, 0, 1.3), -.8, WS, 'frau', 1, HAUT3); lt(k, (.4, 0, 0), 1., GB, 'band', 1, HAUT2); banner63(k, (-.72, 0, -.45), 1.75); banner63(k, (.92, 0, -.45), 1.75, 0, 'loewe'); k.mark('spots', (0, 0, 2.1), PI)
def hall_1_63(k):                                                       # Stadt: zweistöckiger Palast mit blauer Front, zwei Flügel um den Hof, kleiner Stufenturm, Wasserbecken
    bod(k, 5.88, 5.88, GND); platz(k, (0, 0, .95), 2.3, 3.2)
    haus(k, (.45, 0, -1.7), 3.5, 1.55, 1.95, 0, (0,), (0,), .56, .95, (-1.25, 1.25), (-1.1, 0, 1.1), (0,), (), stock=True, loew=(-.72, .72), ls=.17, ly=.62, garten=(.75, 0, 1.5, .85, ((0, -.4, 0, .85), (2, .4, 0, .8)), (0, 1)), tep=(-.85, .1, 1.1, .75))
    with k.at((-2.05, 0, -1.85)): absatz(k, (0, 0, 0), 1.35, 1.6, .95, .07); absatz(k, (0, 1.02, 0), .98, 1.15, .72, .05, (0, 1, 2, 3)); absatz(k, (0, 1.81, 0), .62, .72, .55, .03); [kuebel_(k, (0, 2.43, 0), .55)]; btuer(k, (0, 0, .86), .36, .6)
    for q in (1, -1): haus(k, (q * 2.05, 0, .65), 2.15, 1.2, 1.08, -q * PI / 2, (0,), (0,), .38, .64, (-.7, .7), (-.6, .6), (0,), (0,), garten=(.35, 0, 1.0, .6, ((q > 0, .1, 0, .7),), (0, 2)), tep=(-.62, 0, .6, .6))
    teich(k, (0, 0, 1.15), .85, .85); [gartenbeet(k, (q * 1.75, 0, 2.35), 1.3, .42, .09, 4) for q in (1, -1)]; [palme(k, (q * 2.4, 0, 2.3), 1.15) for q in (1, -1)]
    lt(k, (-.35, 0, .2), .4, T, 'helm'); lt(k, (-.75, 0, 1.75), 1.4, WS, 'frau', 1, HAUT3); lt(k, (.78, 0, .9), -.4, GB, 'hut', 1, HAUT2); [banner63(k, (q * .9, 0, 2.6), 1.8, 0, a) for q, a in ((1, 'stern'), (-1, 'loewe'))]; k.mark('spots', (0, 0, 2.3), PI)
def hall_2_63(k):                                                       # Babylon: großer Stufenturm mit Freitreppe und Seitenrampen, davor das blaue Tor mit der Prozessionsstraße, zwei Palastflügel mit Dachgärten
    bod(k, 5.9, 5.9, GND); platz(k, (0, 0, .85), 1.5, 4.0)
    with k.at((0, 0, -1.3)):
        absatz(k, (0, 0, 0), 4.1, 2.75, .85, .12); absatz(k, (0, .92, -.12), 3.05, 2.0, .8, .09, (0, 1, 2, 3)); absatz(k, (0, 1.79, -.2), 2.15, 1.42, .7, .07); absatz(k, (0, 2.56, -.24), 1.4, .98, .55, .05, (0, 1, 2, 3), rand=T)
        with k.at((0, 3.18, -.24)): bx(k, GL2, (0, 0, 0), (.86, .62, .62), ohne=(0, 1)); [(kacheln(k, (math.sin(a) * u, 0, math.cos(a) * u), L, .62, a, .3, .155), borte(k, (math.sin(a) * (u + .005), .47, math.cos(a) * (u + .005)), L + .01, .13, a)) for a, u, L in ((0, .315, .87), (PI / 2, .435, .63), (PI, .315, .87), (-PI / 2, .435, .63))]; [fen(k, (q * .3, .16, .32), .1, .2) for q in (1, -1)]; btuer(k, (0, 0, .325), .24, .4); bx(k, T, (0, .62, 0), (.96, .09, .72), ohne=(1,)); flach(k, DA, eck(.96, .72), .71); kranz(k, .96, .72, .71, .22, .15, .15)
        treppe(k, (0, 0, 1.43), .8, 8, .125, .115); treppe(k, (0, .92, .9), .6, 6, .09, .145); treppe(k, (0, 1.79, .52), .44, 5, .07, .154)
        for q in (1, -1):                                               # Seitenrampen an der Schauseite
            with k.at((q * 1.28, 0, 1.52)): k.add([(q * .8, 0, .19), (q * .8, 0, -.14), (-q * .72, 0, .19), (-q * .72, 0, -.14), (-q * .72, .86, .19), (-q * .72, .86, -.14)], [f[::q] for f in ((0, 1, 5, 4), (2, 4, 5, 3))], LZ3, jit=.03); fl(k, GL, [(q * .8, 0, .19), (-q * .72, .86, .19), (-q * .72, 0, .19)][::q]); fl(k, GB, [(q * .8, 0, .196), (q * .68, 0, .196), (-q * .72, .79, .196), (-q * .72, .86, .196)][::-q]); rosette(k, -q * .5, .38, .196, .11); rosette(k, -q * .2, .28, .196, .08); kuebel_(k, (-q * .1, .92, -.35), .42)
        [baum(k, (q * 1.75, .92, z), .62, 1) for q in (1, -1) for z in (-.9, .2)]; [gartenbeet(k, (q * 1.28, 1.79, -.15), .3, 1.0, .08, 3, (), (1 if q > 0 else 3,), .3) for q in (1, -1)]
    for q in (1, -1): haus(k, (q * 2.2, 0, 1.0), 1.85, 1.15, 1.05, -q * PI / 2, (0,), (0,), .36, .62, (-.6, .6), (-.5, .5), (0,), (0,), garten=(.3 * q, 0, .95, .55, ((0, 0, 0, .7),), (0,)))
    for q in (1, -1): turm(k, (q * .98, 0, 2.3), .82, 1.75, 0, .8, zs=.29); mauer(k, *((lambda a, b: (a, b) if a[0] < b[0] else (b, a))((q * 1.38, 2.3), (q * 2.6, 2.3))), .8, .26, loew=2)
    with k.at((0, 0, 2.3)): torbau(k, .78, 1.1, 1.16, 1.42, .55, 8, False); [borte(k, (0, 1.24, e * .282), 1.15, .13, 0 if e > 0 else PI) for e in (1, -1)]; bx(k, T, (0, 1.42, 0), (1.14, .09, .62), ohne=(1, 4, 5)); flach(k, DA, eck(1.14, .62), 1.51); [zinne(k, (x, 1.51, e * .26), .19, .18, .08) for x in (-.33, 0, .33) for e in (1, -1)]
    [palme(k, (q * 2.6, 0, -.35), 1.1) for q in (1, -1)]; [banner63(k, (q * .5, 0, 2.78), 1.55, 0, a, .34, .5) for q, a in ()]; [fahne(k, (q * .98, 1.87, 2.3), .95) for q in (1, -1)]
    lt(k, (-.35, 0, 1.35), .5, T, 'helm'); lt(k, (.4, 0, .9), -.7, WS, 'frau', 1, HAUT3); lt(k, (.28, 0, 1.6), 2.4, GB, 'hut', 1, HAUT2); k.mark('spots', (0, 0, 2.75), PI)
# ====================================================================== Wohnhäuser
def fhome_63_0(k):                                                      # a: Lehmziegelhaus mit blauer Türfront, Dachteppich, Palme
    bod(k, 2.85, 2.85, GND); haus(k, (-.2, 0, -.4), 1.75, 1.25, .95, 0, (0,), (-.35,), .32, .56, (.42,), (-.4, .4), (0,), (0,), tep=(.35, .05, .75, .7), luke=(-.5, -.1, 0)); leiter(k, (1.05, 0, -.45), (.75, 1.02, -.45), 4); [krug(k, (x, 0, z), .9, c) for x, z, c in ((.55, .5, TON), (.82, .62, LZ2))]; palme(k, (1.0, 0, .95), .95); lt(k, (-.05, 0, .85), .4, WS, 'frau', 1, HAUT3); banner63(k, (-1.15, 0, .65), 1.25, 0, 'stern', .34, .48)
def fhome_63_0_b(k):                                                    # b: Schilfhaus der Marschen am Wassergraben mit rundem Korbboot und Wasserbüffelweide
    bod(k, 2.85, 2.85, GND); schilfhaus(k, (-.45, 0, -.4), 1.3, 1.75, 1.05, .0, 5); teich(k, (.9, 0, .1), .62, 1.35, ERD); quffa(k, (.9, .06, .1), .62, 0, 'krug'); rind(k, (.75, 0, -1.0), 1.9, .72, 0x5a4a44); [stange(k, GR3, (1.05 + i * .09, 0, .98 + (i % 2) * .12), (1.05 + i * .11, .42 + .06 * (i % 3), .99 + (i % 2) * .12), .012, 3, .3) for i in range(4)]; [stange(k, 0x8a5a34, (1.05 + i * .11, .36, .98 + (i % 2) * .12), (1.05 + i * .11, .48, .99 + (i % 2) * .12), .025, 4, anfang=True, ende=True) for i in range(4)]; lt(k, (.12, 0, .85), .5, GB, 'tuch', 1, HAUT2); fahne(k, (-1.2, 0, .85), 1.3)
def fhome_63_0_c(k):                                                    # c: Haus des Dattelbauern: niedriger Bau, Trockendach mit Datteln, zwei Palmen
    bod(k, 2.85, 2.85, GND); haus(k, (-.55, 0, -.55), 1.35, 1.3, .92, 0, (0,), (0,), .32, .56, (-.42, .42), (0,), (-.3,), (-.3, .35), garten=(0, 0, .95, .75, ((0, .15, 0, .7),), (0, 3))); markise(k, (.8, 0, -.35), 1.0, .95, .72, 0, 4); [dattelkorb(k, (.55 + i * .26, 0, -.3), 1.) for i in range(3)]; [palme(k, (x, 0, z), s) for x, z, s in ((1.05, .85, 1.1), (.55, -1.15, 1.2))]; lt(k, (.4, 0, .5), -.6, T, 'tuch', 1, HAUT2); krug(k, (-1.15, 0, .4), 1.); fahne(k, (-1.2, 0, .95), 1.3)
def fhome_63_1(k):                                                      # a: zweistöckiges Stadthaus mit Dachgarten, niedriger Anbau
    bod(k, 2.9, 2.9, GND); haus(k, (-.4, 0, -.5), 1.6, 1.35, 1.5, 0, (0,), (0,), .34, .62, (-.52, .52), (-.4, .4), (), (0,), stock=True, garten=(.05, -.05, 1.15, .85, ((0, -.25, 0, .8), (1, .32, .1, .6)), (0, 3))); haus(k, (.87, 0, -.57), .92, 1.1, .82, 0, (), (), .3, .5, (0,), (0,), (0,), (), tep=(0, 0, .6, .7), fy=.38); krug(k, (.55, 0, .3), 1.); krug(k, (.85, 0, .4), .9, LZ2); lt(k, (.4, 0, .85), .9, WS, 'frau', 1, HAUT3); lt(k, (-.15, 0, .65), -.4, T, 'band', 1, HAUT2); palme(k, (1.1, 0, .95), .8); banner63(k, (-1.2, 0, .85), 1.45, 0, 'loewe', .36, .5)
def fhome_63_1_b(k):                                                    # b: Ziegelbrenner: Haus im Winkel, Ofen, Stapel blauer Ziegel zum Trocknen
    bod(k, 2.9, 2.9, GND); haus(k, (-.1, 0, -.8), 2.2, 1.0, 1.08, 0, (0,), (.35,), .32, .58, (-.25, .85), (-.6, 0, .6), (0,), (), garten=(.45, 0, 1.0, .55, ((2, .1, 0, .75),), (0,)), luke=(-.6, 0, 0)); haus(k, (-.85, 0, .28), .85, 1.15, .78, 0, (0,), (0,), .28, .5, (), (), (0,), (0,), tep=(0, 0, .45, .6)); brennofen(k, (.98, 0, .1), -.15, .85); ziegel(k, (.1, 0, .85), 3, 3, 2, .1, s=1.05); ziegel(k, (.8, 0, 1.05), 2, 2, 2, -.3, (GB, WS, GL3), 1.05); lt(k, (.15, 0, .3), 0, T, 'tuch', 1, HAUT2); lt(k, (.45, 0, 1.15), PI, GB, 'band', 1, HAUT); fahne(k, (-1.3, 0, 1.15), 1.4)
def fhome_63_1_c(k):                                                    # c: Haus mit Treppengiebel am Kanal: Außentreppe aufs Dach, Laube, Korbboot
    bod(k, 2.9, 2.9, GND); haus(k, (-.5, 0, -.65), 1.5, 1.2, 1.2, 0, (0,), (-.3,), .32, .6, (.35,), (-.4, .4), (), (0,), garten=(-.3, 0, .65, .8, ((0, 0, 0, .7),), (0, 3)), tep=(.35, 0, .5, .8)); [bx(k, LZ3 if i % 2 else LZ, (.42 + .19, 0, .0 - i * .16), (.38, .163 * (i + 1), .16)) for i in range(8)]; rinne(k, (-1.3, 1.02), (1.3, 1.02), .32); quffa(k, (.45, .07, 1.02), .5, 0, 'korn'); bx(k, HOH, (-.55, .1, 1.02), (.34, .04, .52), ohne=()); lt(k, (-.35, 0, .45), .3, WS, 'frau', 1, HAUT3); palme(k, (1.1, 0, -.95), 1.25); krug(k, (.95, 0, .3), 1.); fahne(k, (-1.28, 0, .55), 1.45)
def fhome_63_2(k):                                                      # a: Bürgerpalast: zwei Geschosse, Bogenlaube vor der Tür, Dachgarten mit Sonnensegel
    bod(k, 2.95, 2.95, GND); haus(k, (0, 0, -.6), 2.3, 1.4, 1.65, 0, (0, 1, 3), (0,), .42, .74, (-.78, .78), (-.7, 0, .7), (0,), (0,), stock=True, loew=(-.42, .42), ls=.1, ly=.45, garten=(-.45, 0, 1.1, .85, ((0, -.25, 0, .85), (1, .3, 0, .6)), (0, 3)))
    with k.at((.62, 1.75, -.55)): markise(k, (0, 0, 0), .85, .8, .52, 0, 4, .1); teppich(k, (0, 0, 0), .65, .5, 0, WS)
    [palme(k, (q * 1.2, 0, .55), s) for q, s in ((1, 1.0), (-1, .9))]; [gartenbeet(k, (q * .75, 0, .55), .6, .36, .09, 2) for q in (1, -1)]; lt(k, (.32, 0, 1.0), .5, T, 'helm'); lt(k, (-.4, 0, 1.05), -.7, WS, 'frau', 1, HAUT3); banner63(k, (1.2, 0, 1.1), 1.5, 0, 'loewe', .36, .5); krug(k, (-1.1, 0, 1.1), 1.)
def fhome_63_2_b(k):                                                    # b: Haus des Kaufmanns: Turmstube, Lagerhaus, Packesel, Krüge
    bod(k, 2.95, 2.95, GND); turm(k, (-.82, 0, -.75), 1.05, 2.0, 0, None, (0, 1, 2, 3), (.32, .58), (2, 3), False); haus(k, (.6, 0, -.8), 1.65, 1.1, 1.0, 0, (), (.1,), .5, .72, (), (-.4, .4), (0,), (), garten=(.2, 0, 1.0, .6, ((0, .2, 0, .8),), (0, 1))); esel(k, (.55, 0, .55), .9, 1.05); [krug(k, (1.05 + (i % 2) * .22, 0, .05 + i * .2), .95, (TON, LZ2, TON)[i]) for i in range(3)]; lt(k, (.0, 0, .75), .6, T, 'hut', 1, HAUT); lt(k, (.95, 0, 1.0), -1.4, GB, 'band', 1, HAUT2); palme(k, (-1.2, 0, .55), .8); fahne(k, (-.8, 0, 1.15), 1.45)
def fhome_63_2_c(k):                                                    # c: Gelehrtenhaus: Hof mit Tafelregal, Himmelstafel, Dachplattform mit Visierrohr
    bod(k, 2.95, 2.95, GND); haus(k, (-.1, 0, -.75), 2.3, 1.15, 1.55, 0, (0,), (.45,), .38, .68, (-.65,), (-.75, 0, .75), (0,), (0,), stock=True, tep=(.5, .05, .95, .7), garten=(-.65, 0, .7, .7, ((1, 0, 0, .7),), (0, 3))); visier(k, (.5, 1.67, -.7), .5, .8); haus(k, (-.95, 0, .42), .8, 1.1, .85, 0, (0,), (), .3, .5, (0,), (), (0,), (0,), tep=(0, 0, .45, .55), fy=.4); tafeln(k, (.95, 0, .15), -.2, .95); sternbild(k, (.05, 0, .55), .42, .5, .2); lt(k, (.55, 0, .75), .7, GL, 'hut', 1, HAUT3); lt(k, (.0, 0, 1.1), .5, T, 'helm', 1, HAUT2); banner63(k, (1.2, 0, .9), 1.55, 0, 'stern', .36, .5)
# ====================================================================== Volksbau: die Hängenden Gärten
def rad_(k, p, r=.8, b=.2, n=10):
    """Schöpfrad (Achse x) mit Speichen und Tonkrügen, fest im Bau"""
    with k.at(p):
        for e in (1, -1): lat(k, [(r * .93, -.02), (r, -.02), (r, .02), (r * .93, .02), (r * .93, -.02)], [HO, HOH, HO, HOH], n * 2 - 4, (e * b / 2, 0, 0), rz=PI / 2, cap=False)
        for i in range(n // 2): a = i / (n // 2) * PI; [k.beam(HO2, (e * b / 2, math.cos(a) * r * .95, math.sin(a) * r * .95), (e * b / 2, -math.cos(a) * r * .95, -math.sin(a) * r * .95), .035, .035, 0) for e in (1, -1)]
        for i in range(n): a = (i + .5) / n * TAU; bx(k, TON if i % 2 else T, (0, math.cos(a) * r * .96 - .06, math.sin(a) * r * .96), (b * .8, .12, .13), ohne=())
        k.rod(HO2, (-b, 0, 0), (b, 0, 0), .06, 6)
def terrasse(k, z, y, w, d, h, n, m, vorn=.42, seit=.3, l=.4, B=((), (), (), ()), hin=True, luecke=()):
    """Stufe der Hängenden Gärten: Bogenreihen auf allen Seiten, Farbrand, oben umlaufende Beete mit Ranken; luecke = x-Plätze der Wasserläufe"""
    with k.at((0, y, z)):
        arkade(k, (0, 0, d / 2), w, h, n); arkade(k, (w / 2, 0, 0), d, h, m, PI / 2, .2); arkade(k, (-w / 2, 0, 0), d, h, m, -PI / 2, .2); arkade(k, (0, 0, -d / 2), w, h, max(2, n - 1), PI, .2, rf=False)
        [borte(k, (0, h - .12, d / 2 + .028), w, .12)]; bx(k, T, (0, h, 0), (w + .1, .09, d + .1), ohne=(1,)); y1 = h + .09; flach(k, PFL2, eck(w + .1, d + .1), y1)
        X = sorted([-w / 2 - .02, *[x + e * .14 for x in luecke for e in (-1, 1)], w / 2 + .02]); [gartenbeet(k, ((a + b) / 2, y1, d / 2 - vorn / 2 + .03), b - a, vorn, .1, max(1, round((b - a) / .36)), [(q, x - (a + b) / 2, zz, s) for q, x, zz, s in B[0] if a < x < b], (0,), l, True) for a, b in zip(X[::2], X[1::2])]
        dd = d - vorn - .04; [gartenbeet(k, (e * (w / 2 - seit / 2 + .03), y1, -vorn / 2 - .0), seit, dd, .1, max(2, round(dd / .52)), B[1 if e > 0 else 3], (1 if e > 0 else 3,), l, True) for e in (1, -1)]
        hin and gartenbeet(k, (0, y1, -d / 2 + seit / 2 - .03), w - 2 * seit, seit, .1, max(2, round(w / .7)), B[2], (2,), l, True)
def uniq_63(k):                                                         # Die Hängenden Gärten: vier Terrassen auf Bögen, Bäume, Ranken, zwei Wasserläufe mit Fällen, Schöpfrad an der Seite
    bod(k, 4.45, 4.45, GND); z = -.4; platz(k, (0, 0, 1.75), .7, .8); X = (-.62, .62)
    terrasse(k, z, 0, 3.55, 3.0, .98, 4, 3, .46, .34, .5, (((0, -1.45, 0, 1.0), ('p', 1.4, 0, .85)), ((1, 0, .3, .8),), ((0, -.9, 0, .9), (1, .8, 0, .8)), ((2, 0, -.5, .95),)), luecke=X)
    terrasse(k, z - .22, 1.07, 2.65, 2.1, .88, 3, 2, .42, .28, .46, (((1, -1.12, 0, .8), (0, 0, 0, .9), (1, 1.12, 0, .8)), ((0, 0, -.3, .9),), (('p', .5, 0, .7),), ((0, 0, .2, .85),)), luecke=X)
    terrasse(k, z - .36, 2.04, 1.85, 1.4, .8, 3, 1, .38, .24, .42, (((2, 0, 0, .8),), ((1, 0, 0, .7),), (), ((1, 0, .0, .7),)), luecke=X)
    with k.at((0, 2.93, z - .46)):                                      # oberste Terrasse mit Palmenhain und Wasserbecken
        w, d, h = 1.2, .86, .66; arkade(k, (0, 0, d / 2), w, h, 2); [arkade(k, (e * w / 2, 0, 0), d, h, 1, e * PI / 2, .16, bw=.6, rf=False) for e in (1, -1)]; arkade(k, (0, 0, -d / 2), w, h, 2, PI, .16); borte(k, (0, h - .1, d / 2 + .028), w, .1); bx(k, T, (0, h, 0), (w + .12, .09, d + .12), ohne=()); gartenbeet(k, (0, h + .09, -.02), w + .02, d - .02, .1, 5, (('p', -.3, -.12, 1.0), ('p', .3, .06, .85), (0, .02, -.2, .9)), (0, 1, 2, 3), .4)
    for x in X:                                                         # Wasser von Stufe zu Stufe
        for y0, y1, zz, w in ((.17, 1.07, z + 1.5, .24), (1.16, 2.04, z - .22 + 1.05, .22), (2.13, 2.93, z - .36 + .7, .2)): fall(k, x, y0, y1, zz + .05, w, .07)
        qz_(k, WA, (x, 1.076, z + 1.18), (.24, .7)); qz_(k, WA, (x, 2.046, z + .66), (.22, .46)); qz_(k, WA, (x, 2.936, z + .2), (.18, .34))
        teich(k, (x + (.18 if x > 0 else -.18), 0, 1.5), .8, .42)
    with k.at((2.0, 0, -.55)): rad_(k, (0, .92, 0), .8, .2); [k.beam(HO2, (.17, 0, e * .5), (.17, .95, 0), .07, .07, 0) for e in (1, -1)]; bx(k, LZ2, (-.02, 0, 0), (.36, .1, 1.25)); qz_(k, WA, (-.02, .104, 0), (.26, 1.12))
    [palme(k, (q * 1.85, 0, 1.5), s) for q, s in ((1, 1.1), (-1, 1.2))]; [gartenbeet(k, (-1.98, 0, zz), .3, .8, .09, 2) for zz in (-.9, .2)]
    lt(k, (0, 0, 1.75), .3, T, 'frau', 1, HAUT3); lt(k, (.28, 0, 2.02), -1., WS, 'hut', 1, HAUT2); banner63(k, (-1.25, 0, 1.98), 1.35, 0, 'stern', .36, .5); banner63(k, (1.25, 0, 1.98), 1.35, 0, 'loewe', .36, .5); k.mark('spots', (0, 0, 2.1), PI)
# ====================================================================== Militär
def tschild(k, p, s=1., ry=0, bild_='stern'):
    """Turmschild der Königswache als Wandschmuck: blau glasiert, gelber Rand, Feld in Spielerfarbe"""
    with k.at(p, ry, s): A = [(-.17, 0), (.17, 0), (.17, .36), (.12, .45), (0, .49), (-.12, .45), (-.17, .36)]; bild(k, A, GB, 1, 0); bild(k, [(x * .84, .03 + y * .9) for x, y in A], GL, 1, .012); bild(k, [(-.11, .1), (.11, .1), (.11, .34), (-.11, .34)], T, 1, .02); stern(k, (0, .22, .028), .085, WS, 0, GB)
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .55, 0), .035, 5); k.blob(SCH, (0, .4, 0), (.1, .15, .08), 0, .1); k.ball(SCH, (0, .62, 0), .07, 0); k.rod(HO2, (-.22, .48, 0), (.22, .48, 0), .024, 4); lat(k, [(.108, .33), (.108, .39)], T, 7, cap=False); lat(k, [(.08, .63), (.06, .72), (0, .84)], BRZ, 7); tschild(k, (-.2, .2, .04), .75)
def n63_barracks_0(k):                                                  # Exerzierplatz: Wachhaus mit blauer Front, Strohpuppen mit Turmschild, Speerständer
    bod(k, 4.45, 4.45, GND); wegplatz(k, (0, 0, .8), 2.6, 2.2); haus(k, (-.1, 0, -1.3), 3.1, 1.3, 1.15, 0, (0,), (0,), .42, .7, (-1.15, 1.15), (-1., 0, 1.), (0,), (0,), tep=(.8, 0, 1.0, .7), luke=(-.9, 0, 0)); [tschild(k, (q * .66, .36, -.62), 1.05) for q in (1, -1)]; [puppe(k, (x, 0, .75), a) for x, a in ((-1.25, .3), (-.55, -.1))]; stand_(k, (1.35, 0, .3), -.4, .9, 'spear', 4, HO); stand_(k, (1.6, 0, 1.1), -.7, .8, 'sword', 3, HO); lt(k, (-.95, 0, 1.4), PI, T, 'helm'); lt(k, (-.2, 0, 1.5), PI + .4, T, 'helm', 1, HAUT2); lt(k, (.55, 0, 1.0), -.8, WS, 'helm', 1, HAUT3); banner63(k, (-2.0, 0, 1.95), 1.6); banner63(k, (2.0, 0, 1.95), 1.6, 0, 'loewe'); palme(k, (-1.95, 0, .1), 1.1); palme(k, (1.95, 0, -1.1), 1.2); k.mark('spots', (.1, 0, 1.9), PI)
def n63_barracks_1(k):                                                  # Kaserne der Königswache: zweistöckiger Bau zwischen blauen Türmen, Säulengang, Übungshof
    bod(k, 4.45, 4.45, GND); platz(k, (.1, 0, .85), 2.6, 2.3); haus(k, (0, 0, -1.4), 2.35, 1.2, 1.6, 0, (0,), (0,), .46, .78, (-.85, .85), (-.8, 0, .8), (), (), stock=True, loew=(-.48, .48), ls=.11, ly=.5, tep=(0, 0, 1.3, .6)); [turm(k, (q * 1.65, 0, -1.35), .96, 2.2, 0) for q in (1, -1)]; haus(k, (-1.65, 0, .55), 1.7, .95, .88, PI / 2, (0,), (0,), .3, .54, (-.55, .55), (0,), (0,), (0,), garten=(0, 0, 1.1, .5, ((0, 0, 0, .7),), (0,)), fy=.38)
    puppe(k, (.0, 0, .75), .2); puppe(k, (.7, 0, .85), -.2); stand_(k, (1.75, 0, .2), -.6, .9, 'spear', 4, HO); [tschild(k, (1.55 + i * .28, .02, 1.1 + i * .1), .95, -.5) for i in range(2)]; bx(k, HO, (1.72, 0, 1.05), (.75, .3, .06), (0, -.35, 0)); lt(k, (.0, 0, 1.35), PI, T, 'helm'); lt(k, (.72, 0, 1.45), PI, T, 'helm', 1, HAUT2); lt(k, (-.6, 0, .3), .4, GB, 'band', 1, HAUT3); banner63(k, (-.95, 0, 1.95), 1.7); banner63(k, (2.0, 0, 1.95), 1.7, 0, 'loewe'); k.mark('spots', (.3, 0, 1.9), PI)
def n63_range_0(k):                                                     # Bogenplatz: drei Scheiben im Palmenhain, Schilfhaus der Schützen
    bod(k, 4.45, 4.45, GND); wegplatz(k, (.45, 0, .3), 2.7, 3.0); schilfhaus(k, (-1.45, 0, -.5), 1.25, 2.0, 1.1, PI / 2); [target(k, (x, 0, -1.35), 0) for x in (.05, .85, 1.65)]; [palme(k, (x, 0, z), s) for x, z, s in ((.45, -1.9, 1.25), (1.35, -1.95, 1.1), (-1.85, -1.9, 1.35))]; stand_(k, (-.1, 0, 1.5), .3, .8, 'bow', 3, HO); [lt(k, (x, 0, .95), PI, c, a, 1, h) for x, c, a, h in ((.35, T, 'band', HAUT), (1.1, WS, 'helm', HAUT2))]; ballen(k, (1.7, 0, 1.4)); [krug(k, (x, 0, 1.2), .95, c) for x, c in ((-1.85, TON), (-1.55, LZ2))]; fahne(k, (2.02, 0, 2.0), 1.5); banner63(k, (-.75, 0, 2.0), 1.5); k.mark('spots', (.35, 0, 1.9), PI)
def n63_range_1(k):                                                     # Schützenhof: blauer Turm mit Schießplattform, Halle über den Scheiben
    bod(k, 4.45, 4.45, GND); wegplatz(k, (.5, 0, .5), 2.7, 2.8); turm(k, (-1.45, 0, -1.4), 1.2, 2.0, 0); haus(k, (-1.5, 0, .4), 1.9, 1.1, 1.02, PI / 2, (0,), (0,), .34, .6, (-.6, .6), (-.5, .5), (), (0,), garten=(0, 0, 1.3, .6, ((0, .3, 0, .75),), (0, 1))); laube(k, (.85, 0, -1.6), 2.4, .85, .98, 4); [target(k, (x, .07, -1.4), 0, .85) for x in (.42, 1.28)]; mauer(k, (-.35, .75), (1.5, .75), .34, .18); [lt(k, (x, 0, 1.12), PI, c, a, 1, h) for x, c, a, h in ((-.05, T, 'band', HAUT), (.6, GB, 'helm', HAUT3), (1.2, T, 'helm', HAUT2))]; stand_(k, (1.8, 0, 1.4), -.5, .8, 'bow', 3, HO); lt(k, (-1.45, 2.12, -1.35), .5, T, 'helm'); banner63(k, (2.0, 0, .1), 1.55, 0, 'loewe'); banner63(k, (-.75, 0, 2.0), 1.6); k.mark('spots', (.4, 0, 1.9), PI)
def ross(k, p, ry=0, c=RO[0], s=.8, cloth=True):
    """Pferd mit Quasten an Stirn und Brust"""
    nag(k, p, ry, c, s, cloth)
    with k.at(p, ry, s): k.ball(T, (0, .88, .38), (.03, .06, .03), 0, m='t'); [k.ball(GB, (q * .1, .5, .32), .028, 0) for q in (1, -1)]
def stallwand(k, p, w, h, n, cs, ry=0):
    """Reihe offener Boxen mit Halbtüren und Pferdeköpfen"""
    with k.at(p, ry):
        for i in range(n):
            x = (i + .5) / n * w - w / 2; b = w / n - .16; qd(k, DU, (x, .04, .004), (b, h)); [bx(k, GL, (x + q * (b / 2 + .03), 0, .012), (.06, h + .08, .05), ohne=(0, 3)) for q in (1, -1)]; bx(k, GL, (x, h + .03, .012), (b + .1, .06, .06), ohne=(3,)); qd(k, GB, (x, h + .05, .045), (b + .1, .02)); bx(k, T, (x, .04, .025), (b, .3, .03), ohne=(0, 3)); qd(k, WS, (x, .16, .046), (b * .9, .05)); c = cs[i % len(cs)]
            if c: roskopf_(k, (x, .33, .0), c)
def roskopf_(k, p, c):
    with k.at(p): stange(k, c, (0, 0, -.02), (0, .2, .1), .075, 5, .75); stange(k, c, (0, .22, .07), (0, .13, .24), .058, 5, .65, anfang=True, ende=True); [k.cone(c, (q * .032, .245, .075), .018, .06, 3) for q in (1, -1)]; k.ball(T, (0, .3, .12), (.025, .045, .025), 0, m='t')
def n63_stable_0(k):                                                    # Stall aus Lehmziegeln mit Koppel und Tränke
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.35), 3.5, 1.2, 1.05, 0, (1, 3), (), .4, .6, (), (-1.2, -.4, .4, 1.2), (0,), (0,), tep=(1.0, 0, .9, .65), garten=(-.7, 0, 1.4, .6, ((0, 0, 0, .8),), (0, 2))); stallwand(k, (0, 0, -.71), 3.2, .68, 4, (RO[0], None, RO[1], RO[3])); zaun(k, ((.35, .3), (2.0, .3), (2.0, 1.8), (.35, 1.8)), .26); ross(k, (1.2, 0, 1.05), 1.9, RO[3], .8, False); trough(k, (-.55, 0, .3), 0, .8, LZ2); hayb(k, (-1.75, 0, .2), .3, .9); hayb(k, (-1.7, .22, .22), .5, .85); lt(k, (-.6, 0, .85), PI, GB, 'tuch', 1, HAUT2); palme(k, (-1.75, 0, 1.2), 1.15); fahne(k, (2.02, 0, 2.05), 1.5); banner63(k, (-.45, 0, 2.0), 1.5, 0, 'loewe'); k.mark('spots', (-.2, 0, 1.75), PI)
def n63_stable_1(k):                                                    # Reiterhof: blaues Torhaus, zwei Stallflügel, Wasserbecken
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, .75), 2.0, 2.5); haus(k, (0, 0, -1.45), 3.7, 1.2, 1.5, 0, (0,), (0,), .72, .9, (-1.35, 1.35), (-1.3, -.45, .45, 1.3), (), (), stock=True, loew=(-.85, .85), ls=.17, ly=.5, tep=(-1.0, 0, 1.0, .65), garten=(.7, 0, 1.5, .65, ((0, 0, 0, .85),), (0, 1)))
    for q in (1, -1): haus(k, (q * 1.62, 0, .5), 2.2, 1.0, .95, -q * PI / 2, (1, 3), (), .4, .6, (), (-.6, .6), (0,), (0,), tep=(0, 0, 1.1, .5)); stallwand(k, (q * 1.08, 0, .5), 1.95, .62, 3, ((RO[0], RO[1], None), (RO[3], None, RO[4]))[q > 0], -q * PI / 2)
    teich(k, (-.3, 0, .3), .6, .5); ross(k, (.4, 0, .75), -.4, RO[1], .8); lt(k, (.05, 0, 1.25), 1.2, T, 'helm'); lt(k, (-.55, 0, 1.35), .6, GB, 'band', 1, HAUT2); [banner63(k, (q * .85, 0, 2.05), 1.7, 0, a) for q, a in ((1, 'loewe'), (-1, 'stern'))]; k.mark('spots', (0, 0, 1.75), PI)
# ====================================================================== Markt, Tempel, Turm
def stand63(k, p, ry=0, art=0, w=.95):
    """Marktstand: blau glasierte Theke, Sonnentuch, Ware (0 Krüge, 1 Datteln und Früchte, 2 Stoffe, 3 glasierte Ziegel)"""
    with k.at(p, ry):
        markise(k, (0, 0, 0), w, .72, .82, 0, 5, .16); bx(k, LZ2, (0, 0, .12), (w - .16, .28, .28)); borte(k, (0, .1, .265), w - .16, .13); bx(k, T, (0, .28, .12), (w - .1, .05, .34), ohne=()); y = .33
        if art == 0: [krug(k, (-.27 + i * .18, y, .12), .55, (TON, LZ2, GL3, TON)[i]) for i in range(4)]
        elif art == 1: [korb(k, (-.25 + i * .25, y, .12), .85, c) for i, c in enumerate((0x9a4a22, 0xb02c34, 0x8a9a4a))]
        elif art == 2: [bx(k, c, (-.27 + i * .18, y, .12), (.14, .1 + .03 * (i % 2), .24)) for i, c in enumerate((ROT, T, GB, WS))]
        else: ziegel(k, (0, y, .12), 4, 2, 2, 0, (GL, GB, GL3), .95)
def n63_market_0(k):                                                    # Dorfmarkt: Kaufhaus mit blauer Front, drei Stände, Packesel
    bod(k, 4.45, 4.45, GND); wegplatz(k, (0, 0, .7), 3.6, 2.7); haus(k, (0, 0, -1.4), 3.0, 1.2, 1.12, 0, (0,), (-.5, .5), .34, .62, (-1.15, 0, 1.15), (-.9, 0, .9), (0,), (0,), tep=(-.8, 0, 1.0, .65), garten=(.65, 0, 1.2, .65, ((0, 0, 0, .8),), (0, 1))); stand63(k, (-1.66, 0, .2), PI / 2, 0); stand63(k, (1.6, 0, .25), -PI / 2, 1); stand63(k, (-1.66, 0, 1.38), PI / 2, 2); [krug(k, (x, 0, z), 1., c) for x, z, c in ((1.45, 1.25, TON), (1.75, 1.35, LZ2), (1.5, 1.6, TON))]; lt(k, (-.6, 0, .6), -1.2, T, 'frau', 1, HAUT3); lt(k, (.65, 0, .45), .9, GB, 'band', 1, HAUT2); lt(k, (-.45, 0, 1.6), -.9, WS, 'hut'); esel(k, (.4, 0, 1.15), .6, 1.05); palme(k, (1.9, 0, -.75), 1.15); [fahne(k, (q * 2.05, 0, 2.05), 1.45) for q in (1, -1)]; k.mark('spots', (-.1, 0, 1.95), PI)
def n63_market_1(k):                                                    # Kaufhof der Stadt: zweistöckiges Kontor mit Säulengang, vier Stände, Brunnen mit Palme
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, .7), 3.7, 2.8); haus(k, (0, 0, -1.65), 3.4, .95, 1.65, 0, (0,), (-.9, 0, .9), .36, .62, (), (-1.2, -.4, .4, 1.2), (0,), (0,), stock=True, tep=(-.95, 0, 1.1, .5), garten=(.6, 0, 1.6, .5, ((0, -.4, 0, .8), (1, .4, 0, .6)), (0, 1, 2))); [saeule(k, (-1.55 + i * .62, 0, -.82), .82) for i in range(6)]; bx(k, HO2, (0, .8, -.82), (3.3, .08, .13), ohne=()); bx(k, T, (0, .88, -.96), (3.36, .08, .46), ohne=()); [zinne(k, (-1.5 + i * .5, .96, -.78), .2, .17, .07) for i in range(7)]
    [stand63(k, p, a, i) for i, (p, a) in enumerate((((-1.68, 0, .2), PI / 2), ((1.68, 0, .2), -PI / 2), ((-1.68, 0, 1.38), PI / 2), ((1.68, 0, 1.38), -PI / 2)))]; lat(k, [(.44, 0), (.42, .22), (.33, .22), (.33, .13)], [GL, GB, WA], 10, (0, 0, .65), cap=WA); lat(k, [(.13, .1), (.12, .3)], LZ3, 7, (0, 0, .65), cap=ERD); palme(k, (0, .28, .65), .85); lt(k, (-.75, 0, .7), -1.2, T, 'frau', 1, HAUT3); lt(k, (.75, 0, 1.2), .9, GB, 'band', 1, HAUT2); lt(k, (.05, 0, 1.5), .3, WS, 'hut'); [banner63(k, (q * 2.05, 0, 2.08), 1.55, 0, a, .34) for q, a in ((1, 'stern'), (-1, 'loewe'))]; k.mark('spots', (0, 0, 1.95), PI)
def n63_temple_0(k):                                                    # Heilhaus: kleiner Stufenbau mit Rampe, Kräutergarten, Becken
    bod(k, 4.45, 4.45, GND)
    with k.at((-.55, 0, -1.0)): absatz(k, (0, 0, 0), 2.5, 1.7, .62, .09); absatz(k, (0, .69, -.12), 1.7, 1.12, .6, .06, (0, 1, 2, 3)); haus(k, (0, 1.36, -.14), 1.05, .7, .62, 0, (0,), (0,), .26, .4, (), (0,), (), (), zs=.26, tep=(0, 0, .5, .35)); treppe(k, (0, 0, .91), .7, 6, .13, .115); treppe(k, (0, .69, .48), .5, 5, .075, .134); [kuebel_(k, (q * .95, .69, .55), .5) for q in (1, -1)]
    heil(k, (-.55 + .62, 1.02, -.485), .13); teich(k, (1.45, 0, -1.0), .85, 1.1); [palme(k, (x, 0, z), s) for x, z, s in ((1.95, -1.9, 1.1), (-1.95, .55, 1.05))]; beet(k, (-1.35, 0, 1.45), 1.1, .5, 5, 0, (0x8e6bd8, GR2, GB, GR3), LZ2); markise(k, (1.4, 0, .75), 1.2, .95, .84, 0, 5); kessel(k, (1.4, 0, .7), .8); lt(k, (.75, 0, 1.15), 1., WS, 'frau', 1, HAUT3); lt(k, (.2, 0, .7), .2, T, 'frau', 1, HAUT2); [krug(k, (x, 0, -.05), .9) for x in (1.2, 1.5)]; [banner63(k, (q * 2.0, 0, 2.0), 1.5, 0, a) for q, a in ((1, 'stern'), (-1, 'loewe'))]; k.mark('spots', (.1, 0, 1.8), PI)
def n63_temple_1(k):                                                    # Tempelturm: drei Stufen mit Rampentreppe, blauer Oberbau, Hof mit Säulenhallen und Becken
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, 1.1), 1.7, 1.9)
    with k.at((0, 0, -1.15)): absatz(k, (0, 0, 0), 3.0, 1.75, .75, .1); absatz(k, (0, .82, -.08), 2.1, 1.25, .68, .07, (0, 1, 2, 3)); absatz(k, (0, 1.57, -.12), 1.35, .85, .5, .05); haus(k, (0, 2.14, -.12), .82, .56, .56, 0, (0, 1, 2, 3), (0,), .24, .36, (), (), (), (), zs=.22, ros=True); treppe(k, (0, 0, .97), .72, 7, .13, .117); treppe(k, (0, .82, .6), .54, 6, .07, .126); [kuebel_(k, (q * 1.25, .82, .4), .5) for q in (1, -1)]; [baum(k, (q * .85, 1.57, .1), .5, 1) for q in (1, -1)]
    heil(k, (.72, 1.18, -.565), .13)
    for q in (1, -1): laube(k, (q * 1.62, 0, .85), 1.7, .8, .86, 3, -q * PI / 2, gruen=True); [krug(k, (q * 1.72, .07, .4 + i * .45), .85, (TON, LZ2, TON)[i]) for i in range(3)]
    teich(k, (0, 0, 1.15), .62, .62); lt(k, (.62, 0, 1.55), -.8, WS, 'frau', 1, HAUT3); lt(k, (-.62, 0, .9), 1.4, T, 'frau', 1, HAUT2); [banner63(k, (q * .82, 0, 2.05), 1.6, 0, a) for q, a in ((1, 'loewe'), (-1, 'stern'))]; k.mark('spots', (0, 0, 1.8), PI)
def n63_tower_0(k):                                                     # Wachturm: Lehmziegelsockel, Palmholzgerüst mit Schilfmatten, Plattform mit Stufenzinnen, Signalfeuer
    bod(k, 2.85, 2.85, GND)
    with k.at((0, 0, -.2)):
        h = 1.9; absatz(k, (0, 0, 0), 1.2, 1.2, .62, .07, (0,)); [k.beam(HO, (a * .48, .65, b * .48), (a * .42, h, b * .42), .1, .1, 0) for a in (1, -1) for b in (1, -1)]
        for r in range(4):
            with k.at((0, 0, 0), r * PI / 2): [k.beam(HO2, (q * .46, .74, .47), (-q * .4, 1.5, .435), .05, .05, 0) for q in (1, -1)]; two_(k, T, [(-.4, 1.5, .47), (.4, 1.5, .47), (.4, h, .47), (-.4, h, .47)]); stern(k, (0, 1.7, .485), .15, GB)
        bx(k, HO2, (0, h, 0), (1.24, .07, 1.24), ohne=()); bx(k, GL, (0, h + .07, 0), (1.3, .12, 1.3), ohne=(1,)); [borte(k, (math.sin(r * PI / 2) * .655, h + .07, math.cos(r * PI / 2) * .655), 1.3, .12, r * PI / 2) for r in range(4)]; flach(k, DA, eck(1.3, 1.3), h + .19); kranz(k, 1.3, 1.3, h + .19, .34, .2, .22); leiter(k, (0, .0, 1.02), (0, h + .1, .72), 8, .24); lat(k, [(.06, 0), (.05, .34), (.2, .42), (.17, .43)], [HO2, BRZ, BRZ], 8, (.28, h + .19, -.28), cap=EMBER); k.ball(0xffb04a, (.28, h + .67, -.28), (.09, .13, .09), 0, .1, m='g'); k.mark('fire', (.28, h + .67, -.28)); lt(k, (-.15, h + .19, .1), .2, T, 'helm')
    palme(k, (-1.0, 0, .75), 1.0); [krug(k, (x, 0, z), .85) for x, z in ((.75, .85), (1.0, .7))]; banner63(k, (1.15, 0, .35), 1.35, 0, 'stern', .34, .48); k.mark('spots', (.35, 0, 1.25), PI)
def n63_tower_1(k):                                                     # Wehrturm: blau glasiert vom Fuß bis zu den Zinnen, Löwenreihen, Freitreppe
    bod(k, 2.85, 2.85, GND); absatz(k, (0, 0, -.25), 1.55, 1.55, .32, .08, vorl=False, c=LZ2); turm(k, (0, .39, -.25), 1.3, 2.3, 0, None, zs=.32, zb=.2); btuer(k, (0, .39, .425), .4, .74); treppe(k, (0, 0, .62), .56, 3, .13, .13); lt(k, (0, 2.81, -.2), .2, T, 'helm'); fahne(k, (.4, 2.81, -.6), .85); [kuebel_(k, (q * 1.0, 0, .85), .55) for q in (1, -1)]; lt(k, (.55, 0, 1.2), .3, T, 'helm', 1, HAUT2); banner63(k, (-1.2, 0, .3), 1.4, 0, 'stern', .34, .48); k.mark('spots', (0, 0, 1.3), PI)
# ====================================================================== Schmiede, Schule, Werkstatt, Burg, Lager
def n63_arms_0(k):                                                      # Bronzeschmiede: Ofen, Amboss unter dem Tuch, Turmschilde an der Wand
    bod(k, 2.85, 2.85, GND); haus(k, (-.45, 0, -.65), 1.6, 1.15, 1.05, 0, (0,), (-.38,), .34, .6, (), (-.4, .4), (), (0,), tep=(.3, 0, .7, .6), luke=(-.45, 0, 0)); tschild(k, (.2, .3, -.045), .95); markise(k, (.72, 0, .42), .95, .85, .78, 0, 4); brennofen(k, (.95, 0, -.75), 0, .95); k.cyl(HO2, (.72, 0, .42), .13, .22, 7); bx(k, EIS_, (.72, .22, .42), (.14, .1, .28)); bx(k, EMBER, (.72, .32, .44), (.04, .025, .2), m='g'); lt(k, (.42, 0, .5), 1.4, GB, 'tuch', 1, HAUT2); stand_(k, (-.6, 0, .55), 0, .85, 'spear', 4, HO); lat(k, [(.14, 0), (.15, .24)], GL, 8, (1.12, 0, .12), cap=WA); lt(k, (.0, 0, 1.0), .5, T, 'helm'); banner63(k, (-1.2, 0, 1.0), 1.35, 0, 'loewe', .34, .48); k.mark('spots', (.25, 0, 1.22), PI)
def n63_know_0(k):                                                      # Sternwarte und Tafelhaus: Turm mit Visierrohr, Tontafeln, Himmelstafel
    bod(k, 2.85, 2.85, GND); haus(k, (-.3, 0, -.6), 1.75, 1.1, 1.1, 0, (0,), (.3,), .32, .6, (-.45,), (-.5, .3), (), (0,), tep=(-.35, 0, .75, .55)); turm(k, (.82, 0, -.65), .82, 1.85, 0, loew=False, fe=(0, 1)); visier(k, (.82, 1.97, -.65), .4, .82); tafeln(k, (-.85, 0, .5), .1); sternbild(k, (.8, 0, .4), .56, .6, -.25); lt(k, (-.3, 0, .8), -1.2, GB, 'band', 1, HAUT3); lt(k, (.3, 0, .8), .9, GL, 'hut', 1, HAUT2); banner63(k, (-1.2, 0, 1.1), 1.4, 0, 'stern', .34, .48); k.mark('spots', (.15, 0, 1.2), PI)
def ramme(k, p, ry=0, s=1.):
    """Rammbock unter Schilfdach mit Tuch in Spielerfarbe und bronzener Spitze"""
    with k.at(p, ry, s):
        [bx(k, HO2, (a * .34, .17, 0), (.09, .1, 1.4), ohne=()) for a in (1, -1)]; [bx(k, HO2, (0, .19, b * .58), (.76, .07, .08), ohne=()) for b in (1, -1)]; [stange(k, HO, (a * .34, .24, b * .52), (a * .34, .72, b * .52), .035, 5) for a in (1, -1) for b in (1, -1)]
        A = [(.42 * math.cos(PI * i / 6), .7 + .4 * math.sin(PI * i / 6)) for i in range(7)]
        for j in range(3):
            for a, b in zip(A, A[1:]): z0, z1 = -.72 + j * .48, -.24 + j * .48; V = [(*a, z0), (*b, z0), (*b, z1), (*a, z1)]; two_(k, T if j == 1 else SCH, V)
        [schlauch(k, SCH2, [(x * 1.03, y * 1.01, z) for x, y in A], [.035] * 7, 4, 'v') for z in (-.72, -.24, .24, .72)]
        k.rod(HO, (0, .55, -.75), (0, .55, .85), .085, 7); lat(k, [(.1, 0), (.12, .08), (.08, .2), (0, .26)], BRZ, 8, (0, .55, .83), rx=PI / 2); [k.rod(ROPE, (0, .63, z), (0, 1.05, z), .014, 3) for z in (-.24, .24)]
        for a in (1, -1):
            for b in (1, -1): lat(k, [(0, -.04), (.19, -.04), (.19, .04), (0, .04)], [HO, HO2, HO], 9, (a * .44, .19, b * .42), rz=PI / 2, cap=False)
def n63_siege_0(k):                                                     # Belagerungswerkstatt: Halle, Rammbock unter Schilfdach, Wurfmaschine
    bod(k, 4.45, 4.45, GND); wegplatz(k, (0, 0, .8), 3.4, 2.2); haus(k, (-1.0, 0, -1.4), 2.2, 1.2, 1.18, 0, (0,), (0,), .6, .82, (-.8, .8), (-.7, 0, .7), (), (0,), tep=(.5, 0, .9, .65), luke=(-.65, 0, 0)); laube(k, (1.15, 0, -1.4), 1.85, 1.15, 1.02, 3); karren(k, (1.15, .07, -1.35), .1, .85, 'ziegel'); ramme(k, (-.95, 0, .7), .25, 1.05); onager(k, (.75, 0, .85), -.2, .82, 4); ziegel(k, (1.75, 0, .5), 2, 3, 3, .2); lt(k, (-.1, 0, 1.0), -1.2, GB, 'tuch', 1, HAUT2); lt(k, (.05, 0, .1), .7, T, 'helm'); palme(k, (-2.0, 0, -.35), .95); [banner63(k, (q * 2.05, 0, 2.02), 1.5, 0, a) for q, a in ((1, 'stern'), (-1, 'loewe'))]; k.mark('spots', (-.1, 0, 1.9), PI)
def n63_castle_0(k):                                                    # Stadtfestung: doppelt hohes blaues Tor, vier Türme, glasierte Mauern mit Löwenreihen, Palast mit Dachgarten
    bod(k, 6.0, 6.0, GND); A = 2.2; platz(k, (0, 0, 1.2), 1.5, 3.2); [turm(k, (q * A, 0, z), 1.05, 1.8 if z > 0 else 2.05, 0, None, (0, 1, 2, 3)) for q in (1, -1) for z in (A, -A)]
    mauer(k, (A - .5, -A), (-A + .5, -A), 1.15, .36); mauer(k, (A, A - .5), (A, -A + .5), 1.15, .36, loew=4); mauer(k, (-A, -A + .5), (-A, A - .5), 1.15, .36, loew=4); mauer(k, (-A + .5, A), (-1.2, A), 1.15, .36); mauer(k, (1.2, A), (A - .5, A), 1.15, .36)
    with k.at((0, 0, A)): torbau(k, .92, 1.25, 1.1, 1.7, .5, 8, False); [borte(k, (0, 1.5, e * .255), 1.1, .14, 0 if e > 0 else PI) for e in (1, -1)]; bx(k, T, (0, 1.7, 0), (1.12, .1, .6), ohne=(1, 4, 5)); flach(k, DA, eck(1.12, .6), 1.8); [zinne(k, (x, 1.8, e * .25), .2, .2, .08) for x in (-.33, 0, .33) for e in (1, -1)]; [turm(k, (q * .88, 0, .06), .66, 2.05, 0, .95, zs=.27, zb=.17, fe=(0,)) for q in (1, -1)]
    with k.at((-.45, 0, -1.2)): haus(k, (0, 0, 0), 2.1, 1.15, 1.75, 0, (0,), (0,), .46, .8, (-.75, .75), (-.65, 0, .65), (), (0,), stock=True, garten=(0, 0, 1.6, .7, ((0, -.45, 0, .9), (1, .1, 0, .7), (0, .55, 0, .8)), (0, 3)))
    with k.at((1.2, 0, -1.15)): absatz(k, (0, 0, 0), 1.15, 1.15, 1.2, .06); absatz(k, (0, 1.27, 0), .85, .85, .95, .05, (0, 1, 2, 3)); absatz(k, (0, 2.29, 0), .55, .55, .5, .03); kuebel_(k, (0, 2.86, 0), .5)
    haus(k, (-1.45, 0, .65), 1.4, .85, .82, PI / 2, (0,), (0,), .28, .5, (-.45, .45), (), (0,), (0,), tep=(0, 0, .75, .4), fy=.38); teich(k, (1.35, 0, .5), .7, .8); palme(k, (1.4, 0, 1.3), 1.2); [krug(k, (.85 + i * .22, 0, -.2), .95, (TON, LZ2, TON)[i]) for i in range(3)]; lt(k, (.0, 0, .45), .1, T, 'helm'); lt(k, (-.5, 0, 1.3), 1., T, 'helm', 1, HAUT2); lt(k, (.5, 0, .1), -.6, WS, 'frau', 1, HAUT3); [fahne(k, (q * A, 1.92, A), .9) for q in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def n63_store_0(k):                                                     # Speicher: Kornhaus mit drei gewölbten Silos, Krugreihe, Ochsenkarren
    bod(k, 4.4, 2.9, GND); haus(k, (-1.15, 0, -.55), 1.75, 1.35, 1.12, 0, (0,), (0,), .46, .72, (-.62, .62), (-.5, .5), (), (0,), tep=(.4, 0, .7, .7), luke=(-.45, 0, 0))
    for i in range(3): x = .25 + i * .72; lat(k, [(.36, 0), (.36, .12), (.33, .12), (.33, .62), (.37, .64), (.37, .72), (.27, .95), (.12, 1.1), (.0, 1.14)], [LZ2, LZ2, (LZ, LZ3, LZ)[i], GL, T, LZ3, LZ, LZ3], 10, (x, 0, -.75), cap=False); fl(k, GL, [(x + a, b + .0, -.4) for a, b in bogen_(.28, .4)]); fl(k, HO2, [(x + a, b, -.39) for a, b in bogen_(.18, .32)]); [perle(k, GB, (x + math.sin(a) * .345, .57, -.75 + math.cos(a) * .345), .028) for a in (-.9, -.3, .3, .9)]
    rind(k, (1.5, 0, .75), PI / 2, .8); karren(k, (.62, 0, .75), PI / 2, .85); [krug(k, (-.5 + i * .24, 0, .45 + .1 * (i % 2)), .95, (TON, LZ2, TON)[i]) for i in range(3)]; [sck(k, (x, 0, z), 1., c) for x, z, c in ((-2.0, .5, WS), (-1.8, .7, T))]; lt(k, (1.95, 0, .5), -.8, GB, 'tuch', 1, HAUT2); lt(k, (-1.0, 0, .75), .2, T, 'band'); fahne(k, (2.05, 0, 1.15), 1.35); k.mark('spots', (0, 0, 1.25), PI)
def n63_wood_0(k):                                                      # Holzplatz am Palmenhain: Stammstapel, Sägebock, Schilfhaus
    bod(k, 4.4, 2.9, GND); schilfhaus(k, (-1.4, 0, -.4), 1.2, 1.5, 1.02, .0, 4); stp(k, (.4, 0, -.8), 4, 5, 1.4, .1, 0, 0x9a7046, HOH); [k.beam(HO2, (.45 + q * .38, 0, .4 + e * .16), (.45 + q * .38, .55, .4 - e * .16), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; k.rod(0xa87e50, (-.2, .52, .4), (1.15, .52, .4), .1, 7); bx(k, EIS_, (.47, .48, .4), (.02, .28, .9), (.25, 0, 0), ohne=()); lt(k, (.47, 0, .95), PI, T, 'tuch', 1, HAUT2); lt(k, (.47, 0, -.12), 0, GB, 'band'); [palme(k, (x, 0, z), s) for x, z, s in ((1.55, -.95, 1.45), (1.95, -.2, 1.15))]; k.cyl(0x9a7046, (1.5, 0, .55), .16, .22, 8); axe(k, (1.52, .18, .57), .4, .3); [k.blob((SCH, SCH3)[i % 2], (-1.6 + i * .3, .1, .85), (.1, .1, .3), 0, .05) for i in range(3)]; [bx(k, T, (-1.6 + i * .3, .02, .85), (.21, .19, .06)) for i in range(3)]; fahne(k, (2.0, 0, 1.1), 1.35); k.mark('spots', (0, 0, 1.25), PI)
def n63_stone_0(k):                                                     # Ziegelhof: Lehmgrube, Trockenreihen, Brennöfen, Stapel blauer Ziegel (Babylon baute mit Ziegeln, nicht mit Stein)
    bod(k, 4.4, 2.9, GND); [brennofen(k, (x, 0, -.85), 0, s) for x, s in ((-1.6, 1.05), (-.62, 1.15))]; [k.rock(c, p, d, 12) for c, p, d in ((LZ2, (.85, .16, -1.0), (.5, .4, .3)), (0xa8783e, (1.4, .24, -1.0), (.5, .55, .32)), (LZ, (1.85, .14, -.7), (.32, .4, .4)))]; flach(k, 0x8a6236, [(1.25 + .55 * math.cos(a), -.2 + .3 * math.sin(a)) for a in [i / 9 * TAU for i in range(9)]], .064)
    [bx(k, (LZ, LZ3, LZ2)[(i + j) % 3], (-.55 + i * .2, .055, .2 + j * .16), (.16, .06, .12)) for i in range(5) for j in range(3)]; ziegel(k, (-1.75, 0, .45), 3, 4, 2, .1); ziegel(k, (-1.15, 0, .62), 3, 3, 2, -.15, (GL3, GL, GB)); markise(k, (1.75, 0, .55), .8, .8, .8, 0, 3); ziegel(k, (1.75, 0, .55), 3, 4, 2, 0, (GB, WS, GB)); lt(k, (.75, 0, .2), 1.2, T, 'tuch', 1, HAUT2); lt(k, (-.2, 0, -.05), .2, GB, 'band'); lt(k, (-1.1, 0, -.1), PI, WS, 'tuch', 1, HAUT3); karren(k, (.45, 0, 1.0), PI / 2, .75, 'ziegel'); fahne(k, (2.05, 0, 1.15), 1.35); k.mark('spots', (.0, 0, 1.3), PI)
def n63_harbor_0(k):                                                    # Hafen am Euphrat: Kaimauer aus blauen Ziegeln, Lagerhaus, Turm, zwei Stege, runde Korbboote
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, PECH, (0, -.45, -.25), (4.3, .6, .98)); kacheln(k, (0, -.45, .25), 4.3, .6, 0, .4, .15); borte(k, (0, .0, .256), 4.3, .13); [bx(k, mix(PFL, PFL2, k.R()), (-1.95 + i * .43, .15, -.25), (.415, .035, 1.07), ohne=(0,)) for i in range(10)]
    haus(k, (-.85, 0, -1.75), 2.4, 1.15, 1.18, 0, (0,), (0,), .46, .74, (-.85, .85), (-.8, 0, .8), (), (0,), garten=(-.45, 0, 1.2, .65, ((0, 0, 0, .8),), (0, 3)), tep=(.7, 0, .7, .6)); turm(k, (1.4, 0, -1.75), 1.05, 1.95, 0, None, (0, 1, 2, 3), (.32, .56), (1, 2), False); [steg(k, x, .62, .27, 2.1, (HO, HOH), HO2) for x in (-1.35, 1.35)]; quffa(k, (.05, -.12, 1.0), 1.15, .3, 'krug'); quffa(k, (.1, -.12, 1.95), .85, 1., 'korn'); quffa(k, (-2.0, -.12, 1.3), .62, .5, 'ziegel')
    with k.at((.55, .185, -.05)): k.beam(HO2, (0, 0, 0), (0, 1.2, 0), .09, .09, 0); k.beam(HO, (0, 1.05, -.35), (0, 1.5, .72), .06, .06, 0); k.blob(LZ2, (0, 1.0, -.38), (.11, .11, .11), 0, .08); k.rod(ROPE, (0, 1.48, .68), (0, .85, .68), .01, 3); krug(k, (0, .52, .68), .9); bx(k, T, (0, .85, 0), (.12, .16, .12), ohne=())
    ziegel(k, (1.75, .185, -.5), 3, 3, 2, .1); [krug(k, (x, .185, z), 1., c) for x, z, c in ((-2.0, -.5, TON), (-1.75, -.4, LZ2), (-1.95, -.2, TON))]; ballen(k, (-.35, .185, -.45)); sck(k, (-.08, .185, -.5), 1., WS); lt(k, (-1.35, .22, .9), 0, T, 'tuch', 1, HAUT2); lt(k, (1.35, .22, 1.2), .2, GB, 'band'); lt(k, (.15, .185, -.35), .6, WS, 'frau', 1, HAUT3); mast(k, (2.02, .18, .1), 1.5, .6, .42); mast(k, (-2.02, .18, .1), 1.5, .6, .42); palme(k, (-2.0, .0, -.95), 1.05); k.mark('spots', (.1, .19, .1), 0)
# ====================================================================== Mauern
def n63_walls_c(k):                                                     # Eckturm: tiefblaue Glasurziegel, Rosettenband, Löwe, Stufenzinnen
    k.ao = .6; k.aos = .5; bx(k, LZ2, (0, 0, 0), (.74, .12, .74)); bx(k, GL2, (0, .12, 0), (.68, .98, .68), ohne=(0, 1))
    for r in range(4):
        with k.at((0, 0, 0), r * PI / 2): kacheln(k, (0, .12, .346), .692, .98, 0, .35, .163); borte(k, (0, .12, .35), .7, .05, 0, 'linie'); borte(k, (0, .94, .352), .7, .13); loewe(k, (0, .54, .352), .15, 0, r in (1, 2))
    bx(k, T, (0, 1.1, 0), (.8, .11, .8), ohne=(1,)); flach(k, DA, eck(.8, .8), 1.21); [zinne(k, (a * .28, 1.21, b * .36), .22, .24, .08) for a in (1, -1) for b in (1, -1)]; [zinne(k, (b * .36, 1.21, 0), .22, .24, .08, PI / 2) for b in (1, -1)]
def n63_walls_a(k):                                                     # Mauerstück: glasierte Ziegel, schreitender Löwe, Rosettenband, zwei Stufenzinnen
    k.ao = .6; k.aos = .35; bx(k, LZ2, (.375, 0, 0), (.75, .1, .3), ohne=(0, 4, 5))
    for e in (1, -1):
        with k.at((.375, 0, 0), 0 if e > 0 else PI): kacheln(k, (0, .1, .125), .75, .66, 0, .37, .165); qd(k, GB, (0, .1, .131), (.75, .04)); borte(k, (0, .63, .131), .75, .13); loewe(k, (-.02, .4, .133), .15, 0, e < 0)
    bx(k, T, (.375, .76, 0), (.75, .08, .31), ohne=(0, 1, 4, 5)); flach(k, LZ2, [(0, .155), (.75, .155), (.75, -.155), (0, -.155)], .84); [zinne(k, (x, .84, .075), .22, .2, .1) for x in (.1875, .5625)]
def torblatt(k, w, h, n=10):
    P = bogen_(w, h, n); [k.add([(x, y + .02, e * .035) for x, y in P], [tuple(range(len(P)))[::e]], T, 't', jit=.02) for e in (1, -1)]
    for e in (0, PI):
        with k.at((0, 0, 0), e): qd(k, HO2, (0, .02, .042), (.03, h - .02)); [bx(k, BRZ, (0, y, .036), (w * .98, .06, .016), ohne=(3,)) for y in (.2, .62)]; [perle(k, GB, (q * x, y + .03, .056), .024) for y in (.2, .62) for x in (.16, .4) for q in (1, -1)]; [rosette(k, q * w * .24, .92, .045, .09) for q in (1, -1)]
def n63_gates(k):                                                       # Tor in der Art des Ischtar-Tors: zwei blaue Türme mit Löwen und Rosetten, Rundbogen, Stufenzinnen
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for q in (1, -1):
        with k.at((q * 1.95, 0, 0)):
            bx(k, LZ2, (0, 0, 0), (.54, .1, .3)); bx(k, GL2, (0, .1, 0), (.54, .66, .24), ohne=(0, 1))
            for e in (0, PI):
                with k.at((0, 0, 0), e): kacheln(k, (0, .1, .125), .54, .66, 0, .27, .165); qd(k, GB, (0, .1, .131), (.54, .04)); borte(k, (0, .63, .131), .54, .13)
            bx(k, T, (0, .76, 0), (.54, .08, .31), ohne=(1,)); flach(k, LZ2, eck(.54, .31), .84); zinne(k, (.06 * q, .84, .075), .22, .2, .1)
        turm(k, (q * 1.2, 0, 0), .84, 1.8, 0, .98, fe=(), zs=.29, zb=.18)
    torbau(k, 1.3, 1.32, 1.58, 1.6, .5, 12, False); [borte(k, (0, 1.45, e * .255), 1.56, .15, 0 if e > 0 else PI) for e in (1, -1)]; bx(k, T, (0, 1.6, 0), (1.56, .1, .58), ohne=(1, 4, 5)); flach(k, DA, eck(1.56, .58), 1.7); [zinne(k, (x, 1.7, e * .24), .21, .2, .08) for x in (-.52, -.17, .17, .52) for e in (1, -1)]
    with k.part('door', (0, 0, 0)): torblatt(k, 1.27, 1.29)
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_63|fhome_63_\d(_[bc])?|uniq_63|n63_\w+)$', n)}
