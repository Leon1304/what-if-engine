# Volk 36 Araber (Abbasiden), frei nach der Geschichte: helle gebrannte Ziegel mit sichtbaren Lagen, runde Stützpfeiler wie in Samarra, Hufeisen- und Kielbögen,
# türkise Kacheln mit achtzackigen Sternen, gerippte Kuppeln mit Kielprofil, Windtürme mit Bogenöffnungen, Spiralturm, Erker aus Holzgitter, Höfe mit Wasserläufen und Palmen.
# Frühe Zeit: Lehmhäuser, schwarze Ziegenhaarzelte, Schilfhäuser. Nur Ornamente, keine Schrift und keine religiösen Zeichen.
# Spielerfarbe in Kachelbändern, Zeltbahnen, Sonnensegeln, Teppichen, Behängen und Fahnen.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Volksbau Haus der Weisheit, alle Bauten, Mauern, Tor.
from imm import *
from schlank import kiste, schlauch
from mathutils import Matrix
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
ZI, ZI2, ZI3 = 0xf2c795, 0xd8a06c, 0xb27a50                              # Ziegel hell, Lage, Sockel
PU, PU2 = 0xf6e6cb, 0xe3cba4                                            # Stuck, Dachestrich
LE, LE2, LE3 = 0xcfa070, 0xbb8a5b, 0x966a45                             # Lehm
TK, TK2, KOB = 0x2fa89c, 0x1b7f7b, 0x235066                             # Kacheln türkis, dunkeltürkis, nachtblau
HO, HO2, HOD = 0x9c6236, 0x74452a, 0x472a1c                             # Holz
SZ, SZ2 = 0x38302e, 0x4d423d                                            # Ziegenhaar
SCH, SCH2 = 0xd8bd78, 0xb89a55                                          # Schilf
DUNK, HAUT, GND, ROT, WE, GE = 0x2a1c17, 0xb98052, 0xc49a66, 0xa63f33, 0xf6f1e6, 0xe2a93c
# ====================================================================== Grundformen
def ar(k, p, ry=0, c=T, s=1., tb=WE):
    """Zierfigur mit Turban"""
    leute(k, p, ry, c, HAUT, s); x, y, z = p; lat(k, [(.045, .425), (.072, .445), (.066, .485), (.02, .52)], tb, 7, (x, y, z), s=s, m=mt(tb))
def kielP(w, h, H=None):
    """Umriss Kielbogen von links unten nach rechts unten"""
    r = w / 2; H = H or w * .82; y = h - H; L = [(-r, 0), (-r, y), (-r * .95, y + H * .3), (-r * .72, y + H * .58), (-r * .4, y + H * .77), (-r * .13, y + H * .88)]; return L + [(0, h)] + [(-a, b) for a, b in reversed(L)]
def hufP(w, h, n=10):
    """Umriss Hufeisenbogen"""
    r = w / 2; y = h - r; A = [math.radians(215 - 250 * i / n) for i in range(n + 1)]; q = r * .82; return [(-q, 0)] + [(r * math.cos(a), y + r * math.sin(a)) for a in A] + [(q, 0)]
def bild(k, c, P, z=0., m=None): k.add([(x, y, z) for x, y in P], [tuple(reversed(range(len(P))))], c, m or mt(c), jit=.01)
def bogenwand(k, p, w, h, d, P, c=ZI, ry=0, seiten=(1, -1), oben=True, rand=None, hinten=True):
    """Wand w × h × d mit echter Bogenöffnung (Umriss P); rand = Farbe eines Streifens um den Bogen"""
    n = len(P); a = n // 2
    with k.at(p, ry):
        for s in (1, -1) if hinten else (1,):
            z = s * d / 2
            for e in (1, -1):                                           # Streifen von der Leibung zur Außenkante, damit nichts über die Öffnung greift
                A = [(e * abs(x), y) for x, y in P[:a + 1]] + [(0, h)]; m = len(A); k.add([(x, y, z) for x, y in A] + [(e * w / 2, y, z) for x, y in A], [q if e * s > 0 else q[::-1] for i in range(m - 1) if A[i + 1][1] - A[i][1] > 1e-4 for q in ((i, m + i, m + i + 1, i + 1),)], c, mt(c), jit=0)
        V = [(x, y, z) for z in (d / 2, -d / 2) for x, y in P]; k.add(V, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], tint(c, .86) if c != T else c, mt(c), jit=.02)
        if oben: k.add([(-w / 2, h, d / 2), (w / 2, h, d / 2), (w / 2, h, -d / 2), (-w / 2, h, -d / 2)], [(0, 1, 2, 3)], c, mt(c))
        for e in seiten: k.add([(e * w / 2, 0, d / 2), (e * w / 2, 0, -d / 2), (e * w / 2, h, -d / 2), (e * w / 2, h, d / 2)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], c, mt(c))
        if rand:
            cy = P[1][1]; R = [(x * 1.0 + (.05 if x > 0 else -.05 if x < 0 else 0), y + (.055 if y >= cy and i not in (0, n - 1) else 0)) for i, (x, y) in enumerate(P)]; k.add([(x, y, d / 2 + .012) for x, y in P + R], [(i, n + i, n + i + 1, i + 1) for i in range(n - 1)], rand, mt(rand), jit=.02)
def bogengang(k, p, w, h, d, n, o=.72, oh=.8, c=ZI, ry=0, form=kielP, rand=TK, hinten=True):
    """Reihe von n offenen Bögen"""
    q = w / n
    with k.at(p, ry): [bogenwand(k, (-w / 2 + q * (i + .5), 0, 0), q, h, d, form(q * o, h * oh), c, 0, ((-1,) if i == 0 else ()) + ((1,) if i == n - 1 else ()), True, rand, hinten) for i in range(n)]
def stern(k, p, r, c=WE, c2=None):
    """Achtzackiger Stern, Blick +z"""
    x, y, z = p; disc(k, c, (x, y, z), r, 4); disc(k, c, (x, y, z + .002), r, 4, None, PI / 4); c2 and disc(k, c2, (x, y, z + .006), r * .48, 8)
def fries(k, w, d, y, h=.13, c=TK, seiten='vhlr', c2=WE):
    """Kachelband mit Sternen, dazwischen Rauten in Spielerfarbe"""
    bx(k, c, (0, y, 0), (w + .03, h, d + .03)); [bx(k, PU, (0, y + q, 0), (w + .045, .014, d + .045)) for q in (-.014, h)]
    for q, L, o, r in (('v', w, d / 2, 0), ('h', w, d / 2, PI), ('r', d, w / 2, PI / 2), ('l', d, w / 2, -PI / 2)):
        if q in seiten:
            with k.at((0, y + h / 2, 0), r): n = max(3, round(L / .24) | 1); [stern(k, (-L / 2 + L * (i + .5) / n, 0, o + .02), h * .42, c2) if i % 2 == 0 else disc(k, T, (-L / 2 + L * (i + .5) / n, 0, o + .02), h * .38, 4) for i in range(n)]
def feld(k, p, w, h, ry=0, c=TK, n=2, m=3):
    """Kachelfeld mit Sternmuster"""
    with k.at(p, ry): qd(k, PU, (0, -.03, .008), (w + .06, h + .06)); qd(k, c, (0, 0, .014), (w, h)); [stern(k, (-w / 2 + w * (i + .5) / n, h * (j + .5) / m, .02), min(w / n, h / m) * .46, WE if (i + j) % 2 == 0 else GE, KOB) for i in range(n) for j in range(m)]
def krone(k, w, d, y, c=ZI, s=.2, seiten='vhlr'):
    """Zinnen in Form kleiner Kielbögen"""
    P = [(-.5, 0), (.5, 0), (.5, .55), (.28, .85), (0, 1.15), (-.28, .85), (-.5, .55)]
    def eine(t): q = s * .3; n = 7; V = [(x * s, yy * s, z) for z in (q, -q) for x, yy in P]; k.add(V, [tuple(range(n)), tuple(reversed(range(n, 2 * n)))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(1, n)], c, mt(c), jit=.05)
    for q, L, o, r in (('v', w, d / 2, 0), ('h', w, d / 2, PI), ('r', d, w / 2, PI / 2), ('l', d, w / 2, -PI / 2)):
        if q in seiten:
            n = max(2, round(L / (s * 1.55)))
            for i in range(n):
                with k.at((0, y, 0), r), k.at((-L / 2 + L * (i + .5) / n, 0, o - s * .32)): eine(i)
def lagen(k, w, h, d, c=ZI, st=.26, y0=.2):
    """Durchlaufende dunklere Ziegellagen und einzelne vorstehende Steine"""
    y = y0
    while y < h - .08: bx(k, tint(c, .84), (0, y, 0), (w + .012, .022, d + .012), ohne=(0, 1)); y += st
    for _ in range(int((w + d) * 2.2)):
        q = tint(c, k.R(.78, 1.12)); yy = k.R(.14, h - .12)
        if k.r.random() < w / (w + d): bx(k, q, (k.R(-.44, .44) * w, yy, k.pick((1, -1)) * d / 2), (.13, .05, .03))
        else: bx(k, q, (k.pick((1, -1)) * w / 2, yy, k.R(-.44, .44) * d), (.03, .05, .13))
def tor(k, p, w=.34, h=.62, ry=0, c=HO2, rahm=T, art=hufP, feld_=TK):
    """Tür im Hufeisen- oder Kielbogen, Kachelrahmen, Beschläge"""
    with k.at(p, ry):
        bx(k, PU, (0, 0, .015), (w + .24, h + .17, .05)); qd(k, feld_, (0, 0, .043), (w + .18, h + .14)); [stern(k, (e * (w / 2 + .045), h + .08, .048), .04) for e in (1, -1)]; bild(k, rahm, art(w + .1, h + .05), .05); bild(k, c, art(w, h), .057); qd(k, HOD, (0, 0, .062), (.014, h * .94)); [qd(k, GE, (e * w * .2, h * y, .062), (w * .3, .022)) for e in (1, -1) for y in (.22, .56)]; bx(k, PU2, (0, 0, .13), (w + .2, .05, .2))
def fen(k, p, w=.16, h=.3, ry=0, art=kielP, rahm=PU, gitter=True):
    """Bogenfenster mit warmem Licht und schrägem Gitter"""
    with k.at(p, ry):
        bild(k, rahm, art(w + .09, h + .07), .012); bild(k, GLOW, art(w, h), .02, 'g')
        if gitter: q = w * .5; [k.add([(e * -q, y, .026), (e * -q, y + .016, .026), (e * q, y + w * .9 + .016, .026), (e * q, y + w * .9, .026)], [(0, 3, 2, 1) if e > 0 else (0, 1, 2, 3)], HO2, jit=0) for e in (1, -1) for y in (.01, h * .3)]
def nische(k, p, w=.3, h=.5, ry=0, c=PU, art=kielP, innen=DUNK):
    with k.at(p, ry): bild(k, c, art(w + .1, h + .06), .012); bild(k, innen, art(w, h), .02)
def luke(k, p, ry=0):
    with k.at(p, ry): qd(k, PU2, (0, -.02, .01), (.17, .2)); qd(k, DUNK, (0, 0, .016), (.11, .15)); qd(k, HO, (0, .065, .02), (.11, .018)); qd(k, HO, (0, 0, .02), (.018, .15))
def erker(k, p, w=.5, h=.52, t=.2, ry=0, dach=T):
    """Holzgitter-Erker: Kasten auf Konsolen, Rautengitter, kleine Bogenfenster, Schrägdach"""
    with k.at(p, ry):
        [k.beam(HOD, (e * w * .36, -.16, 0), (e * w * .36, 0, t * .8), .05, .05, 0) for e in (1, -1)]; bx(k, HO, (0, -.02, t / 2), (w + .05, .06, t + .04), ohne=()); bx(k, HO2, (0, .04, t / 2), (w, h - .08, t)); bx(k, HO, (0, h - .06, t / 2), (w + .05, .05, t + .04)); bx(k, HO, (0, h * .5, t / 2), (w + .02, .035, t + .02))
        k.add([(-w / 2 - .06, h - .01, t + .08), (w / 2 + .06, h - .01, t + .08), (w / 2 + .06, h + .1, 0), (-w / 2 - .06, h + .1, 0)], [(0, 1, 2, 3), (3, 2, 1, 0)], dach, mt(dach), jit=.02)
        for f, L, o, r in ((0, w, t, 0), (1, t, w / 2, PI / 2), (2, t, w / 2, -PI / 2)):
            with k.at((0, 0, t / 2 if f else 0), r):
                n = max(1, round(L / .17)); q = L / n
                for i in range(n):
                    x = -L / 2 + q * (i + .5); bild(k, GLOW, [(x + a, h * .55 + b) for a, b in kielP(q * .6, h * .32)], o + .006, 'g'); qd(k, HO, (x, h * .55, o + .01), (.014, h * .3)); [k.add([(x - e * q * .42, .07, o + .006), (x - e * q * .42, .09, o + .006), (x + e * q * .42, h * .47, o + .006), (x + e * q * .42, h * .47 - .02, o + .006)], [(0, 3, 2, 1) if e > 0 else (0, 1, 2, 3)], SCH, jit=0) for e in (1, -1)]
def kranz(k, p, w, d, h, y):
    """Kachelband auf Höhe y, Dach und Zinnen auf Höhe h für einen Aufbau an der Stelle p"""
    with k.at(p): fries(k, w, d, y, .15); sims(k, w, d, h); krone(k, w, d, h + .14, ZI, .15)
def balken(k, w, y, z, n=5, c=HO2, l=.13): [k.rod(c, (-w / 2 + w * (i + .5) / n, y, z), (-w / 2 + w * (i + .5) / n, y, z + l), .024, 5) for i in range(n)]
KP = [(.98, 0), (1.05, .13), (1.03, .32), (.9, .52), (.68, .7), (.4, .85), (.16, .96), (0, 1.12)]
def rippe(k, p, r, h=None, c=TK, n=12, tromm=.2, farb=T, spitz=True, fein=3, hell=None):
    """Gerippte Kuppel mit Kielprofil auf Trommel mit Farbband; n Rippen"""
    h = h or r * 1.12; x, y, z = p; hell = hell or tint(c, 1.22)
    if tromm: lat(k, [(r * 1.08, 0), (r * 1.08, tromm * .3), (r * 1.0, tromm * .3), (r * 1.0, tromm * .8), (r * 1.1, tromm * .8), (r * 1.1, tromm)], [PU, PU, farb, PU, PU], 16, p, cap=PU2)
    U_ = [(0, .9), (.33, 1.0), (.67, 1.0)] if fein == 3 else [(0, .92), (.5, 1.02)]; X = [((i + u) / n * TAU, f) for i in range(n) for u, f in U_]; N = len(X); y += tromm
    for j in range(len(KP) - 1):
        (a, b), (q, u) = KP[j], KP[j + 1]; g = lambda i, rr: rr * r * (1 - (1 - X[i % N][1]) * (1 if j < 4 else .5))
        V = [(math.sin(X[i][0]) * g(i, a), b * h, math.cos(X[i][0]) * g(i, a)) for i in range(N)] + [(math.sin(X[i][0]) * g(i, q), u * h, math.cos(X[i][0]) * g(i, q)) for i in range(N)]
        for t in range(len(U_)): k.add(V, [(i, (i + 1) % N, N + i) if q < 1e-3 else (i, (i + 1) % N, N + (i + 1) % N, N + i) for i in range(t, N, len(U_))], (hell if t == 1 else c) if fein == 3 else (c, hell)[t], jit=.03, M=Matrix.Translation((x, y, z)))
    if spitz: k.rod(GOLD, (x, y + h * 1.05, z), (x, y + h * 1.12 + r * .42, z), r * .04, 5); [k.ball(GOLD, (x, y + h * 1.12 + r * q, z), r * f, 0) for q, f in ((.08, .1), (.25, .07), (.42, .045))]
def halbturm(k, p, r, h, c=ZI, n=10, kappe=True):
    """Runder Stützpfeiler an der Mauer (Samarra)"""
    with k.at(p): lat(k, [(r * 1.12, 0), (r * 1.1, .12), (r, .12), (r * .94, h)], [ZI3, ZI3, c], n, cap=PU2); [lat(k, [(r * (1.0 - .05 * y / h) + .008, y), (r * (1.0 - .05 * y / h) + .008, y + .024)], tint(c, .84), n, cap=False) for y in [.3 + .3 * i for i in range(int((h - .35) / .3))]]; kappe and lat(k, [(r * 1.04, h - .07), (r * 1.04, h + .02)], PU, n, cap=PU2)
def rundturm(k, p, r, h, c=ZI, band=True, n=14, kr=True, s=.17):
    """Freistehender runder Ziegelturm mit Kachelband und Zinnenkranz"""
    halbturm(k, p, r, h, c, n, False)
    with k.at(p):
        if band: lat(k, [(r * .98, h - .34), (r * .98, h - .18)], TK, n, cap=False); lat(k, [(r * .985, h - .17), (r * .985, h - .1)], T, n, cap=False)
        if band:
            for i in range(n):
                with k.at((0, h - .26, 0), (i + .5) / n * TAU): stern(k, (0, 0, r * .98 * math.cos(PI / n) + .008), .058, WE if i % 2 else GE)
        lat(k, [(r * .96, h - .09), (r * 1.14, h - .02), (r * 1.14, h + .05)], [PU, PU], n, cap=PU2)
        if kr:
            m = max(6, round(TAU * r / (s * 1.6)))
            for i in range(m):
                with k.at((0, h + .05, 0), i / m * TAU): krone(k, s * 1.01, r * 2.24, 0, c, s, 'v')
def spirale(k, p, r, h, dreh=4, n=14, top=.3, c=ZI, haube=True):
    """Spiralturm: ansteigende Rampe um einen Kegel, oben ein kleiner Rundbau mit Zeltdach"""
    R_ = lambda u: r * (1 - u / (dreh + 1) * (1 - top)); H_ = lambda u: h * min(u, dreh) / dreh; X = lambda j: (math.sin(j / n * TAU), math.cos(j / n * TAU))
    with k.at(p):
        for i in range(n * (dreh + 1)):
            u, v = i / n, (i + 1) / n; (x0, z0), (x1, z1) = X(i), X(i + 1); a, b = R_(u), R_(v); y0, y1 = H_(u), H_(v); b0, b1 = (H_(u - 1), H_(v - 1)) if u >= 1 else (0, 0); m = .07; last = u >= dreh - 1e-6
            q0, q1 = max(b0, y0 - m), max(b1, y1 - m); k.add([(x0 * a, b0, z0 * a), (x1 * b, b1, z1 * b), (x1 * b, q1, z1 * b), (x0 * a, q0, z0 * a)], [(0, 1, 2, 3)], c if i % 2 else tint(c, .95), jit=.03); y1 - b1 > .02 and k.add([(x0 * a, q0, z0 * a), (x1 * b, q1, z1 * b), (x1 * b, y1, z1 * b), (x0 * a, y0, z0 * a)], [(0, 1, 2, 3)], T if u >= dreh - 1 else TK, 't' if u >= dreh - 1 else 'v', jit=.03)
            a2, b2 = (0, 0) if last else (R_(u + 1), R_(v + 1)); k.add([(x0 * a, y0, z0 * a), (x1 * b, y1, z1 * b), (x1 * b2, y1, z1 * b2), (x0 * a2, y0, z0 * a2)], [(0, 1, 2) if last else (0, 1, 2, 3)], PU2)
            if not last and i % 2 == 0 and u > .35:                      # blinde Nischen in der Wand
                mm = (i + .5) / n * TAU; hh = (y0 + y1) / 2 - (b0 + b1) / 2
                if hh > .26:
                    with k.at((0, (b0 + b1) / 2, 0), mm): bild(k, tint(c, .68), [(x, yy + .05) for x, yy in kielP(min(.13, a * .3), hh * .62)], (a + b) / 2 * math.cos(PI / n) + .012)
        if haube:
            q = r * top; [k.rod(HO, (math.cos(e) * q * .75, h, math.sin(e) * q * .75), (math.cos(e) * q * .75, h + .34, math.sin(e) * q * .75), .022, 4) for e in [i * TAU / 6 for i in range(6)]]; lat(k, [(q * 1.15, h + .32), (q * .75, h + .46), (0, h + .72)], T, 8, cap=False, m='t'); lat(k, [(0.001, h + .33), (q * 1.12, h + .33)], HO2, 8, cap=False, s=(1, 1, 1)); k.ball(GOLD, (0, h + .74, 0), .045, 0)
def windturm(k, p, h=1.8, w=.44, c=ZI):
    """Windturm: Ziegelschaft, oben je Seite zwei offene Kielbögen mit gekreuzten Leitwänden, Stangen, Kachelband"""
    with k.at(p):
        q = h * .62; bx(k, c, (0, 0, 0), (w, q, w)); y = .22
        while y < q - .05: bx(k, tint(c, .84), (0, y, 0), (w + .012, .02, w + .012), ohne=(0, 1)); y += .26
        bx(k, TK, (0, q - .1, 0), (w + .03, .09, w + .03)); bx(k, PU, (0, q, 0), (w + .08, .04, w + .08)); o = h * .32; [bx(k, HOD, (0, q + .04, 0), (w * 1.2, o, .03), (0, r, 0)) for r in (PI / 4, -PI / 4)]
        for a in range(4):
            with k.at((0, q + .04, 0), a * PI / 2): bogengang(k, (0, 0, w / 2 - .03), w, o, .05, 2, .7, .86, PU, rand=None, hinten=False)
        bx(k, T, (0, q + .04 + o, 0), (w + .04, .05, w + .04)); bx(k, PU2, (0, q + .09 + o, 0), (w + .1, .04, w + .1)); [k.rod(HO2, (-w * .72, h * .5, e * w * .3), (w * .72, h * .5, e * w * .3), .018, 4) for e in (1, -1)]
def sims(k, w, d, h, c=ZI, hoch=.12):
    """Flachdach mit Estrich und Brüstung"""
    bx(k, PU, (0, h - .01, 0), (w - .06, .03, d - .06)); [bx(k, c, (0, h, e * (d / 2 - .035)), (w, hoch, .07)) for e in (1, -1)]; [bx(k, c, (e * (w / 2 - .035), h, 0), (.07, hoch, d - .14)) for e in (1, -1)]; [bx(k, PU, (0, h + hoch, e * (d / 2 - .035)), (w + .03, .025, .1)) for e in (1, -1)]; [bx(k, PU, (e * (w / 2 - .035), h + hoch, 0), (.1, .025, d - .1)) for e in (1, -1)]
def bau(k, p, w, h, d, ry=0, c=ZI, tx=0., f=(), kachel=False, dach='flach', tuer=True, band=None, art=hufP, hf=.4):
    """Ziegelbau mit Lagen; dach = flach | krone | kuppel | None. f = x-Lagen der Fenster vorn"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d)); bx(k, ZI3 if c == ZI else LE3, (0, 0, 0), (w + .07, .1, d + .07)); lagen(k, w, h - (.2 if kachel else 0), d, c); tuer and tor(k, (tx, 0, d / 2 + .0), .3, min(.58, h * .74), art=art)
        [fen(k, (x, h * hf, d / 2 + .006), .15, .26) for x in f]; [luke(k, (e * w / 2, h * .55, 0), e * PI / 2) for e in (1, -1)]; [luke(k, (x * w, h * .55, -d / 2), PI) for x in ((-.25, .25) if w > 1.3 else (0,))]
        if kachel: fries(k, w, d, h - .18)
        if band: bx(k, band, (0, h - .1, 0), (w + .03, .06, d + .03))
        if dach in ('flach', 'krone'): sims(k, w, d, h, c)
        if dach == 'krone': krone(k, w, d, h + .14, c)
        if dach == 'kuppel': sims(k, w, d, h, c, .05); rippe(k, (0, h + .02, 0), min(w, d) * .4)
def lehm(k, p, w, h, d, ry=0, c=LE, tx=0., f=(), dach=True, tuer=True):
    """Lehmhaus: geböscht, runde Kanten der Brüstung, Palmstammbalken"""
    with k.at(p, ry):
        stumpf(k, c, (0, 0, 0), w + .1, d + .1, w - .02, d - .02, h); bx(k, LE3, (0, 0, 0), (w + .15, .08, d + .15)); balken(k, w * .9, h - .15, d / 2 - .02, max(3, round(w / .3))); [bx(k, mix(c, LE3, k.R(.2, .7)), (k.R(-.4, .4) * w, k.R(.15, .7) * h, d / 2 + .02), (.13, .045, .03)) for _ in range(int(w * 4))]
        if tuer: bx(k, HO, (tx, h * .68, d / 2 + .03), (.42, .06, .06)); qd(k, DUNK, (tx, 0, d / 2 + .055), (.28, h * .68)); tuch(k, (tx - .05, h * .68, d / 2 + .04), .2, h * .5, 0, T, WE, 3)
        [luke(k, (x, h * .42, d / 2 + .022)) for x in f]; [luke(k, (e * (w / 2 + .012), h * .5, 0), e * PI / 2) for e in (1, -1)]; luke(k, (0, h * .5, -d / 2 - .012), PI)
        if dach: bx(k, tint(c, 1.16), (0, h - .01, 0), (w - .06, .03, d - .06)); [k.rod(tint(c, 1.06), (-w / 2, h + .03, e * (d / 2 - .04)), (w / 2, h + .03, e * (d / 2 - .04)), .055, 6) for e in (1, -1)]; [k.rod(tint(c, 1.06), (e * (w / 2 - .04), h + .03, -d / 2), (e * (w / 2 - .04), h + .03, d / 2), .055, 6) for e in (1, -1)]
def zelt(k, p, w=1.5, d=1., h=.72, ry=0, offen=True):
    """Schwarzes Ziegenhaarzelt: drei Firststangen, hängende Bahnen, gewebte Streifen, Abspannseile"""
    with k.at(p, ry):
        n = 6; X = [-w / 2 + w * i / n for i in range(n + 1)]; F = [h * (1 if i % 2 else .86) for i in range(n + 1)]; F[0] = F[-1] = h * .62
        V = lambda i: [(X[i], h * .06, -d * .62), (X[i], F[i] * .62, -d * .42), (X[i], F[i], 0), (X[i], F[i] * .82, d * .34), (X[i], F[i] * .7, d * .56)]
        for i in range(n):
            a, b = V(i), V(i + 1); [k.add([a[j], a[j + 1], b[j + 1], b[j]], [(0, 1, 2, 3), (3, 2, 1, 0)], T if i in (1, 4) else (SZ, SZ2)[i % 2], 't' if i in (1, 4) else 'v', jit=.05) for j in range(4)]
            k.add([a[4], b[4], (b[4][0], b[4][1] - .09, b[4][2] + .01), (a[4][0], a[4][1] - .09, a[4][2] + .01)], [(3, 2, 1, 0), (0, 1, 2, 3)], (WE, ROT)[i % 2], jit=.02)
        for e, i in ((1, n), (-1, 0)): a = V(i); k.add([(a[0][0], 0, a[0][2])] + a + [(a[4][0], 0, a[4][2])], [(0, 1, 2, 3, 4, 5, 6), (6, 5, 4, 3, 2, 1, 0)], SZ2, jit=.03)
        for i in (1, 3, 5): k.rod(HO, (X[i], 0, 0), (X[i], F[i] + .07, 0), .024, 4); k.rod(HO, (X[i], 0, d * .55), (X[i], F[i] * .72, d * .55), .02, 4); k.rod(ROPE, (X[i], F[i] * .7, d * .56), (X[i], .05, d * .56 + .32), .009, 3)
        teppich(k, (0, 0, d * .2), w * .8, d * .55); [k.ball(c, (x, .11, -.05), (.11, .06, .09), 0, 0, (0, 0, 0), m=mt(c)) for x, c in ((-w * .28, ROT), (-w * .1, T), (w * .22, GE))]
def schilf(k, p, l=1.7, w=1.05, h=.95, ry=0):
    """Schilfhaus der Marschen: Bogenrippen aus Schilfbündeln, Mattendach, Gitterfront. Achse entlang z"""
    with k.at(p, ry):
        n = 8; A = [(-w / 2 * math.cos(i / n * PI), h * math.sin(i / n * PI) ** .8) for i in range(n + 1)]; m = 6
        for j in range(m): z0, z1 = l * (j / m - .5), l * ((j + 1) / m - .5); [k.add([(A[i][0], A[i][1], z1), (A[i + 1][0], A[i + 1][1], z1), (A[i + 1][0], A[i + 1][1], z0), (A[i][0], A[i][1], z0)], [(0, 1, 2, 3)], T if j in (1, 4) and 2 <= i <= 5 else (SCH, tint(SCH, .92))[(i + j) % 2], 't' if j in (1, 4) and 2 <= i <= 5 else 'v', jit=.05) for i in range(n)]
        for j in range(m + 1): z = l * (j / m - .5); schlau(k, SCH2, [(x * 1.02, y + .012, z) for x, y in A], .038)
        for e in (1, -1):
            z = e * (l / 2 - .03); k.add([(x, y, z) for x, y in A], [tuple(range(n + 1))[::-1] if e > 0 else tuple(range(n + 1))], tint(SCH, .8)); [k.rod(SCH2, (e * x, 0, z + e * .03), (e * x, h * math.sqrt(max(0, 1 - (2 * x / w) ** 2)) ** .8, z + e * .03), .045, 5) for x in (-.3, .3)]
        with k.at((0, 0, l / 2 - .02)): bild(k, SCH, kielP(.44, .66), .02); bild(k, DUNK, kielP(.32, .56), .03); [k.rod(SCH2, (-.28, y, .05), (.28, y, .05), .016, 4) for y in (.72,)]
def schlau(k, c, P, r): schlauch(k, c, P, [r] * len(P), 5)
def teppich(k, p, w=.8, d=.5, ry=0, c=T):
    """Teppich mit Bordüre und Sternen"""
    with k.at(p, ry): y = .062; bx(k, ROT if c == T else T, (0, y, 0), (w, .012, d)); bx(k, c, (0, y + .008, 0), (w * .87, .01, d * .8)); [bx(k, q, (w * u, y + .013 + o, 0), (.1, .008, .1), (0, r, 0)) for u in (-.27, 0, .27) for q, o, r in ((WE, 0, 0), (WE, .001, PI / 4))]; [bx(k, WE, (e * w * .52, y, 0), (.03, .008, d * .92)) for e in (1, -1)]
def rinne(k, a, b, w=.16):
    """Wasserlauf in Ziegeleinfassung"""
    L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): bx(k, 0x3f9fb0, (0, .04, 0), (L, .045, w)); bx(k, 0x86d4d8, (0, .05, 0), (L * .9, .038, w * .3)); [bx(k, PU, (0, 0, e * (w / 2 + .035)), (L, .11, .07)) for e in (1, -1)]
def becken(k, p, r=.42, strahl=True):
    """Achteckiges Becken mit Kachelrand"""
    with k.at(p): lat(k, [(r * 1.22, 0), (r * 1.2, .14), (r, .14), (r, .1)], [TK, PU, TK2], 8, ph=PI / 8, cap=0x3f9fb0); lat(k, [(r * .7, .105), (r * .5, .106)], 0x86d4d8, 8, ph=PI / 8, cap=0x55b4c0); strahl and (lat(k, [(.05, .1), (.035, .26), (.12, .32), (.1, .33)], PU, 8, cap=0x86d4d8), k.cone(0xc9f0f0, (0, .33, 0), .035, .18, 5))
def garten(k, p, w=1., d=.6, ry=0):
    """Beet mit Granatäpfeln und Blumen zwischen Ziegelkanten"""
    beet(k, p, w, d, max(3, round(w / .22)), ry, (0xd3402f, 0x7fae4a, 0xf0b63a, 0x6a9a44, 0xe07ab0), PU)
def krug(k, p, s=1.): topf(k, p, s, 0xc07a4c, TK, 1)
def kamel(k, p, ry=0, s=1., c=0xcaa06a): nag(k, p, ry, c, s, True, 0x8a6238, 'camel')
def ross(k, p, ry=0, c=0x6e4128, s=1.): nag(k, p, ry, c, s, True)
def segel(k, p, w=1., d=.8, h=.85, ry=0, n=6):
    """Sonnensegel auf vier Stangen"""
    with k.at(p, ry): [k.rod(HO2, (x * w / 2, 0, z * d / 2), (x * w / 2, h - (.12 if z > 0 else 0), z * d / 2), .024, 4) for x in (1, -1) for z in (1, -1)]; awn(k, (0, h + .01, -d / 2), w * 1.08, d * 1.1, .14, n, T, WE)
def mauer(k, a, b, h=.6, d=.22, c=ZI, kr=True):
    L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): bx(k, ZI3 if c == ZI else LE3, (0, 0, 0), (L + .03, .09, d + .07)); bx(k, c, (0, 0, 0), (L, h, d)); [bx(k, tint(c, .84), (0, y, 0), (L + .01, .022, d + .012), ohne=(0, 1)) for y in [.22 + .24 * i for i in range(int((h - .2) / .24))]]; bx(k, PU, (0, h, 0), (L + .01, .035, d + .05)); kr and krone(k, L, d * .5, h + .035, c, .17, 'v')
def rundmauer(k, r, a0, a1, h=.55, d=.2, n=10, c=LE, p=(0, 0, 0), kr=False):
    """Bogenstück einer runden Mauer (wie die runde Stadt); Winkel ab +z"""
    with k.at(p):
        for i in range(n):
            a, b = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n; m = (a + b) / 2; L = 2 * (r + d / 2) * math.sin(abs(b - a) / 2) + .01
            with k.at((math.sin(m) * r * math.cos((b - a) / 2), 0, math.cos(m) * r * math.cos((b - a) / 2)), m): bx(k, LE3 if c != ZI else ZI3, (0, 0, 0), (L, .09, d + .07)); bx(k, c, (0, 0, 0), (L, h, d)); bx(k, tint(c, .84), (0, h * .5, 0), (L + .004, .022, d + .012)); bx(k, PU if c == ZI else tint(c, 1.12), (0, h, 0), (L, .04, d + .05)); kr and krone(k, L, d * .5, h + .04, c, .17, 'v')
def portal(k, p, w=1.2, h=1.5, d=.5, ow=.62, oh=1.02, ry=0, c=ZI, tief=True, kr=True):
    """Torbau mit Kielbogen, Kachelzwickeln und Sternfries"""
    with k.at(p, ry):
        bogenwand(k, (0, 0, 0), w, h, d, kielP(ow, oh), c, rand=T); bx(k, ZI3, (-w * .5 + (w - ow) / 4, 0, 0), ((w - ow) / 2 + .05, .1, d + .06)); bx(k, ZI3, (w * .5 - (w - ow) / 4, 0, 0), ((w - ow) / 2 + .05, .1, d + .06)); fries(k, w, d, h - .2, .15, TK, 'vh' if d > .3 else 'v'); [feld(k, (e * (ow / 2 + (w - ow) / 4 + .01), .2, d / 2), (w - ow) / 2 * .52, oh * .62, 0, TK, 1, 4) for e in (1, -1)]
        [stern(k, (e * ow * .42, oh * .97, d / 2 + .014), .07, GE, T) for e in (1, -1)]; bx(k, PU, (0, h, 0), (w + .06, .04, d + .06)); kr and krone(k, w, d, h + .04, c, .18, 'vh')
        if tief: bild(k, DUNK, kielP(ow, oh), -d / 2 + .03); tor(k, (0, 0, -d / 2 + .02), ow * .56, oh * .62)
def bude(k, p, art=0, ry=0):
    """Basarstand: Stoffe, Gewürze, Glas und Lampen, Datteln"""
    with k.at(p, ry):
        segel(k, (0, 0, 0), .95, .62, .9); bx(k, HO, (0, .26, .1), (.88, .05, .38)); [bx(k, HO2, (x, 0, .1), (.05, .26, .32)) for x in (-.38, .38)]; tuch(k, (0, .29, .27), .86, .2, 0, T, WE, 7)
        if art == 0: [k.rod(c, (x, .355, -.05), (x, .355, .26), .045, 7, m=mt(c)) for x, c in ((-.3, ROT), (-.18, T), (-.06, TK), (.06, GE), (.18, T))]; [k.rod(c, (x, .435, -.05), (x, .435, .26), .045, 7, m=mt(c)) for x, c in ((-.24, TK), (-.12, GE), (0, ROT))]
        elif art == 1: [(korb(k, (x, .31, .1), .7, None), k.cone(c, (x, .36, .1), .08, .12, 7)) for x, c in ((-.3, 0xd9702a), (-.1, GE), (.1, ROT), (.3, 0x7f9a4a))]
        elif art == 2: [lat(k, [(.03, 0), (.07, .05), (.05, .11), (.02, .16)], c, 6, (x, .31, .1), m='g' if i % 2 == 0 else None) for i, (x, c) in enumerate(((-.3, 0x6ae0d0), (-.15, TK), (0, 0xffc860), (.15, KOB), (.3, 0xf08a70)))]; [(k.rod(BRONZE, (x, .78, .15), (x, .7, .15), .006, 3), k.ball(GLOW, (x, .66, .15), .045, 0, m='g')) for x in (-.25, .25)]
        else: [korb(k, (x, .31, .1), .9, c) for x, c in ((-.28, 0x6a3a1c), (0, 0xe08a2c), (.28, 0x8a2f3a))]
        ar(k, (.05, 0, -.14), 0, (TK2, 0x7a4a70, KOB, 0x8a5a30)[art], .95, T)
def lampe(k, p, h=.9):
    """Hängelampe an gebogenem Bronzestab"""
    x, y, z = p; k.rod(BRONZE, p, (x, y + h, z), .022, 5); k.cyl(BRONZE, p, .09, .04, 7); lat(k, [(.02, 0), (.075, .05), (.06, .12)], TK, 7, (x, y + h - .02, z), cap=False); k.ball(GLOW, (x, y + h + .11, z), .05, 0, m='g'); k.cone(BRONZE, (x, y + h + .13, z), .055, .09, 6)
def fahne(k, p, h=1.6): mast(k, p, h, .6, .42)
def reif(k, c, r, t=.03, d=.012, n=18, ry=0, rx=0, rz=0, p=(0, 0, 0)):
    """Flacher Metallring um die y-Achse"""
    with k.at(p, ry, 1, rx, rz): lat(k, [(r - d, -t), (r, -t), (r, t), (r - d, t), (r - d, -t)], c, n, cap=False)
def armille(k, p, r=.4, s=1.):
    """Armillarsphäre: Ringe um eine Erdkugel auf Bronzegestell"""
    with k.at(p, 0, s):
        lat(k, [(.2, 0), (.1, .08), (.05, .14), (.05, .26)], [TK, PU, BRONZE], 8); y = .28 + r; [schlau(k, BRONZE, [(math.cos(a) * r * t, y - r * u, math.sin(a) * r * t) for t, u in ((.12, 1.12), (.7, 1.0), (1.1, .5), (1.12, 0))], .02) for a in (.78, 2.35, 3.93, 5.5)]
        q = (0, y, 0); reif(k, GOLD, r * 1.1, .035, .02, 20, p=q); reif(k, GOLD, r, .025, .015, 18, rx=PI / 2, p=q); reif(k, GOLD, r * .96, .025, .015, 18, rz=PI / 2, p=q); reif(k, T, r * .9, .04, .015, 18, rx=.42, p=q); reif(k, BRONZE, r * .84, .02, .012, 16, rx=.42, rz=.6, p=q); k.ball(KOB, q, r * .24, 1); k.rod(GOLD, (0, y - r * 1.0, 0), (0, y + r * 1.15, 0), .012, 4)
def astrolab(k, p, r=.32, ry=0):
    """Astrolabium: Scheibe mit Gradkranz, Netz und Zeiger, Blick +z"""
    with k.at(p, ry):
        rng(k, GOLD, (0, 0, -.02), r, .035, 18); disc(k, BRONZE, (0, 0, .018), r * .86, 16); disc(k, GOLD, (0, r * .18, .023), r * .56, 14); disc(k, BRONZE, (0, r * .18, .028), r * .46, 14); [qd(k, GOLD, (0, -r * .8, .032), (.02, r * 1.6)) for _ in (0,)]; qd(k, GOLD, (0, -.01, .033), (r * 1.6, .02)); [stern(k, (math.sin(a) * r * q, math.cos(a) * r * q, .036), r * .09, WE) for a, q in ((.5, .6), (1.9, .66), (3.6, .55), (5.1, .62), (5.9, .3))]
        with k.at((0, 0, .04), 0, 1, 0, .6): bx(k, T, (0, -r * .92, 0), (.035, r * 1.84, .015))
        k.ball(GOLD, (0, 0, .05), r * .1, 0); lat(k, [(r * .12, r * .96), (r * .1, r * 1.16)], GOLD, 6, (0, 0, 0)); k.ball(GOLD, (0, r * 1.24, 0), r * .1, 0)
def buch(k, p, ry=0, s=1.):
    """Buch auf Klappständer"""
    with k.at(p, ry, s): [k.beam(HO, (e * .12, 0, .06), (-e * .12, .24, -.04), .2, .02, 0) for e in (1, -1)]; k.add([(-.17, .27, .07), (0, .22, .07), (.17, .27, .07), (-.17, .33, -.12), (0, .28, -.12), (.17, .33, -.12)], [(0, 1, 4, 3), (1, 2, 5, 4), (3, 4, 1, 0), (4, 5, 2, 1)], WE); k.add([(-.14, .272, .04), (-.03, .24, .04), (-.03, .29, -.09), (-.14, .322, -.09)], [(0, 1, 2, 3)], T, 't')
def regal(k, p, ry=0, w=.8, h=.9):
    """Bücherwand mit farbigen Rücken"""
    with k.at(p, ry):
        bx(k, HO2, (0, 0, 0), (w, h, .2)); [bx(k, HOD, (0, .06 + j * h * .31, .08), (w - .08, h * .25, .06)) for j in range(3)]; n = int(w / .07)
        [bx(k, k.pick((ROT, TK2, GE, KOB, T, HO)), (-w / 2 + .08 + i * (w - .16) / (n - 1), .06 + j * h * .31, .1), (.045, h * k.R(.16, .23), .06)) for j in range(3) for i in range(n)]
# ====================================================================== Haupthallen (4 × 4)
def hall_0_36(k):                                                       # Lager an der Oase: großes schwarzes Fürstenzelt, Lehmhaus, runde Lehmmauer, Brunnen, Kamele
    bod(k, 5.85, 5.85, GND); rundmauer(k, 2.72, PI * .62, PI * 1.38, .5, .22, 9); rundmauer(k, 2.72, PI * .24, PI * .5, .42, .2, 4); lehm(k, (1.35, 0, -1.45), 1.25, .85, 1.1, -.35); lehm(k, (-1.55, 0, -1.55), 1.0, .72, .95, .4, LE2)
    with k.at((-.15, 0, -.35)): zelt(k, (0, 0, 0), 2.9, 1.7, 1.25)
    with k.at((1.55, 0, 1.0)): lat(k, [(.42, 0), (.4, .26), (.29, .26), (.29, .16)], [LE2, PU2, LE3], 10, cap=0x3f8fae); [k.beam(HO2, (e * .34, .2, 0), (e * .1, 1.0, 0), .06, .06, 0) for e in (1, -1)]; k.rod(HO, (-.2, .95, 0), (.2, .95, 0), .035, 5); k.rod(ROPE, (0, .95, 0), (0, .36, 0), .012, 3); lat(k, [(.05, .28), (.08, .4)], HO, 6, cap=False)
    [palm(k, (x, 0, z), s) for x, z, s in ((2.35, .35, 1.35), (2.1, 1.75, 1.1), (-2.3, -.45, 1.3), (-2.45, .35, 1.0), (.35, -2.35, 1.2))]; kamel(k, (-1.7, 0, 1.2), .7); kamel(k, (-1.15, 0, 1.75), 1.0, .92, 0xb88a56); [ballen(k, (x, 0, z), 1.) for x, z in ((.55, 1.45), (.8, 1.65), (.45, 1.75))]; feuerstelle(k, (-.2, 0, 1.25), 1.2); [krug(k, (x, 0, z), 1.) for x, z in ((1.0, .55), (1.12, .72))]
    ar(k, (-.45, 0, .95), .4); ar(k, (.15, 0, 1.05), -.6, TK2, 1., T); [fahne(k, (e * 1.05, 0, 2.2), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.4), PI)
def hall_1_36(k):                                                       # Statthalterhof: Ziegelbau mit runden Pfeilern, gerippte Kuppel, Windturm, Wasserlauf, Palmen
    bod(k, 5.85, 5.85, GND); bau(k, (0, 0, -1.55), 4.1, 1.25, 1.5, 0, ZI, 0, (-1.55, -1.1, 1.1, 1.55), True, 'krone', False); [halbturm(k, (e * x, 0, z), .22, 1.3) for e in (1, -1) for x, z in ((2.05, -.82), (2.05, -2.28))]; portal(k, (0, 0, -.8), 1.3, 1.65, .5, .66, 1.12); rippe(k, (0, 1.3, -1.6), .62, .72); windturm(k, (1.55, 1.2, -1.95), 1.25, .46); erker(k, (-1.35, .72, -.8), .56, .46)
    bogengang(k, (-2.2, 0, .45), 1.7, .78, .16, 3, ry=PI / 2); bx(k, PU2, (-2.42, .78, .45), (.6, .05, 1.76)); bx(k, T, (-2.42, .83, .45), (.36, .012, 1.4)); tuch(k, (-2.11, .78, .45), 1.6, .12, PI / 2, T, WE, 9); bx(k, ZI, (-2.66, 0, .45), (.12, .78, 1.72))
    rinne(k, (0, -.4), (0, .75)); becken(k, (0, 0, 1.15), .42); rinne(k, (.5, 1.15), (1.75, 1.15)); [garten(k, (x, 0, z), .85, .5) for x, z in ((1.1, .55), (1.1, 1.75))]; segel(k, (2.05, 0, .1), 1.0, .85, .95); teppich(k, (2.05, 0, .1), .8, .55)
    rundmauer(k, 2.75, PI * .12, PI * .34, .42, .18, 5, ZI); rundmauer(k, 2.75, -PI * .34, -PI * .12, .42, .18, 5, ZI); [palm(k, (x, 0, z), s) for x, z, s in ((-1.35, 1.6, 1.25), (2.35, 1.35, 1.1), (-2.55, -.75, 1.2))]; kamel(k, (-1.2, 0, .55), -.6); ar(k, (2.0, .07, .1), -.4, TK2, 1., T); ar(k, (-.5, 0, 1.8), .5); [fahne(k, (e * .95, 0, 2.55), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
def hall_2_36(k):                                                       # Palast der runden Stadt: grüne Rippenkuppel über dem Thronsaal, Spiralturm, Rundtürme, vier Wasserläufe
    bod(k, 5.9, 5.9, GND, 22); pfl(k, (0, 0, 1.15), 3.6, 2.6, PU, PU2, .42)
    bau(k, (0, 0, -1.55), 3.5, 1.35, 1.75, 0, ZI, 0, (-1.45, -.98, .98, 1.45), True, 'krone', False); [halbturm(k, (x, 0, -2.45), .2, 1.38) for x in (-1.2, -.4, .4, 1.2)]
    bx(k, ZI, (0, 1.35, -1.6), (1.9, .55, 1.45)); kranz(k, (0, 0, -1.6), 1.9, 1.45, 1.9, 1.7); [fen(k, (x, 1.42, -.87), .13, .22) for x in (-.7, .7)]; rippe(k, (0, 1.95, -1.6), .84, 1.05, 0x1f9080, 14, .3)
    with k.at((0, 3.75, -1.6)): k.blob(GOLD, (0, .16, 0), (.05, .05, .11), 0, 0); [k.rod(GOLD, (x, .13, z), (x, -.0, z * 1.3), .012, 3) for x in (.03, -.03) for z in (.07, -.07)]; k.rod(GOLD, (0, .18, .08), (0, .28, .14), .025, 4); k.rod(GOLD, (0, .2, 0), (0, .33, 0), .03, 5); k.ball(GOLD, (0, .36, 0), .03, 0); k.rod(T, (.05, .2, -.1), (.05, .34, .28), .01, 3, m='t')      # Reiter mit Lanze als Wetterzeichen
    portal(k, (0, 0, -.6), 1.5, 1.95, .5, .78, 1.35); [erker(k, (e * 1.22, .78, -.675), .52, .46) for e in (1, -1)]
    with k.at((-2.15, 0, -1.75)): bx(k, ZI, (0, 0, 0), (1.35, .32, 1.35)); fries(k, 1.35, 1.35, .16, .12, TK, 'vl'); spirale(k, (0, .32, 0), .62, 2.55, 4)
    rundturm(k, (2.2, 0, -1.75), .52, 2.05); windturm(k, (2.2, 2.05, -1.75), 1.0, .42)
    rundmauer(k, 2.72, PI * .16, PI * .52, .72, .2, 8, ZI, kr=True); rundmauer(k, 2.72, -PI * .52, -PI * .16, .72, .2, 8, ZI, kr=True); [rundturm(k, (e * 1.02, 0, 2.42), .34, 1.35, s=.15) for e in (1, -1)]; portal(k, (0, 0, 2.42), 1.42, 1.32, .3, .84, 1.0, tief=False)
    becken(k, (0, 0, 1.0), .46); [rinne(k, a, b) for a, b in (((0, -.3), (0, .48)), ((0, 1.5), (0, 2.2)), ((.52, 1.0), (1.7, 1.0)), ((-1.7, 1.0), (-.52, 1.0)))]; [garten(k, (e * 1.1, 0, .42), .8, .45) for e in (1, -1)]; [palm(k, (e * x, 0, z), s) for e in (1, -1) for x, z, s in ((1.75, 1.45, 1.1), (2.25, .3, 1.25))]; [hang(k, (e * .62, 1.45, -.3), .24, .6) for e in (1, -1)]
    [lampe(k, (e * .62, 0, 1.75)) for e in (1, -1)]; [ar(k, (e * .5, 0, .2), 0) for e in (1, -1)]; ar(k, (.9, 0, 1.5), -.6, TK2, 1., T); [fahne(k, (e * 1.72, 0, 2.35), 1.9) for e in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def dachgut(k, p):
    x, y, z = p; bx(k, SCH, (x, y, z), (.42, .02, .3)); [k.ball(c, (x + u, y + .03, z + v), .035, 0) for u, v, c in ((-.12, -.06, 0x7a3a1c), (0, .05, 0x7a3a1c), (.12, -.04, 0xc4602a), (.05, -.08, 0x7a3a1c))]
def fhome_36_0(k):                                                      # a: Lehmhaus mit Palmwedeldach davor, Datteln auf dem Dach
    bod(k, 2.85, 2.85, GND); lehm(k, (-.2, 0, -.55), 1.55, .82, 1.1, 0, LE, -.2, (.35,)); [k.rod(HO2, (x, 0, .55), (x, .66, .55), .03, 5) for x in (-.25, .5)]; k.add([(-.42, .74, .02), (.68, .74, .02), (.68, .62, .72), (-.42, .62, .72)], [(3, 2, 1, 0), (0, 1, 2, 3)], SCH); [k.rod(0x86a04a, (-.38 + i * .2, .76, .02), (-.42 + i * .21, .63, .8), .035, 4, .3) for i in range(6)]; dachgut(k, (-.45, .83, -.6)); tuch(k, (.3, .83, -.0), .5, .3, 0, T, WE, 5)
    palm(k, (1.05, 0, -.75), 1.05); [krug(k, (x, 0, z), 1.) for x, z in ((.95, .2), (1.08, .38))]; fahne(k, (-1.15, 0, .6), 1.2)
def fhome_36_0_b(k):                                                    # b: schwarzes Zelt mit Ziege und Feuerstelle
    bod(k, 2.85, 2.85, GND); zelt(k, (-.05, 0, -.45), 1.95, 1.2, .95); nag(k, (.85, 0, .75), -.9, 0x5a4030, .55, False, 0x2a1d16); nag(k, (.45, 0, 1.05), -.5, 0xe8dcc4, .5, False, 0xb8a488); feuerstelle(k, (-.35, 0, .85)); ballen(k, (-1.0, 0, .5), .9); krug(k, (-.85, 0, .75), .9); palm(k, (-1.1, 0, -.95), 1.0); fahne(k, (1.2, 0, .2), 1.2)
def fhome_36_0_c(k):                                                    # c: Schilfhaus der Marschen mit kleinem Boot
    bod(k, 2.85, 2.85, GND); schilf(k, (-.3, 0, -.35), 1.75, 1.15, .98); wasser(k, (.82, 0, .35), .7, 1.4, 0x3f9fb0, 0x86d4d8, .07, LE2)
    with k.at((.82, .08, .35), .15): boot(k, .95, .13, HO2)
    [k.rod(0x8aa04c, (x, .05, z), (x + .03, k.R(.4, .6), z), .014, 3, .4) for x, z in ((.55, -.25), (.62, -.32), (1.08, -.3), (1.1, .95), (1.02, 1.0), (.55, .98))]; [stp(k, (-1.0, 0, .85), 2, 3, .5, .06, .3, SCH2, SCH)]; ar(k, (-.3, 0, .9), .5, TK2, .95, T); fahne(k, (-1.15, 0, .4), 1.2)
def boot(k, L, w, c, m=None):
    """Schmales Boot mit hochgezogenen Enden"""
    U_ = [(-.5, .05, .2), (-.3, .8, .09), (0, 1., .07), (.3, .8, .09), (.5, .05, .24)]; V = []
    for z, b, y in U_: V += [(-w * b, y, z * L), (w * b, y, z * L), (-w * b * .5, -.03, z * L * .86), (w * b * .5, -.03, z * L * .86)]
    k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a + 4, a + 5, a + 1, a))], c, jit=.05); [k.tube(m or HO, [(e * w * b, y + .008, z * L) for z, b, y in U_], .016, 4) for e in (1, -1)]
def fhome_36_1(k):                                                      # a: Ziegelhaus mit Gittererker, Beet und Palme
    bod(k, 2.9, 2.9, GND); bau(k, (-.15, 0, -.55), 1.75, 1.15, 1.2, 0, ZI, -.45, (), False, 'flach', band=TK); erker(k, (.32, .5, .05), .56, .46); segel(k, (-.45, 1.16, -.75), .8, .6, .52); dachgut(k, (.4, 1.18, -.75)); garten(k, (.35, 0, .75), .9, .42); palm(k, (1.1, 0, -.35), 1.1); krug(k, (-.95, 0, .3), 1.1); mauer(k, (-1.3, 1.2), (-.4, 1.2), .3, .14, ZI, False); fahne(k, (1.2, 0, .55), 1.4)
def fhome_36_1_b(k):                                                    # b: Haus des Töpfers: gerippte Ziegelkuppel, Brennofen, türkise Ware
    bod(k, 2.9, 2.9, GND); bau(k, (-.35, 0, -.6), 1.35, .85, 1.2, 0, ZI, 0, (-.42, .42)); rippe(k, (-.35, .86, -.6), .5, .55, ZI2, 10, .1, T, False, 3, ZI)
    with k.at((.85, 0, -.55)): lat(k, [(.38, 0), (.36, .3), (.26, .55), (.13, .7), (.12, .86)], [ZI3, ZI2, ZI3, ZI2], 10, cap=DUNK); bild(k, EMBER, kielP(.22, .3), .39, 'g'); bild(k, ZI3, kielP(.3, .36), .383); k.mark('smoke', (0, .95, 0)); k.mark('fire', (0, .15, .42))
    bx(k, HO, (.45, .2, .7), (1.1, .04, .3)); [bx(k, HO2, (x, 0, .7), (.05, .2, .26)) for x in (0., .9)]; [topf(k, (.02 + i * .22, .24, .7), .62, (TK, KOB, TK2, PU, TK)[i], WE, i % 3) for i in range(5)]; [topf(k, (x, 0, z), 1.1, c, TK, 0) for x, z, c in ((.2, 1.1, 0xc07a4c), (.5, 1.15, TK), (-.95, .45, 0xc07a4c))]; ar(k, (.4, 0, .4), 0, T); segel(k, (-.75, 0, .65), .7, .5, .75, 0, 5); fahne(k, (-1.25, 0, .15), 1.4)
def fhome_36_1_c(k):                                                    # c: Hofhaus mit Windturm, Bogengang und Wasserlauf
    bod(k, 2.9, 2.9, GND); bau(k, (.15, 0, -.8), 1.95, .95, .85, 0, ZI, .5, (-.55, 0), False, 'flach', band=T); windturm(k, (-.55, .92, -.9), 1.1, .4); bogengang(k, (-1.12, 0, .3), 1.25, .75, .14, 2, .74, .82, ry=PI / 2); bx(k, PU2, (-1.18, .75, .3), (.5, .05, 1.3)); rinne(k, (.1, -.1), (.1, .55)); becken(k, (.1, 0, .85), .3); palm(k, (1.1, 0, .2), 1.05); teppich(k, (-.7, 0, .75), .55, .4); garten(k, (.95, 0, 1.0), .55, .4); fahne(k, (-.55, 0, 1.25), 1.4)
def fhome_36_2(k):                                                      # a: Stadthaus: zwei Geschosse, Kielportal, zwei Erker, Kachelband, Dachgarten
    bod(k, 2.95, 2.95, GND); bau(k, (0, 0, -.55), 2.05, 1.65, 1.35, 0, ZI, 0, (), True, 'krone', False); bx(k, PU, (0, .8, -.55), (2.09, .05, 1.39)); portal(k, (0, 0, .15), .85, 1.12, .24, .44, .8, kr=False); [erker(k, (e * .68, .92, .125), .5, .46) for e in (1, -1)]; [fen(k, (e * .7, .26, .125), .15, .28) for e in (1, -1)]; fen(k, (0, 1.17, .125), .15, .24); segel(k, (-.35, 1.65, -.7), .85, .6, .55); [k.blob(0x7fae4a, (.4 + i * .2, 1.76, -.75), (.1, .1, .1), 0) for i in range(3)]; pfl(k, (0, 0, .85), 2.0, .8, PU, PU2); becken(k, (.72, 0, .88), .24, False); palm(k, (-1.1, 0, .65), 1.15); lampe(k, (.42, 0, 1.2), .75); fahne(k, (1.25, 0, .5), 1.4)
def fhome_36_2_b(k):                                                    # b: Haus der Gelehrten: türkise Rippenkuppel, Bogengang, Hofbecken
    bod(k, 2.95, 2.95, GND); bau(k, (0, 0, -.65), 2.0, 1.1, 1.15, 0, ZI, 0, (-.65, .65), True, 'flach'); rippe(k, (0, 1.12, -.65), .55, .64); bogengang(k, (0, 0, .28), 2.0, .85, .14, 4, .74, .84); bx(k, PU2, (0, .85, .16), (2.06, .05, .44)); tuch(k, (0, .88, .37), 1.98, .12, 0, T, WE, 11); becken(k, (0, 0, .92), .32); [palm(k, (e * 1.12, 0, .85), 1.0) for e in (1,)]; teppich(k, (-.8, 0, .85), .6, .42); buch(k, (-.8, .07, .85), .3, .8); fahne(k, (-1.25, 0, .35), 1.5)
def fhome_36_2_c(k):                                                    # c: Kaufmannshaus: Eckturm mit Windfang, Erker, Warenhof
    bod(k, 2.95, 2.95, GND); bau(k, (.25, 0, -.65), 1.75, 1.45, 1.1, 0, ZI, .3, (), True, 'krone'); [fen(k, (.25 + x, .85, -.1), .14, .25) for x in (-.1, .22)]; erker(k, (.9, .72, -.1), .42, .46); rundturm(k, (-.85, 0, -.6), .42, 1.6, s=.14); windturm(k, (-.85, 1.6, -.6), .9, .36); segel(k, (-.75, 0, .75), 1.05, .7, .85); [ballen(k, (x, 0, z), 1.) for x, z in ((-.95, .7), (-.65, .8))]; [krug(k, (x, 0, z), 1.) for x, z in ((-.35, .65), (.95, .4))]; kamel(k, (.55, 0, .85), -.9, .9); fahne(k, (1.25, 0, 1.0), 1.5)
# ====================================================================== Volksbau: Haus der Weisheit
def uniq_36(k):                                                         # Haus der Weisheit: Bibliothek mit großer Rippenkuppel, runde Sternwarte mit Armillarsphäre, Astrolabium, Lesehof mit Becken
    bod(k, 4.45, 4.45, GND, 22); pfl(k, (0, 0, 1.05), 3.7, 1.9, PU, PU2, .42)
    bau(k, (-.7, 0, -1.2), 2.75, 1.3, 1.6, 0, ZI, 0, (1.13,), True, 'krone', False); rippe(k, (-.7, 1.35, -1.25), .74, .88, 0x1f9080, 14, .28); portal(k, (-.7, 0, -.36), 1.1, 1.6, .36, .6, 1.08)
    regal(k, (-1.55, 0, -.3), 0, .5, .8); [halbturm(k, (x, 0, -2.02), .17, 1.3) for x in (-1.75, -.7, .35)]
    rundturm(k, (1.35, 0, -1.15), .74, 1.85, n=16, kr=False); lat(k, [(.86, 1.9), (.86, 2.0), (.8, 2.0), (.8, 1.93)], [PU, PU, PU2], 16, (1.35, 0, -1.15), cap=PU2)
    [k.rod(BRONZE, (1.35 + math.sin(a) * .82, 1.98, -1.15 + math.cos(a) * .82), (1.35 + math.sin(a) * .82, 2.2, -1.15 + math.cos(a) * .82), .015, 4) for a in [i / 10 * TAU for i in range(10)]]; reif(k, GOLD, .83, .015, .02, 16, p=(1.35, 2.2, -1.15)); armille(k, (1.35, 1.93, -1.15), .52); tor(k, (1.35, 0, -.42), .3, .55); astrolab(k, (1.35, 1.14, -.4), .34)
    becken(k, (0, 0, .95), .5); [rinne(k, a, b) for a, b in (((-.7, -.1), (-.7, .95)), ((-.7, .95), (-.55, .95)), ((.55, .95), (1.75, .95)))]
    for x, z, r, c in ((-1.45, .6, .4, TK2), (-1.2, 1.55, 2.4, T), (1.15, 1.5, -2.6, KOB)): teppich(k, (x, 0, z), .75, .55, r * .1); buch(k, (x + .12, .07, z + (.1 if r < 1 else -.1)), r, .85); ar(k, (x - .1, .04, z), r, c, .85, T if c != T else WE)
    bx(k, HO, (1.35, .3, .35), (.7, .05, .4)); [bx(k, HO2, (1.35 + x, 0, .35), (.05, .3, .32)) for x in (-.28, .28)]; k.ball(KOB, (1.5, .52, .35), .13, 1); reif(k, GOLD, .16, .015, .012, 14, rx=.4, p=(1.5, .52, .35)); buch(k, (1.2, .35, .4), .1, .55)
    [palm(k, (x, 0, z), s) for x, z, s in ((-1.95, 1.2, .95), (1.95, 1.35, 1.1))]; [lampe(k, (e * .62, 0, 1.9), .8) for e in (1, -1)]; [fahne(k, (e * 1.95, 0, 1.85), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
# ====================================================================== Höfe (3 × 3)
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .42, 0), .035, 5); lat(k, [(.08, .3), (.13, .42), (.1, .56), (.05, .6)], [SCH, SCH2, SCH], 7); k.ball(SCH, (0, .68, 0), .07, 0); rundschild(k, (.02, .44, .14), .13)
def rundschild(k, p, r=.17, ry=0, rx=0, c=T):
    """Runder Lederschild mit Buckeln"""
    with k.at(p, ry, 1, rx): rng(k, BRONZE, (0, 0, -.02), r, .025, 12); disc(k, c, (0, 0, .012), r * .88, 12); stern(k, (0, 0, .018), r * .5, WE, GE); k.ball(BRONZE, (0, 0, .03), r * .14, 0)
def schilde(k, P, ry=0, rx=-.12): [rundschild(k, (x, y, z), .18, ry, rx, T if i % 2 == 0 else HO2) for i, (x, y, z) in enumerate(P)]
def n36_barracks_0(k):                                                  # Aufgebot: zwei schwarze Zelte, Lehmhaus, Sandplatz, Rundschilde
    bod(k, 4.45, 4.45, GND); [zelt(k, (x, 0, -1.35), 1.55, 1.15, .9, r) for x, r in ((-1.25, .12),)]; lehm(k, (.95, 0, -1.4), 1.9, .85, 1.0, 0, LE, .3, (-.4,)); sand(k, (0, 0, .75), 2.7, 1.6); schilde(k, [(-.2 + i * .42, .2, -.72) for i in range(5)]); stand_(k, (1.85, 0, .6), -PI / 2, .9, 'spear', 5, HO2); [puppe(k, (x, 0, .75), r) for x, r in ((-.7, .3), (.7, -.3))]; [ar(k, (x, 0, 1.35), PI) for x in (-.7, .65)]; rundmauer(k, 2.15, -PI * .6, -PI * .3, .4, .2, 4); palm(k, (-1.85, 0, 1.45), 1.1); [fahne(k, (e * 1.6, 0, 1.9), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.5), PI)
def n36_barracks_1(k):                                                  # Garnison wie in Samarra: lange Front mit runden Pfeilern, Kielportal, Übungsplatz
    bod(k, 4.45, 4.45, GND); bau(k, (0, 0, -1.5), 3.6, 1.2, 1.1, 0, ZI, 0, (-1.05, 1.05), True, 'krone', False); [halbturm(k, (x, 0, z), .21, 1.28) for x in (-1.75, 1.75, -.62 * 2.2, .62 * 2.2) for z in (-.97, -2.03)]; portal(k, (0, 0, -.88), 1.15, 1.65, .42, .6, 1.08); rippe(k, (0, 1.25, -1.6), .4, .46, tromm=.14, n=10); sand(k, (0, 0, .75), 2.6, 1.5); schilde(k, [(e * x, .2, -.62) for e in (1, -1) for x in (.82, 1.15)]); stand_(k, (-1.75, 0, .55), PI / 2, .9, 'spear', 5, HO2); stand_(k, (1.75, 0, .55), -PI / 2, .9, 'bow', 4, HO2); [ar(k, (x, 0, z), r) for x, z, r in ((-.5, .7, .5), (0, .95, 0), (.5, .7, -.5))]; [lampe(k, (e * .72, 0, -.4), .8) for e in (1, -1)]; [fahne(k, (e * 1.9, 0, 1.75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n36_range_0(k):                                                     # Bogenplatz an der Lehmmauer, Zelt
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.0, -1.85), (.75, -1.85), .95, .28, LE, False); [target(k, (x, 0, -1.4), 0, 1.) for x in (-1.5, -.7, .1)]; lehm(k, (1.4, 0, -1.35), 1.15, .8, 1.05, 0, LE2); zelt(k, (-1.1, 0, 1.05), 1.4, .9, .85, PI); stand_(k, (1.6, 0, .1), -PI / 2, .9, 'bow', 4, HO2); [ar(k, (x, 0, .2), PI, c) for x, c in ((-.7, T), (.1, TK2))]; [krug(k, (x, 0, z), 1.) for x, z in ((1.2, .55), (1.4, .7))]; palm(k, (1.8, 0, 1.3), 1.2); fahne(k, (.55, 0, 1.75), 1.5); k.mark('spots', (0, 0, 1.7), PI)
def n36_range_1(k):                                                     # Schule der Bogner: Bogengang mit Segel, Rundturm, Scheiben
    bod(k, 4.45, 4.45, GND); mauer(k, (-2.05, -1.9), (.8, -1.9), .95, .28); [nische(k, (x, .12, -2.045), .32, .58, PI, PU, kielP, ZI2) for x in (-1.7, -1.0, -.3, .4)]; [target(k, (x, 0, -1.5), 0, 1.05) for x in (-1.6, -.85, -.1)]; rundturm(k, (1.45, 0, -1.2), .62, 2.0); tor(k, (1.45, 0, -.6), .28, .54); fen(k, (1.45, 1.1, -.6), .14, .26); bogengang(k, (-.55, 0, .95), 2.7, .92, .16, 4, .74, .84); bogengang(k, (-.55, 0, .35), 2.7, .92, .16, 4, .74, .84, rand=None); bx(k, PU2, (-.55, .92, .65), (2.78, .06, .82)); tuch(k, (-.55, .98, 1.06), 2.76, .13, 0, T, WE, 13); [bx(k, T, (-.55 + x, .98, .65), (.3, .012, .8)) for x in (-.9, 0, .9)]; [ar(k, (x, 0, -.1), PI, c) for x, c in ((-1.5, T), (-.75, TK2), (0, T))]; stand_(k, (1.7, 0, .35), -PI / 2, .8, 'bow', 4, HO2); palm(k, (1.75, 0, 1.2), 1.1); [fahne(k, (e * 1.95, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n36_stable_0(k):                                                    # Kamelpferch: Palmwedeldach, Tränke, Kamele und Pferd
    bod(k, 4.45, 4.45, GND); bx(k, LE, (0, 0, -1.95), (3.5, .9, .2)); bx(k, LE3, (0, 0, -1.95), (3.56, .09, .27)); [bx(k, LE, (e * 1.7, 0, -1.5), (.18, .9, .8)) for e in (1, -1)]; [k.rod(HO2, (x, 0, -.95), (x, .85, -.95), .045, 6) for x in (-1.7, -.57, .57, 1.7)]
    k.add([(-1.95, 1.05, -2.1), (1.95, 1.05, -2.1), (1.95, .86, -.72), (-1.95, .86, -.72)], [(3, 2, 1, 0), (0, 1, 2, 3)], SCH2); [k.rod((0x86a04a, SCH, 0x9aa858)[i % 3], (-1.85 + i * .264, 1.08, -2.1), (-1.88 + i * .268, .87, -.6), .06, 4, .45) for i in range(15)]; tuch(k, (0, .87, -.7), 3.6, .16, 0, T, WE, 13)
    [kamel(k, (x, 0, -1.4), r, .95, c) for x, r, c in ((-1.1, .1, 0xcaa06a), (.05, -.15, 0xb88a56), (1.15, .1, 0xe0c090))]; [rail(k, a, b, HO2, .36) for a, b in (((-2.0, -.75), (-2.0, 1.85)), ((2.0, -.75), (2.0, 1.85)), ((-2.0, 1.85), (-.55, 1.85)), ((.55, 1.85), (2.0, 1.85)))]; kamel(k, (-1.0, 0, .6), .7); ross(k, (1.05, 0, .7), -.6, 0xe8dcc8); trough(k, (0, 0, .1), 0, 1.0, HO2); [hayb(k, (x, 0, 1.35), .2) for x in (-1.6, -1.25)]; ar(k, (.1, 0, 1.0), 1.); palm(k, (1.65, 0, 1.45), 1.05); [fahne(k, (e * 2.0, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n36_stable_1(k):                                                    # Karawanserei: Bogenstall unter Ziegeln, Kamele, Becken
    bod(k, 4.45, 4.45, GND); bau(k, (0, 0, -1.85), 3.9, 1.1, .5, 0, ZI, 0, (), True, 'krone', False)
    for e in (1, -1): bogengang(k, (e * 1.27, 0, -1.0), 1.36, .95, .16, 2, .78, .86); bx(k, PU2, (e * 1.27, .95, -1.25), (1.4, .05, .68)); bx(k, T, (e * 1.27, 1.0, -1.25), (1.0, .012, .4)); kamel(k, (e * 1.6, 0, -1.25), 0, .86); ross(k, (e * .95, 0, -1.25), 0, (0xe8dcc8, 0x6e4128)[e > 0], .92); bx(k, ZI, (e * 1.9, 0, -1.3), (.12, .95, .6))
    portal(k, (0, 0, -1.2), 1.1, 1.6, .7, .62, 1.05); becken(k, (0, 0, .35), .42); kamel(k, (-1.15, 0, .7), .6); kamel(k, (1.2, 0, .85), -.9, 1., 0xb88a56); [ballen(k, (x, 0, z), 1.) for x, z in ((-.4, 1.35), (-.15, 1.5), (-.3, 1.4))]; ar(k, (.45, 0, 1.15), -.5); ar(k, (-1.7, 0, 1.2), .5, TK2, 1., T); palm(k, (1.8, 0, .1), 1.05); [hayb(k, (x, 0, -.1), .2) for x in (-1.75,)]; [fahne(k, (e * 2.0, 0, 1.75), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def n36_market_0(k):                                                    # Oasenmarkt: Stände, schwarzes Zelt, Karawane
    bod(k, 4.45, 4.45, GND); zelt(k, (0, 0, -1.45), 1.6, 1.0, .9); [bude(k, (e * 1.45, 0, -1.15), a, -e * .15) for e, a in ((-1, 0), (1, 1))]; bude(k, (-1.55, 0, .5), 3, PI / 2); kamel(k, (1.35, 0, .5), -.6); kamel(k, (1.75, 0, 1.15), -.8, .9, 0xb88a56); [ballen(k, (x, 0, z), 1.) for x, z in ((.5, .3), (.7, .6), (.4, .8))]; teppich(k, (-.35, 0, .35), .8, .5); teppich(k, (-.35, 0, 1.2), .8, .5, .1, TK2); [krug(k, (-.75 + i * .18, 0, .85), .9) for i in range(3)]; [ar(k, (x, 0, z), r, c) for x, z, r, c in ((-.9, 0, 2., T), (.35, -.45, PI, TK2), (1.0, 1.25, .5, T))]; palm(k, (-1.9, 0, 1.6), 1.15); [fahne(k, (e * .85, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n36_market_1(k):                                                    # Gedeckter Suk: Reihe kleiner Rippenkuppeln über Hufeisenbögen, Hof mit Ständen
    bod(k, 4.45, 4.45, GND); bau(k, (0, 0, -1.75), 3.8, .98, .85, 0, ZI, 0, (), False, None, False); bogengang(k, (0, 0, -1.0), 3.8, .98, .18, 5, .74, .82, ZI, form=hufP, rand=T); bx(k, DUNK, (0, .02, -1.3), (3.7, .9, .04)); bx(k, ZI, (0, .98, -1.55), (3.86, .06, 1.3))
    with k.at((0, 0, -1.55)): fries(k, 3.86, 1.3, 1.02, .14)
    bx(k, PU2, (0, 1.17, -1.55), (3.8, .03, 1.24)); [rippe(k, (x, 1.17, -1.55), .38, .46, (TK, 0x1f9080)[i % 2], 10, .1, T, i == 1, 2) for i, x in enumerate((-1.25, 0, 1.25))]
    [k.ball(GLOW, (x, .5, -.98), .045, 0, m='g') for x in (-1.52, -.76, 0, .76, 1.52)]; pfl(k, (0, 0, .55), 3.4, 1.9, PU, PU2); [bude(k, (x, 0, z), a, r) for x, z, a, r in ((-1.55, .35, 2, .3), (1.55, .35, 0, -.3), (-1.5, 1.35, 1, .5))]; becken(k, (0, 0, .5), .36); kamel(k, (1.35, 0, 1.4), -.9); [ballen(k, (x, 0, 1.5), 1.) for x in (.45, .7)]; [ar(k, (x, 0, z), r, c) for x, z, r, c in ((.7, .85, 3., T), (-.65, .0, 1., TK2))]; [fahne(k, (e * 2.05, 0, -.7), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def destille(k, p, s=1.):
    """Destillierkolben auf kleinem Ofen"""
    with k.at(p, 0, s): lat(k, [(.16, 0), (.14, .18)], ZI2, 8, cap=DUNK); k.ball(EMBER, (0, .1, .13), .04, 0, m='g'); lat(k, [(.06, .17), (.13, .25), (.1, .36), (.04, .42), (.07, .48), (.02, .53)], [BRONZE, GOLD, BRONZE, BRONZE, GOLD], 8); k.tube(BRONZE, [(.03, .5, 0), (.2, .44, 0), (.36, .22, 0)], .016, 4); lat(k, [(.04, 0), (.08, .06), (.03, .18)], TK, 7, (.38, 0, 0), m='g')
def n36_temple_0(k):                                                    # Kräutergarten der Heiler: Lehmhaus, Beete, Wasserlauf, Destille
    bod(k, 4.45, 4.45, GND); lehm(k, (.65, 0, -1.35), 2.1, .92, 1.15, 0, LE, 0, (-.6, .6)); heil(k, (.65, .98, -.72), .13); zelt(k, (-1.3, 0, -1.25), 1.2, .95, .8, .15); destille(k, (-.75, 0, -.25), 1.); [garten(k, (e * 1.2, 0, z), 1.1, .5) for e in (1, -1) for z in (.35, 1.2)]; rinne(k, (0, -.4), (0, 1.5), .2); [palm(k, (x, 0, z), s) for x, z, s in ((1.9, -.35, 1.1), (-2.0, -.4, 1.))]; ar(k, (.45, 0, .8), -PI / 2, WE, 1., T); [krug(k, (x, 0, -.45), .9) for x in (1.45, 1.62)]; [fahne(k, (e * 1.95, 0, 1.85), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def n36_temple_1(k):                                                    # Krankenhaus (Bimaristan): Hof mit vier Bögen, Rippenkuppel, Heilgarten
    bod(k, 4.45, 4.45, GND); bau(k, (0, 0, -1.5), 2.6, 1.35, 1.15, 0, ZI, 0, (-1.0, 1.0), True, 'krone', False); rippe(k, (0, 1.4, -1.55), .6, .72, TK, 12, .22); portal(k, (0, 0, -.85), 1.2, 1.7, .4, .64, 1.12); heil(k, (0, 1.3, -.61), .13)
    for e in (1, -1): bogengang(k, (e * 1.62, 0, -.1), 2.4, .85, .16, 3, .74, .84, ry=-e * PI / 2); bx(k, PU2, (e * 1.82, .85, -.1), (.62, .05, 2.46)); bx(k, ZI, (e * 2.06, 0, -.1), (.14, .85, 2.4)); bx(k, T, (e * 1.82, .9, -.1), (.3, .012, 1.9)); [bx(k, WE, (e * 1.88, 0, z), (.26, .18, .5)) for z in (-.85, .7)]
    becken(k, (0, 0, .45), .42); [rinne(k, (e * .5, .45), (e * 1.4, .45)) for e in (1, -1)]; [garten(k, (e * .95, 0, z), .75, .45) for e in (1, -1) for z in (-.1, 1.0)]; destille(k, (-.55, 0, 1.5), .9); [ar(k, (e * .55, 0, 1.2), e * -.6, WE, 1., T) for e in (1,)]; [palm(k, (e * 1.85, 0, 1.6), 1.05) for e in (1, -1)]; [fahne(k, (e * 1.35, 0, 1.95), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 1.9), PI)
def n36_siege_0(k):                                                     # Werkhof: Wurfmaschine mit Gegengewicht, Naphtha-Töpfe, Bogenhalle
    bod(k, 4.45, 4.45, GND); bogengang(k, (0, 0, -.95), 3.7, 1.05, .18, 4, .78, .86); bx(k, ZI, (0, 0, -1.95), (3.7, 1.05, .2)); [nische(k, (x, .12, -2.05), .34, .62, PI, PU, kielP, ZI2) for x in (-1.4, -.7, 0, .7, 1.4)]; [bx(k, ZI, (e * 1.78, 0, -1.45), (.14, 1.05, .9)) for e in (1, -1)]; bx(k, PU2, (0, 1.05, -1.45), (3.78, .06, 1.24)); tuch(k, (0, 1.11, -.84), 3.76, .14, 0, T, WE, 15); [bx(k, T, (x, 1.11, -1.45), (.34, .012, 1.2)) for x in (-1.2, 0, 1.2)]; brt(k, (-1.2, 0, -1.45), 5, .5, 1.0, 0, CUT, HO); [rad(k, (x, .26, -1.4), .26, PI / 2 + .1, .2, HOD) for x in (.55, 1.1)]
    with k.at((-.75, 0, .7), .3):                                       # Blide (Mandschanik)
        [bx(k, HO, (e * .32, .0, 0), (.1, .1, 1.5)) for e in (1, -1)]; [bx(k, HO2, (0, .02, z), (.74, .08, .1)) for z in (-.6, 0, .6)]; [k.beam(HO, (e * .32, .06, z), (e * .24, 1.05, 0), .08, .08, 0) for e in (1, -1) for z in (.55, -.55)]; k.rod(BRONZE, (-.36, 1.02, 0), (.36, 1.02, 0), .04, 6); k.beam(HO2, (0, .62, .5), (0, 1.95, -.95), .09, .09, 0); bx(k, LE3, (0, .3, .5), (.3, .32, .3)); bx(k, T, (0, .42, .5), (.32, .07, .32)); k.tube(ROPE, [(0, 1.95, -.95), (.02, 1.3, -1.02), (.02, 1.0, -.9)], .013, 3); k.ball(STONE3, (.02, .95, -.9), .1, 0)
    [k.rock(ZI3, (x, 0, z), .15, 9) for x, z in ((.45, .3), (.7, .45), (.5, .6))]; [(topf(k, (x, 0, z), 1.2, 0x7a3a24, TK, 0), k.ball(EMBER, (x, .32, z), .035, 0, m='g')) for x, z in ((1.35, .5), (1.6, .65), (1.35, .85), (1.62, 1.0))]; ar(k, (.4, 0, 1.15), .4); ar(k, (1.1, 0, .2), .4, TK2, 1., T); fahne(k, (-1.95, 0, 1.7), 1.6); fahne(k, (1.95, 0, 1.7), 1.6); k.mark('spots', (.3, 0, 1.5), PI)
# ====================================================================== kleine Bauten
def n36_tower_0(k):                                                     # Wachturm aus Lehm mit Palmwedelschirm
    bod(k, 2.85, 2.85, GND); stumpf(k, LE, (0, 0, -.15), 1.2, 1.2, .92, .92, 2.1); bx(k, LE3, (0, 0, -.15), (1.26, .12, 1.26))
    for a in range(4):
        with k.at((0, 0, -.15), a * PI / 2): balken(k, .85, 1.45, .5, 4); [luke(k, (x, 1.7, .478)) for x in (-.2, .2)]
    with k.at((0, 0, -.15)): bx(k, T, (0, 1.95, 0), (.99, .07, .99)); bx(k, tint(LE, 1.1), (0, 2.08, 0), (1.06, .06, 1.06)); krone(k, 1.04, 1.04, 2.14, LE, .22); [k.rod(HO2, (x, 2.1, z), (x, 2.8, z), .025, 4) for x in (-.33, .33) for z in (-.33, .33)]; [lat(k, [(.62, 2.68), (.35, 2.86), (0, 3.02)], [SCH2, SCH], 9, cap=False)]; lat(k, [(.001, 2.69), (.6, 2.69)], HO2, 9, cap=False)
    qd(k, DUNK, (0, 0, .47), (.28, .5)); bx(k, HO, (0, .5, .46), (.42, .06, .08)); tuch(k, (0, .5, .5), .26, .3, 0, T, WE, 3); ar(k, (.1, 2.1, .05), .2); ladder(k, (.95, 0, .35), (.55, 1.95, .05)); [krug(k, (x, 0, z), 1.) for x, z in ((-.9, .55), (-.75, .75))]; palm(k, (-1.0, 0, -.85), 1.); fahne(k, (-1.05, 0, 1.05), 1.4); k.mark('spots', (0, 0, 1.15), PI)
def n36_tower_1(k):                                                     # Spiralturm nach Art von Samarra
    bod(k, 2.85, 2.85, GND); bx(k, ZI, (0, 0, -.1), (2.1, .42, 2.1)); bx(k, ZI3, (0, 0, -.1), (2.17, .1, 2.17))
    with k.at((0, 0, -.1)): fries(k, 2.1, 2.1, .24, .14)
    spirale(k, (0, .42, -.1), .98, 3.0, 4, 18, .3); stu(k, (0, 0, .95), .6, 4, .1, .105, PU); [lampe(k, (e * .5, 0, 1.15), .7) for e in (1, -1)]; ar(k, (-.75, 0, 1.2), .2); [fahne(k, (e * 1.1, 0, 1.05), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 1.25), PI)
def n36_arms_0(k):                                                      # Waffenschmiede: Klingen aus gemustertem Stahl, Esse, Wasserbad
    bod(k, 2.85, 2.85, GND); bau(k, (-.4, 0, -.75), 1.45, .95, 1.0, 0, ZI, 0, (), False, 'flach', False, T); nische(k, (-.65, 0, -.24), .42, .66, 0, TK, hufP); nische(k, (-.05, 0, -.24), .42, .66, 0, TK, hufP)
    with k.at((.8, 0, -.65)): lat(k, [(.44, 0), (.38, .5), (.2, .95), (.17, 1.6), (.22, 1.66), (.22, 1.74)], [ZI3, ZI, ZI2, T, PU], 10, cap=DUNK); bild(k, PU, kielP(.36, .44), .43); bild(k, DUNK, kielP(.28, .36), .438); k.ball(EMBER, (0, .16, .42), .09, 0, .1, m='g'); k.mark('smoke', (0, 1.85, 0)); k.mark('fire', (0, .28, .45))
    bx(k, BARK, (.15, 0, .45), (.24, .24, .24)); bx(k, IRON, (.15, .24, .45), (.36, .08, .14)); k.cone(IRON, (.33, .28, .45), .045, .14, 5, (0, 0, -PI / 2)); bx(k, EMBER, (.1, .325, .45), (.3, .015, .04), m='g'); bx(k, HO, (-.8, .32, .65), (.8, .05, .3)); [bx(k, HO2, (-.8 + x, 0, .65), (.05, .32, .26)) for x in (-.34, .34)]; [krumm(k, (-1.1 + i * .16, .375, .62), .3) for i in range(5)]; rundschild(k, (-1.2, .2, .92), .17, .2, -.2)
    lat(k, [(.15, 0), (.17, .22)], HO2, 8, (.6, 0, .75), cap=0x3f7f9a); ar(k, (.15, 0, .12), 0, 0x7a4a30, 1., T); fahne(k, (1.2, 0, .55), 1.4); k.mark('spots', (0, 0, 1.15), PI)
def krumm(k, p, L=.3):
    """Säbel, flach liegend"""
    x, y, z = p; V = [(x - .012, y, z + .1), (x + .014, y, z + .1), (x + .02, y, z - L * .5), (x + .06, y, z - L), (x - .004, y, z - L * .5)]; k.add(V, [(0, 1, 2, 4), (4, 2, 3)], 0xdfe6ea); bx(k, GOLD, (x, y, z + .11), (.07, .015, .02)); bx(k, T, (x, y, z + .15), (.018, .015, .07))
def n36_know_0(k):                                                      # Papiermühle und Schreibstube: Rippenkuppel, Himmelsglobus, trocknende Bögen
    bod(k, 2.85, 2.85, GND); bau(k, (-.15, 0, -.65), 1.95, 1.0, 1.1, 0, ZI, .0, (-.62, .62), True, 'flach'); rippe(k, (-.15, 1.02, -.65), .46, .54, TK, 11, .14)
    [k.rod(HO, (x, 0, .55), (x, .62, .55), .022, 4) for x in (-1.2, -.35)]; k.rod(ROPE, (-1.2, .6, .55), (-.35, .6, .55), .01, 3); [tuch(k, (-1.05 + i * .28, .6, .54), .2, .28, 0, c) for i, c in enumerate((WE, T, WE))]; wasser(k, (-.78, 0, .95), .6, .35, 0x9fc4c0, 0xe8f0e4, .1, ZI2)
    with k.at((.75, 0, .6)): armille(k, (0, 0, 0), .24)
    buch(k, (.2, 0, .85), 0, 1.); ar(k, (.2, 0, .5), 0, TK2, 1., T); palm(k, (1.1, 0, -.35), .95); fahne(k, (1.2, 0, 1.05), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n36_castle_0(k):                                                    # Wüstenschloss (nach Uchaidir): Mauergeviert mit Rundtürmen und Bogenblenden, Palast mit Kuppel, Spiraltreppe
    bod(k, 6.0, 6.0, GND, 24); W = 2.5
    for a, b, q in (((W, -W), (-W, -W), 0), ((-W, -W), (-W, W), 1), ((W, W), (W, -W), 1), ((-W, W), (-.75, W), 0), ((.75, W), (W, W), 0)):
        mauer(k, a, b, 1.15, .36, ZI); L = math.dist(a, b); r = -math.atan2(b[1] - a[1], b[0] - a[0]); n = round(L / .42)
        with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r): [nische(k, (-L / 2 + L * (i + .5) / n, .25, e * .185), .2, .62, 0 if e > 0 else PI, PU, kielP, ZI2) for i in range(n) for e in ((1,) if q == 0 and a[1] > 0 else (1, -1) if a[1] < 0 and b[1] < 0 else ((-1,) if a[0] < 0 else (1,)))]
    [rundturm(k, (x * W, 0, z * W), .46, 1.75, s=.19) for x in (1, -1) for z in (1, -1)]; [halbturm(k, (x, 0, z), .26, 1.3) for x, z in ((-W, 0), (W, 0), (-.85, -W), (.85, -W))]; [rundturm(k, (e * .95, 0, W), .36, 1.85, s=.15) for e in (1, -1)]
    bogenwand(k, (0, 0, W), 1.4, 1.5, .44, kielP(.92, 1.15), ZI, 0, (), rand=T); 
    with k.at((0, 0, W)): fries(k, 1.4, .44, 1.32, .15, TK, 'vh'); krone(k, 1.36, .44, 1.5, ZI, .17, 'vh')
    bau(k, (0, 0, -1.05), 2.7, 1.55, 1.5, 0, ZI, 0, (), True, 'krone', False); [fen(k, (x, y, -.295), .15, .27) for x in (-1.05, 1.05) for y in (.3, .85)]; portal(k, (0, 0, -.2), 1.15, 1.85, .4, .62, 1.15); rippe(k, (0, 1.6, -1.1), .66, .8, 0x1f9080, 12, .24); windturm(k, (-1.0, 1.55, -1.45), 1.0, .38); windturm(k, (1.0, 1.55, -1.45), 1.0, .38)
    pfl(k, (0, 0, 1.2), 1.6, 1.9, PU, PU2); becken(k, (0, 0, 1.0), .36); zelt(k, (-1.55, 0, 1.25), 1.2, .9, .8, .3); [palm(k, (x, 0, z), 1.05) for x, z in ((1.75, .3), (-1.85, .2))]; kamel(k, (1.5, 0, 1.35), -.7); stand_(k, (1.95, 0, -.6), -PI / 2, .8, 'spear', 5, HO2); [ar(k, (e * .5, 0, 1.85), 0) for e in (1, -1)]; [hang(k, (e * .95, 1.35, W + .37), .28, .6) for e in (1, -1)]; [fahne(k, (e * .75, 0, .35), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 2.75), PI)
def n36_store_0(k):                                                     # Speicher: Bienenkorbhäuser, Zisterne mit Rippendeckel, Dattelkörbe, Ölkrüge
    bod(k, 4.4, 2.9, GND)
    for x, z, s in ((-1.55, -.7, 1.), (-.6, -.75, 1.1), (.35, -.7, 1.)):
        with k.at((x, 0, z), 0, s): lat(k, [(.44, 0), (.45, .3), (.38, .62), (.24, .95), (.06, 1.2), (.05, 1.26)], [LE2, LE, tint(LE, 1.08), LE, HO], 12, cap=DUNK); lat(k, [(.455, .3), (.425, .42)], T, 12, cap=False, m='t'); bild(k, LE3, kielP(.28, .48), .452); bild(k, HO2, kielP(.2, .4), .46); [k.rod(HO, (math.sin(a) * .3, .75, math.cos(a) * .3), (math.sin(a) * .46, .78, math.cos(a) * .46), .02, 4) for a in (.6, -.6, 2.2, -2.2)]
    with k.at((1.45, 0, -.65)): bx(k, ZI, (0, 0, 0), (1.1, .42, 1.0)); bx(k, ZI3, (0, 0, 0), (1.17, .09, 1.07)); fries(k, 1.1, 1.0, .25, .12, TK, 'vlr'); bx(k, PU2, (0, .42, 0), (1.12, .03, 1.02)); rippe(k, (0, .44, 0), .4, .42, ZI, 10, .06, T, False, 2, PU); nische(k, (0, 0, .5), .24, .22)
    [korb(k, (x, 0, z), 1.3, c) for x, z, c in ((-1.8, .45, 0x6a3a1c), (-1.5, .6, 0xc4602a), (-1.8, .8, 0x6a3a1c))]; [topf(k, (x, 0, z), 1.7, 0xc07a4c, TK, 0) for x, z in ((-.35, .4), (-.05, .5), (-.3, .75))]; [sck(k, (x, 0, z), 1.05) for x, z in ((.45, .5), (.62, .68))]; karre(k, (1.25, 0, .7), .2, (0x6a3a1c, 0xc4602a), HO2); ar(k, (-.9, 0, .55), .3); fahne(k, (2.0, 0, 1.05), 1.6); k.mark('spots', (0, 0, 1.15), PI)
def n36_wood_0(k):                                                      # Holzplatz: Palmstämme und Zedern, Unterstand, Säge
    bod(k, 4.4, 2.9, GND); [k.rod(HO2, (-1.1 + x * .8, 0, -.75 + z * .38), (-1.1 + x * .8, .9, -.75 + z * .38), .045, 5) for x in (1, -1) for z in (1, -1)]; bx(k, SCH2, (-1.1, .9, -.75), (1.85, .06, 1.0), ohne=()); [k.rod((0x86a04a, SCH, 0x9aa858)[i % 3], (-1.95 + i * .24, .99, -1.25), (-1.95 + i * .243, .96, -.2), .05, 4, .5) for i in range(8)]; tuch(k, (-1.1, .95, -.24), 1.8, .16, 0, T, WE, 9); brt(k, (-1.3, 0, -.7), 5, .5, 1.0, 0, CUT, HO)
    stp(k, (1.0, 0, -.8), 3, 4, 1.5, .11, 0, 0x9a7448, HO); [palm(k, (x, 0, z), s) for x, z, s in ((1.95, .75, 1.3), (-1.95, .95, 1.1), (1.5, 1.15, .95))]
    with k.at((-.35, 0, .65)): [k.beam(HO2, (x + s * .14, 0, 0), (x - s * .12, .48, 0), .05, .05, 0) for x in (-.3, .3) for s in (1, -1)]; lg(k, (0, .32, 0), 1.0, .085, 0, HO)
    axe(k, (.55, .1, .75), .4, .3, .55); ar(k, (-.35, 0, .3), 0); ar(k, (.6, 0, .35), .6, TK2, 1., T); fahne(k, (-1.0, 0, 1.2), 1.5); k.mark('spots', (.2, 0, 1.0), PI)
def n36_stone_0(k):                                                     # Bruch und Ziegelei: Felswand, Brennofen, Stapel frischer Ziegel, Lehmgrube
    bod(k, 4.4, 2.9, GND); [k.rock(mix(ZI3, STONE2, k.R(.2, .7)), (x, 0, z), (w, h, d), 13) for x, z, w, h, d in ((-1.8, -1.0, .45, .8, .4), (-1.1, -1.15, .65, 1.2, .45), (-.3, -1.15, .5, .8, .4))]
    with k.at((.95, 0, -.75)): stumpf(k, ZI2, (0, 0, 0), 1.3, 1.1, 1.0, .85, .95); bx(k, ZI3, (0, 0, 0), (1.36, .1, 1.16)); bx(k, T, (0, .87, 0), (1.05, .06, .9)); sims(k, 1.0, .85, .95, ZI2, .08); [bild(k, q, [(x + u, v) for u, v in kielP(w, h)], z, m) for x in (-.32, .32) for q, w, h, z, m in ((PU, .36, .5, .545, None), (EMBER, .26, .4, .555, 'g'))]; [k.mark('fire', (x, .2, .58)) for x in (-.32, .32)]; k.mark('smoke', (0, 1.05, 0)); k.ball(EMBER, (0, .97, 0), (.3, .05, .25), 0, .1, m='g')
    for x, z, c in ((-.45, .55, ZI), (.05, .5, ZI2), (1.75, .55, ZI)): [bx(k, tint(c, k.R(.9, 1.1)), (x + (i - 1) * .13, j * .075, z), (.12, .07, .3)) for j in range(4) for i in range(3) if (i + j) % 5 != 4 or j < 2]
    [bx(k, LE, (.55 + i * .17, .05, .75 + j * .16), (.13, .05, .1)) for i in range(4) for j in range(3)]; [bx(k, mix(STONE2, ZI3, k.R()), (x, 0, z), (.3, .22, .24), (0, k.R(-.2, .2), 0)) for x, z in ((-1.55, .15), (-1.2, .35), (-1.6, .55))]; ar(k, (-.9, 0, .15), PI, 0x7a4a30, 1., T); ar(k, (.35, 0, 1.05), .5); fahne(k, (2.0, 0, 1.05), 1.6); k.mark('spots', (-.3, 0, 1.1), PI)
def dau(k, p, ry=0, s=1.):
    """Dau am Kai mit gerefftem Schrägsegel"""
    with k.at(p, ry, s):
        boot(k, 1.35, .2, HO2, TK); bx(k, HO, (0, .09, -.42), (.26, .1, .3)); k.rod(HO, (0, .05, .08), (0, .98, .16), .022, 5); k.rod(HO2, (0, .5, .62), (0, 1.2, -.38), .016, 4); two_(k, [(0, .52, .6), (0, 1.17, -.36), (.18, .36, -.44)]); [ballen(k, (x, .06, .28), .7) for x in (-.05, .07)]
def two_(k, V): k.add(V, [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def n36_harbor_0(k):                                                    # Hafen am Golf: Kai, Zollhaus mit Bogengang, runder Leuchtturm mit Spiralgang, zwei Dauen
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, ZI3, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, PU, PU2, .36, .205); [steg(k, x, .7, .25, 2.7, (HO, HO2), HOD) for x in (-1.45, .45)]; stu(k, (1.45, -.45, .27), .5, 5, .1, .13, PU)
    bau(k, (-1.0, 0, -1.85), 2.0, 1.0, .85, 0, ZI, 0, (-.65, .65), True, 'krone'); rippe(k, (-1.0, 1.02, -1.85), .34, .42, tromm=.1, n=10, fein=2)
    with k.at((1.25, 0, -1.8)): bx(k, ZI, (0, 0, 0), (1.15, .4, 1.15)); fries(k, 1.15, 1.15, .22, .12); spirale(k, (0, .4, 0), .5, 1.7, 3, 12, .42, haube=False); [k.rod(BRONZE, (math.cos(a) * .17, 2.1, math.sin(a) * .17), (math.cos(a) * .17, 2.36, math.sin(a) * .17), .016, 4) for a in (.8, 2.4, 3.9, 5.5)]; k.ball(GLOW, (0, 2.22, 0), .11, 1, m='g'); lat(k, [(.25, 2.35), (0, 2.58)], T, 8, cap=False, m='t'); k.mark('fire', (0, 2.2, 0))
    dau(k, (-.5, -.12, 1.4), .05, 1.15); dau(k, (1.32, -.12, 1.95), -.05, 1.); [ballen(k, (x, .2, z), 1.) for x, z in ((-.55, -.35), (-.3, -.45), (-.45, -.15))]; [topf(k, (x, .2, z), 1.2, 0xc07a4c, TK, 1) for x, z in ((1.6, -.35), (1.8, -.25), (1.7, -.1))]; net(k, (-1.75, .2, -.5), .75, .55, 0, 0xc9b07a, T); [mast(k, (x, .2, .1), 1.6, .62, .42) for x in (-2.0, 2.0)]; ar(k, (.45, .22, .3), 0); k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n36_walls_c(k):                                                     # Pfosten: runder Ziegelturm mit Sternband
    k.ao = .6; k.aos = .5; rundturm(k, (0, 0, 0), .35, 1.05, n=12, s=.17)
def n36_walls_a(k):                                                     # Mauerstück: Ziegellagen, zwei blinde Kielbögen, Kachelstreifen
    k.ao = .6; k.aos = .35; bx(k, ZI3, (.375, 0, 0), (.75, .13, .48), ohne=(0, 4, 5)); bx(k, ZI, (.375, .13, 0), (.75, .75, .36), ohne=(0, 1, 4, 5)); bx(k, TK, (.375, .74, 0), (.75, .08, .38), ohne=(0, 4, 5)); bx(k, PU, (.375, .86, 0), (.75, .05, .44), ohne=(4, 5)); [bx(k, tint(ZI, .84), (.375, y, 0), (.75, .022, .372), ohne=(0, 1, 4, 5)) for y in (.3, .5)]
    for e in (1, -1):
        for x in (.19, .56):
            with k.at((x, .17, e * .186), 0 if e > 0 else PI): bild(k, PU, kielP(.25, .5), .006); bild(k, ZI2, kielP(.17, .43), .013)
        with k.at((.375, .78, e * .19), 0 if e > 0 else PI): [stern(k, (x, 0, .008), .034, WE if i % 2 else GE) for i, x in enumerate((-.3, -.1, .1, .3))]
    with k.at((.375, .91, .1)): krone(k, .75, .1, 0, ZI, .22, 'v')
def n36_gates(k):                                                       # Stadttor: zwei Rundtürme, Kielbogen mit Kachelzwickeln, Kuppel über dem Durchgang
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1): bx(k, ZI3, (s * 1.95, 0, 0), (.6, .13, .48)); bx(k, ZI, (s * 1.95, .13, 0), (.6, .75, .36)); bx(k, TK, (s * 1.95, .74, 0), (.6, .08, .38)); bx(k, PU, (s * 1.95, .86, 0), (.6, .05, .44)); rundturm(k, (s * 1.22, 0, 0), .46, 2.05, s=.19); [hang(k, (s * 1.22, 1.5, e * .47), .28, .62, 0 if e > 0 else PI) for e in (1, -1)]
    bogenwand(k, (0, 0, 0), 1.75, 1.7, .72, kielP(1.5, 1.42, .7), ZI, 0, (), rand=T)
    with k.at((0, 0, 0), PI): [stern(k, (e * .62, 1.36, .375), .08, GE, T) for e in (1, -1)]
    [stern(k, (e * .62, 1.36, .375), .08, GE, T) for e in (1, -1)]; fries(k, 1.72, .72, 1.52, .15, TK, 'vh'); bx(k, PU, (0, 1.7, 0), (1.78, .04, .78)); krone(k, 1.6, .74, 1.74, ZI, .18, 'vh'); rippe(k, (0, 1.72, 0), .33, .38, tromm=.12, n=10, fein=2)
    with k.part('door', (0, 0, 0)): [bx(k, mix(HO, HO2, k.R()), (-.66 + i * .19, .04, 0), (.17, 1.0 + .2 * math.sin((i + .5) / 8 * PI), .08)) for i in range(8)]; [bx(k, BRONZE, (0, y, 0), (1.5, .06, .11)) for y in (.25, .62, .96)]; [k.ball(GOLD, (x, y, e * .06), .024, 0) for x in (-.5, -.15, .15, .5) for y in (.28, .65, .99) for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_36|fhome_36_\d(_[bc])?|uniq_36|n36_\w+)$', n)}
