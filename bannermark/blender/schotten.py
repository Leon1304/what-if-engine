# Volk 25 Schotten (Hochland, 13.–16. Jahrhundert), frei nach der Geschichte: Mauern aus grauem und braunem Feldstein mit runden Ecken, niedrige Blackhouses, deren Reet- und Grassodendach mit Seilen
# und Steinen beschwert auf dicken Doppelmauern sitzt, später verputzte Wohntürme mit Kragtürmchen, Staffelgiebeln und Schieferdach. Keltische Hochkreuze mit Knotenband, Torfstapel, Heidekraut, Hochlandrinder,
# Trockenmauern mit hochkant gestellten Decksteinen, kupferne Brennblasen und Fässer. Spielerfarbe in Tartantuch (Karos mit Grün und Blau), Fahnen, Türen und Turmhelmen. Wappen und Muster sind erfunden.
# Haupthallen, Wohnhäuser (je Stufe drei Varianten), Volksbau Broch (runder Trockenmauerturm), alle Bauten, Mauern, Tor.
from imm import *
import east as E
from nations import qz
from schlank import kiste, perle
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
FS, FS2, FS3, FS4, FUGE = 0x9b968d, 0x837b70, 0xab9878, 0x6f6a66, 0x5e574e                    # Feldstein grau, dunkel, bräunlich, blauschwarz, Fuge
SST, SST2 = 0xcbb592, 0xb59d7c                                                               # Sandstein für Gewände und Abdeckungen
HARL, HARL2, HARL3 = 0xece2cc, 0xeabfa2, 0xd9c193                                            # Kalkputz: hell, rosig, ocker
HO, HO2, HOH, DUNK = 0x5a4432, 0x7a5c40, 0xa98a60, 0x231d1a
GRU, BLA25, KREM, HEID, HEID2 = 0x2f5f48, 0x2c4470, 0xf0e7d0, 0xa65f93, 0xc386ae
KUP, KUP2, TORF, MOOR, GRAS, GRAS2 = 0xb9683a, 0xd58a52, 0x4a3728, 0x8c8b62, 0x7d8a48, 0x98a058
HAUT25 = 0xf0c4a0
SCHI = dict(c=0x5d6470, c2=0x767d88, g=0x4a505a, u=0x4a3c30)                                 # Schiefer
REET = dict(c=0xa08852, c2=0xbda468, g=0x86703f, u=0x5e4a30)                                 # Reet, wettergrau bis gelb
SODE = dict(c=0x7d8a48, c2=0xa39a5c, g=0x6f7540, u=0x5a4630)                                 # Grassoden
# ====================================================================== Mauern
def feld(k, p, w, h, d, ry=0, r=.13, tap=.04, seiten=(0, 1, 2, 3), c=FS, s=1., oben=True):
    """Feldsteinmauer mit gerundeten Ecken, leicht geböscht: ungleiche Steine in unregelmäßigen Lagen"""
    n = max(2, round(h / (.18 * s))); r = min(r, w * .45, d * .45); Z = lambda y: tap * y / h; F = lambda: mix(k.pick((c, c, FS2, FS3)), FS4, k.R(0, .35)); K = []
    with k.at(p, ry):
        for q in range(4):
            W, D = (w, d) if q % 2 == 0 else (d, w); X = lambda y: W / 2 - Z(y) - r; Zz = lambda y: D / 2 - Z(y) - r; an = q in seiten; am = an or (q + 1) % 4 in seiten
            with k.at((0, 0, 0), q * PI / 2):
                k.add([(-X(0), 0, D / 2), (X(0), 0, D / 2), (X(h), h, D / 2 - tap), (-X(h), h, D / 2 - tap)], [(0, 1, 2, 3)], FUGE if an else c)
                for j in range(n if am else 1):                         # runde Ecke
                    y0, y1 = (h * j / n, h * (j + 1) / n) if am else (0, h)
                    for a in (0, PI / 4): g = lambda t, y: (X(y) + r * math.sin(t), y, Zz(y) + r * math.cos(t)); k.add([g(a, y0), g(a + PI / 4, y0), g(a + PI / 4, y1), g(a, y1)], [(0, 1, 2, 3)], F())
                if an:
                    for j in range(n):
                        y0, y1 = h * j / n, h * (j + 1) / n; L = X((y0 + y1) / 2); x = -L; zo = D / 2 - Z((y0 + y1) / 2) + .014
                        while x < L - .02:
                            b = k.R(.17, .36) * s; b = L - x if L - x - b < .12 * s else b; e = lambda: k.R(.006, .026); k.add([(x + e(), y0 + e(), zo), (x + b - e(), y0 + e() * .7, zo), (x + b - e(), y1 - e() * .7, zo), (x + e(), y1 - e(), zo)], [(0, 1, 2, 3)], F(), jit=.05); x += b
                elif q != 4 and not an:                                 # schlichte Rückseite: einzelne sichtbare Steine
                    for i in range(min(16, round(W * h * 5))): b, y0 = k.R(.16, .34), k.R(.02, h - .2); x = k.R(-X(h), max(-X(h), X(h) - b)); z = lambda y: D / 2 - Z(y) + .01; k.add([(x, y0, z(y0)), (x + b, y0 + k.R(-.02, .02), z(y0)), (x + b * .96, y0 + .14, z(y0 + .14)), (x + .01, y0 + .15, z(y0 + .15))], [(0, 1, 2, 3)], mix(k.pick((FS2, FS3, SST2)), c, k.R(.2, .6)), jit=.04)
        if oben: P = [(sx * (w / 2 - tap - r + r * math.sin(a)), h, sz * (d / 2 - tap - r + r * math.cos(a))) for sx, sz, A in ((1, 1, (0, PI / 4, PI / 2)), (1, -1, (PI / 2, PI / 4, 0)), (-1, -1, (0, PI / 4, PI / 2)), (-1, 1, (PI / 2, PI / 4, 0))) for a in A]; k.add(P, [tuple(range(12))], tint(c, 1.06))
def rund25(k, p, r0, r1, h, n=12, s=1., c=FS, deck=True, prof=None):
    """Runder Feldsteinturm; prof(t) = Halbmesser auf der Höhe t (0 … 1)"""
    f = prof or (lambda t: r0 + (r1 - r0) * t); m = max(2, round(h / (.19 * s)))
    with k.at(p):
        q = math.cos(PI / n) * .985; lat(k, [(f(i / 3) * q, h * i / 3) for i in range(4)], FUGE if c == FS else tint(c, .8), n, cap=False)
        for j in range(m):
            a_, b_ = f(j / m), f((j + 1) / m); o = .5 * (j % 2)
            for i in range(n): a, b = (i + o) / n * TAU, (i + 1 + o) / n * TAU; k.add([(math.sin(a) * a_, h * j / m, math.cos(a) * a_), (math.sin(b) * a_, h * j / m, math.cos(b) * a_), (math.sin(b) * b_, h * (j + 1) / m, math.cos(b) * b_), (math.sin(a) * b_, h * (j + 1) / m, math.cos(a) * b_)], [(0, 1, 2, 3)], mix(k.pick((c, c, FS2, FS3)), FS4, k.R(0, .32)) if c == FS else mix(c, SST2, k.R(0, .3)), jit=.03)
        deck and k.add([(math.sin(i / n * TAU) * f(1), h, math.cos(i / n * TAU) * f(1)) for i in range(n)], [tuple(range(n))], tint(c, 1.05))
def putz(k, p, w, h, d, ry=0, c=HARL, eck=1, sockel=.16):
    """Verputzter Baukörper auf Steinsockel, Eckquader aus Sandstein (eck 0 keine, 1 vorn, 2 rundum)"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d)); sockel and bx(k, FS2, (0, 0, 0), (w + .06, sockel, d + .06)); n = max(2, round((h - sockel) / .32))
        for sx in (1, -1):
            for sz in ((1,), (1, -1))[eck > 1] if eck else ():
                for i in range(n): e = (i + (sx > 0)) % 2; bx(k, mix(SST, SST2, k.R()), (sx * (w / 2 - (.085 if e else .045) + .012), sockel + .03 + (h - sockel) * i / n, sz * (d / 2 - (.045 if e else .085) + .012)), ((.17 if e else .09), .16, (.09 if e else .17)))
def zinne(k, w, d, y, seiten='vhlr', h=.24, sp=.36, c=FS, krag=True, t=.11):
    """Brustwehr auf Kragsteinen, Zinnen mit Sandsteinkappe"""
    o = .06 if krag else 0
    for e in seiten:
        W, D, a = {'v': (w, d, 0), 'h': (w, d, PI), 'l': (d, w, -PI / 2), 'r': (d, w, PI / 2)}[e]; W += 2 * o; n = max(1, round(W / sp)); q = max(2, round(W / .27))
        with k.at((0, y, 0), a), k.at((0, 0, D / 2 + o - t / 2)):
            krag and [bx(k, SST2, (-W / 2 + W * (i + .5) / q, -.13, -.02), (.08, .13, .12), ohne=(1, 3)) for i in range(q)]; bx(k, c, (0, 0, 0), (W, h * .5, t), ohne=() if krag else (0,))
            for i in range(n): x = -W / 2 + W * (i + .5) / n; b = W / n * .6; bx(k, mix(c, FS3, k.R(0, .6)), (x, h * .5, 0), (b, h * .5, t), ohne=(0, 1)); bx(k, SST, (x, h, 0), (b + .03, .03, t + .04))
def ringzinne(k, p, r, h=.22, n=8, c=FS, krag=True):
    """Runde Brustwehr"""
    with k.at(p):
        krag and [bx(k, SST2, (math.sin(a) * (r - .03), -.12, math.cos(a) * (r - .03)), (.08, .12, .11), (0, a, 0), ohne=(1, 3)) for a in [i / (n + 2) * TAU for i in range(n + 2)]]; lat(k, [(r - .06, 0), (r + .03, 0), (r + .03, h * .5), (r - .09, h * .5), (r - .09, .0)], c, 12, cap=False)
        for a in [i / n * TAU for i in range(n)]: bx(k, mix(c, FS3, k.R(0, .6)), (math.sin(a) * (r - .03), h * .5, math.cos(a) * (r - .03)), (TAU * r / n * .55, h * .5, .11), (0, a, 0), ohne=(0, 1)); bx(k, SST, (math.sin(a) * (r - .03), h, math.cos(a) * (r - .03)), (TAU * r / n * .6, .03, .14), (0, a, 0))
def kranz(k, p, r, h=.14, c=SST, n=11):
    """Geschlossener Steinkranz auf Kragsteinen, trägt den Helm"""
    with k.at(p): [bx(k, SST2, (math.sin(a) * (r + .01), -.1, math.cos(a) * (r + .01)), (.08, .1, .09), (0, a, 0), ohne=(1, 3)) for a in [i / 9 * TAU for i in range(9)]]; lat(k, [(r - .04, 0), (r + .06, 0), (r + .06, h), (r - .1, h)], c, n, cap=False)
# ====================================================================== Dächer
def sattel(k, p, w, d, h, S=SCHI, over=.07, ry=0, rows=None, tw=.3, eo=0., tb=(), flick=.0):
    """Satteldach zwischen Giebeln, First entlang x, p = Mitte auf Traufhöhe; tb = Reihen in Spielerfarbe, flick = Anteil bemooster Stücke"""
    D = d / 2; y0 = -h * over / D; W = w + 2 * eo; rows = rows or max(3, round(math.hypot(D + over, h - y0) / .24)); m = max(2, round(W / tw))
    with k.at(p, ry):
        for s in (1, -1):
            f = lambda t, o=0.: (y0 + (h - y0) * t + o, s * (D + over) * (1 - t))
            for i in range(rows):
                (ya, za), (yb, zb), (yc, _) = f(i / rows, .045), f((i + 1) / rows, .012), f(i / rows, .0); o = .5 * (i % 2); X = [-W / 2] + [-W / 2 + W * (j + o) / m for j in range(0 if o else 1, m)] + [W / 2]
                for x0, x1 in zip(X, X[1:]): c = T if i in tb else GRAS if k.r.random() < flick else mix(S['c'], S['c2'], k.R()); E.ori(k, [(x0, ya, za), (x1, ya, za), (x1, yb, zb), (x0, yb, zb)], c, (0, 1, s), jit=.05)
                E.ori(k, [(-W / 2, yc - .02, za), (W / 2, yc - .02, za), (W / 2, ya, za), (-W / 2, ya, za)], tint(T, .7) if i in tb else tint(S['c'], .62), (0, 0, s), 't' if i in tb else 'v')
                if eo: [E.ori(k, [(g * W / 2, yc - .05, za), (g * W / 2, ya, za), (g * W / 2, yb, zb), (g * W / 2, yb - .09, zb)], S['g'], (g, 0, 0)) for g in (1, -1)]
            (ya, za) = f(0, -.02); E.ori(k, [(-W / 2, ya, za), (W / 2, ya, za), (W / 2, -.01, s * (D - .02)), (-W / 2, -.01, s * (D - .02))], S['u'], (0, -1, 0)); eo and E.ori(k, [(-W / 2, y0, s * (D + over)), (W / 2, y0, s * (D + over)), (W / 2, h - .03, 0), (-W / 2, h - .03, 0)], S['u'], (0, -1, 0))
        bx(k, S['g'], (0, h - .03, 0), (W + (.04 if eo else 0), .1, .12))
def staffel(k, p, d, h, ry=0, t=.17, n=4, c=FS, stein=True):
    """Staffelgiebel quer zum First (Wand entlang z), Stufen mit Sandsteinplatten; p = Mitte auf Wandhöhe"""
    with k.at(p, ry):
        for i in range(n):
            b = d * (1 - i / n) + .02; bx(k, mix(c, FS3, k.R(0, .3)) if stein else c, (0, h * i / n - (.02 if i else 0), 0), (t, h / n + .07, b)); bx(k, SST, (0, h * (i + 1) / n + .045, 0), (t + .05, .04, b + .05))
            if stein: [bx(k, mix(FS2, FS3, k.R()), (e * (t / 2 + .004), h * i / n + .03, u * b), (.02, h / n * .62, .16), ohne=(0, 5) if e > 0 else (0, 4)) for e in (1, -1) for u in ((-.3, .28) if i < n - 1 else (0,))]
def kamin(k, p, h=.5, w=.3, d=.2, rauch=True, c=FS, ry=0):
    with k.at(p, ry): bx(k, c, (0, 0, 0), (w, h, d)); bx(k, SST, (0, h, 0), (w + .06, .05, d + .06)); [lat(k, [(.055, 0), (.045, .13)], 0xb5673f, 6, (x, h + .05, 0), cap=DUNK) for x in ((-w * .24, w * .24) if w > .24 else (0,))]; rauch and k.mark('smoke', (-w * .24 if w > .24 else 0, h + .24, 0))
def reet(k, p, w, d, h, over=-.1, ry=0, S=REET, gras=.2, seil=True, m=16):
    """Blackhouse-Dach: rundum abgewalmt, rund geböscht, mit Seilen überspannt, an deren Enden Steine hängen. over < 0: es sitzt auf der Mauerkrone zurück"""
    A, B = w / 2 + over, d / 2 + over; R = [(0, -.02), (-.0, .13), (.3, .53), (.64, .85), (.95, 1.)]; W = [(i + .5) / m * TAU for i in range(m)]
    def ab(i): q, y = R[i]; return max(A - B * q * .9, .03), max(B * (1 - q), .03), y * h
    def pt(a, i): a_, b_, y = ab(i); c, s = math.cos(a), math.sin(a); g = lambda v: math.copysign(abs(v) ** .55, v); return (g(c) * a_, y, g(s) * b_)
    with k.at(p, ry):
        for i in range(4):
            for j in range(m): a, b = W[j], W[(j + 1) % m]; k.add([pt(b, i), pt(a, i), pt(a, i + 1), pt(b, i + 1)], [(0, 1, 2, 3)], mix(GRAS, GRAS2, k.R()) if k.r.random() < gras * (1.4 - i * .3) else mix(S['c'], S['c2'], k.R()) if i else S['g'], jit=.06)
        k.add([pt(a, 4) for a in W], [tuple(range(m))[::-1]], S['c2']); k.add([pt(a, 0) for a in W], [tuple(range(m))], S['u']); L = A - B * .8; L > .08 and k.rod(S['g'], (-L, h, 0), (L, h, 0), .06, 6)
        if seil:
            def auf(x, i, e): a_, b_, y = ab(i); return (x, y + .024, e * b_ * max(0, 1 - (abs(x) / a_) ** 3.636) ** .275 + e * .016)
            def zug(P, q): [E.ori(k, [tuple(V3(a) - V3(q)), tuple(V3(b) - V3(q)), tuple(V3(b) + V3(q)), tuple(V3(a) + V3(q))], 0x6e5a3a, (0, 1, a[2] + b[2])) for a, b in zip(P, P[1:])]
            n = max(2, round(w / .42))
            for x in [(-1 + 2 * (i + .5) / n) * A * .84 for i in range(n)]:
                for e in (1, -1):
                    P = [auf(x, i, e) for i in range(1, 5) if abs(x) < ab(i)[0] * .97]; zug(P, (.013, 0, 0)); a = P[0]; k.rod(0x6e5a3a, (a[0], a[1], a[2]), (a[0], a[1] - .1, a[2] + e * .05), .011, 3); perle(k, mix(FS2, FS3, k.R()), (a[0], a[1] - .14, a[2] + e * .055), .058)
            for e in (1, -1): P = [auf(x, 2, e) for x in [(-1 + i / 3) * ab(2)[0] * .86 for i in range(7)]]; zug(P, (0, .012, 0))
def helm25(k, p, r, h, n=10, S=SCHI, tb=True, knauf=GOLD):
    """Schieferner Kegelhelm mit Tuchring in Spielerfarbe an der Traufe"""
    with k.at(p):
        lat(k, [(r * .8, -.01), (r, 0)], S['u'], n, cap=False); lat(k, [(r, 0), (r * .8, h * .2), (r * .42, h * .57), (0, h)], [T if tb else S['c'], S['c2'], S['c']], n, cap=False); k.add([(math.sin(i / n * TAU) * r, -.003, math.cos(i / n * TAU) * r) for i in range(n)], [tuple(range(n))[::-1]], S['u'])
        if knauf: k.rod(IRON, (0, h - .03, 0), (0, h + .16, 0), .014, 4); perle(k, knauf, (0, h + .1, 0), .045)
def strohkegel(k, p, r, h, n=12, S=REET, gras=.2):
    """Rundes Strohdach mit Seilring"""
    P = [(r, -.04), (r, .06), (r * .62, h * .5), (r * .28, h * .84), (0, h)]
    with k.at(p):
        for j in range(4):
            for i in range(n): a, b = i / n * TAU, (i + 1) / n * TAU; (r0, y0), (r1, y1) = P[j], P[j + 1]; V = [(math.sin(a) * r0, y0, math.cos(a) * r0), (math.sin(b) * r0, y0, math.cos(b) * r0), (math.sin(b) * r1, y1, math.cos(b) * r1), (math.sin(a) * r1, y1, math.cos(a) * r1)]; k.add(V[:3] if r1 < .01 else V, [(0, 1, 2) if r1 < .01 else (0, 1, 2, 3)], mix(GRAS, GRAS2, k.R()) if k.r.random() < gras else mix(S['c'], S['c2'], k.R()) if j else S['g'], jit=.06)
        k.add([(math.sin(i / n * TAU) * r, -.04, math.cos(i / n * TAU) * r) for i in range(n)], [tuple(range(n))[::-1]], S['u']); lat(k, [(r * .64, h * .47 + .02), (r * .61, h * .51 + .02)], 0x6e5a3a, n, cap=False); [perle(k, FS2, (math.sin(a) * (r + .02), -.06, math.cos(a) * (r + .02)), .05) for a in [i / 6 * TAU + .3 for i in range(6)]]; lat(k, [(.09, h * .93), (.05, h + .06), (0, h + .1)], S['g'], 6)
def krag(k, p, r=.25, h=.7, hd=.6, c=HARL, ry=0, n=8, tb=True, lit=True):
    """Kragtürmchen: aus gestuften Steinringen wachsend, Fensterchen, Kegelhelm; p = Mitte, Unterkante der Trommel"""
    with k.at(p, ry): lat(k, [(.03, -r * 1.5), (r * .45, -r * 1.05), (r * .5, -r * .98), (r * .8, -r * .5), (r * .86, -r * .42), (r * 1.08, -.04), (r * 1.08, .03)], [SST2, SST, SST2, SST, SST2, SST], n, cap=False); lat(k, [(r, .02), (r, h)], c, n, cap=False); fen(k, (0, h * .4, r * .93), 0, .08, .18, lit, 's'); helm25(k, (0, h, 0), r * 1.24, hd, n, tb=tb)
# ====================================================================== Fenster, Türen, Tuch
def fen(k, p, ry=0, w=.17, h=.28, lit=True, art='r', c=SST):
    """Fenster mit Sandsteingewände: r mit Sprossen, s Scharte, l Lanzett, b breit mit zwei Bahnen; p = Mitte unten auf der Wand"""
    g, m = (E.GL, 'g') if lit else (DUNK, 'v')
    with k.at(p, ry):
        if art == 'l': P = lambda e, z: [(-w / 2 - e, -e, z), (w / 2 + e, -e, z), (w / 2 + e, h * .66, z), (w * .3 + e * .7, h * .86 + e * .4, z), (0, h + e * 1.3, z), (-w * .3 - e * .7, h * .86 + e * .4, z), (-w / 2 - e, h * .66, z)]; A = P(.045, .035); B = P(.045, -.01); k.add(A + B, [tuple(range(7))] + [(i, 7 + i, 7 + (i + 1) % 7, (i + 1) % 7) for i in range(7)], c); k.add(P(0, .042), [tuple(range(7))], g, m); qd(k, c, (0, 0, .048), (.018, h * .9))
        else:
            pl(k, c, (0, -.04, -.012), (w + .09, h + .08, .045)); qd(k, g, (0, 0, .04), (w, h), m)
            if art != 's': qd(k, HO, (0, 0, .045), (.02, h)); [qd(k, HO, (0, h * v, .046), (w, .018)) for v in ((.5,) if h < .3 else (.36, .68))]
def tuer(k, p, ry=0, w=.32, h=.56, c=None, bogen=False, stein=SST):
    """Brettertür mit Eisenbändern in schwerem Steingewände"""
    c = HO2 if c is None else c
    with k.at(p, ry):
        [pl(k, stein, (e * (w / 2 + .05), 0, -.012), (.1, h, .06)) for e in (1, -1)]
        if bogen: P = [(math.cos(a) * w * .5, h + math.sin(a) * w * .42) for a in [i / 6 * PI for i in range(7)]]; k.add([(x, y, .02) for x, y in P], [tuple(range(7))], c, mt(c)); [k.beam(stein, (P[i][0] * 1.2, h + (P[i][1] - h) * 1.2, .02), (P[i + 1][0] * 1.2, h + (P[i + 1][1] - h) * 1.2, .02), .09, .06, 0) for i in range(6)]
        else: pl(k, stein, (0, h, -.012), (w + .28, .1, .07))
        [qd(k, tint(c, (1, .9, 1.06)[i]), (-w / 2 + w * (i + .5) / 3, 0, .02), (w / 3 - .008, h), mt(c)) for i in range(3)]; [qd(k, IRON, (0, h * v, .026), (w * .9, .03)) for v in (.22, .74)]; perle(k, GOLD, (w * .3, h * .48, .035), .02)
def karo(k, Q, nx=2, ny=2, o=.007, beide=True, grund=True, fein=True):
    """Tartan: Tuch in Spielerfarbe mit grünen und blauen Streifen und feinen hellen Fäden. Q = Ecken unten links, unten rechts, oben rechts, oben links"""
    a, b, c, d = map(V3, Q); N = (b - a).cross(d - a).normalized(); f = lambda u, v: (a.lerp(b, u)).lerp(d.lerp(c, u), v)
    grund and k.add([tuple(q) for q in (a, b, c, d)], [(0, 1, 2, 3)] + ([(3, 2, 1, 0)] if beide else []), T, 't', jit=.02)
    for e in ((1, -1) if beide else (1,)):
        def streif(u0, u1, v0, v1, z, q): P = [tuple(f(u, v) + N * (e * z)) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]; k.add(P, [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], q, jit=.02)
        for i in range(nx): u = (i + .5) / nx; w = .19 / nx; streif(u - w / 2, u + w / 2, 0, 1, o, GRU if i % 2 == 0 else BLA25); fein and streif(u + w * 1.05, u + w * 1.3, 0, 1, o, KREM)
        for i in range(ny): v = (i + .5) / ny; w = .19 / ny; streif(0, 1, v - w / 2, v + w / 2, o * 1.7, BLA25 if i % 2 == 0 else GRU); fein and streif(0, 1, v + w * 1.05, v + w * 1.3, o * 1.7, KREM)
def behang(k, p, w=.4, h=.7, ry=0, nx=2, ny=3):
    """Tartanbahn an der Wand, p = Mitte oben"""
    with k.at(p, ry): k.rod(HO, (-w / 2 - .05, .01, .035), (w / 2 + .05, .01, .035), .018, 4); karo(k, ((-w / 2, -h, .045), (w / 2, -h, .045), (w / 2, 0, .035), (-w / 2, 0, .035)), nx, ny, beide=False); [E.zwei(k, [(-w / 2 + w * i / 4, -h, .045), (-w / 2 + w * (i + 1) / 4, -h, .045), (-w / 2 + w * (i + .5) / 4, -h - .07, .05)], T if i % 2 else GRU) for i in range(4)]
def fahne25(k, p, h=1.8, w=.75, l=.5, ry=0, r=1, art=0):
    """Wehende Fahne: art 0 Tartan mit Schwalbenschwanz, 1 Spielerfarbe mit goldenem Knoten"""
    if p[0] > 1. and not ry: r = -1
    with k.at(p, ry):
        k.rod(HO, (0, 0, 0), (0, h, 0), .028, 5, .8); k.cone(GOLD, (0, h, 0), .034, .13, 4); y = h - .06; z = (0, .05, -.03, .04); X = [r * (.03 + w * t) for t in (0, .36, .7, 1)]; Y = lambda i, v: y - l + l * v - .05 * i / 3
        for i in range(3):
            q = lambda a, v, o=0: (X[i] + (X[i + 1] - X[i]) * a, Y(i, v) + (Y(i + 1, v) - Y(i, v)) * a, z[i] + (z[i + 1] - z[i]) * a + o)
            if i < 2: E.zwei(k, [q(0, 0), q(1, 0), q(1, 1), q(0, 1)], T)
            else: E.zwei(k, [q(0, 0), q(1, -.02), q(.3, .5), q(0, .5)], T); E.zwei(k, [q(0, .5), q(.3, .5), q(1, 1.02), q(0, 1)], T)
            if art == 0:
                for e in (1, -1):
                    for v0, v1, c in ((.16, .27, GRU), (.31, .34, KREM), (.7, .81, BLA25), (.63, .66, KREM)): i < 2 and E.ori(k, [q(0, v0, e * .008), q(1, v0, e * .008), q(1, v1, e * .008), q(0, v1, e * .008)], c, (0, 0, e))
                    a0, a1 = ((.45, .8), (.3, .65), (.02, .2))[i]; E.ori(k, [q(a0, 0, e * .014), q(a1, 0, e * .014), q(a1, 1, e * .014), q(a0, 1, e * .014)], (GRU, BLA25, GRU)[i], (0, 0, e))
        if art: [knoten(k, ((X[1] + X[2]) / 2, y - l * .52, .01 + e * .016), min(w, l) * .32, r * math.atan(.08 / (.34 * w)) + (0 if e > 0 else PI)) for e in (1, -1)]
def knoten(k, p, r=.2, ry=0, c=GOLD, n=18, b=.2):
    """Dreifacher Knoten als flaches Band"""
    with k.at(p, ry):
        f = lambda t: V3((math.sin(t) + 2 * math.sin(2 * t), math.cos(t) - 2 * math.cos(2 * t), 0)) * (r / 3); P = [f(i / n * TAU) for i in range(n)]; Q = []
        for i in range(n): d = (P[(i + 1) % n] - P[i - 1]).normalized(); s = V3((-d.y, d.x, 0)) * r * b * .5; z = V3((0, 0, .006 * math.sin(3 * i / n * TAU))); Q.append((P[i] + s + z, P[i] - s + z))
        [E.ori(k, [tuple(Q[i][0]), tuple(Q[i][1]), tuple(Q[(i + 1) % n][1]), tuple(Q[(i + 1) % n][0])], c, (0, 0, 1)) for i in range(n)]
# ====================================================================== Hof und Moor
def lt(k, p, ry=0, c=T, s=1.):
    """Zierfigur: Hemd, Tartanplaid, blaue Mütze"""
    with k.at(p, ry, s): [k.rod(HAUT25, (e * .032, 0, 0), (e * .032, .1, 0), .02, 4) for e in (1, -1)]; lat(k, [(.095, .08), (.065, .2)], c, 7, cap=False); lat(k, [(.065, .19), (.075, .28), (.045, .35)], KREM if c is T or c == T else T, 6); E.zwei(k, [(.07, .33, .03), (.03, .35, .05), (-.07, .2, .07), (-.04, .18, .075)], c); k.ball(HAUT25, (0, .4, 0), .055, 0); k.cyl(BLA25, (0, .432, 0), .068, .03, 7, .75); perle(k, 0xc8402e, (0, .47, 0), .018)
def torf(k, p, ry=0, s=1.):
    """Torfstapel: dunkle Ziegel, schräg geschichtet"""
    with k.at(p, ry, s): bx(k, 0x36281e, (0, 0, 0), (.62, .3, .26)); [bx(k, mix(TORF, 0x6a5038, k.R()), (-.33 + .66 * (i + .5) / n + k.R(-.01, .01), .01 + j * .105, 0), (.66 / n * .84, .09, .42 - j * .06), (0, k.R(-.08, .08), 0)) for j, n in enumerate((5, 4, 3, 2)) for i in range(n)]
def heide(k, p, s=1., n=3):
    for i in range(n): a = i * 2.3 + p[0] * 3; k.blob(mix(HEID, HEID2, k.R()) if i % 3 != 2 else 0x7f8a50, (p[0] + math.sin(a) * .1 * s, p[1] + .055 * s, p[2] + math.cos(a) * .1 * s), (.12 * s, .1 * s, .11 * s), 0, .2)
def distel(k, p, s=1.):
    with k.at(p, k.R(0, 6), s):
        for x, h in ((0, .4), (.08, .28)): k.rod(0x6f8a50, (x * .4, 0, 0), (x, h, .02), .012, 3); k.ball(0x7f9a5a, (x, h + .03, .02), .04, 0); k.cone(HEID, (x, h + .125, .02), .055, -.085, 6)
        [E.zwei(k, [(0, .03, 0), (math.sin(a) * .1, .14, math.cos(a) * .1), (math.sin(a) * .2, .1, math.cos(a) * .2), (math.sin(a + .3) * .1, .05, math.cos(a + .3) * .1)], 0x7f9a5a) for a in (0, 2.1, 4.2)]
def findling(k, p, s=1., ry=0, rz=.05):
    """Stehender Stein mit eingeritzten Ringen"""
    with k.at(p, ry, s, 0, rz): k.add([(-.17, -.03, .1), (.17, -.03, .1), (.16, -.03, -.09), (-.16, -.03, -.09), (-.15, .62, .08), (.16, .7, .07), (.14, .7, -.06), (-.13, .62, -.07), (.03, .86, 0)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 8), (5, 6, 8), (6, 7, 8), (7, 4, 8)], mix(FS, FS3, .3)); [disc(k, c, (.0, .44, .097 + z), r, 9) for c, r, z in ((FS4, .1, 0), (FS, .076, .004), (FS4, .05, .008), (FS, .026, .012))]
def hochkreuz(k, p, s=1., ry=0, c=0xb5aea0):
    """Keltisches Hochkreuz: Stufensockel, Knotenband am Schaft, Ring um die Kreuzung"""
    c2 = tint(c, .72)
    with k.at(p, ry, s):
        bx(k, tint(c, .85), (0, 0, 0), (.5, .1, .42)); stumpf(k, c, (0, .1, 0), .36, .3, .28, .22, .16); stumpf(k, c, (0, .26, 0), .2, .14, .15, .11, .95); bx(k, c, (0, .84, 0), (.6, .15, .112)); [bx(k, tint(c, 1.06), (e * .28, .815, 0), (.07, .2, .13)) for e in (1, -1)]; bx(k, tint(c, 1.06), (0, 1.19, 0), (.2, .06, .14)); k.add([(-.09, 1.25, .06), (.09, 1.25, .06), (.09, 1.25, -.06), (-.09, 1.25, -.06), (-.09, 1.34, 0), (.09, 1.34, 0)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], c)
        for q in range(4):
            A = [q * PI / 2 + .28 + i * (PI / 2 - .56) / 2 for i in range(3)]; g = lambda a, r, z: (math.sin(a) * r, .915 + math.cos(a) * r, z)
            for a, b in zip(A, A[1:]): [E.ori(k, [g(a, .19, z), g(b, .19, z), g(b, .255, z), g(a, .255, z)], c, (0, 0, z)) for z in (.04, -.04)]; E.ori(k, [g(a, .255, .04), g(b, .255, .04), g(b, .255, -.04), g(a, .255, -.04)], tint(c, .9), (math.sin(a), math.cos(a), 0)); E.ori(k, [g(a, .19, .04), g(b, .19, .04), g(b, .19, -.04), g(a, .19, -.04)], c2, (-math.sin(a), -math.cos(a), 0))
        for z in (1, -1):
            with k.at((0, 0, 0), 0 if z > 0 else PI): [k.add([(0, y - .07, .074 - y * .013), (.052, y, .073 - y * .013), (0, y + .07, .072 - y * .013), (-.052, y, .073 - y * .013), (0, y - .035, .078 - y * .013), (.024, y, .078 - y * .013), (0, y + .035, .078 - y * .013), (-.024, y, .078 - y * .013)], [(0, 1, 2, 3), (4, 5, 6, 7)], c2) for y in (.36, .5, .64)]; k.ball(tint(c, 1.1), (0, .915, .06), (.06, .06, .03), 0); [qd(k, c2, (e * .17, .88, .058), (.1, .07)) for e in (1, -1)]
def trocken(k, a, b, h=.42, t=.22, oben=True):
    """Trockenmauer mit hochkant gestellten Decksteinen"""
    L = math.dist(a, b); n = max(2, round(L / .15))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])): feld(k, (0, 0, 0), L, h * .78, t, 0, .08, .03, (0, 2), s=.85, oben=True); oben and [bx(k, mix(FS2, FS3, k.R()), (-L / 2 + L * (i + .5) / n, h * .76, 0), (L / n * k.R(.6, .85), h * k.R(.2, .32), t * .86), (0, k.R(-.1, .1), k.R(-.16, .16)), ohne=(0,)) for i in range(n)]
def rind(k, p, ry=0, s=1., c=0xb5642e):
    """Hochlandrind: zottiges Fell, Pony über den Augen, weit ausladende Hörner"""
    c2 = tint(c, 1.2)
    with k.at(p, ry, s):
        [k.rod(tint(c, .8), (x, 0, z), (x, .22, z), .045, 4, 1.2) for x in (.1, -.1) for z in (.2, -.22)]; k.blob(c, (0, .36, -.02), (.18, .17, .36), 1, .07); k.blob(c, (0, .47, .2), (.14, .13, .16), 0, .1); k.box(c2, (0, .33, .36), (.15, .2, .2), (.25, 0, 0), b=0); k.box(0xd9a88a, (0, .335, .465), (.11, .07, .05), (.25, 0, 0), b=0)
        [E.zwei(k, [(x - .035, .565, .38), (x + .035, .565, .38), (x * 1.15 + .015, .42, .5), (x * 1.15 - .015, .42, .5)], tint(c2, (1, 1.15)[i % 2])) for i, x in enumerate((-.05, 0, .05))]
        for e in (1, -1):
            k.tube(0xe9dfc6, [(e * .06, .54, .37), (e * .22, .53, .4), (e * .34, .62, .43), (e * .37, .74, .4)], [.026, .023, .016, .005], 4); k.cone(c, (e * .08, .5, .36), .03, .1, 3, (0, 0, -e * 1.9))
            [E.zwei(k, [(e * .165, .36, z - .08), (e * .165, .36, z + .08), (e * .15, .13 + .03 * (i % 2), z)], tint(c, (.92, 1.1)[i % 2])) for i, z in enumerate((-.26, -.12, .02, .15))]
        k.rod(c, (0, .46, -.36), (0, .16, -.42), .022, 4, 1.5)
def schaf(k, p, ry=0, s=1.):
    with k.at(p, ry, s): [k.rod(DUNK, (x, 0, z), (x, .1, z), .017, 3) for x in (.05, -.05) for z in (.08, -.09)]; k.blob(0xece6d6, (0, .19, 0), (.11, .11, .17), 0, .12); k.box(DUNK, (0, .19, .16), (.075, .09, .1), (.2, 0, 0), b=0); [k.cone(0xc9b48a, (e * .05, .26, .17), .02, .06, 3, (0, 0, -e * 1.6)) for e in (1, -1)]
def fass25(k, p, s=1., band=T): bar(k, p, s, 0x9a6c40, 0xb98a58); band is not None and lat(k, [(.139, .13), (.141, .17), (.137, .21)], band, 7, p, 0, False, s=s)
def liegend(k, p, ry=0, n=3, s=1., oben=True):
    """Whiskyfässer auf Lagerhölzern, die Böden nach vorn"""
    def f(x, y): lat(k, [(.11, -.19), (.135, -.12), (.142, 0), (.135, .12), (.11, .19)], [0x9a6c40, 0x86592f, 0x9a6c40, 0x86592f], 8, (x, y, 0), PI / 8, 0xc49a66, rx=PI / 2); [lat(k, [(.133, z - .015), (.137, z + .015)], IRON, 8, (x, y, 0), PI / 8, False, rx=PI / 2) for z in (-.13, .13)]; disc(k, T, (x, y, .196), .055, 7)
    with k.at(p, ry, s): [bx(k, HO, (0, 0, z), (n * .29, .05, .06)) for z in (.12, -.12)]; [f((i - (n - 1) / 2) * .29, .185) for i in range(n)]; oben and [f((i - (n - 2) / 2) * .29, .43) for i in range(n - 1)]
def blase(k, p, s=1., ry=0):
    """Kupferne Brennblase über dem Feuer, Schwanenhals in den Kühlbottich"""
    with k.at(p, ry, s):
        rund25(k, (0, 0, 0), .3, .27, .28, 9, .8); bx(k, DUNK, (0, .02, .27), (.18, .17, .04)); k.ball(EMBER, (0, .07, .295), .055, 0, m='g'); k.mark('fire', (0, .1, .3)); lat(k, [(.23, .27), (.28, .36), (.27, .48), (.17, .6), (.085, .68), (.07, .9), (.09, .95), (.05, 1.0)], [KUP, KUP2, KUP, KUP2, KUP, KUP2, KUP], 10); k.tube(KUP2, [(0, .94, 0), (.2, 1.06, 0), (.42, .92, 0), (.55, .62, 0)], [.06, .05, .04, .03], 6); lat(k, [(.2, 0), (.22, .42)], 0x86592f, 9, (.58, 0, 0), cap=0x4f8a9a); [lat(k, [(.215, y), (.222, y + .04)], IRON, 9, (.58, 0, 0), cap=False) for y in (.08, .3)]; k.rod(KUP, (.58, .1, .2), (.58, .08, .32), .02, 4)
def targen(k, p, n=3, ry=0):
    """Runde Lederschilde mit Nieten und Dorn an der Stange"""
    with k.at(p, ry): [k.rod(HO, (e * n * .19, 0, 0), (e * n * .19, .5, 0), .025, 4) for e in (1, -1)]; k.rod(HO, (-n * .19, .46, 0), (n * .19, .46, 0), .02, 4); [targe(k, ((i - (n - 1) / 2) * .36, .3, .04), .16, 0, i % 2) for i in range(n)]
def targe(k, p, r=.16, ry=0, art=0):
    with k.at(p, ry, 1, -.12): lat(k, [(r, 0), (r, .02), (r * .62, .034)], [0x6b4a30, T if art == 0 else 0x86592f], 10, rx=PI / 2, cap=0x86592f if art == 0 else T); [perle(k, GOLD, (math.sin(a) * r * .8, math.cos(a) * r * .8, .032), .012) for a in [i / 6 * TAU for i in range(6)]]; k.cone(0xc9ccd0, (0, 0, .03), .035, .1, 5, (PI / 2, 0, 0))
def claymore(k, p, ry=0, w=.8, n=4):
    """Ständer mit Claymores und Lochaber-Äxten"""
    with k.at(p, ry):
        [k.beam(HO, (e * w / 2, 0, q * .14), (e * w / 2, .56, 0), .045, .045, 0) for e in (1, -1) for q in (1, -1)]; [bx(k, HO2, (0, y, 0), (w + .1, .05, .06)) for y in (.2, .52)]
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n
            if i % 2 == 0: k.add([(x - .028, .72, .03), (x + .028, .72, .03), (x, .04, .06), (x, .72, .045)], [(0, 2, 3), (3, 2, 1), (1, 2, 0)], 0xd4d9de); [k.beam(IRON, (x, .72, .03), (x + e * .1, .78, .03), .025, .025, 0) for e in (1, -1)]; k.rod(HO, (x, .72, .03), (x, .92, .03), .015, 4); perle(k, GOLD, (x, .94, .03), .024)
            else: k.rod(HO2, (x, .02, .06), (x, 1.05, .0), .015, 4); E.zwei(k, [(x + .01, .72, .02), (x + .1, .7, .02), (x + .13, .9, .01), (x + .07, 1.12, .0), (x + .01, 1.0, .0)], 0xd4d9de)
def puppe25(k, p, ry=0):
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .72, 0), .03, 4); lat(k, [(.1, .16), (.13, .3), (.13, .42), (.06, .55)], [STRAW2, T, STRAW2], 7); k.rod(HO2, (-.27, .46, 0), (.27, .46, 0), .025, 4); k.ball(STRAW, (0, .63, 0), .085, 0); targe(k, (-.24, .42, .04), .11)
def tuchgestell(k, p, w=.95, ry=0, n=2):
    """Gestell mit trocknenden Tartanbahnen"""
    with k.at(p, ry): [k.rod(HO2, (e * w / 2, 0, 0), (e * w / 2, .88, 0), .026, 4) for e in (1, -1)]; k.rod(HO2, (-w / 2 - .07, .85, 0), (w / 2 + .07, .85, 0), .022, 4); [karo(k, ((-w / 2 + w * (i + .07) / n, .16 + .08 * (i % 2), .06), (-w / 2 + w * (i + .93) / n, .16 + .08 * (i % 2), .06), (-w / 2 + w * (i + .93) / n, .86, 0), (-w / 2 + w * (i + .07) / n, .86, 0)), 2, 3) for i in range(n)]
def mercat(k, p, s=1.):
    """Marktkreuz: achteckiger Stufensockel, schlanke Säule, sitzendes Fabeltier mit Fähnchen"""
    with k.at(p, 0, s): [lat(k, [(r, y), (r, y + .11)], mix(SST, SST2, i * .4), 8, ph=PI / 8) for i, (r, y) in enumerate(((.5, 0), (.38, .11), (.26, .22)))]; lat(k, [(.075, .33), (.055, 1.25), (.11, 1.32), (.11, 1.38)], [SST, SST2, SST], 8); k.blob(GOLD, (0, 1.5, 0), (.06, .11, .07), 0, .05); k.cone(GOLD, (0, 1.58, .05), .035, .14, 4, (.5, 0, 0)); k.rod(IRON, (.06, 1.42, .04), (.06, 1.95, .04), .012, 3); E.zwei(k, [(.06, 1.93, .04), (.38, 1.86, .06), (.06, 1.72, .04)], T)
def sode(k, p, w, d, h=.06, c=GRAS): k.blob(c, (p[0], p[1], p[2]), (w / 2, h, d / 2), 1, .06)
def bogen25(k, x0, x1, y0, h, z0, z1, c=FS, ks=SST, ob=None, n=8):
    """Mauer mit Rundbogen: füllt über dem Bogen von x0 bis x1 bis zur Höhe ob; Laibung, Bogensteine vorn und hinten"""
    m = (x0 + x1) / 2; r = (x1 - x0) / 2; A = [(m + math.cos(a) * r, y0 + math.sin(a) * h) for a in [i / n * PI for i in range(n + 1)]]; ob = ob or y0 + h + .15
    for z, e in ((z1, 1), (z0, -1)):
        [E.ori(k, [(A[i][0], A[i][1], z), (A[i + 1][0], A[i + 1][1], z), (A[i + 1][0], ob, z), (A[i][0], ob, z)], mix(c, FS3, k.R(0, .6)), (0, 0, e)) for i in range(n)]
        [k.beam(mix(ks, SST2, i % 2), (A[i][0] + (A[i][0] - m) * .04, A[i][1] + .03, z), (A[i + 1][0] + (A[i + 1][0] - m) * .04, A[i + 1][1] + .03, z), .1, .06, 0) for i in range(n)]
    [E.ori(k, [(*A[i], z0), (*A[i], z1), (*A[i + 1], z1), (*A[i + 1], z0)], FS2, (m - A[i][0], -1, 0)) for i in range(n)]
# ====================================================================== Hausbauteile
def blackhouse(k, p, w, d, h=.5, rh=.62, ry=0, tuer_x=0., S=REET, gras=.2, fenster=(), rauch=True, farbe=None):
    """Blackhouse: dicke Doppelmauer mit runden Ecken und Grasnarbe auf der Krone, das Dach sitzt zurück"""
    with k.at(p, ry):
        feld(k, (0, 0, 0), w, h, d, 0, .3, .07); lat_ = [(w / 2 - .12, d / 2 - .12)]; E.ori(k, [(-w / 2 + .3, h + .012, d / 2 - .08), (w / 2 - .3, h + .012, d / 2 - .08), (w / 2 - .3, h + .012, d / 2 - .24), (-w / 2 + .3, h + .012, d / 2 - .24)], GRAS, (0, 1, 0)); reet(k, (0, h, 0), w, d, rh, -.15, 0, S, gras)
        tuer(k, (tuer_x, 0, d / 2 - .035), 0, .3, h * .88, farbe or HO2, stein=FS2); [fen(k, (x, h * .42, d / 2 - .03), 0, .13, .15, True, 's', FS2) for x in fenster]; rauch and k.mark('smoke', (-w * .18, h + rh + .08, 0))
def steinhaus(k, p, w, d, h, rh, ry=0, S=SCHI, wand=None, n=4, eck=1, kam=(1, -1), tb=(), rauch=1, flick=0., over=.07, hinten=(0, 1, 3)):
    """Haus mit Staffelgiebeln und Schornsteinen: wand None = Feldstein, sonst Putzfarbe; First entlang x"""
    with k.at(p, ry):
        feld(k, (0, 0, 0), w, h, d, 0, .09, .0, hinten) if wand is None else putz(k, (0, 0, 0), w, h, d, 0, wand, eck); sattel(k, (0, h, 0), w - .3, d, rh, S, over, tb=tb, flick=flick); [staffel(k, (e * (w / 2 - .085), h, 0), d, rh, 0, .17, n, FS if wand is None else wand, wand is None) for e in (1, -1)]
        [kamin(k, (e * (w / 2 - .1), h + rh * .86, 0), rh * .14 + .34, .2, .3, e == rauch) for e in kam]
def freitreppe(k, p, h, n=6, w=.34, ry=0, c=FS):
    """Steinerne Außentreppe entlang der Wand, steigt nach +x; p = Mitte des Antritts an der Wand"""
    with k.at(p, ry): [bx(k, mix(c, SST2, .2 + .1 * (i % 2)), (i * .15 + .075, 0, 0), (.15, h * (i + 1) / n, w)) for i in range(n)]; bx(k, mix(c, SST2, .3), (n * .15 + .16, 0, 0), (.34, h, w)); [k.rod(IRON, (i * .15 + .07, h * (i + 1) / n, w / 2 - .03), (i * .15 + .07, h * (i + 1) / n + .24, w / 2 - .03), .01, 3) for i in range(0, n, 2)]; k.rod(IRON, (.07, h / n + .23, w / 2 - .03), (n * .15, h + .22, w / 2 - .03), .013, 3); k.rod(IRON, (n * .15, h + .22, w / 2 - .03), (n * .15 + .3, h + .22, w / 2 - .03), .013, 3); k.rod(IRON, (n * .15 + .3, h, w / 2 - .03), (n * .15 + .3, h + .22, w / 2 - .03), .013, 3)
# ====================================================================== Haupthallen
def hall_0_25(k):                                                       # Lager: Langhaus des Clans (Blackhouse) mit Kuhstall, Trockenmauer, Torfstapel, stehende Steine, Hochlandrind
    bod(k, 5.85, 5.85, MOOR); blackhouse(k, (0, 0, -1.45), 4.3, 1.75, .74, 1.05, 0, 0, REET, .18, (-1.45, -.8, .8, 1.45), True, T); blackhouse(k, (-1.95, 0, .65), 1.9, 1.15, .52, .66, PI / 2, .2, SODE, .55, (), False)
    [behang(k, (e * .42, .72, -.555), .26, .5, 0, 1, 2) for e in (1, -1)]; [trocken(k, a, b, .5) for a, b in (((-2.65, 2.35), (-.7, 2.35)), ((.7, 2.35), (2.65, 2.35)), ((2.65, 2.2), (2.65, .4)))]; [findling(k, (e * .6, 0, 2.45), 1.15, 0, -e * .04) for e in (1, -1)]
    rind(k, (1.7, 0, 1.2), -.7, 1.1); schaf(k, (2.15, 0, .35), .6, 1.1); torf(k, (1.75, 0, -.35), .1, 1.15); feuerstelle(k, (.05, 0, .6)); fass25(k, (-1.05, 0, -.3), 1.0); fass25(k, (-.8, 0, -.12), .85, None); claymore(k, (.95, 0, -.3), 0, .6, 3); targen(k, (-1.0, 0, 1.55), 2, .5)
    [heide(k, (x, 0, z), s) for x, z, s in ((-2.35, 2.05, 1.2), (2.45, -2.05, 1.3), (-2.5, -2.05, 1.2), (.85, 2.05, .9), (2.4, 1.95, 1.0))]; distel(k, (-.85, 0, 2.1), 1.1); [fahne25(k, (e * 2.4, 0, -.35), 1.95, .75, .5) for e in (1, -1)]; lt(k, (-.4, 0, .95), .5); lt(k, (.6, 0, 1.35), -2.4, 0x7f8a50); k.mark('spots', (0, 0, 2.2), PI)
def hall_1_25(k):                                                       # Dorf: Halle des Lairds: zweigeschossiges Steinhaus mit Staffelgiebeln, Treppenturm, Freitreppe, Hochkreuz, Kornhaus, Hofmauer
    bod(k, 5.85, 5.85, MOOR); steinhaus(k, (-.15, 0, -1.6), 3.7, 1.45, 1.55, .98, 0, SCHI, None, 5, flick=.08); rund25(k, (-1.35, 0, -.78), .44, .42, 2.35, 11); kranz(k, (-1.35, 2.35, -.78), .42); helm25(k, (-1.35, 2.48, -.78), .56, .72, 11); [fen(k, (-1.35, y, -.36 + .0), 0, .08, .2, True, 's') for y in (1.2, 1.85)]
    freitreppe(k, (-.62, 0, -.7), .72, 6, .36); tuer(k, (.42, .72, -.875), 0, .32, .56, T); [fen(k, (x, .95, -.875), 0, .2, .34, True, 'r') for x in (-.45, .95, 1.4)]; [fen(k, (x, .3, -.875), 0, .1, .18, False, 's') for x in (.95, 1.4)]; [behang(k, (x, 1.42, -.87), .24, .5, 0, 1, 2) for x in (0.1, .72)]
    steinhaus(k, (2.05, 0, .55), 1.75, .95, .72, .6, -PI / 2, REET, None, 3, kam=(), flick=.15); tuer(k, (1.575, 0, .55), -PI / 2, .34, .52); blackhouse(k, (-2.05, 0, .85), 1.45, 1.0, .5, .56, PI / 2, 0, SODE, .5, (), False)
    [trocken(k, (e * 2.7, 2.4), (e * .75, 2.4), .55) for e in (1, -1)]; [(feld(k, (e * .62, 0, 2.4), .34, .95, .34, 0, .08, .02), stumpf(k, SST, (e * .62, .95, 2.4), .4, .4, .05, .05, .24)) for e in (1, -1)]; hochkreuz(k, (.55, 0, .85), 1.15, -.1); fass25(k, (1.35, 0, -.2), 1.0); fass25(k, (1.1, 0, -.1), .85, None); torf(k, (-1.0, 0, 1.75), .2, .9); rind(k, (-.75, 0, .45), .9, .95)
    [heide(k, (x, 0, z), s) for x, z, s in ((-2.35, 2.05, 1.1), (2.4, 2.05, 1.1), (2.55, -2.05, 1.2), (-2.55, -2.05, 1.2))]; [fahne25(k, (x, 0, z), 2.2, .78, .52, 0, 0 or (1 if x < 0 else -1), i) for i, (x, z) in enumerate(((-2.55, -.4), (2.6, -.6)))]; lt(k, (0, 0, 1.6), .3); k.mark('spots', (0, 0, 2.75), PI)
def hall_2_25(k):                                                       # Stadt: Schloss: Wohnturm mit Kragtürmchen und Staffelgiebel, Treppenturm, Große Halle mit hohen Fenstern, Ringmauer (Barmkin) mit Torhaus
    bod(k, 5.9, 5.9, MOOR); [bx(k, mix(FS, SST, k.R(0, .6)), (-.55 + i * .55 + k.R(-.02, .02), .02, -.3 + j * .5), (.51, .04, .46)) for i in range(3) for j in range(5)]
    # Wohnturm
    with k.at((-1.2, 0, -1.55)):
        putz(k, (0, 0, 0), 1.75, 2.95, 1.6, 0, HARL2, 2, .2); bx(k, SST, (0, 2.86, 0), (1.85, .1, 1.7)); [bx(k, SST2, (0 + -.8 + i * .32, 2.76, .8), (.1, .1, .12)) for i in range(6)]; bx(k, HARL2, (0, 2.96, 0), (1.7, .28, 1.55)); sattel(k, (0, 3.2, 0), 1.35, 1.5, .95, SCHI, .02, rows=5); [staffel(k, (e * .76, 3.2, 0), 1.5, .95, 0, .2, 5, HARL2, False) for e in (1, -1)]; kamin(k, (.74, 4.0, 0), .42, .22, .4); kamin(k, (-.74, 4.0, 0), .38, .22, .34, False)
        [krag(k, (sx * .84, 2.55, sz * .77), .26, .85, .68, HARL2, (0 if sz > 0 else PI) + sx * sz * .5, 8) for sx, sz in ((1, 1), (-1, 1), (1, -1))]
        for y, art, w, h in ((.55, 's', .1, .2), (1.18, 'r', .22, .36), (1.85, 'r', .2, .32), (2.38, 'r', .15, .22)): [fen(k, (x, y, .8), 0, w, h, (y * 7 + x) % 2 > .5, art) for x in (-.42, .22)]; [fen(k, (-.875, y, z), -PI / 2, w, h, True, art) for z in (-.3, .3)]
        behang(k, (-.1, 1.85, .82), .3, .95, 0, 2, 5)
        with k.at((-.1, 2.62, .815)): bx(k, SST, (0, -.17, 0), (.36, .34, .04)); bx(k, T, (0, -.14, .01), (.28, .28, .04)); knoten(k, (0, 0, .055), .11)
    rund25(k, (-.17, 0, -.62), .42, .4, 2.5, 12, 1., HARL3); [fen(k, (-.17 + math.sin(a) * .4, y, -.62 + math.cos(a) * .4), a, .08, .2, True, 's') for a, y in ((.0, .95), (.45, 1.5), (0, 2.02))]; bx(k, SST, (-.17, 2.48, -.62), (.86, .08, .86)); putz(k, (-.17, 2.56, -.62), .8, .6, .8, 0, HARL2, 0, 0); [fen(k, (-.17, 2.72, -.22), 0, .17, .24, True), fen(k, (.23, 2.72, -.62), PI / 2, .17, .24, True)]; stumpf(k, T, (-.17, 3.15, -.62), .96, .96, .8, .8, .12); stumpf(k, SCHI['c'], (-.17, 3.27, -.62), .8, .8, .02, .02, .72); perle(k, GOLD, (-.17, 4.05, -.62), .06); tuer(k, (-.17, 0, -.215), 0, .3, .52, T, True)
    # Große Halle
    with k.at((.98, 0, -1.6)):
        feld(k, (0, 0, 0), 2.25, 1.62, 1.4, 0, .09, .0, (0, 1), FS, 1.15); bx(k, SST, (0, 1.58, 0), (2.31, .08, 1.46)); sattel(k, (-.1, 1.62, 0), 2.05, 1.42, 1.05, SCHI, .06, rows=6); staffel(k, (1.035, 1.62, 0), 1.42, 1.05, 0, .2, 5); kamin(k, (1.025, 2.55, 0), .4, .24, .4, False); [fen(k, (x, .62, .7), 0, .26, .74, True, 'l') for x in (-.35, .2, .75)]
        [(bx(k, SST2, (x, 0, .78), (.15, 1.15, .22)), k.add([(x - .075, 1.15, .89), (x + .075, 1.15, .89), (x + .075, 1.36, .7), (x - .075, 1.36, .7)], [(0, 1, 2, 3)], SST)) for x in (-.08, .475, 1.03)]; lat(k, [(.12, 0), (.1, .22), (.13, .26), (.02, .62)], [SST, SST2, SCHI['c']], 6, (-.1, 2.62, 0)); fen(k, (1.13, .75, 0), PI / 2, .3, .8, True, 'l'); [behang(k, (x, 1.5, .89), .13, .32, 0, 1, 1) for x in (-.08, .475, 1.03)]
    # Ringmauer mit Rundtürmen und Torhaus
    for e in (1, -1):
        with k.at((e * 2.66, 0, .72)): feld(k, (0, 0, 0), .3, .8, 3.1, 0, .06, .02, (1, 3), s=1.25); [bx(k, SST, (0, .8, z), (.24, .16, .28)) for z in (-1.1, -.6, -.1, .4, .9)]
        feld(k, (e * 1.62, 0, 2.5), 1.75, .8, .3, 0, .06, .02, (0, 2), s=1.2); [bx(k, SST, (e * (.98 + i * .42), .8, 2.5), (.24, .16, .24)) for i in range(4)]; rund25(k, (e * 2.55, 0, 2.45), .4, .36, 1.2, 10, 1.1); kranz(k, (e * 2.55, 1.2, 2.45), .35, n=10); helm25(k, (e * 2.55, 1.33, 2.45), .48, .62, 10)
        feld(k, (e * .56, 0, 2.45), .38, 1.1, .62, 0, .06, .02, (0, 1, 2, 3)); krag(k, (e * .68, 1.5, 2.7), .16, .4, .4, HARL, 0, 7, lit=False)
    bogen25(k, -.38, .38, .62, .34, 2.16, 2.74, ob=1.12); putz(k, (0, 1.12, 2.45), 1.5, .5, .62, 0, HARL, 0, 0); [fen(k, (x, 1.24, 2.76), 0, .13, .2, True) for x in (-.2, .2)]; sattel(k, (0, 1.62, 2.45), 1.2, .62, .5, SCHI, .05, rows=3); [staffel(k, (e * .67, 1.62, 2.45), .62, .5, 0, .16, 3, HARL, False) for e in (1, -1)]
    hochkreuz(k, (1.05, .02, .55), 1.05, -.15); brunnen25(k, (-1.25, 0, .55), 1.0); liegend(k, (2.05, 0, .0), 0, 3, .95); claymore(k, (-2.15, 0, 0), .2, .7, 4); [fahne25(k, (e * 2.1, 0, 1.65), 2.35, .85, .58, 0, -e if e > 0 else 1, 0 if e > 0 else 1) for e in (1, -1)]; [heide(k, (x, 0, z), 1.1) for x, z in ((2.3, 1.2), (-2.3, 1.15), (-.95, 1.95))]; [lt(k, (e * .5, 0, 1.75), PI, T if e > 0 else 0x7f8a50) for e in (1, -1)]; k.mark('spots', (0, 0, 2.9), PI)
def brunnen25(k, p, s=1.):
    """Runder Ziehbrunnen mit Schindeldächlein"""
    with k.at(p, 0, s): rund25(k, (0, 0, 0), .32, .3, .3, 9, .8, deck=False); lat(k, [(.3, .3), (.2, .3), (.2, .16)], SST, 9, cap=0x3f7f95); [k.rod(HO, (e * .27, .25, 0), (e * .27, .82, 0), .03, 4) for e in (1, -1)]; k.rod(HO2, (-.33, .66, 0), (.33, .66, 0), .03, 5); k.rod(ROPE, (0, .66, 0), (0, .38, 0), .01, 3); sattel(k, (0, .8, 0), .6, .4, .24, SCHI, .06, rows=2, eo=.06)
# ====================================================================== Wohnhäuser
def fhome_25_0(k):                                                      # a: Blackhouse mit Torfstapel und Kohlgarten
    bod(k, 2.85, 2.85, MOOR); blackhouse(k, (-.22, 0, -.55), 2.15, 1.3, .52, .72, 0, .1, REET, .15, (-.55, .62), True, T); torf(k, (-.95, 0, .5), PI / 2 - .2, .85); trocken(k, (.2, 1.2), (1.25, 1.2), .28, .16); trocken(k, (1.25, 1.2), (1.25, .4), .28, .16); [k.blob(mix(0x6f9a4a, 0x9ab868, k.R()), (.45 + i * .27, .07, .62 + j * .28), (.09, .08, .09), 0, .1) for i in range(3) for j in range(2)]; heide(k, (-1.15, 0, 1.1), 1.); fahne25(k, (-.35, 0, .95), 1.4, .5, .34)
def fhome_25_0_b(k):                                                    # b: runde Sennhütte (Shieling) mit Schafpferch
    bod(k, 2.85, 2.85, MOOR); rund25(k, (-.4, 0, -.45), .82, .74, .56, 14); strohkegel(k, (-.4, .56, -.45), .78, .8, 14, SODE, .5); tuer(k, (-.4, 0, .335), 0, .28, .46, T, stein=FS2); k.mark('smoke', (-.4, 1.45, -.45)); [trocken(k, a, b, .34, .16) for a, b in (((.55, .35), (.55, 1.2)), ((.55, 1.2), (1.3, 1.2)), ((1.3, 1.2), (1.3, .05)), ((1.3, .05), (.8, .05)))]; schaf(k, (.95, 0, .75), .5); schaf(k, (.95, 0, .36), -2.2, .8)
    fass25(k, (-1.15, 0, .35), .75, None); [lat(k, [(.05, 0), (.07, .03), (.045, .2), (.055, .22)], [HOH, HOH, HO2], 7, (x, 0, z), cap=KREM) for x, z in ((-.9, .55), (-.75, .68))]; findling(k, (-1.1, 0, -1.1), .85); heide(k, (.95, 0, -1.0), 1.1); fahne25(k, (-1.2, 0, .95), 1.35, .5, .34)
def fhome_25_0_c(k):                                                    # c: Fischerkate: Hakenhaus, Schuppen aus umgedrehtem Boot, Netze, Stockfisch
    bod(k, 2.85, 2.85, MOOR); blackhouse(k, (-.3, 0, -.75), 1.8, 1.05, .48, .62, 0, .1, REET, .1, (-.5,), True)
    with k.at((.82, 0, .44), .06):                                        # kieloben liegendes Boot auf niedriger Mauer
        feld(k, (0, 0, 0), .62, .26, 1.3, 0, .1, .02); n = 6
        for i in range(n):
            t0, t1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; w = lambda t: .4 * (1 - abs(t) ** 2.6) + .02; z = lambda t: t * .82; Y = lambda t: .72 + .06 * t * t
            for e in (1, -1): E.ori(k, [(e * w(t0), .26, z(t0)), (e * w(t1), .26, z(t1)), (e * w(t1) * .72, .55, z(t1)), (e * w(t0) * .72, .55, z(t0))], T if i in (2, 3) else 0x4a3a30, (e, .4, 0)); E.ori(k, [(e * w(t0) * .72, .55, z(t0)), (e * w(t1) * .72, .55, z(t1)), (0, Y(t1), z(t1)), (0, Y(t0), z(t0))], 0x5a4636, (e * .5, 1, 0))
            k.beam(HO, (0, Y(t0), z(t0)), (0, Y(t1), z(t1)), .05, .06, 0)
        qd(k, DUNK, (0, .0, .665), (.24, .24))
    net(k, (-.65, 0, .55), .85, .6, .15); [k.rod(HO2, (x, 0, 1.15), (x, .6, 1.15), .022, 4) for x in (-.05, .55)]; k.rod(HO2, (-.12, .57, 1.15), (.62, .57, 1.15), .018, 4); [k.cone(0xc9c2b0, (.04 + i * .11, .55, 1.15), .035, -.2, 4) for i in range(5)]; heide(k, (-1.3, 0, -.75), .9); fahne25(k, (-1.2, 0, 1.0), 1.35, .5, .34)
def fhome_25_1(k):                                                      # a: Bauernhaus mit Steingiebeln, Seil-Reetdach und zwei Schornsteinen, Kuh im Hof
    bod(k, 2.9, 2.9, MOOR); steinhaus(k, (-.18, 0, -.75), 2.1, 1.05, .82, .68, 0, REET, None, 4, flick=.12, rauch=-1); tuer(k, (-.18, 0, -.225), 0, .32, .56, T); [fen(k, (x, .3, -.22), 0, .19, .26) for x in (-.7, .34)]; [trocken(k, a, b, .36, .17) for a, b in (((-1.3, 1.2), (-.35, 1.2)), ((.35, 1.2), (1.3, 1.2)), ((1.3, 1.2), (1.3, .1)))]; rind(k, (.75, 0, .5), -.9, .8); torf(k, (-1.0, 0, .15), .1, .75); fass25(k, (.68, 0, -.06), .7); heide(k, (-1.15, 0, .85), .9); fahne25(k, (-.7, 0, .95), 1.5, .52, .36)
def fhome_25_1_b(k):                                                    # b: Weberhaus: zwei Geschosse, Freitreppe, Tartanbahnen am Gestell, Färbekessel
    bod(k, 2.9, 2.9, MOOR); steinhaus(k, (-.2, 0, -.8), 1.9, 1.05, 1.15, .72, 0, SCHI, None, 4, kam=(1,), flick=.06); freitreppe(k, (-1.05, 0, -.1), .55, 5, .3); tuer(k, (-.12, .55, -.275), 0, .3, .5, T); [fen(k, (x, .72, -.27), 0, .17, .28) for x in (-.78, .42)]; tuer(k, (.42, 0, -.275), 0, .3, .46); tuchgestell(k, (.55, 0, .62), 1.2, -.12, 2); kessel(k, (-.65, 0, .7), .85, 0x3f3a38, 0x2c4470); [k.blob(c, (x, .08, z), (.12, .09, .11), 0, .1) for x, z, c in ((-1.1, .75, 0xece6d6), (-1.05, 1.0, GRU), (-.85, 1.12, 0xb5432f))]; schaf(k, (1.1, 0, .12), -.5, .85); fahne25(k, (-1.3, 0, .35), 1.5, .5, .36)
def fhome_25_1_c(k):                                                    # c: Brennerei: Steinhaus mit Darre (Zeltdach), Brennblase, Fässer
    bod(k, 2.9, 2.9, MOOR); steinhaus(k, (-.55, 0, -.8), 1.65, 1.0, .85, .66, 0, SCHI, None, 4, kam=(-1,), flick=.06, rauch=-1); tuer(k, (-.55, 0, -.3), 0, .36, .56, T, True); [fen(k, (x, .34, -.295), 0, .16, .24) for x in (-1.05, -.05)]; putz(k, (.6, 0, -.75), .66, .95, .8, 0, HARL, 1); stumpf(k, SCHI['c2'], (.6, .93, -.75), .76, .9, .26, .26, .66); bx(k, HO, (.6, 1.59, -.75), (.22, .16, .22)); stumpf(k, SCHI['g'], (.6, 1.75, -.75), .34, .34, .02, .02, .26); k.mark('smoke', (.6, 2.0, -.75)); fen(k, (.62, .42, -.35), 0, .16, .24)
    blase(k, (.35, 0, .4), .82, .12); liegend(k, (-.75, 0, .62), 0, 3, .85); fass25(k, (1.15, 0, 1.0), .85); [sck(k, (x, 0, z), .8, 0xd9c08a) for x, z in ((.25, 1.12), (.48, 1.18))]; fahne25(k, (-1.25, 0, 1.1), 1.5, .52, .36)
def fhome_25_2(k):                                                      # a: Stadthaus: drei verputzte Geschosse, Staffelgiebel zur Straße, Freitreppe, Kragerker
    bod(k, 2.95, 2.95, MOOR); steinhaus(k, (-.1, 0, -.6), 1.6, 1.5, 1.95, .95, PI / 2, SCHI, HARL3, 5, eck=2, kam=(1,), rauch=1); freitreppe(k, (-.9, 0, .4), .5, 5, .32); tuer(k, (.03, .5, .21), 0, .32, .56, T, True)
    [fen(k, (x, 1.3, .2), 0, .2, .34) for x in (-.5, .07)]; [fen(k, (x, .62, .2), 0, .18, .3) for x in (-.57, .47)]; fen(k, (-.1, 2.02, .2), 0, .17, .26); [fen(k, (.655, y, z), PI / 2, .18, .3, True) for y in (.6, 1.3) for z in (-1.0, -.45)]; krag(k, (.62, 1.45, .17), .24, .72, .58, HARL3, .7, 9); behang(k, (-.74, 1.82, .22), .2, .5, 0, 1, 2)
    liegend(k, (1.05, 0, .32), PI / 2, 2, .85); trocken(k, (1.3, 1.2), (.35, 1.2), .3, .16); fass25(k, (.75, 0, .62), .75, None); torf(k, (.85, 0, -1.12), 0, .6); distel(k, (1.1, 0, .85), .8); fahne25(k, (-1.25, 0, 1.0), 1.75, .56, .4)
def fhome_25_2_b(k):                                                    # b: kleiner Wohnturm mit Kragtürmchen, Hofmauer, Tor
    bod(k, 2.95, 2.95, MOOR); putz(k, (-.48, 0, -.65), 1.35, 2.05, 1.2, 0, HARL2, 2, .18); bx(k, SST, (-.48, 2.03, -.65), (1.43, .07, 1.28)); sattel(k, (-.48, 2.08, -.65), 1.0, 1.2, .82, SCHI, .02, rows=4); [staffel(k, (-.48 + e * .57, 2.08, -.65), 1.2, .82, 0, .18, 4, HARL2, False) for e in (1, -1)]; kamin(k, (-1.03, 2.78, -.65), .36, .2, .34); [krag(k, (-.48 + e * .64, 1.8, -.65 + z * .57), .2, .62, .52, HARL2, 0 if z > 0 else PI, 8) for e, z in ((1, 1), (-1, 1), (1, -1))]
    tuer(k, (-.48, 0, -.05), 0, .32, .54, T, True); [fen(k, (x, y, -.05), 0, .17, .28) for x in (-.83, -.13) for y in (.88, 1.45)]; [fen(k, (.195, y, -.65), PI / 2, .16, .28) for y in (.65, 1.3)]; behang(k, (-.48, 1.68, -.03), .22, .72, 0, 1, 3)
    [trocken(k, a, b, .5, .19) for a, b in (((-1.3, 1.2), (-.88, 1.2)), ((-.08, 1.2), (1.3, 1.2)), ((1.3, 1.2), (1.3, -.28)))]; [feld(k, (x, 0, 1.2), .24, .75, .24, 0, .06, .01) for x in (-.83, -.13)]; [stumpf(k, SST, (x, .75, 1.2), .28, .28, .03, .03, .17) for x in (-.83, -.13)]; brunnen25(k, (.85, 0, .4), .8); heide(k, (.6, 0, -1.2), .7); fahne25(k, (-1.2, 0, .55), 1.7, .55, .38, 0, 1, 1)
def fhome_25_2_c(k):                                                    # c: Kaufmannshaus: Laubengang im Erdgeschoss, runder Treppenturm mit Kapphaus, Gauben, Waren
    bod(k, 2.95, 2.95, MOOR); w = 2.0
    with k.at((-.25, 0, -.65)):
        bx(k, DUNK, (0, 0, -.1), (w - .1, .8, 1.0)); bx(k, FS, (0, 0, -.6), (w, .8, .04)); [feld(k, (x, 0, .5), .22, .5, .24, 0, .05, .0) for x in (-.89, -.3, .3, .89)]; [bogen25(k, x - .19, x + .19, .5, .17, .38, .62, HARL, SST, .8, 6) for x in (-.595, 0, .595)]; [bx(k, HARL, (x, .5, .5), (.22, .3, .24)) for x in (-.89, -.3, .3, .89)]; [bx(k, FS, (e * (w / 2 - .06), 0, -.1), (.12, .8, 1.0)) for e in (1, -1)]; putz(k, (0, .8, 0), w, .92, 1.24, 0, HARL, 2, .06); steinhaus_dach(k, (0, 1.72, 0), w, 1.24, .86, HARL)
        [fen(k, (x, 1.06, .62), 0, .2, .36) for x in (-.62, -.1, .42)]; [gaube25(k, (x, 1.84, .5)) for x in (-.45, .3)]
    rund25(k, (.98, 0, -.05), .36, .35, 1.75, 11, 1., HARL); bx(k, SST, (.98, 1.73, -.05), (.74, .07, .74)); putz(k, (.98, 1.8, -.05), .68, .42, .68, 0, HARL, 0, 0); fen(k, (.98, 1.9, .29), 0, .15, .2); stumpf(k, T, (.98, 2.2, -.05), .8, .8, .68, .68, .1); stumpf(k, SCHI['c'], (.98, 2.3, -.05), .68, .68, .02, .02, .55); perle(k, GOLD, (.98, 2.9, -.05), .045); tuer(k, (.98, 0, .295), 0, .26, .48, T); fen(k, (.98, .95, .3), 0, .08, .2, True, 's')
    bx(k, HO2, (-.55, 0, .42), (.95, .28, .3)); [k.rod(c, (-.92 + i * .15, .32, .3), (-.92 + i * .15, .32, .54), .045, 6, m=mt(c)) for i, c in enumerate((T, GRU, T, BLA25, T, 0xc9a24a))]; fass25(k, (.25, 0, .55), .8); ballen(k, (.5, 0, .85), 1., 0xe6dcc4); ballen(k, (.2, 0, 1.0), .9, 0xe6dcc4); behang(k, (.2 - .29, 1.6, -.0), .2, .55, 0, 1, 2); fahne25(k, (-1.25, 0, 1.05), 1.7, .56, .4)
def steinhaus_dach(k, p, w, d, rh, c, S=SCHI, n=4, kam=(-1,)):
    with k.at(p): sattel(k, (0, 0, 0), w - .3, d, rh, S, .06); [staffel(k, (e * (w / 2 - .085), 0, 0), d, rh, 0, .17, n, c, c is FS) for e in (1, -1)]; [kamin(k, (e * (w / 2 - .1), rh * .86, 0), rh * .14 + .32, .2, .3) for e in kam]
def gaube25(k, p, w=.3, c=HARL):
    """Fenstergiebel über der Traufe"""
    with k.at(p): bx(k, c, (0, -.12, -.06), (w, .36, .3)); fen(k, (0, -.06, .09), 0, w * .46, .22); k.gablewall(SST, (0, .24, .04), w + .06, .2, .1); [E.zwei(k, [(e * (w / 2 + .05), .22, .1), (0, .46, .1), (0, .46, -.42), (e * (w / 2 + .05), .22, -.3)], SCHI['c'] if e > 0 else SCHI['c2']) for e in (1, -1)]
# ====================================================================== Volksbau: Broch
def uniq_25(k):                                                         # Broch: runder, nach oben enger werdender Trockenmauerturm mit doppelter Wand, niedrigem Eingang und Wehrgang
    bod(k, 4.45, 4.45, MOOR, 22); H = 3.5; Zc = -.35; f = lambda t: 1.52 - .62 * t + .2 * t ** 3; [sode(k, (math.sin(a) * 1.55, .02, math.cos(a) * 1.55 + Zc), .6, .5, .07) for a in (1.2, 2.2, 3.5, 4.4, 5.3)]
    rund25(k, (0, 0, Zc), 0, 0, H, 28, 1.05, FS, False, f); o = f(1)
    with k.at((0, H, Zc)):                                              # doppelte Mauerkrone: außen Brustwehr, dazwischen der Wehrgang, innen die zweite Wand
        lat(k, [(o + .02, -.02), (o + .02, .06), (o - .13, .06), (o - .13, -.14), (o - .4, -.14), (o - .4, .0), (o - .52, .0), (o - .52, -.75)], [SST, SST, FS2, HOH, FS2, SST2, FS4], 24, cap=False)
        for i in range(13):
            a = (i + .5) / 13 * TAU; bx(k, mix(k.pick((FS, FS2, FS3)), SST, .2), (math.sin(a) * (o - .06), .05, math.cos(a) * (o - .06)), (.27, .2, .15), (0, a, 0), ohne=(0, 1)); bx(k, SST, (math.sin(a) * (o - .06), .25, math.cos(a) * (o - .06)), (.3, .035, .19), (0, a, 0))
        for i in range(12): a = i / 12 * TAU + .2; bx(k, HO2, (math.sin(a) * (o - .27), -.135, math.cos(a) * (o - .27)), (.05, .03, .27), (0, a, 0))
        strohkegel(k, (0, -.42, 0), o - .5, .62, 14, REET, .15); k.mark('smoke', (0, .35, 0)); k.cyl(IRON, (.0, -.05, o - .27), .07, .24, 6, 1.6); k.ball(EMBER, (0, .22, o - .27), .1, 0, .1, m='g'); k.mark('fire', (0, .26, o - .27))
    # niedriger Eingang mit Dreieckssturz
    with k.at((0, 0, Zc)):
        z = f(0) - .1; feld(k, (0, 0, z), .95, .72, .42, 0, .08, .06); bx(k, DUNK, (0, 0, z + .175), (.34, .46, .03)); [bx(k, SST2, (e * .21, 0, z + .19), (.1, .46, .08)) for e in (1, -1)]; k.add([(-.34, .46, z + .24), (.34, .46, z + .24), (0, .78, z + .22), (-.34, .46, z + .1), (.34, .46, z + .1), (0, .78, z + .1)], [(0, 1, 2), (1, 4, 5, 2), (3, 0, 2, 5), (0, 3, 4, 1)], SST); knoten(k, (0, .56, z + .25), .075, 0, FS4, 15, .3)
        for a in (.55, -.55, 1.5, -1.5, 2.5, -2.5):                     # Schlitze im Mauergang
            for t in (.42, .62, .8): r = f(t); fen(k, (math.sin(a) * (r - .01), H * t, math.cos(a) * (r - .01)), a, .09, .2, t > .5, 's', SST2)
        for a in (.0, 1.02, -1.02):
            t1, t0 = .93, .52; g = lambda u, t, r=0: (math.sin(a + u) * (f(t) + .06 + r), H * t, math.cos(a + u) * (f(t) + .06 + r)); karo(k, (g(-.17, t0), g(.17, t0), g(.2, t1), g(-.2, t1)), 2, 4, .01); k.rod(HO, g(-.26, t1), g(.26, t1), .022, 4)
    [findling(k, (x, 0, z), s, r, rz) for x, z, s, r, rz in ((-1.0, 1.75, 1.05, .2, .05), (1.0, 1.75, 1.15, -.2, -.05), (-1.8, 1.05, .85, .6, .08), (1.85, 1.05, .9, -.6, -.04))]; trocken(k, (-2.0, -1.5), (-2.0, .4), .4); trocken(k, (2.0, -1.5), (2.0, .4), .4); torf(k, (1.45, 0, -1.85), .2, .9); rind(k, (-1.45, 0, 1.5), 2.6, .85); hochkreuz(k, (1.55, 0, 1.55), .85, -.4)
    [heide(k, (x, 0, z), s) for x, z, s in ((-1.75, -1.9, 1.3), (.6, 1.95, .9), (2.0, .75, 1.0), (-.55, 1.35, .8))]; [fahne25(k, (e * .62, 0, 1.6), 1.9, .66, .46, 0, e, e < 0) for e in (1, -1)]; lt(k, (.15, 0, 1.55), .3); k.mark('spots', (0, 0, 2.1), PI)
# ====================================================================== Höfe (3 × 3)
def n25_barracks_0(k):                                                  # Clanlager: langes Blackhouse, Übungspuppen, Targes, Baumstamm und Steine zum Kräftemessen
    bod(k, 4.45, 4.45, MOOR); blackhouse(k, (0, 0, -1.4), 3.7, 1.35, .62, .8, 0, 0, REET, .2, (-1.3, -.7, .7, 1.3), True, T); sand(k, (0, 0, .55), 2.7, 1.5, 0xa89868); [puppe25(k, (x, 0, z), r) for x, z, r in ((-.85, .4, .2), (.0, .2, 0), (.85, .4, -.2))]; targen(k, (1.6, 0, -.35), 2, -.2); claymore(k, (-1.6, 0, -.35), .2, .7, 4); lg(k, (-1.75, 0, .75), 1.5, .075, PI / 2, 0x8a6a48); [k.rock(FS2, (x, .06, z), s, 8) for x, z, s in ((1.75, .5, .14), (1.55, .8, .18), (1.85, 1.05, .22))]
    [trocken(k, a, b, .42) for a, b in (((-2.1, 1.85), (-.6, 1.85)), ((.6, 1.85), (2.1, 1.85)))]; [fahne25(k, (e * 2.0, 0, 1.45), 1.75, .68, .48) for e in (1, -1)]; [lt(k, (x, 0, 1.05), r) for x, r in ((-.45, PI + .3), (.5, PI - .3))]; heide(k, (-1.9, 0, -2.0), 1.1); k.mark('spots', (0, 0, 1.4), PI)
def n25_barracks_1(k):                                                  # Garnison: zweigeschossiges Steinhaus, Rundturm, Seitenflügel, Hofmauer mit Torpfeilern
    bod(k, 4.45, 4.45, MOOR); steinhaus(k, (-.015, 0, -1.5), 3.21, 1.1, 1.3, .8, 0, SCHI, None, 4, flick=.06); bx(k, HARL, (.46, 1.95, -1.5), (.4, .3, .56)); stumpf(k, SCHI['c2'], (.46, 2.25, -1.5), .5, .66, .04, .04, .3); fen(k, (.46, 2.03, -1.22), 0, .12, .15); tuer(k, (-.05, 0, -.95), 0, .36, .6, T, True); [fen(k, (x, y, -.945), 0, .19, .28, (x + y) % .7 > .3) for x in (-1.05, -.6, .5, 1.0) for y in (.24, .84)]; [behang(k, (x, 1.24, -.93), .22, .6, 0, 1, 2) for x in (-.33, .23)]; rund25(k, (-1.72, 0, -.56), .44, .4, 1.85, 11); ringzinne(k, (-1.72, 1.85, -.56), .4, .2, 8); fen(k, (-1.72, 1.2, -.15), 0, .08, .2, True, 's')
    steinhaus(k, (1.75, 0, .2), 1.35, .8, .66, .5, -PI / 2, SCHI, None, 3, kam=()); tuer(k, (1.35, 0, .2), -PI / 2, .3, .5); [trocken(k, (e * 2.08, 1.85), (e * .7, 1.85), .5) for e in (1, -1)]; [(feld(k, (e * .58, 0, 1.85), .3, .85, .3, 0, .07, .02), k.ball(SST, (e * .58, .95, 1.85), .12, 1)) for e in (1, -1)]
    sand(k, (-.2, 0, .5), 2.2, 1.5, 0xa89868); [puppe25(k, (x, 0, .55), r) for x, r in ((-.95, .2), (.45, -.2))]; targen(k, (-1.75, 0, .45), 2, .9); claymore(k, (.75, 0, -.35), 0, .75, 4); [fahne25(k, (e * 2.0, 0, 1.4), 1.9, .7, .5, 0, -e, e < 0) for e in (1, -1)]; [lt(k, (x, 0, .35), 0) for x in (-.4, .0)]; k.mark('spots', (0, 0, 1.4), PI)
def n25_range_0(k):                                                     # Schießplatz: Scheiben auf Graswällen, Unterstand mit Sodendach, Eibenbögen
    bod(k, 4.45, 4.45, MOOR); stumpf(k, 0x8f8a52, (0, 0, -1.85), 4.0, .7, 3.6, .3, .6); [sode(k, (x, .6, -1.85), 1.3, .4, .08) for x in (-1.2, 0, 1.2)]; [target(k, (x, .05, -1.3), 0, 1.05) for x in (-1.2, 0, 1.2)]; heide(k, (-1.8, .5, -1.7), .9); heide(k, (1.8, .5, -1.7), .9)
    with k.at((0, 0, .95)): [feld(k, (e * 1.15, 0, 0), .3, .8, 1.0, 0, .1, .03) for e in (1, -1)]; [k.rod(HO, (x, 0, .42), (x, .86, .42), .045, 5) for x in (-.4, .4)]; k.beam(HO, (-1.2, .82, .42), (1.2, .82, .42), .08, .08, 0); k.beam(HO, (-1.2, .82, -.42), (1.2, .82, -.42), .08, .08, 0); sattel(k, (0, .86, 0), 2.5, .95, .55, SODE, .16, eo=.06, flick=.35)
    stand_(k, (-1.75, 0, .3), .4, .8, 'bow', 3, HO); [koecher(k, (x, 0, .3)) for x in (-.55, .55)]; [lt(k, (x, 0, .15), PI) for x in (-.55, .55)]; torf(k, (1.75, 0, 1.55), .3, .8); [fahne25(k, (e * 2.0, 0, -.6), 1.65, .62, .45) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def koecher(k, p): lat(k, [(.09, 0), (.12, .26)], 0x6b4a30, 7, p, cap=DUNK); lat(k, [(.113, .13), (.119, .19)], T, 7, p, cap=False); [(k.rod(HOH, (p[0] + x * .5, .2, p[2] + z * .5), (p[0] + x, .52, p[2] + z), .009, 3), bx(k, KREM, (p[0] + x, .45, p[2] + z), (.035, .07, .012))) for x, z in ((.06, .03), (-.06, .02), (0, -.06), (.02, .07))]
def n25_range_1(k):                                                     # Schützenhof: steinerner Laubengang mit Schieferdach, Bogner, Scheiben vor hoher Mauer
    bod(k, 4.45, 4.45, MOOR); feld(k, (-.3, 0, -2.0), 3.5, .85, .26, 0, .08, .02, (0,)); [bx(k, SST, (-1.8 + i * .43, .85, -2.0), (.28, .13, .24)) for i in range(8)]; [target(k, (x, 0, -1.55), 0, 1.05) for x in (-1.3, -.45, .4)]
    with k.at((-.27, 0, .75)):
        bx(k, FS2, (0, 0, 0), (2.95, .14, 1.35)); X = (-1.25, -.42, .42, 1.25); [feld(k, (x, .14, z), .24, .52, .24, 0, .06, .0) for x in X for z in (-.5, .5)]
        for z in (-.5, .5): [bogen25(k, a + .12, b - .12, .66, .2, z - .12, z + .12, FS, SST, .98, 6) for a, b in zip(X, X[1:])]; [bx(k, FS, (x, .66, z), (.24, .32, .24)) for x in X]
        sattel(k, (0, .98, 0), 2.5, 1.24, .8, SCHI, .09, tb=(1,)); [staffel(k, (e * 1.33, .98, 0), 1.24, .8, 0, .17, 4) for e in (1, -1)]; [bx(k, FS, (e * 1.33, .66, 0), (.17, .34, .8)) for e in (1, -1)]; [koecher(k, (x, .14, -.1)) for x in (-.8, .8)]
    stand_(k, (1.6, 0, -.6), -.4, .85, 'bow', 4, HO); stand_(k, (1.75, 0, .5), -PI / 2, .75, 'spear', 4, HO); fass25(k, (1.8, 0, 1.2), .9); lt(k, (-1.35, .14, .15), PI); lt(k, (.4, 0, -.35), PI); [fahne25(k, (x, 0, z), 2.0, .72, .5, 0, r, a) for x, z, r, a in ((-2.05, -.6, 1, 0), (2.05, 1.6, -1, 1))]; heide(k, (-1.95, 0, 1.7), 1.1); k.mark('spots', (0, 0, 1.95), PI)
def n25_stable_0(k):                                                    # Stall mit Sodendach, Hochlandponys, Pferch aus Trockenmauern
    bod(k, 4.45, 4.45, MOOR); feld(k, (0, 0, -1.95), 3.6, .8, .3, 0, .1, .03, (0, 2)); [feld(k, (e * 1.7, 0, -1.5), .3, .8, 1.15, 0, .1, .03) for e in (1, -1)]; [k.rod(HO, (x, 0, -1.02), (x, .85, -1.02), .05, 5) for x in (-.57, .57)]; k.beam(HO, (-1.7, .82, -1.02), (1.7, .82, -1.02), .1, .08, 0); reet(k, (0, .82, -1.48), 3.7, 1.25, .72, .02, 0, SODE, .5)
    [nag(k, p, r, c, 1., True, m, 'pony') for p, r, c, m in (((-1.1, 0, -1.3), .1, 0x8a6a48, 0x3a2a20), ((.1, 0, -1.3), -.1, 0xb8a890, 0xe6dcc8), ((-.7, 0, .45), .8, 0x6a5040, 0x2a1d16), ((.75, 0, .35), -.7, 0xa89a88, 0x5a4a40))]; trough(k, (1.1, 0, -.75), 0, .8, HO); hayb(k, (1.25, 0, -1.45), .1); hayb(k, (1.2, .22, -1.5), .3, .9)
    [trocken(k, a, b, .46) for a, b in (((-2.0, -.8), (-2.0, 1.75)), ((2.0, 1.75), (2.0, -.8)), ((-1.95, 1.75), (-.6, 1.75)), ((.6, 1.75), (1.95, 1.75)))]; torf(k, (-1.5, 0, 1.25), .1, .8); [fahne25(k, (e * .62, 0, 1.75), 1.6, .6, .44, 0, e) for e in (-1, 1)]; k.mark('spots', (0, 0, 2.0), PI)
def n25_stable_1(k):                                                    # Marstall: Steinbau mit Boxen, Heuboden, Sattelbock, Hufschmiedstein
    bod(k, 4.45, 4.45, MOOR); steinhaus(k, (-.075, 0, -1.5), 3.35, 1.1, 1.1, .82, 0, SCHI, None, 4, kam=(1,), flick=.05, hinten=(1, 3)); bx(k, SST, (-.075, 1.02, -.96), (3.2, .07, .06)); boxen(k, (-.075, .02, -.945), 4, 2.9, .8, (0x8a5a34, 0xd8d0c0, 0x3a2a22, 0xa87a4a), HO2, T, DUNK); gaube25(k, (-.075, 1.22, -1.0), .42, FS)
    nag(k, (-.55, 0, .55), .6, 0xc9bca8, 1.0, True, 0x8a7a6a); [k.rod(HO, (x, 0, .85), (x, .55, .85), .03, 5) for x in (.6, 1.4)]; k.rod(HO, (.55, .52, .85), (1.45, .52, .85), .026, 5); [(bx(k, T, (x, .54, .85), (.24, .05, .22)), k.box(0x5a3a24, (x, .6, .85), (.17, .06, .2), b=.01)) for x in (.8, 1.2)]; feld(k, (-1.4, 0, .15), .4, .2, .32, 0, .06, .02); trough(k, (1.7, 0, -.1), PI / 2, .8, HO); hayb(k, (-1.75, 0, -.55), .1); fass25(k, (-1.45, 0, -.6), .85)
    [trocken(k, (e * 2.05, -.75), (e * 2.05, 1.85), .46) for e in (1, -1)]; [trocken(k, (e * 2.0, 1.85), (e * .75, 1.85), .46) for e in (1, -1)]; [(feld(k, (e * .62, 0, 1.85), .28, .8, .28, 0, .07, .02), stumpf(k, SST, (e * .62, .8, 1.85), .34, .34, .04, .04, .2)) for e in (1, -1)]; [fahne25(k, (x, 0, 1.6), 1.8, .66, .48, 0, r) for x, r in ((-1.75, 1), (1.8, -1))]; k.mark('spots', (0, 0, 2.05), PI)
def stand25(k, p, w=1.44, ry=0, a=0):
    """Marktstand mit Tartandach"""
    with k.at(p, ry): [k.rod(HO2, (q * w / 2, 0, z), (q * w / 2, .98 - .16 * (z > 0), z), .032, 5) for q in (1, -1) for z in (-.42, .42)]; karo(k, ((-w / 2 - .12, .78, .62), (w / 2 + .12, .78, .62), (w / 2 + .12, 1.06, -.52), (-w / 2 - .12, 1.06, -.52)), 4, 2, .008); [E.zwei(k, [(-w / 2 - .12 + (w + .24) * i / 6, .78, .62), (-w / 2 - .12 + (w + .24) * (i + 1) / 6, .78, .62), (-w / 2 - .12 + (w + .24) * (i + .5) / 6, .66, .64)], (T, GRU)[i % 2]) for i in range(6)]; bx(k, HO2, (0, 0, .1), (w * .9, .28, .48)); bx(k, HOH, (0, .28, .1), (w * .95, .03, .54))
def n25_market_0(k):                                                    # Markttag: Stände unter Tartan, Wolle, Fische, Fässer, Marktkreuz
    bod(k, 4.45, 4.45, MOOR); stand25(k, (-1.15, 0, -1.2)); stand25(k, (1.15, 0, -1.2)); [k.rod(c, (-1.65 + i * .17, .355, -1.28), (-1.65 + i * .17, .355, -.95), .045, 6, m=mt(c)) for i, c in enumerate((GRU, T, BLA25, T, 0xc9a24a, T, GRU))]; [k.ball(c, (.72 + i * .21, .36, -1.1 + .06 * (i % 2)), (.05, .035, .13), 0, m='v') for i, c in enumerate((0x9fb0b8, 0xc98a78, 0x9fb0b8, 0xb0bcc0, 0xc98a78))]
    mercat(k, (0, 0, .35), 1.05); liegend(k, (1.5, 0, .45), -.3, 2, .95); [k.blob(0xece6d6, (x, .1, z), (.16, .12, .14), 0, .1) for x, z in ((-1.75, .2), (-1.45, .3), (-1.62, .55))]; schaf(k, (-1.2, 0, .85), 2.2, 1.05); schaf(k, (-1.55, 0, 1.15), 1.6, .95); rind(k, (1.25, 0, 1.4), -1.9, .9); [korb(k, (-.55 + i * .28, 0, 1.2), 1.0, c) for i, c in enumerate((0x7a9a4a, 0xd8602e))]
    [lt(k, (x, 0, z), r, c) for x, z, r, c in ((-1.1, -.45, PI, T), (1.1, -.45, PI, 0x7f8a50), (.35, 1.25, PI, T))]; [fahne25(k, (e * 2.05, 0, -.25), 1.75, .66, .46) for e in (1, -1)]; heide(k, (1.95, 0, 1.9), 1.); k.mark('spots', (0, 0, 1.75), PI)
def n25_market_1(k):                                                    # Tolbooth: Rathaus der Marktstadt mit Glockenturm, Laubengang, Freitreppe, Marktkreuz
    bod(k, 4.45, 4.45, MOOR); [bx(k, mix(FS, SST, k.R(0, .6)), (-1.0 + i * .5, .02, -.25 + j * .5), (.47, .04, .47)) for i in range(5) for j in range(3)]
    with k.at((.27, 0, -1.4)):
        bx(k, DUNK, (0, 0, -.1), (2.5, .8, .95)); bx(k, FS, (0, 0, -.6), (2.58, .82, .06)); X = (-1.22, -.61, 0, .61, 1.22); [feld(k, (x, 0, .5), .22, .5, .22, 0, .05, .0) for x in X]; [bogen25(k, a + .11, b - .11, .5, .2, .39, .61, HARL, SST, .82, 6) for a, b in zip(X, X[1:])]; [bx(k, HARL, (x, .5, .5), (.22, .32, .22)) for x in X]; [bx(k, FS, (x, 0, -.1), (.12, .82, 1.0)) for x in (1.24, -1.24)]; putz(k, (0, .82, 0), 2.62, .82, 1.22, 0, HARL, 1, .06); sattel(k, (-.1, 1.64, 0), 2.28, 1.22, .84, SCHI, .07, tb=(0,)); staffel(k, (1.22, 1.64, 0), 1.22, .84, 0, .17, 4, HARL, False); kamin(k, (1.22, 2.36, 0), .4, .2, .34); [fen(k, (x, 1.05, .61), 0, .2, .36) for x in (-.9, -.3, .3, .9)]; [behang(k, (x, 1.5, .62), .22, .46, 0, 1, 2) for x in (-.6, 0, .6)]
    with k.at((-1.55, 0, -1.3)):                                        # Glockenturm
        putz(k, (0, 0, 0), .98, 2.35, .98, 0, FS3, 2, .2); bx(k, SST, (0, 2.33, 0), (1.06, .08, 1.06)); zinne(k, 1.0, 1.0, 2.44, 'vhlr', .2, .34, SST2); [bx(k, SST, (x * .26, 2.41, z * .26), (.11, .5, .11)) for x in (1, -1) for z in (1, -1)]; lat(k, [(.13, 2.5), (.12, 2.62), (.05, 2.74)], 0xa8803c, 8); stumpf(k, T, (0, 2.91, 0), .78, .78, .64, .64, .1); stumpf(k, SCHI['c'], (0, 3.01, 0), .64, .64, .02, .02, .7); perle(k, GOLD, (0, 3.78, 0), .055); rng_ = disc(k, KREM, (0, 1.9, .51), .22, 12); disc(k, GOLD, (0, 1.9, .5), .26, 12); [k.beam(DUNK, (0, 1.9, .52), (math.sin(a) * l, 1.9 + math.cos(a) * l, .52), .025, .012, 0) for a, l in ((.6, .13), (-1.2, .18))]; fen(k, (0, 1.15, .49), 0, .16, .3, True); tuer(k, (0, .0, .49), 0, .34, .6, T, True)
    mercat(k, (.35, .04, .45), 1.1); stand25(k, (-1.3, 0, .75), 1.1, .15); [k.rod(c, (-1.7 + i * .17, .355, .7), (-1.7 + i * .17, .355, .98), .045, 6, m=mt(c)) for i, c in enumerate((T, GRU, T, BLA25, T))]; liegend(k, (1.6, 0, .4), -.2, 3, .95); [ballen(k, (x, 0, z), 1., 0xe6dcc4) for x, z in ((1.35, 1.1), (1.7, 1.2))]; [lt(k, (x, .03, z), r, c) for x, z, r, c in ((-1.0, 1.55, PI, 0x7f8a50), (.85, 1.0, -2.2, T))]; [fahne25(k, (x, 0, z), 1.95, .68, .48, 0, r, a) for x, z, r, a in ((-2.05, 1.6, 1, 1), (2.05, -.4, -1, 0))]; k.mark('spots', (0, 0, 1.75), PI)
def n25_temple_0(k):                                                    # Einsiedelei: Bienenkorbzelle und kleine Steinkapelle, Hochkreuz, Kräutergarten
    bod(k, 4.45, 4.45, MOOR); steinhaus(k, (-.55, 0, -1.35), 2.3, 1.15, .95, .85, 0, SODE, None, 4, kam=(), flick=.3); tuer(k, (-.55, 0, -.775), 0, .32, .56, T, True); [fen(k, (x, .4, -.77), 0, .13, .34, True, 'l') for x in (-1.15, .05)]; heil(k, (-.55, 1.02, -.72), .12); bx(k, SST, (.52, 1.72, -1.35), (.12, .3, .34)); lat(k, [(.075, 1.98), (.06, 2.1), (.02, 2.16)], 0xa8803c, 7, (.52, 0, -1.35))
    rund25(k, (1.35, 0, -.95), 0, 0, 1.15, 13, 1.05, FS, True, lambda t: .68 * math.cos(t * 1.25) ** .8); tuer(k, (1.35, 0, -.33), 0, .24, .4, HO2, stein=FS2); sode(k, (1.35, 1.14, -.95), .62, .62, .08); hochkreuz(k, (.35, 0, .55), 1.35, -.1); beet(k, (-1.35, 0, .6), 1.1, .6, 5, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705, 0x5f9440), FS); beet(k, (-1.35, 0, 1.4), 1.1, .5, 5, 0, (0xf3a8bc, 0x7fae4a, 0xe0a23a), FS)
    kessel(k, (1.2, 0, .55), .9, 0x4a4540); [findling(k, (x, 0, z), s, r) for x, z, s, r in ((1.9, 1.35, .8, -.4), (1.5, 1.75, .65, -.2))]; lt(k, (.85, 0, .85), 2.2, 0xe6dcc4); heide(k, (1.9, 0, .3), 1.); fahne25(k, (-1.95, 0, 1.85), 1.6, .6, .44); k.mark('spots', (.2, 0, 1.85), PI)
def n25_temple_1(k):                                                    # Abtei: Kirchenschiff mit Lanzettfenstern und Strebepfeilern, viereckiger Turm, Rundchor, Hochkreuz
    bod(k, 4.45, 4.45, MOOR, 22)
    with k.at((.24, 0, -1.0)):
        feld(k, (0, 0, 0), 2.7, 1.45, 1.35, 0, .06, .0, (0, 1, 3), FS3, 1.1); bx(k, SST, (0, 1.42, 0), (2.74, .07, 1.4)); sattel(k, (-.1, 1.47, 0), 2.5, 1.36, 1.1, SCHI, .06, rows=6, tb=(2,)); staffel(k, (1.27, 1.47, 0), 1.36, 1.1, 0, .18, 5, FS3); [fen(k, (x, .5, .675), 0, .2, .72, True, 'l') for x in (-.75, -.15, .45, 1.05)]; [(bx(k, SST2, (x, 0, .75), (.14, 1.0, .2)), k.add([(x - .07, 1.0, .85), (x + .07, 1.0, .85), (x + .07, 1.22, .67), (x - .07, 1.22, .67)], [(0, 1, 2, 3)], SST)) for x in (-.45, .15, .75, 1.3)]; [fen(k, (1.355, .55, z), PI / 2, .17, h, True, 'l') for z, h in ((-.32, .7), (0, .95), (.32, .7))]
    with k.at((-1.35, 0, -.95)):
        feld(k, (0, 0, 0), 1.2, 2.55, 1.2, 0, .07, .05, (0, 1, 3), FS3, 1.15); zinne(k, 1.1, 1.1, 2.6, 'vhlr', .22, .34, FS3); stumpf(k, T, (0, 2.6, 0), .84, .84, .72, .72, .14); stumpf(k, SCHI['c'], (0, 2.74, 0), .72, .72, .02, .02, 1.0); k.rod(GOLD, (0, 3.7, 0), (0, 4.0, 0), .018, 4); k.rod(GOLD, (-.09, 3.9, 0), (.09, 3.9, 0), .018, 4); tuer(k, (0, 0, .59), 0, .42, .62, T, True); [fen(k, (x, 1.75, .555), 0, .16, .5, True, 'l') for x in (-.2, .2)]; fen(k, (-.56, 1.75, 0), -PI / 2, .2, .5, True, 'l'); heil(k, (0, 1.32, .585), .15)
    [trocken(k, a, b, .4) for a, b in (((-2.1, 1.9), (-.7, 1.9)), ((.7, 1.9), (2.1, 1.9)), ((2.1, 1.85), (2.1, .2)))]; hochkreuz(k, (.5, 0, .75), 1.3, -.1); hochkreuz(k, (1.75, 0, .55), .75, -.2); [(bx(k, FS2, (x, 0, z), (.2, .3, .07), (0, r, 0)), k.ball(FS2, (x, .3, z), (.1, .07, .035), 0, r=(0, 0, 0))) for x, z, r in ((1.25, 1.3, .1), (1.7, 1.35, -.1), (1.35, .75, 0))]; [beet(k, (x, 0, 1.15), .7, .45, 4, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705), FS) for x in (-1.5, -.6)]; lt(k, (-.2, 0, 1.55), PI, 0xe6dcc4); [fahne25(k, (x, 0, 1.7), 1.75, .62, .45, 0, r) for x, r in ((-2.0, 1), (1.95, -1))]; k.mark('spots', (0, 0, 2.1), PI)
def bombarde(k, p, ry=0, s=1.):
    """Riesige Bombarde aus Eisenstäben und Ringen auf niedriger Holzlafette mit Steinkugeln"""
    with k.at(p, ry, s): bx(k, HO, (0, .1, 0), (.3, .13, 1.05)); [rad(k, (e * .24, .17, z), .17, 0, 0, HO, .05, HO2) for e in (1, -1) for z in (.24, -.26)]; lat(k, [(.105, -.55), (.12, -.3), (.12, -.12), (.17, -.08), (.165, .6)], [0x4c5158, 0x5a6068, 0x4c5158, 0x5a6068], 10, (0, .4, 0), 0, DUNK, rx=PI / 2); [lat(k, [(r, z), (r, z + .05)], 0x3a3f45, 10, (0, .4, 0), 0, False, rx=PI / 2) for r, z in ((.128, -.5), (.13, -.3), (.185, -.05), (.185, .16), (.182, .36), (.19, .55))]; disc(k, DUNK, (0, .4, .607), .13, 10)
def n25_siege_0(k):                                                     # Geschützhof: Bombarde, Steinkugeln, offene Werkhalle aus Feldstein
    bod(k, 4.45, 4.45, MOOR)
    with k.at((-.2, 0, -1.4)): feld(k, (0, 0, -.5), 3.4, 1.0, .26, 0, .06, .0, (0, 2)); [feld(k, (e * 1.57, 0, 0), .28, 1.0, 1.2, 0, .06, .0) for e in (1, -1)]; [k.rod(HO, (x, 0, .5), (x, 1.02, .5), .055, 5) for x in (-.57, .57)]; k.beam(HO, (-1.5, 1.0, .5), (1.5, 1.0, .5), .12, .1, 0); sattel(k, (0, 1.05, 0), 3.05, 1.2, .72, SCHI, .1, flick=.05); [staffel(k, (e * 1.59, 1.0, 0), 1.2, .76, 0, .18, 4) for e in (1, -1)]; bx(k, HO2, (-1.0, 0, 0), (1.0, .36, .42)); [k.beam(IRON, (-1.4, .38 + .03 * (i // 5), -.14 + (i % 5) * .07), (-.62, .38 + .03 * (i // 5), -.14 + (i % 5) * .07), .03, .03, 0) for i in range(8)]; [fass25(k, (x, 0, z), .95) for x, z in ((.35, -.1), (.7, .05))]; rad(k, (1.2, .25, -.2), .25, 0, .1, HO, .06, HO2)
    bombarde(k, (-.6, 0, .6), .5, 1.45); [k.ball(FS, (1.15 + (i % 3) * .22 + (i // 3) * .11, .11 + (i // 3) * .17, .55 + (i // 3) * .1), .11, 1, .03) for i in range(5)]; [k.ball(FS2, (1.3 + i * .22, .11, .78), .11, 1, .03) for i in range(2)]; stp(k, (1.45, 0, 1.6), 2, 3, .9, .07, .1, BARK, HO2); lt(k, (.45, 0, .55), -1.2); [fahne25(k, (e * 2.05, 0, -.45), 1.85, .7, .5) for e in (1, -1)]; heide(k, (-1.9, 0, 1.75), 1.1); k.mark('spots', (.1, 0, 1.5), PI)
# ====================================================================== kleine Bauten
def n25_tower_0(k):                                                     # Ausguck: hölzerner Turm auf Steinsockel, Sodendach, Feuerkorb
    bod(k, 2.85, 2.85, MOOR); feld(k, (0, 0, -.15), 1.4, .75, 1.4, 0, .22, .08); [k.rod(HO2, (x * .48, .7, z * .48 - .15), (x * .4, 2.75, z * .4 - .15), .06, 5) for x in (1, -1) for z in (1, -1)]; [k.beam(HO2, (x * .47, .8, .31), (-x * .43, 1.75, .27), .05, .05, 0) for x in (1, -1)]; [k.beam(HO2, (x * .47, .8, .29), (x * .43, 1.75, -.57), .05, .05, 0) for x in (1, -1)]; bx(k, HOH, (0, 1.85, -.15), (1.25, .07, 1.25)); [bx(k, mix(HO2, HOH, k.R()), (-.5 + i * .2, 1.92, .44), (.18, .42, .035)) for i in range(6)]; [bx(k, mix(HO2, HOH, k.R()), (e * .59, 1.92, -.65 + i * .2), (.035, .42, .18)) for e in (1, -1) for i in range(6)]
    karo(k, ((-.42, 1.8, .475), (.42, 1.8, .475), (.42, 2.24, .47), (-.42, 2.24, .47)), 3, 2, beide=False); sattel(k, (0, 2.74, -.15), .95, .9, .56, SODE, .2, eo=.17, flick=.35); [k.gablewall(HO2, (0, 0, 0), .01, .01, .01) for _ in ()]; ladder(k, (.62, 0, .85), (.42, 1.9, .5)); fahne25(k, (-.95, 0, .75), 1.6, .58, .4); torf(k, (1.0, 0, -.85), PI / 2, .7); k.rod(IRON, (1.05, 0, .1), (1.05, .7, .1), .03, 5); lat(k, [(.08, .7), (.15, .9)], IRON, 7, (1.05, 0, .1), cap=False); k.ball(EMBER, (1.05, .9, .1), .11, 0, .1, m='g'); k.mark('fire', (1.05, .95, .1)); k.mark('smoke', (1.05, 1.15, .1)); heide(k, (-1.1, 0, -1.1), 1.); k.mark('spots', (0, 0, 1.15), PI)
def n25_tower_1(k):                                                     # Peel Tower: wehrhafter Grenzturm aus Feldstein, Kragzinnen, Kapphaus mit Staffelgiebeln, Leuchtfeuer
    bod(k, 2.85, 2.85, MOOR); feld(k, (0, 0, -.1), 1.75, 2.3, 1.7, 0, .16, .1, (0, 1, 2, 3), FS, 1.15); [krag(k, (sx * .72, 2.32, -.1 + sz * .7), .2, .34, .01, FS, 0, 8, False, False) for sx, sz in ()]
    with k.at((0, 0, -.1)): zinne(k, 1.58, 1.52, 2.36, 'vhlr', .27, .38, FS); [fen(k, (x, y, .85 - .1 * y / 2.3), 0, .15, .26, True, a) for x, y, a in ((-.4, 1.0, 's'), (.4, 1.0, 's'), (-.32, 1.6, 'r'), (.32, 1.6, 'r'))]; [fen(k, (e * (.875 - .1 * y / 2.3), y, 0), e * PI / 2, .13, .24, True, 'r') for e in (1, -1) for y in (1.0, 1.65)]
    steinhaus(k, (-.1, 2.36, -.2), 1.05, .82, .42, .5, 0, SCHI, HARL3, 3, 0, kam=(-1,), over=.04); fen(k, (-.1, 2.44, .215), 0, .16, .2); tuer(k, (0, .55, .72), 0, .32, .54, T, True); [k.beam(HO2, (x, 0, 1.12), (x, .56, .8), .05, .05, 0) for x in (-.16, .16)]; [bx(k, HOH, (0, .09 + i * .14, 1.06 - i * .085), (.36, .035, .09)) for i in range(4)]
    k.cyl(IRON, (.58, 2.36, .4), .06, .32, 6, 1.7); k.ball(EMBER, (.58, 2.72, .4), .11, 0, .1, m='g'); k.mark('fire', (.58, 2.76, .4)); k.mark('smoke', (.58, 2.9, .4)); behang(k, (0, 2.12, .795), .3, .8, 0, 2, 4); torf(k, (1.1, 0, .35), PI / 2, .65); [fahne25(k, (e * 1.15, 0, .95), 1.7, .52, .38, 0, -e if e > 0 else 1) for e in (1, -1)]; heide(k, (-1.15, 0, .3), .9); k.mark('spots', (0, 0, 1.25), PI)
def n25_arms_0(k):                                                      # Schmiede: Esse mit Steinschlot, Claymores, Targes
    bod(k, 2.85, 2.85, MOOR); feld(k, (-.3, 0, -.78), 1.85, .92, .22, 0, .06, .0, (0, 2)); feld(k, (-1.1, 0, -.44), .24, .92, .8, 0, .06, .0); [k.rod(HO, (x, 0, .02), (x, .92, .02), .05, 5) for x in (-.4, .5)]; k.beam(HO, (-1.2, .9, .02), (.6, .9, .02), .09, .08, 0); sattel(k, (-.3, .96, -.41), 1.8, .92, .56, REET, .1, eo=.05, flick=.2)
    with k.at((.96, 0, -.3)): feld(k, (0, 0, 0), .62, 1.0, .62, 0, .08, .08); stumpf(k, FS2, (0, 1.0, 0), .44, .44, .3, .3, .75); bx(k, SST, (0, 1.75, 0), (.36, .06, .36)); bx(k, DUNK, (0, .3, .29), (.32, .3, .04)); k.ball(EMBER, (0, .34, .3), .1, 0, .1, m='g'); k.mark('fire', (0, .36, .33)); k.mark('smoke', (0, 1.9, 0))
    anvil(k, (-.1, 0, .42), .3); claymore(k, (-.72, 0, .36), .15, .6, 3); bx(k, HO2, (.35, 0, .95), (.62, .2, .26)); [swd(k, (.1 + i * .18, .22, .95), 0, 0, .3, 0xd4d9de, IRON, PI / 2) for i in range(3)]; targe(k, (-.55, .55, -.66), .15); targe(k, (-.15, .6, -.66), .15, 0, 1); fass25(k, (1.15, 0, .45), .8, None); lt(k, (.05, 0, .06), .3); fahne25(k, (-1.15, 0, .95), 1.5, .52, .38); k.mark('spots', (-.2, 0, 1.2), PI)
def n25_know_0(k):                                                      # Kolleg: Schreibhaus mit Rundturm, Sonnenuhr-Obelisk, Lesepult mit bemaltem Buch
    bod(k, 2.85, 2.85, MOOR); steinhaus(k, (.1, 0, -.75), 1.5, .95, 1.1, .72, 0, SCHI, HARL, 4, 1, kam=(1,), rauch=1, tb=(0,)); tuer(k, (.1, 0, -.275), 0, .3, .54, T, True); [fen(k, (x, .5, -.275), 0, .16, .42, True, 'l') for x in (-.33, .53)]; rund25(k, (-.92, 0, -.72), .42, .4, 1.75, 11); lat(k, [(.4, 1.72), (.47, 1.8), (.47, 1.86)], SST, 11, (-.92, 0, -.72), cap=False); helm25(k, (-.92, 1.86, -.72), .5, .72, 11); [fen(k, (-.92 + math.sin(a) * .39, y, -.72 + math.cos(a) * .39), a, .12, .26, True, 'l') for a, y in ((0, .6), (.0, 1.25), (-1.2, 1.25))]
    with k.at((-1.0, 0, .55)): bx(k, SST2, (0, 0, 0), (.36, .1, .36)); stumpf(k, SST, (0, .1, 0), .2, .2, .16, .16, .35); k.ball(SST, (0, .56, 0), .15, 1); stumpf(k, SST, (0, .66, 0), .16, .16, .02, .02, .4); [qd(k, GOLD, (0, .2, .1), (.1, .14)), k.beam(DUNK, (0, .56, .14), (.04, .64, .2), .015, .015, 0)]
    bx(k, HO2, (-.15, 0, .5), (.44, .28, .3)); book(k, (-.15, .3, .5), .75, 0, .35, T); lt(k, (-.15, 0, .15), 0, 0x6a5a48); [lt(k, (x, 0, 1.0), PI, c, .8) for x, c in ((-.42, T), (.1, 0x7f8a50))]; hochkreuz(k, (.95, 0, .5), .75, -.2); fahne25(k, (.6, 0, 1.15), 1.4, .5, .36); k.mark('spots', (-.25, 0, 1.25), PI)
def n25_castle_0(k):                                                    # Burg der Grafen: Ringmauer aus Feldstein, vier runde Ecktürme mit Kragzinnen und Kegelhelm, Doppelturmtor, Wohnturm im Hof
    bod(k, 6.0, 6.0, MOOR, 24); W = 2.55
    for a, b, l in (((0, -W), PI, 5.1), ((-W, 0), -PI / 2, 5.1), ((W, 0), PI / 2, 5.1)):
        with k.at((a[0], 0, a[1]), b): feld(k, (0, 0, 0), l, 1.15, .55, 0, .06, .05, (0, 2), FS, 1.45); zinne(k, l - .9, .44, 1.17, 'v', .24, .44)
    for e in (1, -1):
        with k.at((e * 1.6, 0, W)): feld(k, (0, 0, 0), 1.7, 1.15, .55, 0, .06, .05, (0, 2), FS, 1.25); zinne(k, .75, .44, 1.17, 'v', .24, .38)
        for z in (W, -W):
            if e > 0 and z < 0: rund25(k, (e * W, 0, z), .52, .48, 1.3, 12, 1.2); ringzinne(k, (e * W, 1.3, z), .48, .2, 9); continue      # flache Bastion: hier steht später der Schlot
            rund25(k, (e * W, 0, z), .52, .46, 1.75, 12, 1.2); ringzinne(k, (e * W, 1.75, z), .47, .2, 8); rund25(k, (e * W, 1.75, z), .32, .32, .3, 9, 1.2, HARL3, False); helm25(k, (e * W, 2.03, z), .44, .72, 10); z > 0 and [fen(k, (e * W + math.sin(a) * .48, y, z + math.cos(a) * .48), a, .08, .22, True, 's') for a, y in ((e * .1, 1.2), (e * .9, .75))]
        rund25(k, (e * .8, 0, W + .05), .42, .39, 1.7, 11, 1.1); kranz(k, (e * .8, 1.7, W + .05), .38, n=11); helm25(k, (e * .8, 1.83, W + .05), .47, .62, 9); behang(k, (e * .8, 1.45, W + .455), .26, .72, 0, 1, 3)
    bogen25(k, -.45, .45, .72, .36, W - .27, W + .3, ob=1.2); feld(k, (0, 1.2, W), 1.0, .4, .57, 0, .02, .0, (0, 2)); [bx(k, FS, (0, 1.6, W + z), (.9, .12, .11)) for z in (.23, -.23)]; [(bx(k, FS3, (x, 1.72, W + z), (.17, .12, .11)), bx(k, SST, (x, 1.84, W + z), (.2, .03, .15))) for x in (-.27, 0, .27) for z in (.23, -.23)]; [bx(k, HO2, (e * .47, .04, W + .1), (.04, .95, .4)) for e in (1, -1)]
    with k.at((0, 1.32, W + .3)): bx(k, SST, (0, -.1, 0), (.36, .34, .04)); bx(k, T, (0, -.07, .01), (.28, .28, .04)); knoten(k, (0, .07, .055), .1)
    with k.at((.1, 0, -.85)):                                         # Wohnturm
        putz(k, (0, 0, 0), 1.9, 2.4, 1.5, 0, HARL2, 2, .22); bx(k, SST, (0, 2.36, 0), (1.98, .09, 1.58)); sattel(k, (0, 2.45, 0), 1.5, 1.5, 1.0, SCHI, .02, rows=5); [staffel(k, (e * .84, 2.45, 0), 1.5, 1.0, 0, .2, 5, HARL2, False) for e in (1, -1)]; kamin(k, (.84, 3.3, 0), .42, .22, .38); [krag(k, (sx * .92, 2.1, sz * .73), .25, .75, .62, HARL2, 0 if sz > 0 else PI, 8) for sx in (1, -1) for sz in (1, -1)]; tuer(k, (0, 0, .75), 0, .4, .62, T, True); [fen(k, (x, y, .75), 0, .2, .34, (x > 0) == (y > 1.2)) for x in (-.5, .5) for y in (.95, 1.65)]; fen(k, (0, 1.75, .75), 0, .18, .3); behang(k, (0, 1.52, .77), .3, .55, 0, 2, 3); [fen(k, (.95, y, z), PI / 2, .18, .3) for y in (1.7,) for z in (-.3, .3)]
    steinhaus(k, (1.55, 0, -1.2), 1.7, .95, .95, .68, PI / 2, SCHI, None, 4, kam=(-1,), rauch=0); tuer(k, (1.55, 0, -.35), 0, .3, .54); k.cyl(IRON, (-1.95, 0, -.5), .1, .5, 6, 1.6); k.ball(EMBER, (-1.95, .55, -.5), .13, 0, .1, m='g'); k.mark('fire', (-1.95, .6, -.5)); k.mark('smoke', (-1.95, .8, -.5))
    bombarde(k, (-1.6, 0, .85), .3, 1.1); claymore(k, (1.6, 0, .4), -.5, .8, 4); targen(k, (1.75, 0, 1.5), 2, -.7); brunnen25(k, (-.95, 0, 1.5), .85); [lt(k, (e * .35, 0, 1.5), PI) for e in (1, -1)]; [fahne25(k, (e * 1.65, 1.17, W - .1), 1.5, .62, .44, 0, e, e < 0) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def n25_store_0(k):                                                     # Zehntscheune: Lagerhaus mit Ladeluke, runde Getreidedarre, Fässer, Säcke, Haferstiegen
    bod(k, 4.4, 2.9, MOOR); steinhaus(k, (.75, 0, -.7), 2.4, 1.05, 1.05, .72, 0, SCHI, None, 4, kam=(), flick=.05, tb=(1,)); tuer(k, (.75, 0, -.175), 0, .5, .62, T, True); [fen(k, (x, .5, -.17), 0, .12, .24, False, 's') for x in (.05, 1.5)]; rund25(k, (-1.25, 0, -.65), .62, .52, .85, 13); strohkegel(k, (-1.25, .85, -.65), .62, .72, 13, REET, .12); tuer(k, (-1.25, 0, -.075), 0, .28, .48, HO2, stein=FS2); k.mark('smoke', (-1.25, 1.75, -.65))
    liegend(k, (.35, 0, .6), 0, 4, .95); [sck(k, (x, 0, z), 1.0, 0xe0cfa0) for x, z in ((-.75, .4), (-.5, .55), (-.72, .72))]; [fass25(k, (1.35 + i * .3, 0, .55 + .1 * (i % 2)), 1.0, T if i % 2 == 0 else None) for i in range(2)]; [(k.cone(STRAW, (x, 0, z), .13, .42, 7), k.cone(STRAW2, (x, .34, z), .02, .16, 5, (PI, 0, 0))) for x, z in ((-1.95, .55), (-1.7, .75), (-1.98, .9))]; karre(k, (-1.0, 0, 1.05), .1, None, HO2, .8); lt(k, (-.2, 0, .95), .4); fahne25(k, (2.0, 0, .2), 1.6, .6, .44); k.mark('spots', (.1, 0, 1.15), PI)
def n25_wood_0(k):                                                      # Holzplatz: Kiefernstämme, Baumstamm zum Werfen, Sägegrube, Schuppen mit Sodendach
    bod(k, 4.4, 2.9, MOOR)
    with k.at((-1.15, 0, -.65)): feld(k, (0, 0, -.45), 1.7, .8, .22, 0, .06, .0, (0, 2)); [k.rod(HO, (x, 0, .42), (x, .82, .42), .05, 5) for x in (-.75, .75)]; k.beam(HO, (-.85, .8, .42), (.85, .8, .42), .09, .08, 0); sattel(k, (0, .84, 0), 1.7, .95, .5, SODE, .14, eo=.05, flick=.35); brt(k, (0, 0, 0), 5, .5, 1.1, 0, HOH, HO2)
    stp(k, (.75, 0, -.85), 3, 3, 1.4, .1, 0, 0x8a5a40, HOH); stp(k, (1.75, 0, -.7), 2, 3, 1.1, .085, PI / 2, 0x9a6a48, HO2); [k.beam(HO, (x + e * .14, 0, .65), (x - e * .14, .45, .65), .05, .05, 0) for x in (.25, .95) for e in (1, -1)]; lg(k, (.6, .32, .65), 1.15, .09, 0, 0x8a5a40); axe(k, (-.9, .05, .7), .4, .3, .55); k.cyl(0x8a5a40, (-.85, 0, .72), .13, .16, 8); [kiefer25(k, (x, 0, z), s) for x, z, s in ((1.9, .9, 1.0), (-1.95, .75, .85), (1.5, 1.15, .7))]; lt(k, (.6, 0, 1.0), PI); fahne25(k, (-.3, 0, 1.2), 1.5, .54, .38); torf(k, (-1.4, 0, 1.0), .1, .65); k.mark('spots', (0, 0, .95), PI)
def kiefer25(k, p, s=1.):
    """Waldkiefer: rötlicher Stamm, schirmige Krone"""
    with k.at(p, k.R(0, 6), s): k.tube(0xa86a48, [(0, -.03, 0), (.04, .5, .02), (-.03, 1.0, 0)], [.075, .055, .035], 5); k.rod(0xa86a48, (0, .62, 0), (.25, .86, .05), .03, 4, .5); [k.blob(mix(0x3f6e48, 0x5f8a50, k.R()), (x, y, z), (r, r * .5, r), 0, .14) for x, y, z, r in ((.26, .92, .05, .24), (-.12, 1.02, .08, .3), (.05, 1.2, -.05, .27), (-.2, .8, -.1, .18))]
def n25_stone_0(k):                                                     # Steinbruch: Schieferwand, gestapelte Platten, ein Hochkreuz in Arbeit, Dreibein
    bod(k, 4.4, 2.9, MOOR); [k.rock(mix(FS4, 0x8a8a90, k.R()), (x, 0, z), (w, h, d), 13) for x, z, w, h, d in ((-1.6, -.95, .6, 1.2, .5), (-.75, -1.05, .65, 1.55, .42), (.15, -1.05, .55, .95, .42))]; [sode(k, (x, y, z), w, .42, .2) for x, y, z, w in ((-1.6, .92, -.95, .62), (-.75, 1.2, -1.05, .6), (.15, .7, -1.05, .56))]; heide(k, (-1.15, .55, -.7), .7)
    [[bx(k, mix(SCHI['c'], SCHI['c2'], k.R()), (x + k.R(-.02, .02), j * .045, z), (.42, .038, .34), (0, k.R(-.06, .06), 0)) for j in range(n)] for x, z, n in ((.95, -.85, 7), (1.45, -.9, 5), (1.9, -.75, 6))]; [k.rod(HO2, (-1.75 + i * .24, .05, .05), (-1.75 + i * .24, .05, .65), .045, 6) for i in range(4)]; bx(k, FS3, (-1.4, .1, .35), (.8, .34, .42)); [bx(k, ROPE, (x, .095, .35), (.04, .35, .44)) for x in (-1.6, -1.2)]
    [k.rod(HO2, (.15 + math.sin(a) * .5, 0, .25 + math.cos(a) * .42), (.15, 1.35, .25), .04, 5) for a in (.5, 2.6, 4.7)]; k.rod(ROPE, (.15, 1.3, .25), (.15, .5, .25), .012, 3); bx(k, FS, (.15, .22, .25), (.36, .28, .3)); hochkreuz(k, (1.35, 0, .4), 1.0, -.25, 0xc2bbab); [bx(k, SST, (x, 0, z), (.1, .05, .08), (0, x * 5, 0)) for x, z in ((1.05, .75), (1.7, .7), (1.2, .95))]; lt(k, (-.75, 0, .75), -1.3); lt(k, (1.75, 0, .75), -2.4, 0x7f8a50); axe(k, (-.35, 0, 1.0), .2, .35, .5, IRON); fahne25(k, (2.0, 0, 1.0), 1.5, .56, .4); k.mark('spots', (.4, 0, .95), PI)
def n25_harbor_0(k):                                                    # Hafen: Feldsteinkai, Speicher mit Staffelgiebeln, runder Leuchtturm, Birlinn am Steg
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, MOOR)
    see(k); feld(k, (0, -.45, -.25), 4.4, .67, 1.1, 0, .06, .03, (0, 1, 3)); bx(k, SST2, (0, .19, -.25), (4.32, .035, 1.02)); [steg(k, x, .7, .25, 2.7, (HOH, HO2), HO) for x in (-1.45, .45)]; stu(k, (1.5, -.45, .55), .5, 5, .1, .13, SST2); steinhaus(k, (-.7, 0, -1.8), 2.4, 1.05, 1.15, .78, 0, SCHI, HARL, 4, 1, kam=(-1,), tb=(0,)); tuer(k, (-.7, 0, -1.275), 0, .46, .62, T, True); [fen(k, (x, .38, -1.275), 0, .18, .3) for x in (-1.45, .05)]; gaube25(k, (-.7, 1.27, -1.35), .4)
    with k.at((1.45, 0, -1.5)):                                         # Leuchtturm
        rund25(k, (0, 0, 0), .5, .36, 1.85, 12, 1.05, HARL); lat(k, [(.43, .98), (.42, 1.16)], T, 12, cap=False); ringzinne(k, (0, 1.85, 0), .38, .12, 8); lat(k, [(.22, 1.87), (.22, 2.18)], GLOW, 8, m='g', cap=False); [k.rod(HO, (math.sin(a) * .24, 1.86, math.cos(a) * .24), (math.sin(a) * .24, 2.2, math.cos(a) * .24), .02, 4) for a in [i / 4 * TAU + .4 for i in range(4)]]; helm25(k, (0, 2.18, 0), .34, .42, 9); k.mark('fire', (0, 2.0, .2)); tuer(k, (0, 0, .47), 0, .26, .46); fen(k, (0, 1.3, .39), 0, .09, .2, True, 's')
    with k.at((-.5, -.42, 1.55)): birlinn25(k)
    liegend(k, (-.55, .22, -.5), 0, 3, .85); net(k, (.95, .22, -.45), .7, .5, .1); [fass25(k, (x, .22, z), .85) for x, z in ((1.75, -.45), (1.95, -.2))]; [korb(k, (x, .22, -.15), .9, 0x9fb0b8) for x in (.3, .6)]; [fahne25(k, (x, .2, .1), 1.65, .6, .44, 0, r) for x, r in ((-2.02, 1), (2.05, -1))]; lt(k, (.45, .22, .1), 0); lt(k, (-1.1, .22, -.1), .3, 0x7f8a50); k.mark('spots', (-.4, .2, .1), PI)
def birlinn25(k, L=1.8):
    """Kleines Klinkerboot am Steg mit hochgezogenen Steven und Tartansegel; Wasserlinie y .42"""
    n = 7; W = lambda t: .26 * (1 - abs(t) ** 2.4) + .015; Y = lambda t: .62 + .3 * abs(t) ** 3
    for i in range(n):
        t0, t1 = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; z0, z1 = t0 * L / 2, t1 * L / 2
        for e in (1, -1): E.zwei(k, [(e * W(t0) * .55, .3 + .16 * abs(t0) ** 3, z0), (e * W(t1) * .55, .3 + .16 * abs(t1) ** 3, z1), (e * W(t1) * .9, .3 + (Y(t1) - .3) * .55, z1), (e * W(t0) * .9, .3 + (Y(t0) - .3) * .55, z0)], 0x5a4030); E.zwei(k, [(e * W(t0) * .9, .3 + (Y(t0) - .3) * .55, z0), (e * W(t1) * .9, .3 + (Y(t1) - .3) * .55, z1), (e * W(t1), Y(t1), z1), (e * W(t0), Y(t0), z0)], 0x7a5a40); k.beam(HOH, (e * W(t0), Y(t0), z0), (e * W(t1), Y(t1), z1), .03, .04, 0)
        E.ori(k, [(-W(t0) * .85, .5, z0), (W(t0) * .85, .5, z0), (W(t1) * .85, .5, z1), (-W(t1) * .85, .5, z1)], HO2)
    [k.tube(HO, [(0, .45, e * L * .48), (0, .92, e * L * .5), (0, 1.12, e * L * .47)], [.035, .03, .02], 4) for e in (1, -1)]; k.rod(HO, (0, .5, .05), (0, 1.75, .05), .028, 5); k.rod(HO, (-.42, 1.62, .08), (.42, 1.62, .08), .02, 4); karo(k, ((-.36, .86, .16), (.36, .86, .16), (.4, 1.6, .1), (-.4, 1.6, .1)), 3, 3, .008)
# ====================================================================== Mauern und Tor
def n25_walls_c(k):
    k.ao = .6; k.aos = .5; rund25(k, (0, 0, 0), .39, .35, 1.06, 9, 1.35, deck=True); lat(k, [(.35, 1.02), (.38, 1.08), (.38, 1.2), (.27, 1.2), (.27, 1.08)], FS, 9, cap=False)
    for i in range(6): a = (i + .5) / 6 * TAU; bx(k, mix(FS, FS3, k.R()), (math.sin(a) * .325, 1.19, math.cos(a) * .325), (.19, .13, .11), (0, a, 0), ohne=(0, 1)); bx(k, SST, (math.sin(a) * .325, 1.32, math.cos(a) * .325), (.21, .03, .13), (0, a, 0))
    k.rod(HO, (.2, 1.06, 0), (.2, 1.75, 0), .018, 4); k.add([(.2, 1.73, 0), (.46, 1.64, 0), (.2, 1.53, 0)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def n25_walls_a(k):
    k.ao = .6; k.aos = .35; w = .76
    with k.at((.375, 0, 0)):
        stumpf(k, FUGE, (0, 0, 0), w, .54, w, .47, .69)
        for e in (0, PI):
            with k.at((0, 0, 0), e):
                for j, X in enumerate(((-.38, -.08, .16, .38), (-.38, -.2, .12, .38), (-.38, .02, .38), (-.38, -.14, .14, .38))):
                    for a, b in zip(X, X[1:]): y0, y1 = .69 * j / 4, .69 * (j + 1) / 4; z = lambda y: .27 - .035 * y / .69 + .01; q = lambda: k.R(.006, .02); k.add([(a + q(), y0 + q(), z(y0)), (b - q(), y0 + q(), z(y0)), (b - q(), y1 - q(), z(y1)), (a + q(), y1 - q(), z(y1))], [(0, 1, 2, 3)], mix(k.pick((FS, FS2, FS3)), FS4, k.R(0, .3)), jit=.05)
        for i in range(5): bx(k, mix(FS2, FS3, k.R()), (-.3 + i * .15, .68, 0), (k.R(.09, .125), k.R(.16, .25), .4), (0, 0, k.R(-.14, .14)), ohne=(0,))
def n25_gates(k):                                                       # Stadttor: zwei runde Feldsteintürme mit Kegelhelm, Bogen, Kapphaus mit Staffelgiebeln, eisenbeschlagene Flügel
    bod(k, 4.4, 1.5, MOOR, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 1.95, 0, 0)): feld(k, (0, 0, 0), .6, .69, .54, 0, .02, .035, (0, 2)); [bx(k, mix(FS2, FS3, k.R()), (-.22 + i * .15, .68, 0), (.11, k.R(.16, .25), .4), (0, 0, k.R(-.14, .14)), ohne=(0,)) for i in range(4)]
        rund25(k, (s * 1.27, 0, 0), .47, .44, 1.85, 14, 1.05); feld(k, (s * .95, 0, 0), .3, 1.62, 1.04, 0, .03, .0, (0, 2, 1 if s < 0 else 3)); ringzinne(k, (s * 1.27, 1.85, 0), .45, .22, 9); rund25(k, (s * 1.27, 1.85, 0), .3, .3, .34, 9, 1.2, HARL3, False); helm25(k, (s * 1.27, 2.17, 0), .42, .74, 10)
        for e in (1, -1): behang(k, (s * 1.27, 1.55, e * .455), .28, .8, 0 if e > 0 else PI, 1, 3)
    bogen25(k, -.8, .8, 1.0, .34, -.52, .52, ob=1.62, n=10); bx(k, SST, (0, 1.62, 0), (1.72, .07, 1.12)); [knoten(k, (0, 1.49, e * .535), .11, 0 if e > 0 else PI, GOLD, 15, .26) for e in (1, -1)]
    putz(k, (0, 1.69, 0), 1.5, .5, .8, 0, HARL3, 0, 0); [fen(k, (x, 1.82, e * .4), 0 if e > 0 else PI, .15, .22) for x in (-.4, 0, .4) for e in (1, -1)]; sattel(k, (0, 2.19, 0), 1.2, .8, .62, SCHI, .05); [staffel(k, (e * .67, 2.19, 0), .8, .62, 0, .16, 4, HARL3, False) for e in (1, -1)]; kamin(k, (.67, 2.72, 0), .26, .18, .24, False)
    with k.part('door', (0, 0, 0)): [bx(k, mix(HO2, HO, k.R()), (-.66 + i * .19, .04, 0), (.18, 1.16, .07)) for i in range(8)]; [bx(k, IRON, (0, y, 0), (1.52, .05, .09)) for y in (.2, .6, 1.0)]; [bx(k, T, (e * .38, .7, 0), (.3, .24, .085)) for e in (1, -1)]; [perle(k, 0x8a9098, (x, y, e * .05), .024) for x in (-.62, -.38, -.14, .14, .38, .62) for y in (.4, .85) for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_25|fhome_25_\d(_[bc])?|uniq_25|n25_\w+)$', n)}
