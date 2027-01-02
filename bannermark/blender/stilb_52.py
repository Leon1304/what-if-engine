# Neuer Bildstil, Gebäude der Uhrwerker (Volk 52): Ziegel und dunkles Holz, genietete Tonnendächer aus Messing und Kupfer, sichtbare Zahnräder, Zifferblätter, Dampfkessel mit Rohren, Aufziehschlüssel an den Hauswänden, Sheddächer, Schlote
#   Blender -b --factory-startup --python bannermark/blender/stilb_52.py [-- nur=hall_2_52,fhome*]      danach: node bannermark/tools/pack.mjs sb52
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilextra_besondere import *
PU, PU2 = 0xdcc79e, 0xc2a878; HO, HO2, HO3, HO4 = 0x6e4630, 0x5c3a28, 0x3f2a1e, 0x87593a; BA, BA2, BA3 = 0xa75d43, 0x8c4a36, 0xbd7354; ST, ST2, ST3 = 0xa09a8e, 0x857f76, 0xbab3a4; ME, ME2, ME3, ME4 = 0xd09c40, 0xa8752e, 0xecc872, 0x8c5e28; KU, KU2, KU3 = 0xbe6a3c, 0x93492c, 0xd98a58; PA, PA2, PA3 = 0x6ba894, 0x578f7d, 0x82bda9; GR, DU = 0x5d646e, 0x3a4048; WE, SW, ROT_ = 0xf6edd6, 0x2a2522, 0xbe3f34; HOF = 0xa5967c; LI = 0xffb040
# ---------- Mechanik ----------
def prisma(k, c, O, d=.08, z=0., m=None, hinten=False):
    """Umriss O (x, y) als Platte der Dicke d, Vorderseite nach +z"""
    O = O if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(O, O[1:] + O[:1])) > 0 else O[::-1]; n = len(O); faces(k, [(x, y, z + d) for x, y in O] + [(x, y, z) for x, y in O], [tuple(range(n))] + [(n + i, n + (i + 1) % n, (i + 1) % n, i) for i in range(n)] + ([tuple(reversed(range(n, 2 * n)))] if hinten else []), [rgb(c)] + [tint(c, .72)] * n + ([tint(c, .7)] if hinten else []), m or mt(c))
def rund_(k, c, r, z=0., d=.03, n=14, m=None): prisma(k, c, [(S_(i / n * TAU) * r, C_(i / n * TAU) * r) for i in range(n)], d, z, m)
def zahnrad(k, p, r=.4, ry=0, n=10, c=ME, d=.08, rot=0., sp=4, hinten=False, rx=0., nabe=True):
    """Zahnrad, aufrecht, zeigt nach ry; sp = Speichen vor dunklen Aussparungen, 0 = volle Scheibe"""
    with k.at(p, ry, 1, rx):
        O = [(S_(rot + (i + a) / n * TAU) * q * r, C_(rot + (i + a) / n * TAU) * q * r) for i in range(n) for a, q in ((-.3, .8), (-.17, 1), (.17, 1), (.3, .8))]; prisma(k, c, O, d, 0, None, hinten)
        for s in ((1, -1) if hinten else (1,)):
            with k.at((0, 0, d if s > 0 else 0), 0 if s > 0 else PI):
                if sp: rund_(k, SW, r * .62, 0, .006, 12); [k.beam(tint(c, 1.1), (-S_(a) * r * .66, -C_(a) * r * .66, .012), (S_(a) * r * .66, C_(a) * r * .66, .012), r * .15, .03, 0) for a in [rot + i * PI / (sp // 2) for i in range(sp // 2)]]
                nabe and rund_(k, tint(c, 1.22), r * .24, 0, .05, 8)
def getriebe(k, p, ry, L):
    """Mehrere Räder an einer Wand: L = [(x, y, r, Zähne, Farbe), …]"""
    with k.at(p, ry): [zahnrad(k, (x, y, .03 * (i % 2)), r, 0, n, c, .07, .15 * i) for i, (x, y, r, n, c) in enumerate(L)]
def uhr52(k, p, r=.3, ry=0, kranz=True, c=ME, zeit=(.0, 1.1)):
    """Zifferblatt: cremefarbene Scheibe mit zwölf Strichen und dunklen Zeigern, außen ein Zahnkranz"""
    with k.at(p, ry):
        if kranz: zahnrad(k, (0, 0, 0), r * 1.34, 0, 14 if r > .45 else 11, c, .06, 0, 0, False, 0., False)
        n = 18 if r > .45 else 12; rund_(k, tint(c, 1.15), r * 1.06, .0, .085, n); rund_(k, WE, r * .92, .05, .04, n)
        strich = lambda a, u, v, w, z: [(S_(a) * q + C_(a) * e * w, C_(a) * q - S_(a) * e * w, z) for q, e in ((u, 1), (v, 1), (v, -1), (u, -1))]; Q = [strich(i * TAU / 12, r * (.84 - (.17 if i % 3 == 0 else .09)), r * .84, r * (.045 if i % 3 == 0 else .025), .1) for i in range(12)] + [strich(zeit[0], -r * .12, r * .7, r * .045, .112), strich(zeit[1], -r * .12, r * .48, r * .06, .118)]
        faces(k, [q for v in Q for q in v], [tuple(4 * i + j for j in range(4)) for i in range(len(Q))], [rgb(SW)] * len(Q))
        rund_(k, ROT_, r * .09, .11, .02, 7)
def schluessel(k, p, s=1., ry=PI / 2, c=ME):
    """Aufziehschlüssel: steckt in der Wand, Schaft nach ry"""
    with k.at(p, ry, s): zahnrad(k, (0, 0, 0), .2, 0, 8, ME2, .05, 0, 0); k.rod(c, (0, 0, 0), (0, 0, .34), .06, 7); k.rod(ME3, (0, 0, .2), (0, 0, .26), .085, 7); [reifen(k, c, (0, e * .2, .46), .15, .055, PI / 2, 10, .09) for e in (1, -1)]; k.box(c, (0, -.09, .36), (.09, .18, .16), b=0)
def lkessel(k, p, L=1.2, r=.35, ry=0, c=KU, feuer=True, baender=3, fuss=True):
    """Liegender Dampfkessel, Achse nach x (gedreht um ry), mit Messingreifen, Nieten, Manometer und Feuertür an der Stirn"""
    with k.at(p, ry + PI / 2):
        dreh(k, [tint(c, 1.1), c, c, c, tint(c, .9)], [(0, L / 2 + .1), (r * .72, L / 2 + .06), (r, L / 2 - .05), (r, -L / 2 + .05), (r * .72, -L / 2 - .06), (0, -L / 2 - .1)][::-1], 12, r=(PI / 2, 0, 0)); [dreh(k, ME, [(r, -.045), (r * 1.06, -.04), (r * 1.06, .04), (r, .045)], 12, p=(0, 0, z), r=(PI / 2, 0, 0)) for z in [(-.5 + (i + .5) / baender) * L * .92 for i in range(baender)]]
        if fuss: [k.box(HO2, (0, -p[1], z), (r * 1.5, max(.05, p[1] - r * .55), .14), b=0) for z in (-L * .3, L * .3)]
        k.cyl(ME, (0, r * .95, L * .18), .1, .16, 8); k.ball(ME3, (0, r * .95 + .18, L * .18), .08, 1); k.cyl(ME2, (0, r * .95, -L * .2), .035, .2, 6)
        if feuer: k.box(DU, (0, -.17, L / 2 + .06), (r * .9, .3, .07), b=0); flach(k, LI, (0, -.02, L / 2 + .135), r * .6, .16, m='g'); uhr52(k, (0, r * .5, L / 2 + .07), r * .2, 0, False)
def skessel(k, p, h=.9, r=.28, c=KU):
    """Stehender Kessel mit Kuppel, Reifen, Manometer und Ventilrad"""
    k.cyl(ST2, p, r * 1.2, .1, 10); dreh(k, [c, c, tint(c, 1.12), tint(c, 1.2)], [(r, .08), (r, h * .74), (r * .78, h * .92), (r * .3, h), (0, h * 1.01)], 11, p=p); [k.cyl(ME, (p[0], p[1] + h * f, p[2]), r * 1.06, .05, 11) for f in (.2, .68)]; uhr52(k, (p[0], p[1] + h * .48, p[2] + r * .97), r * .36, 0, False); k.cyl(ME2, (p[0], p[1] + h, p[2]), .04, .12, 6); reifen(k, ROT_, (p[0], p[1] + h + .15, p[2]), .1, .022, 0, 8, .04, PI / 2)
def rohr52(k, P, r=.06, c=KU):
    """Rohrleitung mit Messingmuffen an den Ecken"""
    zug(k, c, P, r, 7); [k.ball(ME, q, r * 1.45, 1) for q in P]
def schlot52(k, p, h=1., r=.15, unten=None):
    """Ziegelschlot mit Messingkrone"""
    with k.at(p): dreh(k, [BA2, BA, BA3, BA, ME, ME2, SW, SW], [(r * 1.25, 0), (r * 1.18, h * .12), (r * 1.05, h * .4), (r, h * .7), (r * .95, h * .86), (r * 1.3, h * .9), (r * 1.3, h), (r * .85, h), (0, h - .02)], 9); k.cyl(ME, (0, h * .4, 0), r * 1.12, .05, 9); k.mark('smoke', (0, h + .06, 0))
def dampfrohr(k, p, h=.7, r=.085):
    """Schlankes Dampfrohr mit ausgestelltem Messingtrichter"""
    with k.at(p): dreh(k, [KU2, KU, ME, ME3, SW], [(r, 0), (r, h * .5), (r, h * .8), (r * 1.7, h), (r * 1.4, h), (0, h - .05)], 8); k.cyl(ME, (0, h * .42, 0), r * 1.25, .05, 8); k.mark('smoke', (0, h + .06, 0))
def pendel(k, p, l=.6, ry=0, aus=.15):
    with k.at(p, ry): x, y = S_(aus) * l, -C_(aus) * l; k.rod(ME2, (0, 0, .03), (x, y, .03), .018, 5); k.ball(ME3, (x, y, .03), (.1, .1, .04), 1)
def nieten(k, a, b, n, r=.03, c=ME3):
    """Nietenreihe, zeigt nach vorn: kleine Rauten knapp vor dem Blech"""
    P = [tuple(u + (v - u) * (i + .5) / n for u, v in zip(a, b)) for i in range(n)]; faces(k, [q for x, y, z in P for q in ((x - r, y, z + .008), (x, y - r, z + .008), (x + r, y, z + .008), (x, y + r, z + .008), (x, y, z + .03))], [(5 * i + j, 5 * i + (j + 1) % 4, 5 * i + 4) for i in range(n) for j in range(4)], [tint(c, .9 + .1 * j) for i in range(n) for j in range(4)])
# ---------- Dächer ----------
def tonne52(k, p, w, d, h, ry=0, c=KU, c2=KU2, rk=ME, stirn=BA, over=.16, seite=.14, n=9, feld=.5):
    """Genietetes Tonnendach, Achse entlang x: Blechbahnen abwechselnd c und c2, Messingrippen über den Stößen; stirn = Farbe der Giebelfelder"""
    L = w + 2 * seite; Z = d / 2 + over; q = max(2, round(L / feld)); P = lambda x, a, o=0.: (x, (h + o) * S_(a) ** .86 if S_(a) > 0 else 0., (Z + o) * C_(a)); A_ = [PI * i / n for i in range(n + 1)]; A_[-1] = PI
    with k.at(p, ry):
        for cc in {c, c2}:
            V, F, C = [], [], []
            for j in range(q):
                if (c if j % 2 == 0 else c2) != cc: continue
                for a, b in zip(A_, A_[1:]): x0, x1 = -L / 2 + L * j / q + (.07 if j == 0 else .045), -L / 2 + L * (j + 1) / q - (.07 if j == q - 1 else .045); o = len(V); V += [P(x0, a), P(x1, a), P(x1, b), P(x0, b)]; F.append((o, o + 1, o + 2, o + 3)); C.append(tint(cc, k.R(.93, 1.05)))
            faces(k, V, F, C, mt(cc))
        for j in range(q + 1):
            x = -L / 2 + L * j / q; b_ = .07 if j in (0, q) else .045; V = [P(x + s * b_, a, .05 * (s == 0)) for a in A_ for s in (-1, 0, 1)]; faces(k, V, [(3 * i + t, 3 * i + t + 1, 3 * i + t + 4, 3 * i + t + 3) for i in range(n) for t in (0, 1)], [tint(rk, 1.06 - .12 * t) for i in range(n) for t in (0, 1)])
            if j in (0, q): e = -1 if j == 0 else 1; V = [P(x + e * b_, a, o) for a in A_ for o in (0., -.09)]; G = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)]; faces(k, V, G if e < 0 else [g[::-1] for g in G], [tint(rk, .85)] * n)
        for e in (1, -1): V = [P(e * w / 2, a, -.03) for a in A_]; faces(k, V, [tuple(range(n + 1)) if e > 0 else tuple(reversed(range(n + 1)))][::1] if False else [tuple(reversed(range(n + 1))) if e > 0 else tuple(range(n + 1))], [rgb(stirn)]); k.beam(HO2, (-L / 2, -.03, e * Z * .99), (L / 2, -.03, e * Z * .99), .09, .1, 0)
        nieten(k, (-L / 2 + .1, .05, Z + .01), (L / 2 - .1, .05, Z + .01), max(3, round(L / .32)))
    return h
def mansard(k, p, w, d, h, c=PA, c2=PA2, rk=ME, over=.16, ein=.34, kante=True):
    """Hohes Mansarddach aus Blechtafeln: steiler Fuß, flacher Kopf, Messinggrate und Firstgitter"""
    R = [(w / 2 + over, d / 2 + over, 0), (w / 2 + over * .3, d / 2 + over * .3, h * .22), (w / 2 - ein * .7, d / 2 - ein * .7, h * .8), (max(.06, w / 2 - ein * 1.5), max(.06, d / 2 - ein * 1.5), h)]
    with k.at(p):
        for s in range(4):
            a_ = lambda j: (R[j][0], R[j][1]) if s % 2 == 0 else (R[j][1], R[j][0]); V, F, C = [], [], []
            for j in range(3):
                (x0, z0), (x1, z1) = a_(j), a_(j + 1); q = max(2, round(x0 * 2 / .42))
                for i in range(q): u, v = -1 + 2 * i / q, -1 + 2 * (i + 1) / q; o = len(V); V += [(u * x0, R[j][2], z0), (v * x0, R[j][2], z0), (v * x1, R[j + 1][2], z1), (u * x1, R[j + 1][2], z1)]; F.append((o, o + 1, o + 2, o + 3)); C.append(tint(c if (i + j) % 2 == 0 or c == T else c2, k.R(.92, 1.06)))
            with k.at((0, 0, 0), s * PI / 2): faces(k, V, F, C, mt(c)); (x0, z0) = a_(0); k.beam(ME2, (-x0, -.02, z0), (x0, -.02, z0), .08, .09, 0)
        kante and [[k.beam(rk, (x * a[0], a[2], z * a[1]), (x * b[0], b[2], z * b[1]), .065, .065, 0) for a, b in zip(R, R[1:])] for x in (1, -1) for z in (1, -1)]; x, z, y = R[3]; faces(k, [(-x, y + .01, z), (x, y + .01, z), (x, y + .01, -z), (-x, y + .01, -z)], [(0, 1, 2, 3)], [tint(DU, 1.1)]); [k.cone(rk, (a * x, y, b * z), .06, .24, 5) for a in (1, -1) for b in (1, -1)]; [k.beam(rk, (-x, y + .1, b * z), (x, y + .1, b * z), .03, .03, 0) for b in (1, -1)]
    return h
def shed(k, p, w, d, h, n=3, c=ME2, c2=ME4, wand=BA, glas=LI):
    """Sägezahndach: Giebelwand vorn sichtbar, schräge Bleche, senkrechte Fensterbänder nach rechts"""
    b = w / n
    with k.at(p):
        for i in range(n):
            x0, x1 = -w / 2 + b * i, -w / 2 + b * (i + 1); O = [(x0, 0), (x1, 0), (x1 - .05, h)]; prisma(k, wand, O, d, -d / 2, None, True); D = d / 2 + .14; u, v = (x0 - .07, .02), (x1 - .02, h + .05); faces(k, [(u[0], u[1], D), (v[0], v[1], D), (v[0], v[1], -D), (u[0], u[1], -D)], [(0, 1, 2, 3)], [tint(c, k.R(.94, 1.05))], mt(c)); faces(k, [(u[0], u[1] - .06, D), (v[0], v[1] - .06, D), (v[0], v[1], D), (u[0], u[1], D)], [(0, 1, 2, 3)], [rgb(ME3)]); [k.beam(ME, (*u, z), (*v, z), .05, .05, 0) for z in (D, 0, -D)]; [rel(k, LI if j % 2 else tint(LI, .9), (x1 - .03, h * .2, -d / 2 + d * (j + .5) / 4), d / 4 - .1, h * .6, .03, PI / 2) for j in range(4)]
    return h
def helm52(k, p, r, h, c=KU, c2=KU2, n=8, uhrchen=False):
    """Geschweifter Turmhelm aus Blech mit Zahnkranz am Fuß und Messingspitze"""
    with k.at(p): dreh(k, [ME2, ME, c2, c, tint(c, 1.08), tint(c, 1.16)], [(r * 1.0, -.02), (r * 1.2, 0), (r * 1.2, .07), (r * .98, h * .16), (r * .62, h * .46), (r * .24, h * .8), (.03, h)], n, mt(c) if False else 'v'); [k.box(ME, (S_(a) * r * 1.2, 0, C_(a) * r * 1.2), (.1, .1, .1), (0, a, 0), b=0) for a in [(i + .5) * TAU / n for i in range(n)]]; k.cyl(ME, (0, h - .05, 0), .04, .25, 5, .5); k.ball(ME3, (0, h + .22, 0), .065, 1)
def haube52(k, p, r, h, c=KU, c2=None, n=12, rippen=ME):
    """Genietete Kuppel auf Messingring"""
    R = [(1., 0), (.97, .28), (.84, .58), (.6, .83), (.3, .96), (0, 1.)]; G = lambda j, i, o=0.: (S_(i / n * TAU) * (R[j][0] * r + o), R[j][1] * h + o, C_(i / n * TAU) * (R[j][0] * r + o)); c2 = c2 or tint(c, .9)
    with k.at(p):
        dreh(k, [ME2, ME, ME3], [(r, -.08), (r * 1.1, -.06), (r * 1.1, .05), (r * .96, .08)], n)
        for q in ((c, c2) if c != c2 else (c,)):
            V, F, C = [], [], []
            for i in range(n):
                if (c if i // 2 % 2 == 0 else c2) != q: continue
                for j in range(5): Q = [G(j, i), G(j, i + 1), G(j + 1, i + 1), G(j + 1, i)][:3 if j == 4 else 4]; o = len(V); V += Q; F.append(tuple(range(o, o + len(Q)))); C.append(tint(q, k.R(.95, 1.05)))
            faces(k, V, F, C, mt(q))
        [zug(k, rippen, [G(j, i, .01) for j in range(6)], .028, 4, zu=.7) for i in range(0, n, 2)]; k.cyl(ME, (0, h - .03, 0), r * .2, .12, 8); k.cyl(ME3, (0, h + .09, 0), .035, .22, 5, .5)
    return h
# ---------- Wände und Teile ----------
def zieg(k, p, w, h, d, c=BA, n=None): wand_ziegel(k, p, w, h, d, c, (BA3, BA2, 0xb4664a), ST3, (.5,) if h > .7 else (), ST, n)
def fach(k, p, w, h, d, c=PU): wand_fach(k, p, w, h, d, c, HO)
def brett(k, p, w, h, d): wand_bretter(k, p, w, h, d, (HO, HO4, HO2), False, HO3)
def sock(k, w, d, h=.2, p=(0, 0)): sockel(k, w, d, h, p=p, c=(ST2, ST, ST3, 0x6f6a62))
def sims(k, p, w, d, h=.09, c=ME2): k.box(c, p, (w, h, d), b=0); [nieten(k, (p[0] - w / 2 + .05, p[1] + h / 2, p[2] + e * d / 2), (p[0] + w / 2 - .05, p[1] + h / 2, p[2] + e * d / 2), max(3, round(w / .36)), .026) for e in (1,)]
def fen52(k, p, w=.3, h=.46, ry=0, **kw): fenster_bogen(k, p, w, h, ry, 'rund', ME2, LI, HO3)
def rfen(k, p, r=.17, ry=0):
    """Rundfenster im Zahnkranz"""
    with k.at(p, ry): zahnrad(k, (0, 0, 0), r * 1.45, 0, 10, ME2, .06, 0, 0); rund_(k, ME3, r * 1.08, .05, .03, 12); rund_(k, LI, r * .88, .06, .03, 12, 'g'); [k.beam(HO3, (-S_(a) * r * .9, -C_(a) * r * .9, .1), (S_(a) * r * .9, C_(a) * r * .9, .1), .03, .02, 0) for a in (0, PI / 2)]
def tuer52(k, p, w=.56, h=.92, ry=0, **kw): tuer_art(k, p, w, h, ry, 'rund', HO2, ME2, ME, knaeufe=ME3)
def schild52(k, p, r=.24, ry=0):
    """Wappen: Zahnkranz aus Messing, Feld in Spielerfarbe, weißes Zahnrad"""
    with k.at(p, ry):
        zahnrad(k, (0, 0, 0), r * 1.3, 0, 12, ME, .06, 0, 0); rund_(k, T, r, .03, .05, 14)
        with k.at((0, 0, .07)): z_zahnrad(k, r * .72, WE)
def ban(k, p, w=.36, h=.8, ry=0): banner(k, p, w, h, ry, zeichen=lambda k, r: z_zahnrad(k, r, WE), c2=ME)
def mark52(k, p, w=.9, tief=.5, ry=0, c=T, c2=None):
    """Blechvordach mit Streifen an zwei Zugstangen"""
    with k.at(p, ry):
        n = 5; [faces(k, [(x0, 0, 0), (x0, -.16, tief), (x1, -.16, tief), (x1, 0, 0)], [(0, 1, 2, 3)], [tint(c if c2 is None or i % 2 == 0 else c2, 1 - .05 * (i % 2))], mt(c if c2 is None or i % 2 == 0 else c2)) for i in range(n) for x0, x1 in ((-w / 2 + w * i / n, -w / 2 + w * (i + 1) / n),)]; k.beam(ME, (-w / 2, -.17, tief), (w / 2, -.17, tief), .05, .07, 0); [(k.beam(ME2, (e * w / 2, 0, 0), (e * w / 2, -.16, tief), .04, .05, 0), k.rod(DU, (e * w * .46, .34, .02), (e * w * .46, -.12, tief * .9), .016, 4)) for e in (1, -1)]; rund_ if False else None
def lat(k, p, h=1.1):
    """Gaslaterne auf Gusseisenmast mit Zahnrad am Fuß"""
    with k.at(p): k.cyl(DU, (0, 0, 0), .12, .1, 8); k.cyl(GR, (0, .1, 0), .035, h - .1, 6); k.cyl(ME, (0, h * .45, 0), .06, .05, 7); k.cyl(ME2, (0, h - .04, 0), .1, .05, 7); k.box(LI, (0, h, 0), (.13, .18, .13), b=0, m='g'); [k.beam(DU, (x * .075, h, z * .075), (x * .085, h + .19, z * .085), .02, .02, 0) for x in (1, -1) for z in (1, -1)]; dreh(k, [ME, ME3], [(.14, h + .18), (.08, h + .28), (0, h + .36)], 6)
def grund(k, c=HOF): platz(k, (0, 0, .02), 2.78, 2.78, c)
def pf(k, p, w, d): pflaster(k, p, w, d, (ST, ST3, ST2), .38)
def kist(k, P): kisten(k, P, HO4)
def raeder(k, p, ry=0, s=1.):
    """Ersatzräder: eines lehnt, zwei liegen am Boden"""
    with k.at(p, ry, s): zahnrad(k, (0, .27, 0), .28, 0, 9, ME, .07, 0, 4, True, -.25); zahnrad(k, (.42, .01, .12), .2, 0, 8, KU, .07, 0, 4, False, -PI / 2); zahnrad(k, (.36, .08, .16), .15, 0, 8, ME2, .06, .3, 4, False, -PI / 2)
def stange_(k, p, h=1.6, w=.44): fahne(k, p, h, w, .28, HO3); k.cyl(ME, (p[0], p[1], p[2]), .08, .1, 7)
def puppe(k, p, ry=0, s=1., c=ME, knopf=T):
    """Aufziehsoldat in Ruhe: Blechkörper, Kopf mit Augenlichtern, Schlüssel im Rücken"""
    with k.at(p, ry, s): [k.box(DU, (e * .07, 0, .01), (.09, .07, .14), b=0) or k.cyl(ME2, (e * .07, .06, 0), .035, .18, 6) for e in (1, -1)]; k.cyl(c, (0, .22, 0), .13, .24, 9, 1.1); k.cyl(knopf, (0, .25, 0), .14, .07, 9, 1.03, m=mt(knopf)); k.cyl(ME3, (0, .47, 0), .05, .04, 7); k.box(tint(c, 1.1), (0, .5, 0), (.19, .17, .17), b=.03); [k.ball(LI, (e * .045, .6, .088), .024, 0, m='g') for e in (1, -1)]; k.cone(ME2, (0, .67, 0), .07, .1, 7); [k.rod(ME2, (e * .15, .43, 0), (e * .2, .22, .03), .032, 5) for e in (1, -1)]; schluessel(k, (0, .35, -.13), .42, PI)
def turm52(k, p, r=.45, h=2., dach_='helm', n=8, fen=(0,), dh=.8, c=KU, c2=KU2, uhren=()):
    """Achteckiger Ziegelturm mit Messingbändern; Helm (helm), Kuppel (kuppel) oder Plattform (offen)"""
    with k.at(p):
        dreh(k, [ST2, ST, BA, ST3, BA, BA3, ME2, ME], [(r * 1.2, 0), (r * 1.14, .22), (r, .25), (r * .98, h * .5), (r * .99, h * .5 + .07), (r * .97, h * .8), (r * .95, h - .12), (r * 1.14, h - .02), (r * 1.14, h + .05)], n); flach_oben(k, ST2, (0, h + .05, 0), r * 1.13, n); [k.ball(ME3, (S_(a) * r * 1.03, h * .5 + .035, C_(a) * r * 1.03), .035, 0) for a in [(i + .5) * TAU / n for i in range(n)]]; [fen52(k, (S_(a) * r * .95, h * .58, C_(a) * r * .95), r * .46, min(.42, h * .2), a) for a in fen]; [uhr52(k, (S_(a) * r * .95, h * .78, C_(a) * r * .95), r * .42, a) for a in uhren]
        if dach_ == 'helm': helm52(k, (0, h + .06, 0), r * 1.02, dh, c, c2, n)
        elif dach_ == 'kuppel': k.cyl(HO2, (0, h + .05, 0), r * .86, .16, n); haube52(k, (0, h + .24, 0), r * .95, dh, c, c2, n if n % 2 == 0 else 8)
        else: [k.box(ME2 if i % 2 else BA2, (S_(a) * r * 1.02, h + .05, C_(a) * r * 1.02), (r * .5, .2, .1), (0, a, 0), b=0) for i, a in enumerate([(j + .5) * TAU / n for j in range(n)])]
# ---------- Häuser ----------
def h00(k):      # Kesselhaus: Wohnung in einem großen liegenden Kupferkessel auf Ziegelsockel
    grund(k); sock(k, 2.2, 1.35, .2, (0, -.35)); zieg(k, (0, 0, -.35), 2.1, .5, 1.25); lkessel(k, (0, .92, -.35), 2.1, .66, 0, KU, False, 4, False); k.box(BA2, (0, 0, .36), (.82, 1.0, .3), b=0); tonne52(k, (0, .98, .32), .34, .86, .34, PI / 2, ME2, ME2, ME, BA, .06, .06, 7); tuer52(k, (0, 0, .51), .5, .78); [rfen(k, (e * .72, .92, .28), .15) for e in (1, -1)]; schluessel(k, (1.1, .92, -.35), .75); dampfrohr(k, (-.62, 1.45, -.5), .55); rohr52(k, [(-1.0, .5, -.95), (-1.25, .5, -.95), (-1.25, .1, -.95)], .06); raeder(k, (-1.0, 0, .85), .3); stange_(k, (1.2, 0, .95), 1.35); kist(k, ((.85, 0, 1.1, .26),)); anker(k, 'laterne', (-.45, 0, 1.1), .9); anker(k, 'schlot', (.45, 1.5, -.7), .8, .1)
def h00b(k):      # Aufziehhäuschen: Fachwerk unter hohem Blechdach in Spielerfarbe, großer Schlüssel an der Seite
    grund(k); sock(k, 1.7, 1.4, .2, (-.1, -.35)); fach(k, (-.1, 0, -.35), 1.6, .8, 1.3); sims(k, (-.1, .8, -.35), 1.72, 1.42); mansard(k, (-.1, .9, -.35), 1.6, 1.3, .95, T); schluessel(k, (.7, .5, -.35), 1.05); tuer52(k, (-.45, 0, .31), .5, .7); fen52(k, (.3, .3, .31), .28, .36); k.box(HO, (-.1, 1.0, .25), (.5, .5, .4), b=0); uhr52(k, (-.1, 1.28, .46), .17); prisma_dach(k, (-.1, 1.5, .25), .62, .5, .2); schlot52(k, (-.65, 1.3, -.75), .85, .11); skessel(k, (-1.15, 0, .2), .6, .18); raeder(k, (.75, 0, .75), -.2, .9); anker(k, 'laterne', (0, 0, 1.15), .9); anker(k, 'schlot', (.35, 1.4, -.75), .7, .1)
def prisma_dach(k, p, w, d, h, c=ME2, c2=ME):
    """Kleines Giebeldach, First nach vorn"""
    with k.at(p):
        for e in (1, -1): V = [(e * w / 2, 0, d / 2), (e * w / 2, 0, -d / 2), (0, h, -d / 2), (0, h, d / 2)]; faces(k, V, [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], [tint(c, 1.05 if e > 0 else .92)], mt(c)); k.beam(c2, (e * w / 2, 0, d / 2), (0, h, d / 2), .06, .06, 0)
        prisma(k, HO, [(-w * .42, 0), (w * .42, 0), (0, h * .84)], .02, d / 2 - .06)
def h00c(k):      # Radmacherhütte: Ziegelbau unter Sägezahndach, an der Front drei kämmende Zahnräder
    grund(k); sock(k, 2.1, 1.3, .2, (0, -.4)); zieg(k, (0, 0, -.4), 2.0, .85, 1.2); sims(k, (0, .82, -.4), 2.1, 1.28); shed(k, (0, .9, -.4), 2.0, 1.2, .6, 2); tuer52(k, (.5, 0, .21), .52, .72); getriebe(k, (-.45, .5, .22), 0, [(-.2, .02, .28, 10, ME), (.2, -.2, .19, 8, KU), (.2, .2, .15, 7, GR)]); mark52(k, (.5, .84, .24), .8, .45); dampfrohr(k, (-.8, 1.1, -.75), .75); lkessel(k, (-.75, .3, .85), .7, .2, 0, KU, True, 2); stange_(k, (1.2, 0, .9), 1.5); schlotring(k); kist(k, ((1.15, 0, .3, .28),)); anker(k, 'laterne', (.1, 0, 1.15), .9); anker(k, 'schlot', (.2, 1.0, -.8), 1.0, .1)
def schlotring(k): reifen(k, ROT_, (1.02, .55, -.35), .17, .03, PI / 2, 10)
def h10(k):      # Uhrmacherhaus: Giebel zur Straße, genietete Tonne in Spielerfarbe, großes Zifferblatt
    grund(k); sock(k, 1.75, 1.9, .24, (-.15, -.25)); zieg(k, (-.15, 0, -.25), 1.65, 1.0, 1.8); sims(k, (-.15, .98, -.25), 1.78, 1.92); tonne52(k, (-.15, 1.06, -.25), 1.8, 1.65, .95, PI / 2, T, T, ME, PU, .12, .12, 9, .48); uhr52(k, (-.15, 1.46, .66), .3); tuer52(k, (-.15, 0, .66), .54, .84); [fen52(k, (-.15 + e * .55, .38, .66), .26, .42) for e in (1, -1)]; schlot52(k, (-.55, 1.5, -.8), .95, .12); schluessel(k, (.68, .55, -.3), .8); skessel(k, (1.05, 0, -.85), .85, .22); rohr52(k, [(1.05, .7, -.85), (.85, .85, -.85), (.6, .85, -.85)], .045); raeder(k, (-1.1, 0, 1.05), .2); kist(k, ((1.1, 0, .55),)); anker(k, 'laterne', (.5, 0, 1.15), .95); anker(k, 'schlot', (.3, 1.7, -.8), .8, .11)
def h10b(k):      # Standuhrhaus: dunkles Holz wie eine Standuhr, Pendel hinter Glas, geschweifter Messinggiebel, niedriger Anbau
    grund(k); sock(k, 1.15, 1.15, .24, (-.45, -.35)); brett(k, (-.45, 0, -.35), 1.05, 1.0, 1.05); sims(k, (-.45, 1.0, -.35), 1.2, 1.2); brett(k, (-.45, 1.08, -.35), .95, .95, .95); uhr52(k, (-.45, 1.56, .13), .3); sims(k, (-.45, 2.02, -.35), 1.15, 1.15); tonne52(k, (-.45, 2.1, -.35), 1.0, .95, .42, PI / 2, ME2, ME4, ME3, HO, .1, .08, 8); k.ball(ME3, (-.45, 2.6, .2), .07, 1)
    k.box(ME2, (-.45, .1, .19), (.66, .84, .05), b=0); flach(k, 0xe0a860, (-.45, .52, .25), .54, .72, m='g') if False else flach(k, SW, (-.45, .52, .25), .54, .72); pendel(k, (-.45, .86, .27), .5); [k.rod(ME3, (-.45 + e * .17, .86, .28), (-.45 + e * .17, .45 + e * .08, .28), .03, 6) for e in (1, -1)]
    sock(k, 1.3, 1.1, .22, (.65, -.4)); zieg(k, (.65, 0, -.4), 1.2, .8, 1.0); tonne52(k, (.65, .84, -.4), 1.2, 1.0, .5, 0, KU, KU2, ME, BA, .12, .08, 7); tuer52(k, (.5, 0, .12), .48, .68); fen52(k, (.98, .28, .12), .24, .36); schlot52(k, (.95, 1.0, -.75), 1.1, .11); mark52(k, (.5, .78, .15), .66, .4); raeder(k, (-1.0, 0, .9), .2, .9); stange_(k, (1.25, 0, 1.0), 1.5); anker(k, 'laterne', (.05, 0, 1.15), .95); anker(k, 'schlot', (.3, 1.0, -.85), 1.2, .1)
def h10c(k):      # Kugelhaus: runder Ziegelbau mit genieteter Patinakuppel, Kessel und Rohre außen herum
    grund(k); dreh(k, [ST2, ST, BA, ST3, BA3, ME2], [(.95, 0), (.9, .22), (.84, .24), (.83, .6), (.83, .68), (.82, 1.05), (.94, 1.1)], 12, p=(-.25, 0, -.35)); haube52(k, (-.25, 1.14, -.35), .88, .85, PA, PA2, 12); tuer52(k, (-.25, 0, .49), .54, .82); [rfen(k, (-.25 + S_(a) * .82, .62, -.35 + C_(a) * .82), .14, a) for a in (.85, -.85)]; mark52(k, (-.25, .98, .5), .85, .45); lkessel(k, (.95, .42, -.3), 1.3, .3, PI / 2, KU, True, 3); rohr52(k, [(.95, .7, -.7), (.95, 1.25, -.7), (.45, 1.25, -.6)], .055); schlot52(k, (.9, 0, -1.15), 2.1, .13); raeder(k, (-1.15, 0, .75), .2); stange_(k, (1.2, 0, 1.1), 1.5); anker(k, 'laterne', (.35, 0, 1.15), .95); anker(k, 'schlot', (-1.05, 0, -1.1), 1.9, .1)
def h20(k):      # Patrizierhaus der Uhrmacher: Ziegel unten, Fachwerk darüber, Patina-Mansarddach, Erker mit Uhr
    grund(k); sock(k, 2.1, 1.45, .24, (-.1, -.4)); zieg(k, (-.1, 0, -.4), 2.0, 1.0, 1.35); sims(k, (-.1, 1.0, -.4), 2.14, 1.5); fach(k, (-.1, 1.08, -.4), 2.05, .85, 1.4); sims(k, (-.1, 1.93, -.4), 2.16, 1.52); mansard(k, (-.1, 2.02, -.4), 2.0, 1.35, 1.0, PA, PA2); tuer52(k, (-.1, 0, .28), .56, .84); [fen52(k, (-.1 + e * .65, .36, .28), .28, .46) for e in (1, -1)]
    k.box(HO, (-.1, 1.12, .42), (.74, 1.15, .34), b=0); [k.beam(ME2, (-.1 + e * .3, .9, .3), (-.1 + e * .3, 1.12, .54), .07, .07, 0) for e in (1, -1)]; uhr52(k, (-.1, 1.95, .6), .24); fen52(k, (-.1, 1.22, .6), .3, .36); prisma_dach(k, (-.1, 2.27, .42), .95, .5, .32); [fen52(k, (-.1 + e * .72, 1.24, .31), .26, .42) for e in (1, -1)]; schlot52(k, (.55, 2.4, -.75), 1.1, .13); schluessel(k, (.93, .55, -.4), .85); raeder(k, (-1.1, 0, .9), .2); skessel(k, (1.1, 0, .5), .7, .2); anker(k, 'laterne', (.4, 0, 1.15), .95); anker(k, 'schlot', (-.75, 2.4, -.8), 1.0, .12); stange_(k, (-1.3, 0, .3), 1.9)
def h20b(k):      # Fabrikantenhaus: drei schmale Ziegelgeschosse, Sägezahndach, Getriebe über die ganze Front, hoher Schlot
    grund(k); sock(k, 1.85, 1.3, .24, (-.3, -.45)); zieg(k, (-.3, 0, -.45), 1.75, 2.0, 1.2); sims(k, (-.3, .98, -.45), 1.86, 1.32); sims(k, (-.3, 1.98, -.45), 1.9, 1.36); shed(k, (-.3, 2.08, -.45), 1.75, 1.2, .55, 3, KU, KU2); tuer52(k, (-.72, 0, .16), .54, .84); fen52(k, (-.05, .36, .16), .28, .46); [fen52(k, (x, 1.18, .16), .26, .46) for x in (-.9, -.5)]; getriebe(k, (.12, 1.45, .17), 0, [(0, 0, .34, 11, ME), (-.14, -.42, .17, 8, KU), (.3, .34, .15, 7, GR)])
    mark52(k, (-.72, .98, .2), .8, .45); schlot52(k, (.95, 0, -.9), 3.3, .2); lkessel(k, (.95, .36, .0), 1.0, .26, PI / 2, KU, True, 2); rohr52(k, [(.95, .6, -.4), (.95, 1.1, -.4), (.55, 1.1, -.4)], .055); kist(k, ((-1.15, 0, .7), (-.9, 0, .95, .24))); raeder(k, (.15, 0, .85), -.2, .9); stange_(k, (-1.28, 0, .1), 2.0); anker(k, 'laterne', (-.3, 0, 1.15), .95); anker(k, 'schlot', (-.9, 2.15, -.85), 1.0, .11)
def h20c(k):      # Haus am Uhrturm: Tonnendach in Spielerfarbe quer, daneben achteckiger Uhrturm mit Kupferhelm
    grund(k); sock(k, 1.6, 1.35, .24, (-.45, -.4)); zieg(k, (-.45, 0, -.4), 1.5, .95, 1.25); sims(k, (-.45, .95, -.4), 1.64, 1.4); fach(k, (-.45, 1.03, -.4), 1.5, .6, 1.25); tonne52(k, (-.45, 1.66, -.4), 1.5, 1.25, .8, 0, T, T, ME, PU, .15, .1, 8); turm52(k, (.75, 0, -.5), .46, 2.35, 'helm', 8, (), .85, uhren=(0, PI / 2)); tuer52(k, (-.45, 0, .24), .54, .82); [fen52(k, (-.45 + e * .5, .36, .24), .24, .42) for e in (1, -1)]; [fen52(k, (-.45 + x, 1.14, .24), .24, .36) for x in (-.4, 0, .4)]; fen52(k, (.75, .5, -.06), .24, .46); schlot52(k, (-.95, 2.0, -.8), .8, .12); schluessel(k, (-1.2, .5, -.4), .6, -PI / 2); raeder(k, (-1.05, 0, .9), .25); anker(k, 'laterne', (0, 0, 1.15), .95); anker(k, 'schlot', (0, 2.1, -.8), .8, .11)
# ---------- Hallen ----------
def portal(k, p, w=1.4, h=1.3, tief=.8, c=T, r=.34, dh=.62, uhr_=True):
    """Torbau mit genieteter Tonne zur Straße und Zifferblatt oder Wappen im Bogenfeld"""
    with k.at(p): sock(k, w + .12, tief + .1, .22); zieg(k, (0, 0, 0), w, h, tief); sims(k, (0, h - .04, 0), w + .1, tief + .1); tonne52(k, (0, h + .05, 0), tief, w, dh, PI / 2, c, c, ME, PU, .1, .1, 9, .45); tuer52(k, (0, 0, tief / 2), w * .46, min(1., h * .8)); (uhr52 if uhr_ else schild52)(k, (0, h + .05 + dh * .42, tief / 2 + .02), dh * (.36 if uhr_ else .34))
def hall0(k):      # Werkhalle: Ziegel, breite Patinatonne, Torbau mit Uhr, zwei Dampfkessel an den Seiten
    platz(k, (0, 0, 0), 5.5, 5.5, HOF, n=18); sock(k, 3.9, 2.3, .28, (0, -.95)); zieg(k, (0, 0, -.95), 3.7, 1.1, 2.1, n=14); sims(k, (0, 1.08, -.95), 3.85, 2.25); tonne52(k, (0, 1.16, -.95), 3.7, 2.1, 1.25, 0, PA, PA2, ME, BA, .16, .12, 10, .55); portal(k, (0, 0, .25), 1.45, 1.15, .8); [fen52(k, (e * x, .42, .11), .32, .5) for e in (1, -1) for x in (1.05, 1.55)]
    for e in (1, -1): lkessel(k, (e * 2.35, .5, -.95), 1.9, .36, PI / 2, KU, True, 4); rohr52(k, [(e * 2.35, .85, -1.3), (e * 2.35, 1.35, -1.3), (e * 1.75, 1.35, -1.3)], .07); zahnrad(k, (e * 1.86, 1.6, -.95), .5, e * PI / 2, 12, ME, .09); lat(k, (e * .85, 0, 1.5)); stange_(k, (e * 2.5, 0, 2.3), 1.7); beet(k, (e * 1.55, 0, 1.15), 1.0, .4, 0, ST2)
    schlot52(k, (-1.15, 2.0, -1.5), 1.0, .17); schlot52(k, (-.65, 2.1, -1.5), .7, .14); raeder(k, (1.75, 0, 1.9), -.2, 1.2); skessel(k, (-1.85, 0, 1.8), .9, .26); pf(k, (0, 0, 1.8), 1.3, 1.6); [anker(k, 'laterne', (e * .75, 0, 2.5)) for e in (1, -1)]; anker(k, 'schlot', (1.1, 2.0, -1.55), 1.1, .15)
def hall1(k):      # Zunfthaus: zwei Geschosse, Patina-Mansarddach, Mitteltrakt mit großer Uhr, zwei Türme mit Kupferhelm
    platz(k, (0, 0, 0), 5.5, 5.5, HOF, n=18); sock(k, 3.3, 2.2, .3, (0, -.95)); zieg(k, (0, 0, -.95), 3.1, 1.15, 2.0, n=12); sims(k, (0, 1.14, -.95), 3.26, 2.16); fach(k, (0, 1.22, -.95), 3.1, .95, 2.0); sims(k, (0, 2.17, -.95), 3.3, 2.2); mansard(k, (0, 2.26, -.95), 3.1, 2.0, 1.15, PA, PA2); portal(k, (0, 0, .25), 1.4, 1.15, .9, T, uhr_=False); [fen52(k, (e * 1.1, .44, .06), .32, .52) for e in (1, -1)]; [fen52(k, (x, 1.42, .06), .28, .48) for x in (-1.2, 1.2)]
    k.box(HO, (0, 2.2, -.1), (1.15, 1.05, .6), b=0); uhr52(k, (0, 2.78, .2), .4); tonne52(k, (0, 3.24, -.1), .6, 1.15, .35, PI / 2, ME2, ME4, ME3, HO, .06, .06, 8)
    for e in (1, -1): turm52(k, (e * 2.0, 0, .2), .5, 2.5, 'helm', 8, (0, e * PI / 2), 1.0); ban(k, (e * 2.0, 1.25, .72), .34, .62); lat(k, (e * .9, 0, 1.6)); stange_(k, (e * 2.6, 0, 2.2), 1.7); beet(k, (e * 1.5, 0, 1.55), .8, .4, 0, ST2); schluessel(k, (e * 1.55, .7, -1.2), 1.2, e * PI / 2)
    schlot52(k, (-1.0, 3.0, -1.5), 1.0, .16); raeder(k, (1.7, 0, 2.1), -.2, 1.2); lkessel(k, (-1.85, .34, 1.75), .9, .26, 0, KU, True, 2); pf(k, (0, 0, 1.8), 1.3, 1.7); [anker(k, 'laterne', (e * .75, 0, 2.55)) for e in (1, -1)]; anker(k, 'schlot', (1.0, 3.0, -1.5), 1.0, .15)
def hall2(k):      # Palast der Stunden: Mittelturm mit Riesenuhr, darunter Räderwerk, Patinakuppel, vier Türme
    platz(k, (0, 0, 0), 5.5, 5.5, HOF, n=20); sock(k, 3.3, 2.5, .34, (0, -.85)); zieg(k, (0, 0, -.85), 3.1, 1.3, 2.3, n=12); sims(k, (0, 1.3, -.85), 3.3, 2.5, .11); fach(k, (0, 1.4, -.85), 3.0, .9, 2.2); sims(k, (0, 2.3, -.85), 3.2, 2.4, .11); [tonne52(k, (e * 1.0, 2.4, -.85), 1.1, 2.2, .85, 0, PA, PA2, ME, PU, .1, .06, 9) for e in (1, -1)]
    zieg(k, (0, 1.4, -.55), 1.45, 2.9, 1.9, n=8); sims(k, (0, 3.1, -.55), 1.56, 2.02, .1); uhr52(k, (0, 3.68, .42), .5); [uhr52(k, (e * .75, 3.68, -.55), .4, e * PI / 2) for e in (1, -1)]; sims(k, (0, 4.28, -.55), 1.66, 2.1, .11); k.cyl(HO2, (0, 4.38, -.55), .72, .2, 12); haube52(k, (0, 4.64, -.55), .8, .8, PA, PA2, 12); getriebe(k, (0, 2.5, .41), 0, [(-.24, .12, .36, 12, ME), (.3, .28, .25, 9, KU), (.22, -.22, .22, 9, GR)])
    portal(k, (0, 0, .5), 1.5, 1.35, .95, T, uhr_=False); [fen52(k, (e * 1.1, .48, .31), .34, .58) for e in (1, -1)]; [fen52(k, (x, 1.58, .26), .28, .5) for x in (-1.15, 1.15)]
    for e in (1, -1): turm52(k, (e * 2.05, 0, .35), .54, 2.5, 'helm', 8, (0, e * PI / 2), 1.1); turm52(k, (e * 2.1, 0, -2.05), .46, 2.1, 'kuppel', 8, (PI,), .5); ban(k, (e * 2.05, 1.3, .9), .38, .72); lat(k, (e * .95, 0, 1.75)); stange_(k, (e * 2.65, 0, 2.4), 1.8); beet(k, (e * 1.55, 0, 1.6), .8, .4, 0, ST2); lkessel(k, (e * 2.1, .4, -.85), 1.2, .3, PI / 2, KU, False, 3)
    schlot52(k, (-1.15, 3.0, -1.55), 1.1, .15); puppe(k, (-1.75, 0, 2.3), .3, 1.25); raeder(k, (1.7, 0, 2.3), -.2, 1.2); pf(k, (0, 0, 1.9), 1.4, 1.6); [anker(k, 'laterne', (e * .8, 0, 2.6)) for e in (1, -1)]; anker(k, 'schlot', (1.15, 3.0, -1.55), 1.1, .14)
# ---------- Sonderbau: die Große Uhr ----------
def uniq52(k):      # Uhrturm: Dampfwerk im Sockel, offenes Räderwerk, großes Rad dreht sich um das Zifferblatt, Glockenstube mit Spielfiguren
    platz(k, (0, 0, 0), 4.35, 4.3, HOF, n=16); sock(k, 2.7, 2.1, .34, (0, -.3)); zieg(k, (0, 0, -.3), 2.5, 1.25, 1.9, n=12); sims(k, (0, 1.24, -.3), 2.66, 2.06, .1); [mansard(k, (e * .98, 1.34, -.3), .6, 1.9, .5, KU, KU2, ME, .08, .16) for e in (1, -1)]; zieg(k, (0, 1.34, -.3), 1.5, 3.3, 1.6, n=14); sims(k, (0, 2.16, -.3), 1.62, 1.72, .1); [k.beam(HO2, (e * .74, 1.34, z), (e * .74, 4.6, z), .14, .14, 0) for e in (1, -1) for z in (.5, -1.1)]
    k.rod(ME2, (0, 3.35, .45), (0, 3.35, .88), .16, 9)
    with k.part('sails', (0, 3.35, .88)): zahnkranz(k, 1.2, .9, 24, ME); [k.beam(ME2, (S_(a) * .2, C_(a) * .2, -.03), (S_(a) * .95, C_(a) * .95, -.03), .13, .05, 0) for a in [i * TAU / 6 for i in range(6)]]; [k.ball(T if i % 2 == 0 else ME3, (S_(a) * 1.0, C_(a) * 1.0, .08), .075, 1, m='t' if i % 2 == 0 else 'v') for i, a in enumerate([(i + .5) * TAU / 6 for i in range(6)])]
    uhr52(k, (0, 3.35, .98), .68, 0, False); [uhr52(k, (e * .75, 3.35, -.3), .48, e * PI / 2) for e in (1, -1)]; uhr52(k, (0, 3.35, -1.1), .55, PI); getriebe(k, (0, 1.72, .51), 0, [(-.36, .05, .3, 11, KU), (.12, .1, .2, 9, GR), (.48, -.04, .24, 9, ME)])
    sims(k, (0, 4.62, -.3), 1.8, 1.9, .12); k.box(HO3, (0, 4.74, -.3), (.9, .8, .9), b=0); [k.cyl(HO2, (x * .66, 4.74, -.3 + z * .7), .075, .85, 7) for x in (1, -1) for z in (1, -1)]; dreh(k, [ME3, ME, ME2], [(0, .42), (.16, .36), (.2, .12), (.3, 0)][::-1], 10, p=(0, 5.0, .28)); [puppe(k, (e * .42, 4.74, .42), e * -.3, .85, KU if e > 0 else ME) for e in (1, -1)]; sims(k, (0, 5.58, -.3), 1.75, 1.85, .1); helm4(k, (0, 5.68, -.3), 1.62, 1.72, 1.5)
    portal(k, (0, 0, .85), 1.15, 1.0, .5, T, uhr_=False, dh=.5); [fen52(k, (e * .92, .42, .66), .28, .5) for e in (1, -1)]; lkessel(k, (1.65, .42, -.6), 1.5, .32, PI / 2, KU, True, 3); lkessel(k, (-1.65, .42, -.6), 1.5, .32, PI / 2, KU, True, 3); [rohr52(k, [(e * 1.65, .7, -.95), (e * 1.65, 1.65, -.95), (e * .8, 1.9, -.95)], .07) for e in (1, -1)]; schluessel(k, (1.25, .8, -.95), .01) if False else None; [schluessel(k, (e * .75, 2.55, -.3), 1.05, e * PI / 2) for e in (1, -1)]; [dampfrohr(k, (e * 1.3, 0, -1.65), 2.4, .1) for e in (1, -1)]
    [lat(k, (e * .9, 0, 1.75), 1.2) for e in (1, -1)]; raeder(k, (1.5, 0, 1.2), -.2, 1.2); [stange_(k, (e * 2.0, 0, 1.95), 1.6) for e in (1, -1)]; kist(k, ((-1.5, 0, 1.15), (-1.25, 0, 1.35, .24))); pf(k, (0, 0, 1.65), 1.2, 1.0); [anker(k, 'laterne', (e * .5, 0, 2.05)) for e in (1, -1)]; anker(k, 'schlot', (0, 0, -1.85), 3.4, .14)
def zahnkranz(k, r, ri, n, c, d=.09):
    """Offener Zahnkranz um den Ursprung in der Ebene x-y"""
    Q = [(i + a, q) for i in range(n) for a, q in ((-.28, .88), (-.16, 1), (.16, 1), (.28, .88))]; m = len(Q); E = lambda w, q, z: (S_(w / n * TAU) * q, C_(w / n * TAU) * q, z); V = [E(w, q * r, d / 2) for w, q in Q] + [E(w, ri, d / 2) for w, q in Q] + [E(w, q * r, -d / 2) for w, q in Q] + [E(w, ri, -d / 2) for w, q in Q]; F, C = [], []
    for i in range(m): j = (i + 1) % m; F += [(i, m + i, m + j, j), (2 * m + j, 3 * m + j, 3 * m + i, 2 * m + i), (2 * m + i, i, j, 2 * m + j), (m + i, 3 * m + i, 3 * m + j, m + j)]; C += [rgb(c), tint(c, .7), tint(c, .78), tint(c, .6)]
    faces(k, V, F, C)
def helm4(k, p, w, d, h, c=PA, c2=PA2):
    """Vierseitiger geschweifter Helm mit Messinggraten"""
    R = [(1.08, 0), (.86, .14), (.5, .42), (.3, .58), (.24, .62), (.16, .8), (.0, 1)]
    with k.at(p):
        for s in range(4):
            a, b = (w / 2, d / 2) if s % 2 == 0 else (d / 2, w / 2); V, F, C = [], [], []
            for j, ((q, y), (q2, y2)) in enumerate(zip(R, R[1:])):
                for i in (0, 1): u, v = -1 + i, i; o = len(V); Q = [(u * a * q, y * h, b * q), (v * a * q, y * h, b * q), (v * a * q2, y2 * h, b * q2), (u * a * q2, y2 * h, b * q2)][:3 if q2 == 0 else 4]; V += Q; F.append(tuple(range(o, o + len(Q)))); C.append(tint(c if (i + j) % 2 else c2, k.R(.95, 1.05)))
            with k.at((0, 0, 0), s * PI / 2): faces(k, V, F, C)
        for x in (1, -1):
            for z in (1, -1): zug(k, ME, [(x * w / 2 * q, y * h, z * d / 2 * q) for q, y in R], .045, 4, zu=.6)
        k.cyl(ME, (0, h - .1, 0), .05, .4, 6, .4); k.ball(ME3, (0, h + .02, 0), .1, 1); zahnrad(k, (0, h + .36, -.02), .15, 0, 8, ME3, .04, 0, 0, True)
# ---------- Tempel ----------
def ringwerk(k, p, r=.6, fuss=.5):
    """Himmelsmaschine: Kugel mit Ringen und drei Planeten"""
    with k.at(p): k.cyl(ME2, (0, 0, 0), .1, fuss, 8, .6); y = fuss + r * .55; k.ball(ME3, (0, y, 0), r * .3, 2 if False else 1); reifen(k, ME, (0, y, 0), r, .03, .5, 18, .05, .35); reifen(k, KU, (0, y, 0), r * .8, .03, -.7, 16, .05, .9); reifen(k, ME3, (0, y, 0), r * .62, .025, 1.3, 14, .05, -.5); [k.ball(c, (S_(a) * r * q, y + f, C_(a) * r * q), s, 1, m=mt(c)) for a, q, f, s, c in ((.6, .95, .2, .09, T), (2.9, .8, -.1, .07, PA), (4.6, .9, .1, .08, KU3))]
def temple0(k):      # Haus der Zeit: Rundbau mit Messingkuppel, Uhr über der Tür, Sonnenuhr davor
    platz(k, (0, 0, 0), 4.35, 4.3, HOF, n=16); dreh(k, [ST2, ST, BA, ST3, BA3, ME2], [(1.32, 0), (1.27, .24), (1.12, .26), (1.1, .62), (1.1, .7), (1.08, 1.05), (1.22, 1.12)], 14, p=(0, 0, -.7)); haube52(k, (0, 1.16, -.7), 1.16, 1.0, ME, ME2, 14, ME3); portal(k, (0, 0, .3), 1.05, .95, .7, T, dh=.5); [rfen(k, (S_(a) * 1.09, .66, -.7 + C_(a) * 1.09), .17, a) for a in (1.0, -1.0, 1.75, -1.75)]; [(k.cyl(ST3, (e * 1.5, 0, .25), .2, .3, 8), skessel(k, (e * 1.5, .3, .25), .6, .17)) for e in (1, -1)]
    for e in (1, -1): beet(k, (e * 1.35, 0, 1.35), .9, .5, 0, ST2, art='kraeuter'); lat(k, (e * .6, 0, 1.55)); stange_(k, (e * 2.0, 0, 1.9), 1.4)
    dampfrohr(k, (-1.45, 0, -1.7), 1.7); pf(k, (0, 0, 1.3), .9, 1.5); [anker(k, 'laterne', (e * .55, 0, 2.05)) for e in (1, -1)]; anker(k, 'schlot', (1.45, 0, -1.75), 1.7, .12)
def temple1(k):      # Dom der Himmelsmaschine: Säulenrund, Messingkuppel, obenauf die Planetenmaschine
    platz(k, (0, 0, 0), 4.35, 4.3, HOF, n=16); c = (0, 0, -.5); dreh(k, [ST2, ST, ST2, ST3, BA, ST3, BA3, ME2], [(1.75, 0), (1.7, .16), (1.5, .17), (1.45, .32), (1.1, .33), (1.09, .9), (1.09, .98), (1.06, 1.5), (1.22, 1.56)], 16, p=c); [(k.cyl(ME2, (S_(a) * 1.32, .32, -.5 + C_(a) * 1.32), .08, 1.2, 8), k.cyl(ME3, (S_(a) * 1.32, 1.42, -.5 + C_(a) * 1.32), .12, .1, 8)) for a in [PI / 8 + i * TAU / 8 for i in range(8)]]; dreh(k, [ME2, ME, ME2, DU], [(1.2, 1.52), (1.5, 1.54), (1.5, 1.68), (1.3, 1.7), (1.0, 1.72)], 16, p=c); haube52(k, (0, 1.76, -.5), 1.22, .9, ME, ME2, 16, ME3); ringwerk(k, (0, 2.6, -.5), .58, .35); [rfen(k, (S_(a) * 1.08, .95, -.5 + C_(a) * 1.08), .18, a) for a in (.8, -.8, 1.6, -1.6)]; portal(k, (0, 0, .8), 1.1, 1.05, .7, T, dh=.52); treppe(k, (0, 0, 1.17), .9, 2, 0, ST3)
    for e in (1, -1): skessel(k, (e * 1.8, 0, .6), .85, .22); beet(k, (e * 1.35, 0, 1.6), .8, .5, 0, ST2, art='kraeuter'); lat(k, (e * .68, 0, 1.6)); stange_(k, (e * 2.05, 0, 2.0), 1.5); rohr52(k, [(e * 1.8, .6, .6), (e * 1.8, .6, -.2), (e * 1.4, .6, -.5)], .05)
    dampfrohr(k, (-1.35, 0, -2.0), 1.9); pf(k, (0, 0, 1.78), .9, .7); [anker(k, 'laterne', (e * .5, 0, 2.05)) for e in (1, -1)]; anker(k, 'schlot', (1.3, 0, -2.0), 1.9, .12)
# ---------- Türme ----------
def tower0(k):      # Signalturm: genietetes Gerüst mit Räderwerk, Kabine und zwei Signalarmen
    platz(k, (0, 0, .02), 2.75, 2.75, HOF); [(k.beam(HO2, (x * .68, 0, z * .68), (x * .4, 2.35, z * .4), .15, .15, 0), k.box(ST2, (x * .68, 0, z * .68), (.3, .16, .3), b=.02)) for x in (1, -1) for z in (1, -1)]
    for a in range(4):
        with k.at((0, 0, 0), a * PI / 2): k.beam(ME2, (-.6, .7, .6), (.6, .7, .6), .08, .07, 0); k.beam(ME2, (-.5, 1.5, .5), (.5, 1.5, .5), .08, .07, 0); k.beam(HO, (-.58, .74, .58), (.48, 1.46, .5), .06, .05, 0)
    zahnrad(k, (0, 1.1, .5), .42, 0, 12, ME, .08, 0, 4, True); zahnrad(k, (.34, 1.64, .44), .24, 0, 9, KU, .07, .2, 4, True); k.box(HO2, (0, 2.3, 0), (1.25, .12, 1.25), b=0); brett(k, (0, 2.42, 0), .95, .62, .95); [fen52(k, (S_(a) * .48, 2.52, C_(a) * .48), .3, .36, a) for a in (0, PI / 2, -PI / 2, PI)]; sims(k, (0, 3.03, 0), 1.1, 1.1); mansard(k, (0, 3.12, 0), .95, .95, .62, T, ein=.24); Q = [(-.58, .58), (.58, .58), (.58, -.58), (-.58, -.58)]; [k.beam(ME, (a[0], 2.72, a[1]), (b[0], 2.72, b[1]), .035, .035, 0) for a, b in zip(Q, Q[1:] + Q[:1])]; [k.beam(ME2, (x, 2.4, z), (x, 2.74, z), .05, .05, 0) for x, z in Q]
    k.cyl(DU, (0, 3.7, 0), .05, .85, 6); [(k.beam(ROT_ if e > 0 else WE, (0, 4.3, 0), (e * .58, 4.3 + .26 * e, 0), .15, .04, 0), k.ball(ME3, (e * .58, 4.3 + .26 * e, 0), .07, 0)) for e in (1, -1)]; k.ball(ME3, (0, 4.55, 0), .08, 1); leiter_(k, (-.95, 0, .0), (-.55, 2.36, .0), .28, None, HO4); ban(k, (0, 2.3, .66), .4, .6); ban(k, (0, 2.3, -.66), .4, .7, PI); skessel(k, (1.0, 0, -.85), .75, .21); raeder(k, (.75, 0, .95), -.2); kist(k, ((-.95, 0, .9),)); anker(k, 'laterne', (.1, 0, 1.15), .95); anker(k, 'kessel', (1.1, 0, .1), .45)
def tower1(k):      # Stundenturm: hoher Ziegelturm, vier Zifferblätter, Umgang, Patinahelm
    platz(k, (0, 0, .02), 2.75, 2.75, HOF); sock(k, 1.5, 1.5, .3); zieg(k, (0, 0, 0), 1.35, 2.3, 1.35, n=4); sims(k, (0, 1.15, 0), 1.46, 1.46); sims(k, (0, 2.28, 0), 1.6, 1.6, .12); k.box(HO2, (0, 2.4, 0), (1.15, 1.25, 1.15), b=0); [k.beam(ME2, (x * .58, 2.4, z * .58), (x * .58, 3.65, z * .58), .12, .12, 0) for x in (1, -1) for z in (1, -1)]; [uhr52(k, (S_(a) * .58, 3.02, C_(a) * .58), .36, a) for a in (0, PI / 2, PI, -PI / 2)]; sims(k, (0, 3.64, 0), 1.4, 1.4, .1); helm4(k, (0, 3.74, 0), 1.3, 1.3, 1.5); tuer52(k, (0, 0, .68), .54, .86); [ban(k, (S_(a) * .7, 2.24, C_(a) * .7), .4, .8, a) for a in (0, PI)]; schluessel(k, (.68, .7, -.25), .8); raeder(k, (.85, 0, .95), -.3); kist(k, ((-1.05, 0, .55),)); lat(k, (-.55, 0, 1.15), 1.); anker(k, 'laterne', (.45, 0, 1.15), .95); anker(k, 'schlot', (.95, 0, -1.15), 1.9, .1)
# ---------- Mauer, Tor, Burg ----------
def walls(k): mauer_a(k, h=.8, t=.42, c=BA, c2=(BA2, BA3, 0xb4664a), ck=ME2, art='stufe', band=ME, steine=5, zh=.22, bh=.2)
def pfosten52(k): k.ao = .6; k.aos = .5; dreh(k, [ST2, ST, BA, ME2, BA3, ME], [(.4, 0), (.38, .18), (.34, .2), (.32, .6), (.34, .68), (.31, .98), (.38, 1.08)], 8); flach_oben(k, ME2, (0, 1.08, 0), .38, 8); dreh(k, [KU2, KU, KU3], [(.34, 1.08), (.3, 1.25), (.16, 1.42), (0, 1.48)], 8); k.cyl(ME3, (0, 1.45, 0), .035, .18, 5)
def torturm(k, e): turm52(k, (0, 0, 0), .5, 2.1, 'helm', 8, (), .85); [ban(k, (0, 1.9, q * .5), .34, .8, 0 if q > 0 else PI) for q in (1, -1)]
def tormitte(k): [bogenwand(k, (0, 0, q * .36), 1.62, 1.75, .3, 1, 1.42, 1.5, 'rund', BA, ME2, 0 if q > 0 else PI, kaempfer=False, deckel=False) for q in (1, -1)]; sims(k, (0, 1.72, 0), 1.72, 1.05); tonne52(k, (0, 1.82, 0), .9, 1.5, .8, PI / 2, T, T, ME, PU, .04, .1, 8, .5); [uhr52(k, (0, 2.14, q * .46), .27, 0 if q > 0 else PI) for q in (1, -1)]
def gates(k): tor_kern(k, walls, torturm, tormitte, HO2, ME)
def castle(k):      # Eiserne Feste: Ziegelring mit Kupferhelmen, Kesselhaus als Palas, Bergfried mit Uhren und Rad
    platz(k, (0, 0, 0), 5.5, 5.5, HOF, n=18); [mauerzug(k, a, b, 1.25, .38, BA, (BA2, BA3), 'block', ME2) for a, b in (((-2.4, 2.4), (-.8, 2.4)), ((.8, 2.4), (2.4, 2.4)), ((2.4, 2.4), (2.4, -2.4)), ((2.4, -2.4), (-2.4, -2.4)), ((-2.4, -2.4), (-2.4, 2.4)))]; [turm52(k, (x * 2.3, 0, z * 2.3), .52, 2.0, 'helm', 8, (0,) if z > 0 else (PI,), .85) for x in (1, -1) for z in (1, -1)]; bogenwand(k, (0, 0, 2.45), 1.7, 1.75, .34, 1, 1.0, 1.35, 'rund', BA, ME2, kaempfer=False); flach(k, SW, (0, 0, 2.27), .98, 1.3); [rel(k, ME, (x, .2, 2.4), .06, 1.1, .05) for x in (-.32, -.11, .11, .32)]; sims(k, (0, 1.72, 2.45), 1.85, .5); schild52(k, (0, 1.98, 2.5), .26); [k.box(ME2, (x, 1.8, 2.5), (.24, .22, .2), b=0) for x in (-.75, .75)]
    sock(k, 1.9, 2.3, .3, (-1.0, -.95)); zieg(k, (-1.0, 0, -.95), 1.8, 1.4, 2.2, n=8); sims(k, (-1.0, 1.4, -.95), 1.94, 2.34); tonne52(k, (-1.0, 1.5, -.95), 2.2, 1.8, 1.05, PI / 2, KU, KU2, ME, BA, .12, .12, 9, .5); tuer52(k, (-1.0, 0, .17), .58, .9); [fen52(k, (-1.0 + x, .48, .17), .28, .48) for x in (-.62, .62)]; rfen(k, (-1.0, 1.92, .17), .22); schlot52(k, (-1.5, 1.9, -1.5), 1.3, .15)
    zieg(k, (1.05, 0, -1.05), 1.4, 3.4, 1.4, n=12); sims(k, (1.05, 1.7, -1.05), 1.52, 1.52); sims(k, (1.05, 3.38, -1.05), 1.66, 1.66, .12); k.cyl(HO2, (1.05, 3.5, -1.05), .66, .2, 12); haube52(k, (1.05, 3.76, -1.05), .74, .75, DU, GR, 12); uhr52(k, (1.05, 2.72, -.35), .42); uhr52(k, (1.75, 2.72, -1.05), .42, PI / 2); ban(k, (1.05, 1.66, -.33), .5, 1.0); skessel(k, (1.75, 0, .6), .95, .25); lkessel(k, (.75, .36, .45), .9, .26, 0, KU, True, 2); [ban(k, (e * 1.55, 1.15, 2.62), .36, .75) for e in (1, -1)]; raeder(k, (-1.75, 0, .9), .2, 1.2); pf(k, (0, 0, 1.3), 1.0, 1.4); [anker(k, 'laterne', (e * .55, 0, 2.95)) for e in (1, -1)]; anker(k, 'schlot', (0, 1.0, -2.0), 2.6, .15)
# ---------- Dienstbauten ----------
def haus_(k, p, w, h, d, dh, c=T, c2=None, ry=0, h2=0., form='tonne'):
    W, D = (w, d) if not ry else (d, w); sock(k, W + .12, D + .12, .22, (p[0], p[2])); zieg(k, p, W, h, D, n=max(5, round(w * 3))); sims(k, (p[0], h - .02, p[2]), W + .13, D + .13); h2 and (fach(k, (p[0], h + .06, p[2]), W, h2, D), sims(k, (p[0], h + h2 + .04, p[2]), W + .13, D + .13)); y = h + .07 + (h2 + .06 if h2 else 0)
    if form == 'tonne': tonne52(k, (p[0], y, p[2]), w, d, dh, ry, c, c2 or c, ME, BA if not h2 else PU, .14, .12)
    elif form == 'mansard': mansard(k, (p[0], y, p[2]), W, D, dh, c, c2 or c)
    else: shed(k, (p[0], y, p[2]), W, D, dh, 3, c, c2 or c)
def kaserne0(k): exerzierhof(k, c=HOF, rand=HO2); haus_(k, (0, 0, -1.35), 3.2, .95, 1.2, .8); tuer52(k, (0, 0, -.74), .6, .8); [fen52(k, (x, .36, -.74), .28, .44) for x in (-1.3, -.8, .8, 1.3)]; schlot52(k, (.9, 1.45, -1.65), .8, .13); schluessel(k, (1.6, .5, -1.35), .9); [stange_(k, (e * 2.0, 0, .9), 1.5) for e in (1, -1)]; puppe(k, (-1.75, 0, -.35), .2, 1.1); schild52(k, (0, 1.2, -.58), .2); anker(k, 'schlot', (-1.1, 1.4, -1.7), .9, .12)
def kaserne1(k): exerzierhof(k, c=HOF, rand=HO2); haus_(k, (-.35, 0, -1.35), 2.7, 1.05, 1.3, .8, T, None, 0, .6, 'mansard'); tuer52(k, (-.35, 0, -.69), .6, .84); [fen52(k, (x, .4, -.69), .28, .46) for x in (-1.3, .6)]; [fen52(k, (x, 1.24, -.69), .26, .36) for x in (-1.3, -.35, .6)]; turm52(k, (1.6, 0, -1.25), .48, 2.4, 'helm', 8, (), .9, uhren=(0, PI / 2)); schlot52(k, (.4, 2.0, -1.75), 1.0, .13); ban(k, (1.6, 1.6, -.74), .36, .7); [stange_(k, (e * 2.05, 0, .7), 1.6) for e in (1, -1)]; [puppe(k, (x, 0, -.35), .2, 1.05, c) for x, c in ((-1.95, ME), (-1.55, KU))]; anker(k, 'schlot', (-1.1, 2.0, -1.75), 1.0, .12)
def schuetzen0(k): schuetzenhof(k, HOF, 0x9a8f72, HO2, A.zaun); haus_(k, (-1.2, 0, -1.15), 1.4, .85, 1.35, .6, T, None, 0, 0, 'mansard'); tuer52(k, (-1.2, 0, -.46), .5, .74); schluessel(k, (-.5, .45, -1.15), .7); stange_(k, (-2.0, 0, .6), 1.45); stange_(k, (2.05, 0, 1.7), 1.25); raeder(k, (-1.55, 0, .5), .2); dampfrohr(k, (-1.55, 1.3, -1.5), .5)
def schuetzen1(k): schuetzenhof(k, HOF, 0x9a8f72, HO2, A.zaun); haus_(k, (-1.15, 0, -1.15), 1.4, 1.0, 1.5, .75, T, None, PI / 2, .55); tuer52(k, (-1.15, 0, -.44), .54, .82); [fen52(k, (-1.15 + x, 1.16, -.44), .26, .36) for x in (-.4, .4)]; uhr52(k, (-1.15, 1.98, -.42), .2); turm52(k, (-1.85, 0, .0), .28, 2.5, 'helm', 8, (0,), .7); mark52(k, (.9, 1.55, -2.0), 2.3, .8, 0, KU, ME2); [k.beam(HO2, (x, 0, -1.98), (x, 1.58, -1.98), .09, .09, 0) for x in (-.2, 2.0)]; k.beam(ME2, (-.25, 1.6, -1.98), (2.05, 1.6, -1.98), .08, .08, 0); schlot52(k, (-.8, 1.9, -1.55), 1.0, .11); stange_(k, (2.05, 0, 1.7), 1.3); raeder(k, (-1.5, 0, .7), .2); anker(k, 'schlot', (-1.5, 1.9, -1.6), 1.0, .12)
def stall_(k, x0, w, h): boxen_(k, x0, w, h); [(k.beam(HO2, (x0 + (i / 3 - .5) * w, 0, z), (x0 + (i / 3 - .5) * w, h + .05, z), .13, .13, 0), k.box(ME2, (x0 + (i / 3 - .5) * w, h * .5, z), (.17, .07, .17), b=0)) for i in range(4) for z in (-1.95, -.72)]; k.beam(HO2, (x0 - w / 2 - .05, h + .03, -.72), (x0 + w / 2 + .05, h + .03, -.72), .11, .11, 0)
def stall0(k): koppelhof(k, A.zaun, 0x9c8a6c, trog=HO4); stall_(k, .4, 2.9, 1.0); tonne52(k, (.4, 1.08, -1.35), 2.9, 1.2, .7, 0, T, T, ME, HO, .2, .1, 8); skessel(k, (-1.6, 0, -1.55), .95, .25); raeder(k, (-1.6, 0, -.8), .2); stange_(k, (-2.0, 0, -.4), 1.6); lat(k, (.45, 0, 2.05), 1.0); schild52(k, (.4, 1.3, -.62), .2)
def stall1(k): koppelhof(k, A.zaun, 0x9c8a6c, trog=HO4); stall_(k, .6, 2.8, 1.0); fach(k, (.6, 1.1, -1.35), 2.8, .5, 1.25); sims(k, (.6, 1.04, -1.35), 2.95, 1.38); [fen52(k, (x, 1.18, -.72), .22, .3) for x in (-.4, .3, 1.0, 1.7)]; tonne52(k, (.6, 1.64, -1.35), 2.8, 1.25, .7, 0, KU, KU2, ME, PU, .14, .08, 8); turm52(k, (-1.5, 0, -1.3), .52, 2.0, 'helm', 8, (), .9, uhren=(0,)); ban(k, (-1.5, 1.35, -.76), .36, .7); stange_(k, (2.05, 0, -.4), 1.5); raeder(k, (-1.6, 0, -.3), .2); lat(k, (.45, 0, 2.05), 1.1); dampfrohr(k, (1.6, 2.1, -1.6), .6, .08)
WARE = (((0xd09c40, 0xbe6a3c), (0xecc872, 0x5d646e)), ((0xbe3f34, 0xf6edd6), (0x6ba894, 0xd09c40)), ((0xd98a58, 0x6f9a4a), (0xdcc79e, 0xbe3f34)))
def standd(k, p, ry, W, c=T, c2=None):
    """Verkaufsstand mit Blechtonne auf vier Pfosten, am Giebel ein Zahnrad"""
    with k.at(p, ry): k.box(HO2, (0, 0, .1), (1.2, .46, .46), b=0); k.box(HO4, (0, .46, .1), (1.3, .05, .56), b=0); [[knauf(k, k.pick(W[i % 2]), (-.48 + .19 * i, .56, .1 + z), .07) for z in (-.12, .12)] for i in range(6)]; [k.beam(HO2, (e * .6, 0, z), (e * .6, 1.16, z), .07, .07, 0) for e in (1, -1) for z in (-.3, .42)]; tonne52(k, (0, 1.16, .06), 1.2, .76, .36, 0, c, c2 or c, ME, HO, .1, .04, 6, .44); zahnrad(k, (0, .2, .33), .17, 0, 8, ME, .04)
def markt0(k): platz(k, (0, 0, 0), 4.35, 4.3, HOF, n=16); pf(k, (0, 0, 0), 1.6, 1.6); dreh(k, [ST2, ST, ST3], [(.5, 0), (.46, .24), (.4, .26), (0, .26)], 10); k.cyl(DU, (0, .26, 0), .07, 1.3, 8); k.box(ME2, (0, 1.5, 0), (.5, .62, .3), b=.03); uhr52(k, (0, 1.82, .14), .22); uhr52(k, (0, 1.82, -.14), .22, PI); k.cone(KU, (0, 2.1, 0), .3, .28, 6); [standd(k, (x, 0, z), a, w, *c) for (x, z, a, c), w in zip(((-1.35, -1.35, .3, (T,)), (1.35, -1.35, -.3, (KU, KU2)), (-1.45, .95, .25, (PA, PA2))), WARE)]; karren(k, (1.25, 0, .95), -1.0, .95, 'kisten', HO2); kist(k, ((1.9, 0, 1.7), (1.9, 0, .1, .28), (.1, 0, -1.8))); raeder(k, (.2, 0, -1.6), .1); [lat(k, (e * .9, 0, .4), 1.1) for e in (1, -1)]; [anker(k, 'laterne', (x, 0, 1.5)) for x in (-.6, .6)]; stange_(k, (2.0, 0, 2.0), 1.4)
def markt1(k): platz(k, (0, 0, 0), 4.35, 4.3, HOF, n=16); pf(k, (0, 0, .7), 1.8, 2.2); haus_(k, (0, 0, -1.3), 3.3, 1.1, 1.25, .6, KU, KU2, 0, 0, 'shed'); portal(k, (0, 0, -.62), 1.25, 1.45, .95, T, dh=.6); [fen52(k, (e * x, .42, -.66), .3, .48) for e in (1, -1) for x in (.95, 1.4)]; schlot52(k, (-1.25, 1.2, -1.75), 1.6, .15); [standd(k, (e * 1.45, 0, .55), -e * .3, WARE[e > 0], *((T,) if e < 0 else (PA, PA2))) for e in (1, -1)]; karren(k, (1.4, 0, 1.6), -1.2, .9, 'kisten', HO2); raeder(k, (-1.7, 0, 1.75), .2); [lat(k, (e * .8, 0, 1.9), 1.15) for e in (1, -1)]; stange_(k, (2.05, 0, 2.0), 1.4); [anker(k, 'laterne', (e * .55, 0, 1.0)) for e in (1, -1)]; anker(k, 'schlot', (1.25, 1.2, -1.7), 1.4, .12)
def werk(k): platz(k, (0, 0, 0), 4.35, 4.3, HOF, n=16); werkhof(k, ST, 2.0); [(k.beam(HO2, (x, 0, z), (x, 1.52, z), .15, .15, 0), k.box(ME2, (x, .75, z), (.19, .07, .19), b=0)) for x in (-2.0, -.6, .85) for z in (-2.0, -.15)]; [k.beam(HO2, (-2.1, 1.48, z), (.95, 1.48, z), .14, .14, 0) for z in (-2.0, -.15)]; tonne52(k, (-.58, 1.56, -1.08), 2.95, 1.85, .85, 0, T, T, ME, HO, .1, .04, 9, .5); zahnrad(k, (-1.3, 1.35, -.06), .34, 0, 11, ME, .08); zahnrad(k, (-.78, 1.42, -.06), .2, 0, 8, KU, .08); stange_(k, (-2.05, 0, .9), 1.5); raeder(k, (1.55, 0, 1.8), -.2); skessel(k, (1.9, 0, -.2), .9, .22); k.smoke or k.mark('smoke', (.25, 2.0, -1.7))
def schmiede52(k): grund(k); haus_(k, (-.6, 0, -.55), 1.2, .85, 1.15, .6, T, None, PI / 2); tuer52(k, (-.6, 0, .07), .5, .74); zahnrad(k, (-.6, 1.2, .18), .22, 0, 9, ME, .06); esse(k, (.75, 0, -.6), 0, BA2, 1.9); amboss(k, (.5, 0, .4), .3); waffenstaender(k, (-.35, 0, 1.15), 0, 'speer'); dreh(k, [HO2, 0x8fb0c4], [(.17, 0), (.19, .28), (0, .24)], 8, p=(.95, 0, 1.15)); skessel(k, (1.2, 0, .3), .7, .17); raeder(k, (-1.15, 0, .65), .1, .8); stange_(k, (1.25, 0, .8), 1.3); anker(k, 'laterne', (-.1, 0, .6), .9); anker(k, 'kessel', (1.25, 0, -.2), .4)
def wissen52(k):      # Erfinderwerkstatt: achteckiger Bau mit Patinakuppel und Himmelsmaschine, Anbau mit Zeichentisch davor
    grund(k); turm52(k, (-.45, 0, -.4), .74, 1.3, 'kuppel', 8, (PI / 2, -PI / 2), .6, PA, PA2); tuer52(k, (-.45, 0, .3), .52, .8); uhr52(k, (-.45, 1.12, .29), .01) if False else None; ringwerk(k, (-.45, 2.16, -.4), .36, .14); haus_(k, (.75, 0, -.6), .95, .75, .95, .5, T, None, PI / 2); fen52(k, (.75, .3, -.11), .3, .36); k.box(HO2, (-.95, 0, .95), (.12, .5, .12), b=0); k.box(WE, (-.95, .5, .95), (.42, .05, .3), (.35, 0, 0), b=0); puppe(k, (.65, 0, .75), -.2, 1.05, KU); raeder(k, (.15, 0, 1.0), .1, .7); dampfrohr(k, (1.0, 1.0, -.95), .7, .08); stange_(k, (1.28, 0, 1.1), 1.4); anker(k, 'laterne', (-.3, 0, 1.15), .95); anker(k, 'schlot', (.25, .4, -1.15), 1.5, .1)
def lager52(k): lagerhof(k, HOF); haus_(k, (-.6, 0, -.62), 2.3, 1.0, 1.15, .6, T, None, 0, 0, 'shed'); tuer52(k, (-.6, 0, .0), .66, .84); [fen52(k, (x, .42, .0), .26, .42) for x in (-1.4, .2)]; schluessel(k, (.55, .5, -.62), .8); raeder(k, (-1.65, 0, .6), .2); stange_(k, (-1.98, 0, .9), 1.9); lat(k, (.35, 0, 1.3), 1.0); schlot52(k, (.3, 1.1, -1.0), 1.1, .12); anker(k, 'laterne', (-.1, 0, .7), .95); anker(k, 'schlot', (-1.3, 1.2, -1.05), .9, .1)
def holz52(k): holzhof(k, HOF); haus_(k, (-1.15, 0, -.6), 1.15, .75, 1.2, .6, T, None, PI / 2); tuer52(k, (-1.15, 0, .02), .5, .68); zahnrad(k, (-1.15, 1.12, .14), .2, 0, 9, ME, .06); schlot52(k, (-1.5, 1.0, -.95), .9, .11); stange_(k, (-.2, 0, .3), 1.4); lat(k, (1.95, 0, .2), .95); raeder(k, (-.35, 0, -.95), .1, .9); anker(k, 'laterne', (-.6, 0, .7), .9); anker(k, 'kessel', (-.1, 0, -.35), .5)
def stein52(k): bruchhof(k, (ST2, 0x6f6a62, ST), HOF, HO2, lambda k: tonne52(k, (0, .35, 0), .95, .85, .42, 0, T, T, ME, HO, .08, .04, 7), ME, None, (0x9a8f72, 0xa5967c)); stange_(k, (2.0, 0, .2), 1.35); lat(k, (-2.0, 0, .7), .9); raeder(k, (-1.15, 0, 1.1), .1, .8); skessel(k, (-1.75, 0, .1), .75, .2); dampfrohr(k, (-1.75, .6, -.2), .9, .07); anker(k, 'laterne', (.2, 0, .9), .9); anker(k, 'kessel', (1.8, 0, -1.1), .6)
def hafen52(k):
    hafenhof(k, (ST2, (ST, ST3, 0x8a847a)), pc=HO2, boden=HOF, steg=2.9); haus_(k, (-.35, 0, -1.85), 2.2, 1.05, 1.2, .75, T, None, 0, .45); tuer52(k, (-.35, 0, -1.24), .6, .84); [fen52(k, (x, .4, -1.24), .28, .46) for x in (-1.1, .4)]; tuer52(k, (-.35, 0, -2.46), .56, .82, PI); [fen52(k, (x, .4, -2.46), .28, .46, PI) for x in (-1.1, .4)]; turm52(k, (1.5, 0, -1.8), .5, 2.6, 'helm', 8, (), .95, uhren=(0, PI)); [ban(k, (1.5, 1.7, -1.8 + q * .5), .34, .8, 0 if q > 0 else PI) for q in (1, -1)]; schlot52(k, (-1.0, 1.9, -2.15), .9, .13); frachtschiff(k, (0, 0, 1.75), PI, 1.4, HO, T, 1.5); skessel(k, (-1.8, .0, -1.0), .9, .22); zahnrad(k, (.5, .5, .1), .3, 0, 10, ME, .08, 0, 4, True); k.beam(HO2, (.5, .2, .13), (.5, .52, .13), .1, .06, 0); lat(k, (-.9, .2, .05), 1.1); stange_(k, (2.05, 0, -.95), 1.6); anker(k, 'schlot', (.45, 1.8, -2.25), 1.1, .12)
A = Art(wand=lambda k, p, w, h, d, *a: zieg(k, p, w, h, d), wand2=lambda k, p, w, h, d, *a: fach(k, p, w, h, d), deck=[DT, DT, DT], form=lambda k, A, p, w, d, h, rang, ry, over, seite: tonne52(k, p, w, d, min(h, d * .62), ry, *((T, T) if not rang else (KU, KU2)), ME, PU, min(over, .16), min(seite, .14), 8), turm=lambda k, A, p, r, h, rang, n: helm52(k, p, r, h), sockel=lambda k, w, d, h, p=(0, 0): sock(k, w, d, h, p), tuer=tuer52, fenster=fen52, pfosten=lambda k, p, h: saeule(k, p, h, .07, 'holz', HO2), steil=.7, zaun=lambda k, a, b: gitter(k, (a[0], 0, a[1]), (b[0], 0, b[1])), rauch=lambda k, p, h: schlot52(k, p, h), boden=(ST2, ST, ST3), holz=HO2, stein=(ST2, ST, ST3), platz=HOF, zeichen=z_zahnrad, hof=HOF_NORD, baum='laub', tordach='walm')
def gitter(k, a, b, h=.42):
    """Gusseisenzaun: Pfosten mit Messingknauf, zwei Holme, Stäbe"""
    n = max(1, round(math.dist(a, b) / .6)); P = [tuple(x + (y - x) * i / n for x, y in zip(a, b)) for i in range(n + 1)]; [(k.beam(DU, q, (q[0], q[1] + h, q[2]), .07, .07, 0), k.ball(ME, (q[0], q[1] + h + .03, q[2]), .05, 0)) for q in P]; [k.beam(GR, (a[0], a[1] + h * f, a[2]), (b[0], b[1] + h * f, b[2]), .035, .035, 0) for f in (.35, .85)]
ALL = volk(52, A, uniq=uniq52, fhome_0=h00, fhome_0_b=h00b, fhome_0_c=h00c, fhome_1=h10, fhome_1_b=h10b, fhome_1_c=h10c, fhome_2=h20, fhome_2_b=h20b, fhome_2_c=h20c, hall_0=hall0, hall_1=hall1, hall_2=hall2, temple_0=temple0, temple_1=temple1, tower_0=tower0, tower_1=tower1, walls_a=walls, walls_c=pfosten52, gates=gates, castle_0=castle, barracks_0=kaserne0, barracks_1=kaserne1, range_0=schuetzen0, range_1=schuetzen1, stable_0=stall0, stable_1=stall1, market_0=markt0, market_1=markt1, siege_0=werk, arms_0=schmiede52, know_0=wissen52, store_0=lager52, wood_0=holz52, stone_0=stein52, harbor_0=hafen52)
if __name__ == '__main__': bauen(52, ALL)
