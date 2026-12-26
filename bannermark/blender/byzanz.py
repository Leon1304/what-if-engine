# Volk 26 Byzantiner (9.–12. Jahrhundert), frei nach der Geschichte: gestreiftes Mauerwerk aus hellem Kalkstein und rotem Backstein, Rundbogenfenster in Gruppen mit Ziegelbögen,
# flache Bleikuppeln auf durchfensterten Tambouren, Halbkuppeln und Tonnen, rote Mönch-Nonnen-Dächer, Säulen aus grünem und purpurnem Marmor, Goldmosaik mit Rauten und Ranken, Zypressen, Ölbäume, Weinlauben, Pfauenbrunnen.
# Mauern, Tor und Türme nach der Landmauer der Hauptstadt (hohe eckige Türme, Zinnen, Goldenes Tor). Volksbau: Kuppelkirche mit Fensterkranz, zwei Halbkuppeln, gestuften Strebepfeilern und Vorhof.
# Haupthallen, Wohnhäuser (je Stufe drei Varianten), Volksbau, alle Bauten, Mauern, Tor. Keine Minarette, keine Spitzbögen (das sind die Osmanen in east.py), keine Tempelgiebel (Römer in empires.py).
from imm import *
from schlank import kiste
import east as E, empires as R
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
KS, KS2, KS3 = 0xeadfc4, 0xd8c9a6, 0xb9a988                                                     # Kalkstein
ZI, ZI2, ZI3 = 0xb9583c, 0x9d4730, 0xcf7450                                                     # Backstein
BLEI, BLEI2, BLEI3 = 0x7d898c, 0x98a4a5, 0xb6c0bf                                               # Bleideckung
MA, MA2, GRM, PUM = 0xf1ece0, 0xdcd5c5, 0x4f8f74, 0x7d3f5c                                      # Marmor weiß, grau, grün, purpurn
GOM, GOM2, PURP, BL26, SMAR = 0xe3b23e, 0xf3d274, 0x6f2a54, 0x355f96, 0x2f8a66                  # Mosaikgold, Purpur, Blau, Smaragd
HO, HO2, HO3, DUNK, HAUT, ERD = 0x6f4a30, 0x8f6540, 0xb98d5e, 0x2a201b, 0xdba77c, 0xb7a37c
ROTD = (0xb85535, 0xd0714a, 0x8f3f28)                                                           # Dachziegel: Nonne, Mönch, First
LAND = dict(stein=0xd3c4a2, steil=0xb8a47f, ziegel=ZI2, lag=.36, ant=.17, bl=.23)               # ländliches Bruchsteinmauerwerk
GL = E.GL
# ====================================================================== Mauerwerk, Bögen, Fenster
def mw(k, p, w, h, d, ry=0, lag=.21, ant=.38, seiten=(0, 1, 2, 3), fein=(0,), bl=.36, stein=KS, steil=KS2, ziegel=ZI, oben=True, sockel=True):
    """Gestreifter Mauerkörper: Quaderlagen und Ziegelbänder; fein = Seiten mit einzelnen Quadern (0 vorn, 1 rechts, 2 hinten, 3 links)"""
    n = max(1, round(h / lag)); u = h / n
    with k.at(p, ry):
        for q in seiten:
            W, D = (w, d) if q % 2 == 0 else (d, w); m = max(1, round(W / bl)) if q in fein else 1
            with k.at((0, 0, 0), q * PI / 2):
                for i in range(n):
                    o = .5 if i % 2 and m > 1 else 0; X = [-W / 2] + [-W / 2 + W * (j + 1 - o) / m for j in range(m - (0 if o else 1))] + [W / 2]
                    for a, b in zip(X, X[1:]): qd(k, mix(stein, steil, k.R()), ((a + b) / 2, u * i, D / 2), (b - a, u * (1 - ant)))
                    qd(k, ziegel, (0, u * (i + 1 - ant), D / 2), (W, u * ant))
        oben and qz(k, stein, (0, h, 0), (w, d)); sockel and bx(k, KS3, (0, 0, 0), (w + .07, min(.1, h * .15), d + .07))
def qz(k, c, p, d): x, y, z = p; w, l = d[0] / 2, d[1] / 2; k.add([(x - w, y, z + l), (x + w, y, z + l), (x + w, y, z - l), (x - w, y, z - l)], [(0, 1, 2, 3)], c, mt(c), jit=.03)
def gesims(k, p, w, d, c=KS, tb=False):
    """Traufgesims: Ziegelkante oder Farbband, darüber heller Stein"""
    x, y, z = p; bx(k, T if tb else ZI2, (x, y - .075, z), (w + .035, .08, d + .035)); bx(k, c, (x, y, z), (w + .1, .05, d + .1))
def bog(k, x, y, z, w, h, c=DUNK, m=None, rahm=True, t=.055, seg=6, r1=ZI, r2=KS, fuss=True):
    """Rundbogenfläche mit Keilsteinen im Wechsel aus Ziegel und Kalkstein; (x, y) = Mitte unten, Blick +z"""
    r = w / 2; ys = y + h - r; A = [(x + math.cos(i / seg * PI) * r, ys + math.sin(i / seg * PI) * r) for i in range(seg + 1)]; k.add([(x - r, y, z), (x + r, y, z)] + [(a, b, z) for a, b in A], [tuple(range(seg + 3))], c, m or mt(c), jit=.02)
    if rahm:
        q = 1 + t / r; O = [(x + (a - x) * q, ys + (b - ys) * q) for a, b in A]; e = z + .006
        for i in range(seg): cc = r1 if i % 2 == 0 or not r2 else r2; k.add([(*A[i], e), (*O[i], e), (*O[i + 1], e), (*A[i + 1], e)], [(0, 1, 2, 3)], cc, mt(cc), jit=.03)
        fuss and h > r and [qd(k, KS, (x + s * (r + t / 2), y, e), (t, h - r)) for s in (1, -1)]
def fg(k, p, n=2, w=.14, h=.32, ry=0, licht=True, feld=KS, seg=4):
    """Fenstergruppe unter einem großen Ziegelbogen: n schmale Rundbögen mit Marmorsäulchen, das mittlere höher; p = Mitte unten"""
    with k.at(p, ry):
        g = .04; W = n * w + (n - 1) * g
        if n > 1: bog(k, 0, 0, .008, W + .07, h + W * .42, feld, seg=6, t=.06); qd(k, KS, (0, -.05, .012), (W + .2, .05))
        for i in range(n): x = -W / 2 + w / 2 + i * (w + g); bog(k, x, .015, .018, w, h * (1.14 if n == 3 and i == 1 else 1.), GL if licht else DUNK, 'g' if licht else 'v', n == 1, .05, seg)
        [qd(k, GRM if n == 2 else PUM, (-W / 2 + (w + g) * i - g / 2, .015, .024), (g * .9, h * .8)) for i in range(1, n)]; n > 2 and qd(k, GOM, (0, h * 1.18 + .03, .02), (.05, .05))
def tuer(k, p, w=.32, h=.62, ry=0, c=HO, tuch_=False, gold=False):
    """Bogentür mit Marmorrahmen, Bronzenägeln und Schwelle; tuch_ = Vorhang in Spielerfarbe"""
    with k.at(p, ry):
        bog(k, 0, 0, .012, w + .08, h + .05, MA, seg=6, t=.07); bog(k, 0, 0, .02, w, h, c if not tuch_ else DUNK, None, False)
        if tuch_: [E.zwei(k, [(s * w * .5, h * .12, .03), (s * w * .3, h * .16, .045), (s * w * .24, h * .45, .05), (s * w * .06, h * .78, .03), (s * w * .5, h * .78, .03)], T) for s in (1, -1)]
        else: qd(k, tint(c, .55), (0, 0, .025), (.016, h * .97)); [k.ball(GOM, (x * w, h * y, .026), .015, 0) for x in (-.3, .3) for y in (.22, .5)] if gold else [qd(k, tint(c, .7), (0, h * y, .026), (w * .96, .025)) for y in (.2, .55)]
        bx(k, KS, (0, 0, .09), (w + .2, .05, .18))
def mosaik(k, p, w, h, ry=0, rund=True, gr=GOM):
    """Goldmosaik: Bogenfeld mit Rauten in Spielerfarbe, Blau und Smaragd, Ranken außen"""
    with k.at(p, ry):
        bog(k, 0, 0, .012, w, h, gr, seg=8, t=.05, r1=BL26, r2=GOM2) if rund else (qd(k, BL26, (0, -.03, .008), (w + .06, h + .06)), qd(k, gr, (0, 0, .012), (w, h)))
        q = min(w, h) * .3; cy = h * (.45 if rund else .5); raute(k, (0, cy, .02), q, T); raute(k, (0, cy, .026), q * .5, GOM2); [raute(k, (s * (q + w * .12), cy * .72, .02), q * .36, c) for s, c in ((1, SMAR), (-1, SMAR))]
def raute(k, p, r, c, s=1.): x, y, z = p; k.add([(x - r * s, y, z), (x, y - r, z), (x + r * s, y, z), (x, y + r, z)], [(0, 1, 2, 3)], c, mt(c), jit=.02)
def fries(k, w, z, y, h=.12, c=T, c2=GOM, n=None):
    """Schmuckband vorn: Rauten auf Spielerfarbe"""
    qd(k, c, (0, y, z + .008), (w, h)); n = n or max(2, round(w / (h * 1.9))); [raute(k, (-w / 2 + w * (i + .5) / n, y + h / 2, z + .014), h * .38, c2 if i % 2 == 0 else MA, 1.3) for i in range(n)]
def adler26(k, p, s=.2, ry=0, c=GOM):
    """Vereinfachter Doppeladler als flache Scheibe: Raute als Leib, zwei Schwingen, zwei Köpfe, gegabelter Schwanz"""
    with k.at(p, ry, s):
        F = [[(0, .5, 0), (-.24, .1, 0), (0, -.35, 0), (.24, .1, 0)], [(0, -.2, 0), (-.28, -.75, 0), (0, -.55, 0), (.28, -.75, 0)]]
        for e in (1, -1): F += [[(e * .16, .3, 0), (e * .5, .75, 0), (e * .95, .6, 0), (e * .78, .22, 0), (e * .82, -.12, 0), (e * .5, -.05, 0), (e * .42, -.32, 0), (e * .14, -.06, 0)], [(e * .02, .4, 0), (e * .1, .82, 0), (e * .28, .92, 0), (e * .46, .74, 0), (e * .24, .72, 0), (e * .2, .42, 0)]]
        for q in F: E.ori(k, q, c, (0, 0, 1))
# ====================================================================== Dächer, Kuppeln
def dfl(k, A, B, C, D, S=ROTD, cw=.15, rows=2, band=(), bw=.05):
    """Mönch-Nonnen-Fläche als gewellte Bahnen: A, B Traufe links und rechts, C, D oben rechts und links (von außen gesehen); band = Lagen (0…1) mit Bahnen in Spielerfarbe"""
    a, b, e, d = V3(A), V3(B), V3(C), V3(D); X = b - a; W = X.length; X /= W; Y = (d + e) / 2 - (a + b) / 2; Y -= X * Y.dot(X); H = Y.length; Y /= H; N = X.cross(Y); xl, xr = (d - a).dot(X), (e - a).dot(X)
    cut = lambda x: max(0., min(1., x / xl if xl > .01 else 1., (W - x) / (W - xr) if W - xr > .01 else 1.)); f = lambda x, t, o: tuple(a + X * x + Y * (H * t) + N * o); n = max(2, round(W / cw)); k.add([tuple(a), tuple(b), tuple(e), tuple(d)] if xr - xl > .01 else [tuple(a), tuple(b), tuple(e)], [(3, 2, 1, 0) if xr - xl > .01 else (2, 1, 0)], tint(S[2], .7), jit=0)
    for i in range(n):
        x0, x1 = W * i / n, W * (i + 1) / n; xm = (x0 + x1) / 2; eig = any(abs((i + .5) / n - u) < max(bw, .55 / n) for u in band); s = k.R(-.06, .06)
        for xa, oa, xb, ob, he in ((x0, .008, xm, .05, 0), (xm, .05, x1, .008, 1)):
            ca, cb = cut(xa), cut(xb)
            for r in range(rows):
                P = [f(xa, min(r / rows, ca), oa), f(xb, min(r / rows, cb), ob), f(xb, min((r + 1) / rows, cb), ob - .012), f(xa, min((r + 1) / rows, ca), oa - .004)]; Q = [q for j, q in enumerate(P) if j == 0 or math.dist(q, P[j - 1]) > .004]; Q = Q[:-1] if math.dist(Q[0], Q[-1]) < .004 else Q
                if len(Q) < 3 or (min(r / rows, ca) == ca and min(r / rows, cb) == cb): continue
                c = T if eig else tint(mix(S[0], S[1], .85 if he == 0 else .25), 1 + s + .05 * r); k.add(Q, [tuple(range(len(Q)))], c, 't' if eig else 'v', jit=.02)
def dach(k, p, w, d, h, over=.14, ry=0, gi=0., S=ROTD, band=(), rows=2, cw=.15, giebel=True, first=True):
    """Rotes Ziegeldach, First entlang x; gi 0 Satteldach mit gestreiftem Giebel, 1 Walmdach; p = Mitte auf Traufhöhe"""
    B = d / 2 + over; A = w / 2 + (over if gi else .08); y0 = -h * over / (d / 2); L = max(.0, A - B * .9) if gi else A
    with k.at(p, ry), k.at((0, .078, 0)):
        for s in (1, -1): dfl(k, (-s * A, y0, s * B), (s * A, y0, s * B), (s * L, h, 0), (-s * L, h, 0), S, cw, rows if s > 0 else 1, band)
        if gi: [dfl(k, (s * A, y0, s * B), (s * A, y0, -s * B), (s * L, h, 0), (s * L, h, 0), S, cw, 1) for s in (1, -1)]; [k.rod(S[2], (sx * A, y0 + .02, sz * B), (sx * L, h + .02, 0), .035, 4) for sx in (1, -1) for sz in (1, -1)]
        elif giebel:
            for s in (1, -1):
                g = lambda t: d / 2 * (1 - t); t = (0, .3, .42, .72, .84, 1); [E.ori(k, [(s * w / 2, h * a, -g(a)), (s * w / 2, h * a, g(a)), (s * w / 2, h * b, g(b)), (s * w / 2, h * b, -g(b))][:4 if b < 1 else 3], (KS, ZI)[i % 2], (s, 0, 0)) for i, (a, b) in enumerate(zip(t, t[1:]))]
        first and L > .06 and k.rod(S[2], (-L - .02, h + .025, 0), (L + .02, h + .025, 0), .05, 5)
def pult(k, p, w, d, h, over=.12, ry=0, band=(), rows=1):
    """Pultdach, hinten um h höher; p = Mitte auf vorderer Traufhöhe"""
    with k.at(p, ry): y0 = -h * over / d; dfl(k, (-w / 2 - .05, y0 + .03, d / 2 + over), (w / 2 + .05, y0 + .03, d / 2 + over), (w / 2 + .05, h + .03, -d / 2), (-w / 2 - .05, h + .03, -d / 2), ROTD, .15, rows, band); [E.ori(k, [(s * w / 2, 0, d / 2), (s * w / 2, 0, -d / 2), (s * w / 2, h, -d / 2)], KS2, (s, 0, 0)) for s in (1, -1)]
def kup(k, p, r, h=None, tr=.0, fen=0, n=None, C=(BLEI, BLEI2), knauf=1., rows=4, tb=True, ph=None, fh=.62, gl=True):
    """Flache Kuppel mit Rippen auf gestreiftem Tambour, fen Rundbogenfenster im Kranz, gewelltes Gesims"""
    n = n or max(12, fen); h = h or r * .62; R1 = r * 1.01
    with k.at(p):
        if tr:
            lat(k, [(R1, 0), (R1, tr * .2), (R1, tr * .32), (R1, tr * .78), (R1, tr * .9), (R1, tr)], [KS, ZI, KS, ZI, KS], n, cap=False); a = R1 * math.cos(PI / n)
            for i in range(fen):
                with k.at((0, 0, 0), (i * (n // fen) + .5) * TAU / n): bog(k, 0, tr * .2, a + .012, min(TAU * r / n * .52, tr * .5), tr * fh, GL if gl else DUNK, 'g' if gl else 'v', True, .03, 4, ZI, None, False)
        tb and lat(k, [(r * 1.045, tr - .05), (r * 1.045, tr + .005)], T, n, cap=False); lat(k, [(r * 1.045, tr), (r * 1.09, tr + .035), (r * .97, tr + .05)], [KS, C[1]], n, cap=False)
        rev(k, [(r * math.cos(t), tr + .045 + h * math.sin(t)) for t in [i / rows * PI / 2 for i in range(rows)]] + [(0, tr + .045 + h)], C[0], n, C[1]); y = tr + .03 + h
        if knauf: k.cyl(GOM2, (0, y - .02, 0), .06 * knauf, .05 * knauf, 6, .7); k.rod(GOM, (0, y, 0), (0, y + .3 * knauf, 0), .016 * knauf, 4); [k.ball(GOM, (0, y + u * knauf, 0), q * knauf, 0) for u, q in ((.11, .055), (.24, .036))]
def halb(k, p, r, h, sz=.62, ry=0, wand_=0., fen=0, n=8, C=(BLEI, BLEI2), rows=3, lag=3):
    """Halbkuppel nach +z (um sz gestaucht) auf halbrunder Wand mit Fensterkranz; p = Mitte der Rückseite unten"""
    A = [-PI / 2 + PI * i / n for i in range(n + 1)]; g = lambda a, q, y: (math.sin(a) * r * q, y, math.cos(a) * r * q * sz)
    with k.at(p, ry):
        for i in range(n):
            a, b = A[i], A[i + 1]; m = (a + b) / 2; N = (math.sin(m), 0, math.cos(m) / sz)
            if wand_:
                for j in range(lag): y0, y1 = wand_ * j / lag, wand_ * (j + 1) / lag; ym = y0 + (y1 - y0) * .64; E.ori(k, [g(a, 1, y0), g(b, 1, y0), g(b, 1, ym), g(a, 1, ym)], mix(KS, KS2, k.R()), N); E.ori(k, [g(a, 1, ym), g(b, 1, ym), g(b, 1, y1), g(a, 1, y1)], ZI, N)
                if fen and i % max(1, n // fen) == (n // fen) // 2:
                    with k.at(tuple((u + v) / 2 for u, v in zip(g(a, 1, 0), g(b, 1, 0))), math.atan2(N[0], N[2])): L = math.dist(g(a, 1, 0), g(b, 1, 0)); bog(k, 0, wand_ * .3, .012, min(.2, L * .52), wand_ * .5, GL, 'g', True, .035, 4)
            E.ori(k, [g(a, 1, wand_ - .02), g(b, 1, wand_ - .02), g(b, 1.06, wand_ + .035), g(a, 1.06, wand_ + .035)], KS, N)
            for j in range(rows): t0, t1 = j / rows * PI / 2, (j + 1) / rows * PI / 2; q0, q1 = math.cos(t0) * (1.06 if j == 0 else 1), math.cos(t1); y0, y1 = wand_ + .035 + h * math.sin(t0), wand_ + .035 + h * math.sin(t1); E.ori(k, [g(a, q0, y0), g(b, q0, y0), g(b, q1, y1), g(a, q1, y1)][:4 if j < rows - 1 else 3], C[i % 2], (N[0], .8, N[2]))
def tonne(k, p, w, d, h=None, ry=0, n=6, C=(BLEI, BLEI2), stirn=True, fen=0, hinten=True):
    """Tonnengewölbe mit Bleidach, Achse z, vorn Bogenfeld mit Ziegelrand"""
    h = h or w / 2; A = [(-w / 2 * math.cos(i / n * PI), h * math.sin(i / n * PI)) for i in range(n + 1)]
    with k.at(p, ry):
        for i in range(n): (x0, y0), (x1, y1) = A[i], A[i + 1]; E.ori(k, [(x0 * 1.06, y0 * 1.06, d / 2 + .04), (x1 * 1.06, y1 * 1.06, d / 2 + .04), (x1 * 1.06, y1 * 1.06, -d / 2 - .04), (x0 * 1.06, y0 * 1.06, -d / 2 - .04)], C[i % 2], (x0 + x1, y0 + y1, 0))
        for e in (1, -1)[:1 + hinten]:
            k.add([(x, y, e * d / 2) for x, y in A], [tuple(range(n + 1))[::-1] if e > 0 else tuple(range(n + 1))], KS if stirn else C[0])
            for i in range(n): (x0, y0), (x1, y1) = A[i], A[i + 1]; E.ori(k, [(x0 * 1.06, y0 * 1.06, e * (d / 2 + .04)), (x1 * 1.06, y1 * 1.06, e * (d / 2 + .04)), (x1 * .84, y1 * .84, e * (d / 2 + .04)), (x0 * .84, y0 * .84, e * (d / 2 + .04))], ZI if i % 2 == 0 else KS, (0, 0, e))
        fen and fg(k, (0, h * .08, d / 2 + .01), fen, w * .15, h * .52, 0, True)
# ====================================================================== Säulen, Arkaden, ganze Baukörper
def sl(k, p, h, r=.05, c=GRM, n=6):
    """Marmorsäule mit heller Basis und Korbkapitell"""
    with k.at(p): lat(k, [(r * 1.6, 0), (r * 1.15, .055)], MA, n, cap=False); lat(k, [(r, .05), (r * .88, h - .13)], c, n, cap=False); lat(k, [(r * .9, h - .14), (r * 1.55, h - .035)], MA, n, cap=False); bx(k, MA2, (0, h - .04, 0), (r * 3.3, .045, r * 3.3), ohne=())
def ark(k, p, L, h, n, ry=0, t=.2, top=.14, tief=.0, C=(GRM, PUM), r=.045, gs=True, beid=False, innen=0x4a3a2e, vor=(), tb=False, enden=True):
    """Bogengang: Marmorsäulen, Rundbögen mit gestreiften Keilsteinen, Gesims; tief = dunkle Rückwand; vor = Felder mit Vorhang"""
    u = L / n; rr = u / 2 - .06; H = h + top; ys = h - rr; sg = 6
    with k.at(p, ry):
        [sl(k, (-L / 2 + u * i, 0, 0), ys, r, C[i % len(C)]) for i in range(0 if enden else 1, n + (1 if enden else 0))]
        for j in range(n):
            x = -L / 2 + u * (j + .5); A = [(x - math.cos(i / sg * PI) * rr, ys + math.sin(i / sg * PI) * rr) for i in range(sg + 1)]; Y = [x - u / 2] + [a for a, _ in A] + [x + u / 2]
            for e in (1, -1) if beid else (1,):
                z = e * t / 2; E.ori(k, [(x - u / 2, ys, z), (x - rr, ys, z), (x - rr, H, z), (x - u / 2, H, z)], KS, (0, 0, e)); E.ori(k, [(x + u / 2, ys, z), (x + rr, ys, z), (x + rr, H, z), (x + u / 2, H, z)], KS, (0, 0, e))
                for i in range(sg): (a, b), (c, d) = A[i], A[i + 1]; E.ori(k, [(a, b, z), (c, d, z), (c, H, z), (a, H, z)], mix(KS, KS2, .3), (0, 0, e)); q = 1 + .075 / rr; f = lambda s, v: (x + (s - x) * q, ys + (v - ys) * q, z + e * .008); E.ori(k, [(a, b, z + e * .008), (c, d, z + e * .008), f(c, d), f(a, b)], ZI if i % 2 == 0 else MA, (0, 0, e))
            for i in range(sg): (a, b), (c, d) = A[i], A[i + 1]; E.ori(k, [(a, b, t / 2), (c, d, t / 2), (c, d, -t / 2), (a, b, -t / 2)], KS3, (x - (a + c) / 2, ys - (b + d) / 2, 0))
            tief and qd(k, innen, (x, 0, -tief), (u, H - .02))
            if j in vor: [E.zwei(k, [(x + s * rr, .02, -.03), (x + s * rr * .62, .02, .0), (x + s * rr * .5, ys * .5, .02), (x + s * rr * .1, ys + rr * .4, -.02), (x + s * rr, ys + rr * .4, -.03)], T) for s in (1, -1)]
        if gs: gesims(k, (0, H, 0), L + .06, t, KS, tb)
def kreuz(k, p, s, h, r, ry=0, tr=.34, fen=8, ecken=True, C=(BLEI, BLEI2), tief=None, tor=True, apsis=True, mitte=3, tf=True):
    """Kreuzkuppelbau: gestreifter Würfel, zwei Tonnen im Kreuz, Tambour mit Kuppel, auf Wunsch vier Eckkuppeln und Apsis; s = Seitenlänge, h = Wandhöhe, r = Kuppelradius"""
    d = tief or s; a = s * .46; he = h * .74
    with k.at(p, ry):
        mw(k, (0, 0, 0), s, he, d, 0, .2, oben=False, fein=(0, 1, 3)); gesims(k, (0, he, 0), s, d, KS, True); bx(k, BLEI, (0, he + .05, 0), (s + .02, .035, d + .02))
        mw(k, (0, 0, 0), a, h, d + .09, 0, .2, seiten=(0, 2), oben=False, sockel=False); [bx(k, KS2, (e * (a / 2 - .03), 0, 0), (.06, h, d + .085)) for e in (1, -1)]; mw(k, (0, he, 0), s + .06, h - he, a, 0, .2, oben=False, sockel=False)
        tonne(k, (0, h, 0), a, d + .09, a * .46, 0, fen=2 if mitte and tf else 0); tonne(k, (0, h, 0), a, s + .06, a * .46, PI / 2); y = h + a * .3
        mw(k, (0, h, 0), r * 1.75, a * .42, r * 1.75, 0, .14, oben=False, sockel=False); bx(k, BLEI2, (0, h + a * .42, 0), (r * 2.0, .05, r * 2.0)); kup(k, (0, h + a * .42 + .04, 0), r, r * .72, tr, fen, max(12, fen), C)
        if ecken: [kup(k, (x * (s / 2 - (s - a) / 4), he + .08, z * (d / 2 - (d - a) / 4)), (s - a) * .19, None, .12, 0, 8, C, .5, 2, False) for x in (1, -1) for z in (1, -1)]
        z = d / 2 + .045; tor and tuer(k, (0, 0, z), a * .42, h * .44, 0, HO, False, True); mitte and fg(k, (0, h * .56, z), mitte, a * .15, h * .23); [fg(k, (e * (s / 2 - (s - a) / 4), he * .42, d / 2), 1, .13, he * .34) for e in (1, -1)]
        for e in (1, -1): fg(k, (e * (s / 2), he * .4, 0), 2, .14, he * .38, e * PI / 2)
        if apsis: halb(k, (0, 0, -d / 2 - .04), a * .46, a * .3, .8, PI, h * .66, 3, 6)
def haus(k, p, w, h, d, ry=0, tx=0., fx=(), rh=.4, gi=0., art=None, tw=.3, over=.15, stock=1, band=(.5,), fn=1, tuch_=False, seite=True, licht=True, tb=True, th=None):
    """Wohnbau: art None = Streifenmauerwerk, LAND = Bruchstein; stock 2 mit Gurtgesims und Fenstergruppen fn im Obergeschoss"""
    u = h / stock
    with k.at(p, ry):
        mw(k, (0, 0, 0), w, h, d, **{**dict(oben=False, fein=(0, 1, 3)), **(art or {})}); gesims(k, (0, h, 0), w, d, KS if not art else KS2, tb); stock > 1 and bx(k, KS, (0, u - .02, 0), (w + .06, .05, d + .06)); tx is not None and tuer(k, (tx, 0, d / 2), tw, th or min(.6, u * .76), 0, HO if not tuch_ else HO, tuch_)
        for i in range(stock): [fg(k, (x, u * i + u * .36, d / 2), fn if i or stock == 1 else 1, .13, u * .36, 0, licht or i == 0) for x in (fx if i == 0 else sorted({*fx, *([tx] if tx is not None else [])}))]; seite and [fg(k, (e * w / 2, u * i + u * .36, 0), 1, .13, u * .36, e * PI / 2, i == 0) for e in (1, -1)]
        rh and dach(k, (0, h + .03, 0), w, d, rh, over, 0, gi, band=band)
def turm(k, p, w, h, ry=0, zin=True, fen=True, lag=.21, d=None, tb=True, dach_=0., stw=2):
    """Eckiger Mauerturm der Landmauer: Streifen, Gurtgesims, Rundbogenfenster, Zinnen"""
    d = d or w
    with k.at(p, ry):
        mw(k, (0, 0, 0), w, h, d, 0, lag, fein=(0, 1, 3)); bx(k, KS, (0, h * .62, 0), (w + .05, .05, d + .05)); gesims(k, (0, h, 0), w, d, KS, tb)
        n = max(1, min(stw, int(w / .34)))
        for q in range(4 if fen else 0):
            W, D = (w, d) if q % 2 == 0 else (d, w)
            with k.at((0, 0, 0), q * PI / 2): [bog(k, (-(n - 1) / 2 + i) * W / (n + .4), h * .7, D / 2 + .008, .13, min(.3, h * .19), GL if q == 0 else DUNK, 'g' if q == 0 else 'v', True, .045, 4) for i in range(n)]
        if zin: zi(k, w + .06, d + .06, h + .05)
        if dach_: dach(k, (0, h + .05, 0), w, d, dach_, .1, 0, 1)
def zi(k, w, d, y, seiten='vhlr', h=.24, sp=.32, br=True, t=.1):
    """Zinnen: Brüstung, Kalksteinzinnen mit Ziegelkappe"""
    for e in seiten:
        W, D, a = {'v': (w, d, 0), 'h': (w, d, PI), 'l': (d, w, -PI / 2), 'r': (d, w, PI / 2)}[e]; n = max(1, round(W / sp))
        with k.at((0, y, 0), a), k.at((0, 0, D / 2 - t / 2)):
            br and bx(k, KS2, (0, 0, 0), (W, h * .36, t))
            for i in range(n): x = -W / 2 + W * (i + .5) / n if n > 1 else 0; b = W / n * .56; bx(k, mix(KS, KS2, k.R(0, .8)), (x, h * .36, 0), (b, h * .5, t), ohne=(0, 1)); bx(k, ZI, (x, h * .86, 0), (b + .02, h * .16, t + .02), ohne=())
def hofm(k, a, b, h=.5, t=.14, art=None, kappe=True):
    """Hofmauer mit Ziegelkappe"""
    L = math.dist(a, b)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])):
        mw(k, (0, 0, 0), L, h, t, **{**dict(lag=.18, fein=(), sockel=False, oben=not kappe), **(art or {}), **dict(fein=(0,) if art else ())})
        if kappe: w = t / 2 + .05; m = max(2, round(L / .2)); [E.ori(k, [(-L / 2 + L * i / m, h, g * w), (-L / 2 + L * (i + 1) / m, h, g * w), (-L / 2 + L * (i + 1) / m, h + .08, 0), (-L / 2 + L * i / m, h + .08, 0)], ROTD[i % 2], (0, 1, g)) for g in (1, -1) for i in range(m)]; [E.ori(k, [(-L / 2, h, g * w), (L / 2, h, g * w), (L / 2, h, 0), (-L / 2, h, 0)], ZI2, (0, -1, 0)) for g in (1, -1)]
def bogtor(k, p, w=.9, h=1.0, ry=0, t=.24, gold=False):
    """Freistehendes Bogentor mit Farbband und kleinem Ziegeldach"""
    with k.at(p, ry): [bx(k, KS3, (e * w / 2, 0, 0), (.26, .1, t + .06)) for e in (1, -1)]; ark(k, (0, 0, 0), w, h, 1, 0, t, .16, 0., (PUM, PUM), .055, True, True, tb=True); dach(k, (0, h + .21, 0), w + .16, t, .15, .09, 0, 0, giebel=False); gold and adler26(k, (0, h + .05, t / 2 + .02), .15)
def strebe(k, p, w, h, t, ry=0, st=3, dach_=True):
    """Gestufter Strebepfeiler: Rücken bei z = 0, fällt nach +z in Stufen ab"""
    with k.at(p, ry):
        for i in range(st): z = t * (st - i) / st; H0, H1 = h * i / st * .96, h * (i + 1) / st; mw(k, (0, H0 if i else 0, z / 2), w, H1 - (H0 if i else 0), z, 0, .19, seiten=(0, 1, 3), fein=(), oben=True, sockel=i == 0); E.ori(k, [(-w / 2 - .02, H1, z + .03), (w / 2 + .02, H1, z + .03), (w / 2 + .02, H1 + .1, max(0, z - t / st)), (-w / 2 - .02, H1 + .1, max(0, z - t / st))], BLEI2, (0, 1, .5)); [E.ori(k, [(e * w / 2, H1, z), (e * w / 2, H1, max(0, z - t / st)), (e * w / 2, H1 + .1, max(0, z - t / st))], KS2, (e, 0, 0)) for e in (1, -1)]
# ====================================================================== Hof und Garten
def flam(k, p, h=1.8, w=.62, l=.42, ry=0, r=1, art=0):
    """Feldzeichen der Themen: quadratisches Tuch mit Goldrand und drei wehenden Zungen; art 1 = Doppeladler statt Raute"""
    if p[0] > 1.05: r = -1
    with k.at(p, ry):
        k.rod(HO, (0, 0, 0), (0, h, 0), .027, 5, .8); k.cone(GOM, (0, h - .01, 0), .038, .13, 4); y = h - .07; q = w * .55; E.zwei(k, [(r * .02, y - l, 0), (r * (.02 + q), y - l * .98, .03), (r * (.02 + q), y - .02, .03), (r * .02, y, 0)], T)
        for i in range(3): y1 = y - .02 - l * .96 * i / 3; E.zwei(k, [(r * (.02 + q), y1 - l * .3, .03), (r * (.02 + q), y1, .03), (r * (.02 + w * 1.05), y1 - l * (.1 + .06 * i), -.03)], T if i != 1 else GOM)
        for e in (1, -1):
            with k.at((r * (.02 + q / 2), y - l / 2, .015 + e * .014), 0 if e > 0 else PI): adler26(k, (0, 0, 0), l * .4) if art else (raute(k, (0, 0, 0), l * .33, GOM), raute(k, (0, 0, .004), l * .17, PURP))
def behang(k, p, w=.32, h=.7, ry=0, art=0):
    """Hängende Bahn in Spielerfarbe mit Goldsaum und Zeichen"""
    with k.at(p, ry): k.rod(GOM, (-w / 2 - .04, 0, .02), (w / 2 + .04, 0, .02), .015, 4); E.zwei(k, [(-w / 2, -h, .03), (0, -h * 1.12, .035), (w / 2, -h, .03), (w / 2, 0, .02), (-w / 2, 0, .02)], T); qd(k, GOM, (0, -h * .96, .036), (w, .035)); qd(k, GOM, (0, -.05, .03), (w, .03)); adler26(k, (0, -h * .48, .034), w * .46) if art else (raute(k, (0, -h * .48, .034), w * .34, GOM), raute(k, (0, -h * .48, .038), w * .17, T))
def zyp(k, p, s=1.): x, y, z = p; k.rod(0x6a4a34, p, (x, y + .2 * s, z), .04 * s, 5); lat(k, [(.1, .12), (.19, .5), (.145, 1.0), (0, 1.55)], [0x3a6238, 0x46733f, 0x568548], 7, p, k.R(), s=s, jit=.08)
def ol(k, p, s=1.): R.oliv(k, p, s, 0x96a672)
def amp(k, p, s=1., c=0xc27a4a, rx=0): R.amph(k, p, s, c, None, rx)
def ampst(k, p, n=4, ry=0, s=1.):
    """Amphoren im Holzgestell"""
    with k.at(p, ry): w = n * .2 * s; [bx(k, HO2, (0, .16 * s, e * .1 * s), (w, .04, .035)) for e in (1, -1)]; [bx(k, HO, (e * w / 2, 0, 0), (.04, .24 * s, .26 * s)) for e in (1, -1)]; [amp(k, (-w / 2 + .2 * s * (i + .5), .02, 0), s, mix(0xc27a4a, 0xd9a06a, k.R())) for i in range(n)]
def pfau(k, p, s=1., ry=0, rad_=False):
    """Pfau: blauer Leib, Krönchen, Schleppe oder geschlagenes Rad"""
    with k.at(p, ry, s):
        [k.rod(0x9a7a4a, (e * .03, 0, 0), (e * .03, .1, 0), .01, 3) for e in (1, -1)]; k.blob(0x2f6fae, (0, .16, 0), (.06, .06, .1), 0, 0); k.rod(0x2f7fc0, (0, .17, .06), (0, .33, .1), .034, 5, .6); k.ball(0x2f7fc0, (0, .345, .11), .03, 0); k.cone(GOM, (0, .335, .135), .012, .04, 3, (PI / 2, 0, 0)); [k.rod(GOM, (0, .37, .1), (x, .43, .09), .005, 3) for x in (-.02, .02)]
        if rad_:
            n = 8; A = [-1.35 + 2.7 * i / n for i in range(n + 1)]
            for i in range(n): a, b = A[i], A[i + 1]; E.zwei(k, [(0, .16, -.05), (math.sin(a) * .34, .16 + math.cos(a) * .34, -.1), (math.sin(b) * .34, .16 + math.cos(b) * .34, -.1)], SMAR if i % 2 else 0x4aa87a); m = (a + b) / 2; raute(k, (math.sin(m) * .28, .16 + math.cos(m) * .28, -.075), .034, GOM); raute(k, (math.sin(m) * .28, .16 + math.cos(m) * .28, -.071), .017, 0x2f6fae)
        else: E.zwei(k, [(-.04, .19, -.06), (.04, .19, -.06), (.1, .05, -.42), (0, .03, -.5), (-.1, .05, -.42)], SMAR); [k.add([(x - .02, y, z), (x, y + .004, z + .025), (x + .02, y, z), (x, y - .002, z - .025)], [(0, 1, 2, 3)], GOM) for x, y, z in ((0, .13, -.24), (-.04, .085, -.36), (.045, .085, -.36), (0, .065, -.43))]
def brunnen26(k, p, s=1., pf=True):
    """Achteckiges Marmorbecken mit Schale, Pinienzapfen und zwei Pfauen"""
    with k.at(p, 0, s):
        lat(k, [(.5, 0), (.5, .06), (.44, .07), (.44, .2), (.48, .24), (.38, .24), (.36, .14)], [MA2, MA2, GRM, MA, MA, MA2], 8, ph=PI / 8, cap=0x4fa3bf); k.cyl(PUM, (0, .1, 0), .05, .3, 6); lat(k, [(.05, .38), (.2, .46), (.21, .49)], MA, 8, cap=0x7cc4d8); lat(k, [(.05, .48), (.075, .56), (.05, .66), (0, .72)], GOM, 6)
        if pf: [pfau(k, (e * .41, .24, .02), .72, -e * PI / 2 * .8) for e in (1, -1)]
def goldbaum(k, p, s=1.):
    """Der goldene Baum mit künstlichen Vögeln aus dem Thronsaal"""
    with k.at(p, 0, s):
        lat(k, [(.26, 0), (.24, .1), (.14, .16)], [MA, PUM], 8, cap=GOM); k.tube(GOM, [(0, .14, 0), (.03, .4, .02), (0, .68, 0)], [.045, .035, .025], 5)
        for i in range(7): a = i * TAU / 7 * 2; y = .4 + i * .05; q = (math.sin(a) * .26, y + .2, math.cos(a) * .26); k.rod(0xc9952e, (0, y, 0), q, .016, 4, .6); k.ball(GOM2 if i % 2 else GOM, q, (.12, .07, .12), 0, .1); i % 2 == 0 and (k.ball((T, SMAR, BL26, T)[i // 2], (q[0], q[1] + .1, q[2]), (.03, .035, .05), 0), k.cone(GOM, (q[0] * 1.05, q[1] + .12, q[2] * 1.05), .012, .04, 3))
        k.ball(GOM2, (0, .8, 0), (.14, .1, .14), 0, .1)
def lt(k, p, ry=0, c=T, s=1., hut=0):
    """Zierfigur in Tunika: hut 0 phrygische Kappe, 1 Schleier, 2 Haar, 3 Spitzhelm"""
    with k.at(p, ry, s):
        lat(k, [(.085, 0), (.083, .035), (.062, .2), (.072, .3), (.03, .355)], [GOM if c is not GOM else PURP, c, c, c], 6); [k.rod(c, (e * .068, .3, 0), (e * .085, .17, .055), .024, 4, m=mt(c)) for e in (1, -1)]; k.ball(HAUT, (0, .4, 0), .053, 0)
        hut == 0 and k.cone(ZI2 if c is T else T, (0, .42, .0), .055, .1, 5, (.5, 0, 0), m='v' if c is T else 't'); hut == 1 and lat(k, [(.075, .34), (.066, .42), (0, .475)], MA, 6); hut == 2 and k.ball(0x3a261a, (0, .425, -.012), (.052, .045, .05), 0, 0); hut == 3 and k.cone(0x9aa3a8, (0, .42, 0), .06, .12, 6)
def lanzen(k, p, ry=0, w=.8, n=5, schild_=True):
    """Waffenständer mit Lanzen, daran Tropfenschilde"""
    with k.at(p, ry): stand_(k, (0, 0, 0), 0, w, 'spear', n, HO2); schild_ and [tropf(k, (x, .05, .2), .2, .42, 0, -.18, i) for i, x in enumerate((-w * .25, w * .25))]
def tropf(k, p, w=.22, h=.45, ry=0, rx=0, art=0):
    """Tropfenschild mit Raute oder Streifen, p = Spitze unten"""
    with k.at(p, ry, 1, rx): O = [(0, 0), (w * .3, h * .3), (w * .5, h * .68), (w * .36, h * .92), (0, h), (-w * .36, h * .92), (-w * .5, h * .68), (-w * .3, h * .3)]; g = lambda q, z: [(x * q, h * .55 + (y - h * .55) * q, z) for x, y in O]; k.add(g(1.12, 0), [tuple(range(8)), tuple(range(8))[::-1]], GOM); k.add(g(1, .008) + [(0, h * .62, .05)], [(i, (i + 1) % 8, 8) for i in range(8)], T if art % 2 == 0 else MA, 't' if art % 2 == 0 else 'v'); raute(k, (0, h * .62, .052), w * .17, GOM if art % 2 == 0 else T)
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .5, 0), .035, 5); lat(k, [(.1, .26), (.14, .42), (.11, .55), (.05, .6)], [0xd2ae58, T, 0xc09c48], 7); k.rod(HO2, (-.27, .5, 0), (.27, .5, 0), .024, 4); k.ball(0xd2ae58, (0, .68, 0), .075, 0); k.cone(0x9aa3a8, (0, .72, 0), .085, .12, 6)
def feuerk(k, p, s=1.):
    """Eiserner Feuerkorb auf Marmorfuß"""
    with k.at(p, 0, s): lat(k, [(.13, 0), (.06, .08), (.05, .42)], MA2, 6, cap=False); lat(k, [(.06, .42), (.15, .56)], 0x6a5a3a, 7, cap=0x2a1d16); [k.cone(c, (x, .54, z), .055, .2, 4, m='g') for c, x, z in ((EMBER, .04, 0), (0xffb04a, -.04, .03), (EMBER, 0, -.05))]; k.mark('fire', (0, .6, 0))
def siphon(k, p, ry=0, s=1.):
    """Flüssiges Feuer: Kupferkessel über Glut mit Pumphebel, Bronzerohr mit Löwenmaul auf Karren"""
    with k.at(p, ry, s):
        bx(k, HO, (0, .16, 0), (.42, .07, .95)); [rad(k, (e * .27, .17, z), .17, 0, 0, HO, .05, HO2) for e in (1, -1) for z in (.28, -.28)]; bx(k, EMBER, (0, .23, -.2), (.22, .05, .22), m='g'); lat(k, [(.17, .27), (.2, .4), (.17, .55), (.08, .64)], [0xb8683a, 0xc97a48, 0xb8683a], 9, (0, 0, -.2), cap=0x7a4426); lat(k, [(.205, .4), (.205, .44)], T, 9, (0, 0, -.2), cap=False)
        k.rod(HO2, (-.2, .72, -.36), (.16, .7, -.16), .02, 4); k.rod(0x7a4426, (0, .62, -.24), (0, .72, -.24), .025, 5); k.tube(0xc98a3a, [(0, .5, -.05), (0, .56, .2), (0, .56, .58)], [.045, .05, .055], 6); loewenmaul(k, (0, .56, .62), .95); k.mark('smoke', (0, .8, -.2))
def loewenmaul(k, p, s=1., c=0xd9983e):
    """Bronzener Löwenkopf mit offenem Maul und Glut, Blick +z"""
    with k.at(p, 0, s): lat(k, [(.06, -.06), (.13, .0), (.1, .06)], [0xb8742e, c], 8, rx=PI / 2, cap=c); bx(k, c, (0, .0, .1), (.13, .05, .14), (-.1, 0, 0)); bx(k, tint(c, .8), (0, -.08, .08), (.11, .03, .12), (.3, 0, 0)); k.ball(0xff9a3a, (0, -.02, .1), (.04, .035, .06), 0, m='g'); [(k.ball(DUNK, (e * .045, .06, .12), .014, 0), k.cone(c, (e * .08, .07, .02), .03, .06, 4)) for e in (1, -1)]
def ross26(k, p, ry=0, c=0x8a5a34, s=.96, mane=0x2a1d16): nag(k, p, ry, c, s, True, mane, 'horse')
def bude(k, p, art=0, ry=0):
    """Marktstand mit gestreiftem Segel: 0 Seide, 1 Gewürze, 2 Glas und Gold, 3 Oliven und Brot"""
    with k.at(p, ry):
        [k.rod(HO2, (x, 0, z), (x, .87 if z > 0 else 1.02, z), .03, 5) for x in (-.55, .55) for z in (-.36, .36)]; awn(k, (0, 1.08, -.42), 1.3, .92, .2, 6, T, (MA, 0xe8c878, MA, 0xe8c878)[art]); bx(k, HO, (0, 0, .1), (1.1, .3, .42)); bx(k, HO3, (0, .3, .1), (1.16, .035, .48))
        if art == 0: [k.rod(c, (-.42 + i * .17, .39, -.08), (-.42 + i * .17, .39, .28), .05, 6, m=mt(c)) for i, c in enumerate((PURP, T, GOM, SMAR, 0xc8453a, T))]
        elif art == 1: [korb(k, (-.42 + i * .21, .32, .1 + .06 * (i % 2)), .8, c) for i, c in enumerate((0xd9862e, 0xa8382a, 0xe8c040, 0x6f8f4f, 0x8a5a34))]
        elif art == 2: [lat(k, [(.03, 0), (.06, .06), (.025, .12), (.035, .17)], c, 6, (-.4 + i * .2, .335, .12)) for i, c in enumerate((0x4fa3bf, GOM, SMAR, 0x4fa3bf, GOM2))]
        else: [korb(k, (x, .32, .08), .85, c) for x, c in ((-.38, 0x7f8f4a), (-.12, 0x3f3a44))]; [k.ball(0xd9a35a, (.15 + (i % 3) * .13, .37 + .06 * (i // 3), .1), (.07, .045, .055), 0) for i in range(5)]
def tisch(k, p, ry=0):
    with k.at(p, ry): bx(k, HO2, (0, .22, 0), (.5, .04, .34)); [bx(k, HO, (x, 0, 0), (.05, .22, .28)) for x in (-.19, .19)]; jug(k, (.1, .26, .03), .5, 0xc27a4a, GOM); k.cyl(GOM, (-.1, .26, .05), .035, .06, 6, 1.3)
def pfl26(k, p, w, d, y=.05):
    """Hofpflaster aus Marmorplatten mit Rauten aus Porphyr"""
    nx, nz = max(1, round(w / .5)), max(1, round(d / .5)); x0, _, z0 = p
    for i in range(nx):
        for j in range(nz): x, z = x0 - w / 2 + w * (i + .5) / nx, z0 - d / 2 + d * (j + .5) / nz; qz(k, mix(MA2, KS2, .8 * ((i + j) % 2)), (x, y + .012, z), (w / nx - .02, d / nz - .02)); (i + j) % 2 == 0 and k.add([(x - .12, y + .02, z), (x, y + .02, z + .12), (x + .12, y + .02, z), (x, y + .02, z - .12)], [(0, 1, 2, 3)], PUM if i % 2 else GRM)
def podest(k, p, w, d, h=.18, stufen=(0,), sw=.8, st=2):
    """Stufenpodest aus hellem Stein"""
    with k.at(p): bx(k, KS2, (0, 0, 0), (w, h - .04, d)); bx(k, KS, (0, h - .045, 0), (w + .06, .045, d + .06)); [stu(k, (x, 0, d / 2), sw, st, .13, h / st, MA2) for x in stufen]
def ofen26(k, p, ry=0, s=1.):
    """Kuppelofen zum Backen und Brennen"""
    with k.at(p, ry, s): lat(k, [(.38, 0), (.38, .2)], KS2, 10, cap=False); lat(k, [(.36, .2), (.33, .38), (.2, .52), (0, .57)], [ZI, ZI3, ZI], 10); bog(k, 0, .16, .385, .24, .24, DUNK, seg=4); k.ball(EMBER, (0, .22, .37), .06, 0, m='g'); k.cyl(ZI2, (0, .48, -.16), .07, .32, 6, .85); k.mark('fire', (0, .24, .4)); k.mark('smoke', (0, .86, -.16))
def balkon26(k, p, w=.9, t=.28, h=.42, ry=0, dach_=True):
    """Holzerker auf Balken mit Ziegeldach"""
    with k.at(p, ry): [k.beam(HO, (x, -.18, 0), (x, 0, t * .85), .05, .05, 0) for x in (-w * .4, w * .4)]; bx(k, HO2, (0, -.02, t / 2), (w, .05, t), ohne=()); bx(k, HO3, (0, .03, t - .02), (w, h * .42, .035)); [bx(k, HO3, (e * (w / 2 - .02), .03, t / 2), (.035, h * .42, t)) for e in (1, -1)]; [k.rod(HO, (x, .03, t - .03), (x, h + .06, t - .03), .022, 4) for x in (-w / 2 + .03, 0, w / 2 - .03)]; raute(k, (-w * .25, .03 + h * .21, t + .004), h * .15, T); raute(k, (w * .25, .03 + h * .21, t + .004), h * .15, T); dach_ and pult(k, (0, h + .04, t / 2), w, t, .13, .07)
# ====================================================================== Haupthallen
def hall_0_26(k):                                                       # Lager: Gutshof der Wehrbauern: Bruchsteinhaus mit Holzerker, Kapellchen mit Kuppel, Weinlaube, Ölbäume, Backofen
    bod(k, 5.85, 5.85, ERD); haus(k, (0, 0, -1.55), 3.2, 1.35, 1.35, 0, 0., (-1.1, 1.1), .62, 0, LAND, .36, .13, 2, (.12, .88), 2); balkon26(k, (0, .74, -.875), 1.0, .32, .4); haus(k, (-2.05, 0, .55), 1.5, .8, .9, PI / 2, 0, (-.45, .45), .4, 0, LAND, .26, .12)
    with k.at((1.95, 0, -.1)): mw(k, (0, 0, 0), .95, .8, .95, 0, **LAND); gesims(k, (0, .8, 0), .95, .95, KS2, True); bx(k, BLEI, (0, .85, 0), (.98, .03, .98)); kup(k, (0, .86, 0), .38, .26, .2, 8, 8, knauf=.7); tuer(k, (0, 0, .48), .26, .5); fg(k, (.48, .35, 0), 1, .12, .26, PI / 2)
    R.rebe(k, (1.85, 0, 1.6), 1.2, .95, .8); tisch(k, (1.8, 0, 1.6)); ofen26(k, (-1.0, 0, .05), .3, .9); ampst(k, (1.0, 0, -.55), 3, .0); ol(k, (-2.2, 0, 2.05), 1.0); zyp(k, (2.5, 0, -1.25), 1.0); [hofm(k, a, b, .4, .16, LAND) for a, b in (((-1.75, 2.45), (-.6, 2.45)), ((.6, 2.45), (2.55, 2.45)))]; bogtor(k, (0, 0, 2.45), 1.05, .95)
    [flam(k, (e * .85, 0, .55), 1.75) for e in (1, -1)]; lt(k, (-.35, 0, 1.0), .4); lt(k, (.4, 0, 1.4), -2.4, MA, 1, 1); k.mark('spots', (0, 0, 2.15), PI)
def hall_1_26(k):                                                       # Dorf: Sitz des Strategen: zweigeschossige Halle mit Bogengang, Seitenflügel, Kuppelsaal, Pfauenbrunnen, Hoftor
    bod(k, 5.85, 5.85, ERD); pfl26(k, (0, 0, .75), 2.0, 2.5); podest(k, (0, 0, -1.45), 5.0, 2.1, .16, (0,), 1.0)
    with k.at((0, .16, -1.6)): mw(k, (0, 0, 0), 4.6, 1.75, 1.3, 0, oben=False, fein=(0, 1, 3)); bx(k, KS, (0, .86, 0), (4.66, .05, 1.36)); gesims(k, (0, 1.75, 0), 4.6, 1.3, KS, True); [fg(k, (x, 1.05, .65), 2, .14, .34) for x in (-1.85, -1.1, 1.1, 1.85)]; [fg(k, (e * 2.3, 1.05, 0), 2, .14, .34, e * PI / 2) for e in (1, -1)]; [dach(k, (e * 1.5, 1.79, 0), 1.6, 1.3, .55, .16, 0, 1, band=(.5,)) for e in (1, -1)]
    with k.at((0, .16, -1.35)): mw(k, (0, 0, 0), 1.45, 2.05, 1.45, 0, oben=False); gesims(k, (0, 2.05, 0), 1.45, 1.45, KS, True); bx(k, BLEI, (0, 2.1, 0), (1.5, .04, 1.5)); kup(k, (0, 2.12, 0), .64, .42, .4, 12, 12); fg(k, (0, 1.12, .725), 3, .17, .42); mosaik(k, (0, .82, .74), .6, .2, 0, False)
    ark(k, (0, .16, -.45), 4.3, .72, 7, 0, .18, .1, .45, vor=(1, 5)); pult(k, (0, .94, -.62), 4.3, .5, .18, .12)
    for e in (1, -1): haus(k, (e * 2.2, 0, .85), 1.6, .85, .95, -e * PI / 2, 0, (-.5, .5), .4, 0, None, .28, .12, 1, (.5,)); hofm(k, (e * 2.6, 2.45), (e * .75, 2.45), .5); zyp(k, (e * 1.25, 0, 2.05), .85)
    bogtor(k, (0, 0, 2.45), 1.15, 1.1, 0, .28, True); brunnen26(k, (0, .05, .9), .95); ampst(k, (-1.35, 0, .2), 2, .4, .9); [flam(k, (e * .85, 0, -.02), 1.9, art=1) for e in (1, -1)]; lt(k, (-.55, .05, 1.75), .3); lt(k, (.75, .05, .3), -1., PURP, 1, 1); k.mark('spots', (0, 0, 2.75), PI)
def hall_2_26(k):                                                       # Stadt: Kaiserpalast: Achtecksaal mit Goldkuppel, zweigeschossige Loggien, Vorhalle mit Mosaik, Wandelgänge, goldener Baum, Pfauenbrunnen
    bod(k, 5.9, 5.9, ERD); pfl26(k, (0, 0, .95), 3.0, 2.6); podest(k, (0, 0, -1.4), 5.3, 2.6, .2, (0,), 1.4, 2); Z = -1.5
    with k.at((0, .2, Z)):                                              # Achteck
        n = 8; H = 2.05; [lat(k, [(1.12, H * i / n), (1.12, H * (i + .62) / n), (1.12, H * (i + 1) / n)], [mix(KS, KS2, k.R()), ZI], 8, ph=PI / 8, cap=False) for i in range(n)]; lat(k, [(1.15, H - .08), (1.15, H), (1.2, H + .05), (1.18, H + .07), (.86, H + .24)], [T, KS, KS, GOM], 8, ph=PI / 8, cap=False)
        for i in range(8):
            with k.at((0, 0, 0), i * PI / 4): z = 1.12 * math.cos(PI / 8); i in (0, 1, 7, 2, 6) and fg(k, (0, 1.38, z + .003), 2, .15, .38); a = PI / 8; lat(k, [(.085, 0), (.075, H)], MA if i % 2 else PUM, 5, (math.sin(a) * 1.13, 0, math.cos(a) * 1.13), cap=False)
        kup(k, (0, H + .2, 0), .84, .66, .42, 16, 16, (GOM, GOM2), 1.5, 5)
    for e in (1, -1):                                                   # Loggienflügel
        with k.at((e * 1.78, .2, Z)):
            mw(k, (0, 0, -.1), 1.55, 1.6, 1.1, 0, oben=False, fein=(1, 3)); qd(k, DUNK, (0, .04, .456), (1.4, .72)); ark(k, (0, 0, .6), 1.45, .7, 3, 0, .2, .1, 0, tb=True, vor=(1,)); bx(k, KS, (0, .84, .5), (1.6, .06, .5)); ark(k, (0, .9, .6), 1.45, .56, 4, 0, .18, .08, 0, (PUM, GRM), .035); qd(k, 0x5a3a2a, (0, .9, .458), (1.4, .6)); [fg(k, (e * .775, y, -.1), 2, .14, .34, e * PI / 2) for y in (.28, 1.05)]; bx(k, KS2, (0, 1.58, .04), (1.6, .05, 1.38)); dach(k, (0, 1.62, .03), 1.5, 1.24, .5, .14, 0, 1, band=(.5,))
        with k.at((e * 2.48, 0, .95)): ark(k, (0, 0, 0), 2.1, .74, 4, -e * PI / 2, .18, .1, .3, vor=(1,)); mw(k, (e * .33, 0, 0), .1, .95, 2.1, 0, seiten=(e % 4,), fein=()); pult(k, (e * .1, .88, 0), 2.1, .5, .2, .1, -e * PI / 2, (.2, .8))
        zyp(k, (e * 1.75, 0, 2.35), .85); flam(k, (e * .98, 0, 2.5), 2.1, .66, .46, art=1); sl(k, (e * .62, 0, 2.55), 1.35, .085, PUM, 8); pfau(k, (e * .62, 1.35, 2.55), 1.0, -e * .5, True)
    with k.at((0, .2, -.35)): ark(k, (0, 0, .3), 1.5, .84, 3, 0, .22, .1, .0, (PUM, GRM), .055, True, tb=True); bx(k, KS, (0, .94, -.05), (1.6, .06, .8)); tonne(k, (0, 1.05, -.02), 1.3, .76, .52); mosaik(k, (0, 1.07, .41), .86, .4); tuer(k, (0, 0, -.12), .44, .72, 0, 0xb8862e, False, True); [qd(k, KS2, (x, 0, -.11), (.42, .9)) for x in (-.5, .5)]
    brunnen26(k, (0, .05, 1.15), 1.0); goldbaum(k, (1.35, .05, .35), .95); goldbaum(k, (-1.35, .05, .35), .95); [lt(k, (x, .05, z), r, c, 1, h) for x, z, r, c, h in ((-.55, 1.95, .3, PURP, 1), (.7, 1.9, -.6, T, 0), (-1.1, 1.45, 1.2, T, 3))]; k.mark('spots', (0, 0, 2.9), PI)
# ====================================================================== Wohnhäuser
def fhome_26_0(k):                                                      # a: Bruchsteinhaus mit Ziegeldach, Ölbaum, Amphoren
    bod(k, 2.85, 2.85, ERD); haus(k, (.02, 0, -.65), 1.85, .78, 1.0, 0, -.1, (-.62, .48), .5, 0, LAND, .28, .15, 1, (.5,)); ol(k, (.95, 0, .6), .85); ampst(k, (-.95, 0, .15), 2, .0, .85); beet(k, (-.55, 0, .85), .9, .42, 4, 0, (0x7fae4a, 0x8f3f5a, 0x7fae4a), KS3); flam(k, (-1.2, 0, 1.1), 1.35, .5, .34)
def fhome_26_0_b(k):                                                    # b: Weiß gekalktes Tonnenhaus mit Weinlaube, Backofen, Ziege
    bod(k, 2.85, 2.85, ERD); [(bx(k, MA, (x, 0, -.72), (.84, .62, 1.05)), bx(k, KS3, (x, 0, -.72), (.88, .08, 1.1)), tonne(k, (x, .62, -.72), .84, 1.05, .36, 0, 6, (MA, MA2))) for x in (-.54, .34)]; tuer(k, (-.54, 0, -.195), .28, .54, 0, HO, True); fg(k, (.34, .22, -.195), 2, .13, .28); bx(k, T, (-.1, .56, -.72), (1.76, .06, 1.08)); R.rebe(k, (-.3, 0, .35), 1.3, .7, .7, 0, 4); ofen26(k, (1.1, 0, -.5), -.3, .78); amp(k, (.65, 0, .1), .9); amp(k, (.8, 0, .2), .75)
    nag(k, (.75, 0, .85), -.8, 0xe8e0d0, .5, False, 0xc9bca4, 'pony'); flam(k, (-1.2, 0, 1.1), 1.3, .5, .34)
def fhome_26_0_c(k):                                                    # c: Hanghaus: Steinsockel, Holzerker, Außentreppe
    bod(k, 2.85, 2.85, ERD); mw(k, (-.15, 0, -.7), 1.5, .62, .95, 0, **{**LAND, 'oben': False}); bx(k, HO2, (-.15, .6, -.65), (1.62, .06, 1.1)); bx(k, 0xe6d6b4, (-.15, .66, -.68), (1.5, .55, .95)); [bx(k, HO, (-.15 + x, .66, -.2), (.05, .55, .03)) for x in (-.73, -.25, .25, .73)]; bx(k, HO, (-.15, .92, -.2), (1.5, .04, .028)); tuer(k, (-.15, 0, -.225), .3, .5); [fg(k, (-.15 + x, .76, -.2), 1, .13, .26) for x in (-.48, .48)]; tuer(k, (.6, .66, -.95), .26, .46, PI / 2); dach(k, (-.15, 1.22, -.68), 1.6, 1.05, .42, .14, 0, 0, band=(.15, .85))
    [bx(k, KS2, (.78, 0, -1.02 + i * .19), (.36, .6 - i * .1, .2)) for i in range(6)]; [korb(k, (x, 0, .35), 1., c) for x, c in ((-.85, 0x7f8f4a), (-.6, 0x3f3a44))]; hofm(k, (-1.3, 1.15), (-.25, 1.15), .32, .14, LAND); ol(k, (1.0, 0, .85), .75); flam(k, (-1.2, 0, .7), 1.3, .5, .34)
def fhome_26_1(k):                                                      # a: Streifenhaus mit zwei Geschossen, Bogenfenstern und Erker
    bod(k, 2.9, 2.9, ERD); haus(k, (.13, 0, -.7), 2.1, 1.3, 1.05, 0, -.45, (.45,), .48, 0, None, .3, .16, 2, (.12, .88), 2); balkon26(k, (.58, .78, -.175), .75, .28, .42, 0, False); R.rebe(k, (.65, 0, .5), 1.0, .6, .62); tisch(k, (.65, 0, .5)); zyp(k, (-1.15, 0, .2), .8); amp(k, (-.05, 0, .0), .9); hofm(k, (-1.3, 1.2), (-.45, 1.2), .36); flam(k, (-1.2, 0, .85), 1.45, .52, .36)
def fhome_26_1_b(k):                                                    # b: Töpferhaus: Halle mit Ziegeldach, Kuppelofen, Amphorenreihe
    bod(k, 2.9, 2.9, ERD); haus(k, (-.1, 0, -.8), 1.7, .85, .95, 0, None, (), .45, 0, None, .3, .15, 1, (.5,)); [bog(k, x, 0, -.315, .4, .6, DUNK) for x in (-.62, -.07)]; fg(k, (.45, .3, -.325), 1, .15, .3); bx(k, HO2, (-.75, .0, -.2), (.4, .24, .16)); [jug(k, (-.87 + i * .13, .24, -.2), .6, ZI3, GOM) for i in range(3)]; ofen26(k, (.88, 0, .1), -.25, 1.05); ampst(k, (-.7, 0, .55), 5, 0, .95); k.cyl(HO, (.05, 0, .35), .12, .2, 7); k.cyl(KS2, (.05, .2, .35), .16, .03, 9); lat(k, [(.05, 0), (.09, .06), (.05, .13)], ZI3, 7, (.05, .23, .35)); lt(k, (.05, 0, .62), PI, T, .9, 2); flam(k, (-1.2, 0, 1.15), 1.4, .5, .36)
def fhome_26_1_c(k):                                                    # c: Haus mit Bogengang unten und Fenstergalerie, Zisterne
    bod(k, 2.9, 2.9, ERD)
    with k.at((0.13, 0, 0)): mw(k, (0, 0, -.9), 2.05, 1.2, .8, 0, oben=False, fein=(1, 3)); qd(k, DUNK, (0, .02, -.496), (1.9, .58)); ark(k, (0, 0, -.35), 1.95, .56, 4, 0, .16, .08, vor=(0,)); bx(k, KS, (0, .66, -.42), (2.09, .05, .3)); mw(k, (0, .7, -.4), 2.05, .5, .24, 0, oben=False, sockel=False, seiten=(0, 1, 3)); [fg(k, (x, .8, -.28), 2, .13, .24) for x in (-.65, .0, .65)]; gesims(k, (0, 1.2, -.78), 2.05, 1.02, KS, True); dach(k, (0, 1.24, -.78), 2.0, 1.0, .46, .14, 0, 1, band=(.3, .7))
    lat(k, [(.3, 0), (.3, .22), (.23, .22), (.22, .14)], [KS2, MA, KS3], 8, (.75, 0, .55), cap=0x4fa3bf); zyp(k, (-1.1, 0, .35), .8); amp(k, (.35, 0, .4), .8); beet(k, (-.35, 0, .95), .9, .38, 4, 0, (0xd34a7a, 0x7fae4a, 0xf2b705), KS3); flam(k, (1.2, 0, 1.1), 1.45, .5, .36)
def fhome_26_2(k):                                                      # a: Stadthaus mit Kuppelsaal, Bogenhof und Marmorbecken
    bod(k, 2.95, 2.95, ERD)
    with k.at((0.13, 0, 0)): haus(k, (0, 0, -.95), 2.22, 1.25, .8, 0, None, (-.78, .78), .4, 1, None, .3, .09, 2, (), 2); mw(k, (0, 0, -.8), .95, 1.55, .95, 0, oben=False); gesims(k, (0, 1.55, -.8), .95, .95, KS, True); bx(k, BLEI, (0, 1.6, -.8), (1.0, .03, 1.0)); kup(k, (0, 1.61, -.8), .42, .3, .24, 8, 12, knauf=.8); tuer(k, (0, 0, -.325), .32, .6, 0, HO, False, True); mosaik(k, (0, .76, -.32), .5, .22, 0, False); fg(k, (0, 1.06, -.325), 3, .12, .26)
    for e in (1, -1): ark(k, (e * 1.05, 0, .3), 1.1, .6, 2, -e * PI / 2, .16, .1, .22); mw(k, (e * 1.32, 0, .3), .08, .84, 1.14, 0, fein=(), sockel=False); pult(k, (e * 1.18, .74, .3), 1.15, .38, .14, .08, -e * PI / 2, (.5,)); zyp(k, (e * .62, 0, 1.15), .62)
    lat(k, [(.3, 0), (.3, .16), (.24, .16), (.22, .1)], MA, 8, (0, 0, .4), PI / 8, cap=0x4fa3bf); pfau(k, (.2, 0, .85), .8, -.6); flam(k, (-1.25, 0, 1.15), 1.6, .52, .38)
def fhome_26_2_b(k):                                                    # b: Kaufmannshaus: drei Geschosse, Läden, Erker, Walmdach
    bod(k, 2.95, 2.95, ERD)
    with k.at((0.12, 0, 0)): mw(k, (0, 0, -.7), 2.02, 1.95, 1.15, 0, oben=False, fein=(0, 1, 3)); [bx(k, KS, (0, y, -.7), (2.07, .05, 1.2)) for y in (.7, 1.32)]; [bog(k, x, 0, -.115, .44, .6, DUNK, t=.06) for x in (-.68, .0, .68)]; [fg(k, (x, .84, -.125), 2, .13, .28) for x in (-.7, .7)]; [fg(k, (x, 1.45, -.125), 3, .11, .26) for x in (-.62, .62)]; [fg(k, (e * 1.01, y, -.7), 2, .13, .28, e * PI / 2) for e in (1, -1) for y in (.84, 1.45)]; balkon26(k, (0, .85, -.125), .7, .28, .44); gesims(k, (0, 1.95, -.7), 2.02, 1.15, KS, True); dach(k, (0, 1.99, -.7), 2.02, 1.15, .46, .13, 0, 1, band=(.5,))
    [awn(k, (x, .66, -.08), .56, .36, .12, 4, T, MA) for x in (-.7, .7)]; bx(k, HO2, (-.7, 0, .18), (.56, .24, .22)); [k.rod(c, (-.88 + i * .12, .28, .08), (-.88 + i * .12, .28, .28), .04, 6, m=mt(c)) for i, c in enumerate((PURP, T, GOM, SMAR))]; bx(k, HO2, (.7, 0, .18), (.56, .24, .22)); [korb(k, (.55 + i * .16, .24, .18), .6, c) for i, c in enumerate((0xd9862e, 0xa8382a, 0xe8c040))]; [ballen(k, (x, 0, .75), .9, MA) for x in (.7, 1.0)]; behang(k, (0, 1.78, -.12), .24, .34); lt(k, (0, 0, .55), .2, PURP, .95, 0); flam(k, (-1.25, 0, 1.0), 1.65, .55, .4)
def fhome_26_2_c(k):                                                    # c: Villa mit Goldmosaik im Tonnengiebel, Apsis, Garten mit Laube
    bod(k, 2.95, 2.95, ERD)
    with k.at((0.17, 0, 0)): podest(k, (0, 0, -.8), 2.28, 1.25, .12, (0,), .7); mw(k, (0, .12, -.9), .95, 1.2, 1.0, 0, oben=False); tonne(k, (0, 1.34, -.9), .98, 1.02, .5); gesims(k, (0, 1.32, -.9), .95, 1.0, KS, True); mosaik(k, (0, 1.36, -.34), .7, .38); tuer(k, (0, .12, -.4), .34, .62, 0, 0xb8862e, False, True); fg(k, (0, .9, -.4), 2, .12, .2)
    for e in (1, -1): mw(k, (e * .77, .12, -.95), .72, .85, .85, 0, oben=False, fein=(0, e % 4)); fg(k, (e * .8, .42, -.525), 2, .13, .3); gesims(k, (e * .77, .97, -.95), .72, .85, KS); bx(k, BLEI, (e * .77, 1.02, -.95), (.76, .03, .9)); kup(k, (e * .79, 1.03, -.95), .32, .24, .13, 0, 10, knauf=.6); sl(k, (e * .33, .12, -.22), .55, .04, PUM if e > 0 else GRM)
    [hofm(k, (e * 1.32, 1.2), (e * .4, 1.2), .36) for e in (1, -1)]; R.rebe(k, (.85, 0, .55), .75, .7, .62); [beet(k, (-.85, 0, z), .75, .3, 4, 0, (0xd34a7a, 0x7fae4a, 0xf2b705), MA2) for z in (.3, .8)]; pfau(k, (.05, 0, .75), .85, .5, True); zyp(k, (-1.2, 0, -.2), .75); flam(k, (-1.22, 0, 1.05), 1.55, .5, .38)
# ====================================================================== Volksbau: Kuppelkirche der Heiligen Weisheit
def uniq_26(k):                                                         # Hauptkuppel mit 20 Fenstern, zwei Halbkuppeln, vier gestufte Strebetürme, Schildwand mit Fensterreihen, Narthex, Vorhof mit Arkaden
    bod(k, 4.45, 4.45, ERD, 22); pfl26(k, (0, 0, 1.62), 1.9, .95); Z = -.55; S = 2.15
    bx(k, KS3, (0, 0, Z), (3.75, .1, 3.05)); mw(k, (0, .1, Z), 3.6, .95, 2.75, 0, .2, oben=False, fein=(0, 1, 3)); gesims(k, (0, 1.05, Z), 3.6, 2.75, KS, True); bx(k, BLEI, (0, 1.1, Z), (3.6, .05, 2.75)); [fg(k, (e * 1.8, .4, Z + z), 2, .16, .36, e * PI / 2) for e in (1, -1) for z in (-.95, 0, .95)]
    mw(k, (0, 1.1, Z), S, 1.05, 1.95, 0, .19, oben=False, fein=(0, 1, 3)); gesims(k, (0, 2.15, Z), S, 1.95, KS, True); bx(k, BLEI, (0, 2.2, Z), (S + .04, .06, 2.0)); kup(k, (0, 2.24, Z), .94, .56, .36, 20, 20, knauf=1.5, rows=5)
    for e in (1, -1):                                                   # Schildwände seitlich, Strebetürme, Eckkuppeln
        with k.at((e * S / 2, 1.14, Z), e * PI / 2): bog(k, 0, 0, .02, 1.25, .92, KS, seg=10, t=.09); [bog(k, x, .1, .032, .13, .28, GL, 'g', False, seg=4) for x in (-.4, -.2, 0, .2, .4)]; [bog(k, x, .46, .032, .13, .26, GL, 'g', False, seg=4) for x in (-.2, 0, .2)]
        for q in (1, -1):
            strebe(k, (e * (S / 2 - .02), .1, Z + q * .78), .42, 1.96, .72, e * PI / 2, 3); mw(k, (e * (S / 2 - .1), 2.1, Z + q * .8), .4, .22, .4, 0, .11, oben=False, sockel=False); kup(k, (e * (S / 2 - .1), 2.32, Z + q * .8), .19, .13, 0, 0, 8, knauf=.5, rows=2, tb=False)
        kup(k, (e * 1.42, 1.13, Z + 1.05), .25, .17, .16, 0, 10, knauf=.55, rows=3, tb=False); kup(k, (e * 1.42, 1.13, Z - 1.05), .25, .17, .16, 0, 10, knauf=.55, rows=3, tb=False)
    halb(k, (0, 1.12, Z + .97), .92, .5, .5, 0, .5, 5, 10, lag=2); halb(k, (0, 1.12, Z - .97), .92, .5, .42, PI, .5, 5, 10, lag=2)
    with k.at((0, 0, .95)): mw(k, (0, 0, 0), 3.3, .8, .4, 0, .2, oben=False); gesims(k, (0, .8, 0), 3.3, .4, KS); pult(k, (0, .84, .02), 3.3, .38, .16, .06, 0, (.12, .5, .88)); [tuer(k, (x, 0, .2), .3 if x else .42, .52 if x else .62, 0, 0xb8862e, False, True) for x in (-.62, 0, .62)]; [fg(k, (x, .24, .2), 2, .13, .3) for x in (-1.25, 1.25)]; mosaik(k, (0, .98, .02), .62, .34)
    for e in (1, -1): ark(k, (e * 1.32, 0, 1.68), 1.0, .5, 3, -e * PI / 2, .16, .08, .24); mw(k, (e * 1.6, 0, 1.68), .08, .68, 1.05, 0, seiten=(0, e % 4), fein=()); pult(k, (e * 1.44, .62, 1.68), 1.05, .38, .14, .06, -e * PI / 2); zyp(k, (e * 1.95, 0, 1.65), .85); sl(k, (e * .72, 0, 2.08), .85, .06, PUM); k.ball(GOM, (e * .72, .92, 2.08), .07, 1); flam(k, (e * 2.0, 0, 1.1), 1.9, .55, .4, art=1)
    brunnen26(k, (0, .05, 1.62), .55, False); lt(k, (.4, .05, 1.5), -2., MA, .9, 1); lt(k, (-.45, .05, 1.85), .5, T, .9); k.mark('spots', (0, 0, 2.1), PI)
# ====================================================================== Höfe (3 × 3)
def n26_barracks_0(k):                                                  # Wehrhof der Themen: Bruchsteinkaserne, Übungsplatz, Tropfenschilde
    bod(k, 4.45, 4.45, ERD); haus(k, (0, 0, -1.4), 3.5, .85, 1.1, 0, 0, (-1.3, -.7, .7, 1.3), .52, 0, LAND, .34, .16, 1, (.12, .5, .88)); sand(k, (0, 0, .6), 2.8, 1.7); [puppe(k, (x, 0, z), r) for x, z, r in ((-.85, .4, .2), (.0, .2, 0), (.85, .4, -.2))]; lanzen(k, (1.75, 0, -.35), -.5); lanzen(k, (-1.75, 0, -.35), .5); [tropf(k, (-.55 + i * .37, .04, -.72), .24, .5, 0, -.2, i) for i in (0, 3)]
    [hofm(k, (e * 2.05, 1.85), (e * .65, 1.85), .36, .16, LAND) for e in (1, -1)]; [flam(k, (e * 2.0, 0, 1.5), 1.75) for e in (1, -1)]; [lt(k, (x, 0, 1.05), r, T, 1, 3) for x, r in ((-.45, PI + .3), (.5, PI - .3))]; feuerk(k, (1.55, 0, 1.35), .8); k.mark('spots', (0, 0, 1.4), PI)
def n26_barracks_1(k):                                                  # Garnison der Tagmata: Streifenbau mit Tortürmen, Bogenflügel, Doppeladler
    bod(k, 4.45, 4.45, ERD); haus(k, (0, 0, -1.45), 2.9, 1.35, 1.05, 0, None, (-1.05, -.6, .6, 1.05), .5, 0, None, .34, .14, 2, (.3, .7), 1); turm(k, (0, 0, -1.3), .9, 2.15, 0, True, False, d=1.05); tuer(k, (0, 0, -.775), .4, .68, 0, HO, False, True); fg(k, (0, .84, -.775), 3, .13, .3); [turm(k, (e * 1.78, 0, -1.22), .72, 2.0, stw=1) for e in (1, -1)]
    for e in (1, -1): ark(k, (e * 1.7, 0, .35), 1.7, .6, 3, -e * PI / 2, .16, .1, .3); mw(k, (e * 2.05, 0, .35), .1, .76, 1.75, 0, seiten=(0, e % 4), fein=()); pult(k, (e * 1.86, .74, .35), 1.75, .46, .18, .08, -e * PI / 2, (.5,)); hofm(k, (e * 2.05, 1.9), (e * .72, 1.9), .42)
    sand(k, (0, 0, .5), 2.3, 1.6); [puppe(k, (x, 0, .75), 0) for x in (-.7, .7)]; lanzen(k, (0, 0, -.35), 0, .8, 5); [behang(k, (e * .2, 2.0, -.76), .26, .5) for e in (1, -1)]; bogtor(k, (0, 0, 1.9), 1.1, .95, 0, .24, True); [flam(k, (e * 1.25, 0, 1.6), 1.9, art=1) for e in (1, -1)]; [lt(k, (x, 0, .25), 0, T, 1, 3) for x in (-.35, .35)]; k.mark('spots', (0, 0, 1.4), PI)
def bogenst26(k, p, ry=0, w=.8, n=3):
    with k.at(p, ry): stand_(k, (0, 0, 0), 0, w, 'bow', n, HO2)
def n26_range_0(k):                                                     # Schießbahn: Scheiben vor Bruchsteinwall, Laube, Ölbaum
    bod(k, 4.45, 4.45, ERD); hofm(k, (-2.0, -1.9), (2.0, -1.9), .9, .22, LAND); [target(k, (x, 0, -1.45), 0, 1.05) for x in (-1.5, -.6, .3)]
    with k.at((-.3, 0, .95)): bx(k, KS2, (0, 0, 0), (2.4, .08, 1.05)); [k.rod(HO2, (x, .08, z), (x, .95, z), .045, 5) for x in (-1.05, 0, 1.05) for z in (-.4, .4)]; bx(k, HO, (0, .93, 0), (2.3, .06, .95)); dach(k, (0, .97, 0), 2.2, .85, .4, .14, 0, 0, band=(.5,), giebel=False)
    bogenst26(k, (-.3, .08, .9), 0, .9, 4); ampst(k, (1.35, 0, .55), 2, .2); ol(k, (1.75, 0, 1.5), .95); haus(k, (1.7, 0, -.75), .8, .65, .6, -PI / 2, 0, (), .3, 0, LAND, .24, .1); [lt(k, (x, 0, .1), PI, c) for x, c in ((-.85, T), (.2, SMAR))]; [flam(k, (e * 2.0, 0, -.6), 1.65) if e < 0 else flam(k, (1.35, 0, 1.85), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n26_range_1(k):                                                     # Schule der Bogner: Loggia mit Säulen, Turm, Scheiben
    bod(k, 4.45, 4.45, ERD); hofm(k, (-1.55, -1.95), (.95, -1.95), .95, .2); [target(k, (x, 0, -1.5), 0, 1.05) for x in (-1.6, -.8, 0)]; turm(k, (1.55, 0, -1.4), 1.0, 1.95, stw=2); tuer(k, (1.55, 0, -.9), .32, .6, 0, HO, False, True); mosaik(k, (1.55, .82, -.895), .5, .22, 0, False)
    with k.at((-.45, 0, .85)): podest(k, (0, 0, 0), 2.9, 1.1, .14, (0,), .6, 2); ark(k, (0, .14, .38), 2.5, .72, 5, 0, .16, .08, 0, beid=True, tb=True, vor=(0, 4)); ark(k, (0, .14, -.38), 2.5, .72, 5, PI, .16, .08, 0, tb=True); dach(k, (0, 1.12, 0), 2.6, .92, .42, .1, 0, 1, band=(.5,))
    bogenst26(k, (-.45, .14, .0), 0, 1.0, 5); [lt(k, (x, 0, .05), PI, c) for x, c in ((-1.2, T), (-.4, SMAR), (.4, T))]; zyp(k, (1.85, 0, .3), .95); ampst(k, (1.55, 0, 1.0), 2); [flam(k, (x, 0, z), 1.9) for x, z in ((-2.05, -.7), (2.0, 1.65))]; k.mark('spots', (0, 0, 1.95), PI)
def n26_stable_0(k):                                                    # Pferch: offener Stall mit Ziegeldach, Koppel
    bod(k, 4.45, 4.45, ERD); mw(k, (0, 0, -1.88), 3.6, .85, .16, 0, **LAND); [mw(k, (e * 1.72, 0, -1.45), .16, .85, .95, 0, **{**LAND, 'fein': (e % 4,)}) for e in (1, -1)]; [k.rod(HO2, (x, 0, -1.0), (x, .87, -1.0), .045, 5) for x in (-.58, .58)]; bx(k, HO, (0, .84, -1.0), (3.6, .07, .08)); dach(k, (0, .88, -1.45), 3.6, .95, .5, .16, 0, 0, band=(.12, .5, .88))
    [ross26(k, (x, 0, z), r, c) for x, z, r, c in ((-1.1, -1.35, .1, 0x8a5a34), (.05, -1.35, -.1, 0x4a3226), (-.75, .5, .8, 0xe0d2bc), (.8, .35, -.7, 0x7a4a2e))]; trough(k, (1.1, 0, -.75), 0, .8, KS2); hayb(k, (1.3, 0, -1.4), .1); hayb(k, (1.25, .22, -1.45), .3, .9); [rail(k, a, b, HO2, .4) for a, b in (((-2.0, -.85), (-2.0, 1.8)), ((2.0, -.85), (2.0, 1.8)), ((-2.0, 1.8), (-.55, 1.8)), ((.55, 1.8), (2.0, 1.8)))]
    ol(k, (-1.55, 0, 1.35), .85); lt(k, (.15, 0, 1.05), 1., KS2, 1, 0); [flam(k, (e * .62, 0, 1.8), 1.6) for e in (-1, 1)]; k.mark('spots', (0, 0, 2.0), PI)
def n26_stable_1(k):                                                    # Marstall des Hippodroms: Boxen unter Bögen, Kuppel, Wendesäule
    bod(k, 4.45, 4.45, ERD)
    with k.at((.17, 0, 0)):
        mw(k, (0, 0, -1.5), 3.55, 1.0, 1.0, 0, oben=False, fein=(0, 1, 3)); gesims(k, (0, 1.0, -1.5), 3.55, 1.0, KS, True); [boxen(k, (e * 1.1, 0, -.99), 2, 1.3, .66, (0xe8e0d0, 0x8a5a34) if e > 0 else (0x4a3226, 0xb98a5a), HO, HO3, DUNK) for e in (1, -1)]; [bog(k, e * 1.1 + x, .6, -.985, .5, .34, KS, seg=6, t=.06, fuss=False) for e in (1, -1) for x in (-.325, .325)]; [dach(k, (e * 1.12, 1.04, -1.5), 1.26, 1.0, .42, .08, 0, 1, band=(.5,)) for e in (1, -1)]
        mw(k, (0, 0, -1.4), .85, 1.4, 1.1, 0, oben=False); gesims(k, (0, 1.4, -1.4), .85, 1.1, KS, True); bx(k, BLEI, (0, 1.45, -1.4), (.9, .03, 1.15)); kup(k, (0, 1.47, -1.4), .4, .3, .24, 8, 12, knauf=.8); tuer(k, (0, 0, -.85), .46, .7, 0, HO, True); fg(k, (0, .92, -.85), 2, .13, .26)
    ross26(k, (-.7, 0, .45), .6, 0xe8e0d0, 1.0, 0x9a8a78); ross26(k, (.95, 0, .2), -.7, 0x4a3226); podest(k, (.25, 0, 1.0), 1.3, .4, .12, (), .5); lat(k, [(.12, .12), (.05, 1.15), (0, 1.3)], [PUM, GOM], 6, (.25, 0, 1.0)); [lat(k, [(.08, .12), (.06, .4), (0, .55)], [GRM, GOM], 6, (.25 + x, 0, 1.0)) for x in (-.45, .45)]; trough(k, (1.65, 0, -.45), PI / 2, .7, MA2); hayb(k, (-1.75, 0, -.55), .1)
    [rail(k, (e * 2.05, -.7), (e * 2.05, 1.8), HO2, .4) for e in (1, -1)]; [zyp(k, (e * 1.75, 0, 1.75), .75) for e in (1, -1)]; [flam(k, (e * 1.2, 0, 1.75), 1.8, art=1) for e in (1, -1)]; lt(k, (-.05, 0, .3), -1.); k.mark('spots', (0, 0, 1.95), PI)
def n26_market_0(k):                                                    # Wochenmarkt unter Segeln: Oliven, Gewürze, Amphoren
    bod(k, 4.45, 4.45, ERD); [bude(k, (x, 0, -1.3), a) for x, a in ((-1.35, 3), (0, 1), (1.35, 0))]; bude(k, (-1.55, 0, .45), 1, PI / 2); ampst(k, (.95, 0, .25), 5, .15); karre(k, (1.3, 0, 1.0), -.4, (0x7f8f4a, 0x3f3a44), HO2, 1.); [korb(k, (-.35 + i * .28, 0, 1.0), 1., c) for i, c in enumerate((0x7f8f4a, 0xd9862e, 0xa8382a))]; [lt(k, (x, 0, z), r, c, 1, h) for x, z, r, c, h in ((-1.1, -.5, PI, T, 0), (.2, -.45, PI, MA, 1), (1.4, -.5, PI, SMAR, 0), (-.1, .6, .3, PURP, 1))]
    ol(k, (-1.75, 0, 1.6), .85); [flam(k, (e * 2.03, 0, -.4), 1.75) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n26_market_1(k):                                                    # Haus der Lichter: überdachte Marktstraße mit Kuppelreihe, Seidenstand, Brunnen
    bod(k, 4.45, 4.45, ERD)
    with k.at((.29, 0, 0)):
        mw(k, (0, 0, -1.55), 3.5, 1.0, 1.0, 0, oben=False, fein=(1, 3)); qd(k, DUNK, (0, 0, -1.044), (3.35, .9)); ark(k, (0, 0, -.88), 3.4, .82, 6, 0, .2, .1, tb=True, vor=(0, 5)); bx(k, KS, (0, .97, -1.4), (3.58, .06, 1.34)); bx(k, BLEI, (0, 1.03, -1.4), (3.5, .04, 1.25)); [kup(k, (x, 1.05, -1.42), .5, .36, .2, 8 if x == 0 else 0, 12, knauf=.75) for x in (-1.16, 0, 1.16)]; [bx(k, HO3, (x, 0, -.95), (.5, .3, .14)) for x in (-.85, .85)]
        [[k.rod(c, (x - .18 + i * .12, .34, -1.02), (x - .18 + i * .12, .34, -.86), .045, 6, m=mt(c)) for i, c in enumerate(C)] for x, C in ((-.85, (PURP, T, GOM, SMAR)), (.85, (GOM, 0xc8453a, T, BL26)))]; [(k.rod(GOM, (x, .5, -.72), (x, .74, -.72), .006, 3), k.ball(GLOW, (x, .47, -.72), .045, 0, m='g')) for x in (-1.13, -.57, 0, .57, 1.13)]
    pfl26(k, (0, 0, .6), 3.0, 2.0); brunnen26(k, (0, .05, .55), .95); bude(k, (-1.55, 0, .75), 2, PI / 2 * .9); nag(k, (1.45, 0, .55), -.6, 0xc49a64, .95, True, 0x8a6238, 'camel'); [ballen(k, (x, .05, 1.25), 1., MA) for x in (.95, 1.25)]; [lt(k, (x, .05, z), r, c, 1, h) for x, z, r, c, h in ((-.75, -.1, 2.6, PURP, 1), (.65, 1.35, .4, T, 0), (-.85, 1.3, 1., SMAR, 0))]; [flam(k, (e * 2.05, 0, 1.6), 1.9, art=1) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n26_temple_0(k):                                                    # Landkapelle mit Hospiz: kleiner Kuppelbau, Kräuterbeete, Kessel
    bod(k, 4.45, 4.45, ERD); haus(k, (-1.0, 0, -1.4), 1.9, .8, 1.0, 0, -.2, (-.65, .4), .45, 0, LAND, .28, .14, 1, (.5,)); heil(k, (-.2, .62, -.875), .1)
    with k.at((1.05, 0, -1.2)): mw(k, (0, 0, 0), 1.3, 1.0, 1.3, 0, **LAND); gesims(k, (0, 1.0, 0), 1.3, 1.3, KS2, True); bx(k, BLEI, (0, 1.05, 0), (1.34, .03, 1.34)); kup(k, (0, 1.06, 0), .54, .36, .26, 8, 12, knauf=.8); tuer(k, (0, 0, .655), .32, .6, 0, HO, False, True); [fg(k, (x, .42, .655), 1, .12, .3) for x in (-.43, .43)]; fg(k, (.65, .42, 0), 2, .13, .3, PI / 2)
    beet(k, (-1.3, 0, .45), 1.1, .55, 5, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705, 0x5f9440), KS3); beet(k, (-1.3, 0, 1.25), 1.1, .5, 5, 0, (0xf3a8bc, 0x7fae4a, 0xe0a23a), KS3); kessel(k, (.0, 0, .35), .9, 0x4a3a30); ampst(k, (.75, 0, .35), 3); ol(k, (1.6, 0, 1.2), 1.0); zyp(k, (1.98, 0, -1.8), .9); zyp(k, (-2.0, 0, -1.9), .8); lt(k, (.05, 0, .95), PI, 0x3a3230, 1, 1); flam(k, (-1.98, 0, 1.75), 1.6); k.mark('spots', (.2, 0, 1.85), PI)
def n26_temple_1(k):                                                    # Kreuzkuppelkirche mit fünf Kuppeln, Vorhalle und Goldmosaik, Heilgarten
    bod(k, 4.45, 4.45, ERD); podest(k, (0, 0, -.75), 3.0, 2.55, .16, (0,), 1.0); kreuz(k, (0, .16, -.85), 2.25, 1.5, .5, 0, .42, 12, tf=False)
    ark(k, (0, .16, .42), 1.65, .62, 3, 0, .18, .1, tb=True); bx(k, KS2, (0, .84, .3), (1.75, .05, .5)); pult(k, (0, .9, .32), 1.68, .36, .14, .06); mosaik(k, (0, 1.665, .345), .72, .36); heil(k, (0, 1.9, .39), .09)
    [beet(k, (e * 1.55, 0, 1.25), .85, .55, 4, 0, (0x8e6bd8, 0x7fae4a, 0xf2b705), MA2) for e in (1, -1)]; brunnen26(k, (0, 0, 1.45), .6, False); [zyp(k, (x, 0, z), s) for x, z, s in ((1.9, -1.8, .95), (1.9, .35, .85), (-1.9, .35, .85))]; [flam(k, (e * 2.0, 0, 1.85), 1.75) for e in (1, -1)]; lt(k, (-.6, 0, 1.5), .5, 0x3a3230, 1, 1); lt(k, (.65, 0, 1.3), -1., MA, 1, 1); k.mark('spots', (0, 0, 2.1), PI)
def n26_siege_0(k):                                                     # Zeughaus des flüssigen Feuers: Siphon auf Karren, Zugblide, Ölkrüge
    bod(k, 4.45, 4.45, ERD)
    with k.at((.27, 0, 0)):
        mw(k, (0, 0, -1.85), 3.4, 1.05, .2, 0, fein=(0,)); [mw(k, (e * 1.65, 0, -1.4), .2, 1.05, 1.0, 0, fein=(e % 4,)) for e in (1, -1)]; ark(k, (0, 0, -.95), 3.2, .9, 4, 0, .18, .12, tb=True); dach(k, (0, 1.1, -1.4), 3.4, 1.1, .5, .12, 0, 1, band=(.15, .5, .85)); [lat(k, [(.1, 0), (.17, .15), (.17, .32), (.09, .42), (.1, .48)], [0xb8683a, 0xc97a48, 0xb8683a, GOM], 8, (x, 0, -1.4), cap=DUNK) for x in (-1.2, -.75)]; onager(k, (1.0, 0, -1.22), .1, .55)
    siphon(k, (-.95, 0, .55), .45, 1.35)
    with k.at((.95, 0, .45), -.35): [k.beam(HO, (e * .3, 0, z), (e * .22, .95, 0), .07, .07, 0) for e in (1, -1) for z in (-.38, .38)]; [bx(k, HO2, (e * .3, .02, 0), (.09, .08, .95)) for e in (1, -1)]; k.rod(IRON, (-.3, .95, 0), (.3, .95, 0), .035, 6); k.rod(HO2, (0, .55, .62), (0, 1.75, -.95), .045, 6, .6); [k.rod(ROPE, (x, .6, .55), (x * 2.2, .05, .72), .01, 3) for x in (-.05, 0, .05)]; k.rod(ROPE, (0, 1.75, -.95), (0, 1.25, -1.05), .012, 3); k.ball(KS3, (0, 1.2, -1.05), .08, 0); behang(k, (0, .86, .1), .3, .32)
    [k.rock(KS3, (x, 0, z), .13, 9) for x, z in ((1.7, 1.3), (1.5, 1.5), (1.85, 1.55))]; [amp(k, (-1.75 + i * .2, 0, 1.35 + .1 * (i % 2)), 1.05, 0x9a5a34) for i in range(4)]; lt(k, (0, 0, .6), 1.2); [flam(k, (e * 2.02, 0, -.6), 1.85) for e in (1, -1)]; k.mark('spots', (.1, 0, 1.5), PI)
# ====================================================================== kleine Bauten
def n26_tower_0(k):                                                     # Signalturm auf dem Land: Bruchstein, Holzkanzel, Feuerkorb
    bod(k, 2.85, 2.85, ERD); mw(k, (0, 0, -.15), 1.15, 1.65, 1.15, 0, **{**LAND, 'fein': (0, 1, 3)}); tuer(k, (0, 0, .425), .3, .56); [fg(k, (0, 1.0, .425), 1, .13, .32), fg(k, (.575, 1.0, -.15), 1, .13, .32, PI / 2, False), fg(k, (-.575, 1.0, -.15), 1, .13, .32, -PI / 2, False)]; bx(k, HO, (0, 1.65, -.15), (1.4, .07, 1.4), ohne=()); [bx(k, HO2, (0, 1.75 + .15 * j, -.15 + e * .66), (1.38, .06, .035)) for e in (1, -1) for j in (0, 1)]; [bx(k, HO2, (e * .66, 1.75 + .15 * j, -.15), (.035, .06, 1.35)) for e in (1, -1) for j in (0, 1)]
    [k.rod(HO, (x * .62, 1.7, z * .62 - .15), (x * .62, 2.5, z * .62 - .15), .035, 5) for x in (1, -1) for z in (1, -1)]; tuch(k, (0, 2.02, .53), 1.15, .28, 0, T, MA, 5); dach(k, (0, 2.5, -.15), 1.25, 1.25, .45, .1, 0, 1, band=(.5,)); feuerk(k, (0, 1.72, -.25), .7); lt(k, (.32, 1.72, .15), .2, T, .9, 3); ladder(k, (.85, 0, .45), (.62, 1.65, .2)); amp(k, (-.8, 0, .55), .9); flam(k, (-1.05, 0, .85), 1.5, .52, .36); k.mark('spots', (0, 0, 1.15), PI)
def n26_tower_1(k):                                                     # Turm der Landmauer: hohe Streifen, zwei Fensterreihen, Zinnen, Signalfeuer
    bod(k, 2.85, 2.85, ERD); mw(k, (0, 0, -.15), 1.7, .5, 1.7, 0, .17, ant=.2, fein=(0, 1, 3)); turm(k, (0, .5, -.15), 1.5, 2.05, stw=3); tuer(k, (0, 0, .7), .38, .66, 0, HO, False, True); [bog(k, x, .95, .61, .2, .42, GL if x else DUNK, 'g' if x else 'v', True, .055, 5) for x in (-.42, .42)]
    with k.at((0, 2.6, -.2)): mw(k, (0, 0, 0), .75, .55, .75, 0, .18, oben=False); gesims(k, (0, .55, 0), .75, .75, KS, True); kup(k, (0, .6, 0), .36, .25, 0, 0, 10, knauf=.0, tb=False); fg(k, (0, .14, .375), 2, .11, .22)
    feuerk(k, (.5, 2.6, .3), .75); k.mark('smoke', (.5, 3.2, .3)); [flam(k, (e * 1.1, 0, .95), 1.7, .5, .38) for e in (1, -1)]; k.mark('spots', (0, 0, 1.25), PI)
def n26_arms_0(k):                                                      # Waffenschmiede: Bogenhalle, Esse, Lamellenpanzer am Ständer, Spitzhelme
    bod(k, 2.85, 2.85, ERD); mw(k, (-.05, 0, -.98), 1.5, 1.13, .36, 0, oben=False, fein=(0, 1, 3)); ark(k, (-.05, 0, -.35), 1.42, .72, 3, 0, .16, .1, tb=True); [mw(k, (-.05 + e * .69, 0, -.6), .12, .82, .45, 0, fein=(), sockel=False) for e in (1, -1)]; pult(k, (-.05, .84, -.68), 1.5, .95, .32, .1, 0, (.5,)); qd(k, DUNK, (-.05, .02, -.79), (1.26, .7))
    with k.at((1.08, 0, -.45)): lat(k, [(.3, 0), (.28, .4), (.18, .75), (.14, 1.35), (.18, 1.4)], [KS2, ZI, ZI2, KS], 8, cap=DUNK); bog(k, 0, .1, .285, .22, .28, DUNK, seg=4); k.ball(EMBER, (0, .2, .28), .08, 0, .1, m='g'); k.mark('fire', (0, .22, .32)); k.mark('smoke', (0, 1.48, 0))
    anvil(k, (.35, 0, .3), .3); lamellar(k, (-.85, 0, .5), .25); lamellar(k, (-.35, 0, .65), -.1, GOM); bx(k, HO2, (.55, 0, .9), (.6, .2, .24)); [k.cone(0x9aa3a8, (.36 + i * .19, .2, .9), .075, .16, 6) for i in range(3)]; lt(k, (.35, 0, .02), 0, KS2, 1, 2); flam(k, (-1.2, 0, 1.0), 1.5, .52, .38); k.mark('spots', (0, 0, 1.2), PI)
def lamellar(k, p, ry=0, c=0xa8b0b4):
    """Lamellenpanzer auf dem Ständer mit Spitzhelm"""
    with k.at(p, ry): k.rod(HO, (0, 0, 0), (0, .66, 0), .025, 4); [lat(k, [(.15 - i * .008, .18 + i * .09), (.135 - i * .008, .28 + i * .09)], c if i % 2 else tint(c, .72), 8, s=(1, 1, .75), cap=False) for i in range(4)]; lat(k, [(.12, .54), (.05, .6)], T, 8, s=(1, 1, .75)); k.ball(HAUT, (0, .68, 0), .055, 0); lat(k, [(.08, .69), (.06, .77), (0, .88)], c, 7); [k.ball(GOM, (e * .13, .52, 0), (.055, .035, .06), 0) for e in (1, -1)]
def n26_know_0(k):                                                      # Hochschule im Magnaura-Palast: kleiner Kreuzkuppelbau, Schreibpult, Himmelsscheibe, goldener Baum
    bod(k, 2.85, 2.85, ERD); kreuz(k, (0, 0, -.72), 1.5, 1.0, .34, 0, .28, 8, False, apsis=False, mitte=2)
    with k.at((1.14, 0, -.2)): lat(k, [(.2, 0), (.1, .1), (.08, .5), (.16, .58)], [MA2, PUM, MA], 8); k.cyl(0xc98a3a, (0, .85, 0), .27, .03, 14, 1, (1.2, 0, 0)); [k.tube(GOM, [(math.cos(i / 10 * TAU) * r, .86 + math.sin(i / 10 * TAU) * r * .93, .05 - math.sin(i / 10 * TAU) * r * .36) for i in range(11)], .012, 3) for r in (.26, .15)]; k.rod(GOM, (-.18, .98, .02), (.18, .74, .09), .012, 4)
    bx(k, HO2, (-.45, .26, .55), (.66, .04, .34)); [bx(k, HO, (-.45 + x, 0, .55), (.05, .26, .28)) for x in (-.27, .27)]; book(k, (-.45, .31, .55), .55, 0, .25); [bx(k, c, (-.72, .3 + i * .045, .5), (.14, .04, .2)) for i, c in enumerate((PURP, SMAR, 0x8f3f2c))]; lt(k, (-.45, 0, .25), 0, PURP, 1, 0); [lt(k, (x, 0, 1.0), PI, c, .8, 2) for x, c in ((-.7, T), (-.2, MA))]; goldbaum(k, (.72, 0, .6), .72); zyp(k, (1.2, 0, -1.15), .7); flam(k, (-1.22, 0, 1.0), 1.45, .5, .38); k.mark('spots', (-.25, 0, 1.25), PI)
def n26_castle_0(k):                                                    # Kastell: doppelte Streifenmauer mit eckigen Türmen, Goldenes Tor, Kuppelpalast im Hof
    bod(k, 6.0, 6.0, ERD, 24); W = 2.55
    for a, b, l in (((0, -W), PI, 4.3), ((-W, 0), -PI / 2, 4.3), ((W, 0), PI / 2, 4.3)):
        with k.at((a[0], 0, a[1]), b): mw(k, (0, 0, 0), l, 1.1, .55, 0, .21, seiten=(0, 2)); zi(k, l, .55, 1.1, 'v', .24, .36); turm(k, (0, 0, .02), .72, 1.5, 0, True, False)
    for e in (1, -1):
        with k.at((e * 1.55, 0, W)): mw(k, (0, 0, 0), 1.1, 1.1, .55, 0, .21, seiten=(0, 2)); zi(k, 1.1, .55, 1.1, 'v', .24, .36); [bog(k, x, .45, .285, .1, .3, DUNK, seg=4, t=.04) for x in (-.25, .25)]
        [turm(k, (e * W, 0, z), .92, 1.9, 0, stw=2) for z in (W, -W)]; turm(k, (e * .78, 0, W), .62, 2.0, 0, stw=1, d=.86); behang(k, (e * .78, 1.18, W + .45), .32, .62, 0, 1); kup(k, (e * .78, 2.06, W), .2, .15, 0, 0, 8, (GOM, GOM2), .7, 2, False)
    bog_durch(k, (0, 0, W), 1.0, .62, .82, 1.75); fries(k, .92, W + .415, 1.42, .16); [bx(k, 0xc99a3a, (e * .42, .04, W + .22), (.05, 1.0, .4)) for e in (1, -1)]
    with k.at((0, 0, W)): zi(k, .98, .8, 1.75, 'vh', .22, .33)
    podest(k, (0, 0, -.95), 3.0, 2.2, .2, (0,), .9); kreuz(k, (0, .2, -1.0), 1.8, 1.7, .5, 0, .4, 12, False, (BLEI, BLEI2), 1.5, apsis=False)
    for e in (1, -1): haus(k, (e * 1.2, .2, -1.05), .75, 1.1, 1.2, 0, None, (0,), .38, 1, None, .3, .1, 2, (), 1, seite=False); ark(k, (e * 1.2, .2, -.3), .8, .5, 2, 0, .14, .08); pult(k, (e * 1.2, .8, -.38), .8, .26, .1, .06); zyp(k, (e * 1.95, 0, -.2), .8)
    pfl26(k, (0, 0, 1.15), 1.5, 1.5); siphon(k, (-1.5, 0, 1.0), .4, 1.05); lanzen(k, (1.65, 0, .55), -.6, .8, 5); feuerk(k, (1.45, 0, 1.5), .9); [lt(k, (e * .5, .05, 1.55), PI, T, 1, 3) for e in (1, -1)]; [flam(k, (e * 1.55, 1.1, W - .12), 1.45, .6, .44, art=1) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def bog_durch(k, p, w, ys, d, h, f=1., c=KS, seg=8):
    """Offener Rundbogendurchgang der Breite w bis Höhe h, Tiefe d; ys = Kämpferhöhe, f = Stauchung des Bogens"""
    r = w / 2; A = [(-math.cos(i / seg * PI) * r, ys + math.sin(i / seg * PI) * r * f) for i in range(seg + 1)]
    with k.at(p):
        for i in range(seg):
            (a, b), (c_, e_) = A[i], A[i + 1]; E.ori(k, [(a, b, d / 2), (c_, e_, d / 2), (c_, e_, -d / 2), (a, b, -d / 2)], KS3, (-(a + c_), ys - (b + e_) / 2, 0))
            for e in (1, -1): z = e * d / 2; E.ori(k, [(a, b, z), (c_, e_, z), (c_, h, z), (a, h, z)], c, (0, 0, e)); q = lambda x, y: (x * 1.16, ys + (y - ys) * 1.2 + .0, z + e * .02); E.ori(k, [(a, b, z + e * .02), (c_, e_, z + e * .02), q(c_, e_), q(a, b)], GOM if i % 2 == 0 else PUM, (0, 0, e))
        E.ori(k, [(-r, h, d / 2), (r, h, d / 2), (r, h, -d / 2), (-r, h, -d / 2)], KS2, (0, 1, 0))
def n26_store_0(k):                                                     # Kaiserlicher Speicher: Tonnenhallen mit Lüftungsbögen, Zisternenkuppel, Ölkrüge
    bod(k, 4.4, 2.9, ERD); [(mw(k, (x, 0, -.72), .92, .68, 1.1, 0, oben=False, fein=(0,)), tonne(k, (x, .7, -.72), .92, 1.1, .38)) for x in (-1.6, -.62)]; [tuer(k, (x, 0, -.17), .38, .55) for x in (-1.6, -.62)]; bx(k, T, (-1.11, .62, -.72), (1.94, .07, 1.14)); [raute(k, (x, .87, -.12), .1, T) for x in (-1.6, -.62)]
    haus(k, (1.05, 0, -.72), 1.6, .85, 1.0, 0, 0, (-.52, .52), .42, 0, None, .36, .12, 1, (.5,)); [lat(k, [(.1, 0), (.18, .14), (.19, .3), (.11, .42), (.13, .47)], [ZI3, tint(ZI3, 1.1), ZI3, KS2], 8, (x, 0, z), cap=DUNK) for x, z in ((1.85, .3), (1.45, .35), (1.65, .7))]; [sck(k, (x, 0, z), 1.05, 0xe6d8b0) for x, z in ((-1.95, .3), (-1.7, .42), (-1.9, .6))]; ampst(k, (-.75, 0, .5), 4); karre(k, (.45, 0, .75), .3, (0xd9b04a, 0xe3bf5c), HO2, .95); lt(k, (-.2, 0, .95), .4); flam(k, (-2.0, 0, .95), 1.6); k.mark('spots', (.1, 0, 1.15), PI)
def n26_wood_0(k):                                                      # Werftholzplatz: Schuppen mit Ziegeldach, Spanten, Stämme
    bod(k, 4.4, 2.9, ERD)
    with k.at((-1.15, 0, -.7)): mw(k, (0, 0, -.42), 1.7, .85, .14, 0, **LAND); [k.rod(HO2, (x, 0, .4), (x, .87, .4), .045, 5) for x in (-.78, .78)]; bx(k, HO, (0, .85, .4), (1.7, .06, .07)); dach(k, (0, .88, 0), 1.7, .85, .42, .12, 0, 0, band=(.5,)); brt(k, (0, 0, .02), 5, .5, 1.1, 0, HO3, HO2)
    stp(k, (.8, 0, -.85), 3, 4, 1.5, .1, 0, BARK, HO2)
    with k.at((.9, 0, .45), .15): bx(k, HO, (0, .08, 0), (1.3, .08, .08)); [k.tube(HO3, [(x, .5, -.3), (x, .22, -.22), (x, .12, 0), (x, .22, .22), (x, .5, .3)], .03, 4) for x in (-.45, -.15, .15, .45)]; [bx(k, HO, (x, 0, 0), (.1, .08, .3)) for x in (-.5, .5)]
    axe(k, (-.45, .05, .55), .4, .3, .55); k.cyl(BARK, (-.4, 0, .57), .12, .16, 7); [zyp(k, (x, 0, z), s) for x, z, s in ((1.98, -.4, 1.), (-1.95, .55, .95))]; ol(k, (-1.5, 0, 1.0), .75); lt(k, (.2, 0, .85), 1.8, KS2, 1, 2); flam(k, (-.95, 0, 1.15), 1.5); k.mark('spots', (.0, 0, .95), PI)
def n26_stone_0(k):                                                     # Marmorbruch: Säulentrommeln aus Porphyr und grünem Marmor, Kapitell, Dreibein
    bod(k, 4.4, 2.9, ERD); [k.rock(mix(0xd8d2c4, 0xb4ada0, k.R()), (x, 0, z), (w, h, d), 13) for x, z, w, h, d in ((-1.6, -.95, .55, .95, .45), (-.8, -1.05, .65, 1.35, .42), (.1, -1.05, .55, .85, .42))]; [bx(k, mix(MA, MA2, k.R()), p, d) for p, d in (((-1.3, 0, -.25), (.5, .26, .36)), ((-.7, 0, -.3), (.42, .26, .36)), ((-1.05, .26, -.28), (.46, .24, .32)))]
    [k.cyl(c, (x, y, z), .19, .24, 10) for c, x, y, z in ((PUM, .85, 0, -.75), (PUM, .85, .25, -.75), (GRM, 1.35, 0, -.85), (GRM, 1.35, .25, -.85), (MA, 1.35, .5, -.85))]; k.rod(GRM, (.55, .13, .75), (1.65, .13, .95), .13, 10, .9)
    with k.at((1.85, 0, .1)): lat(k, [(.12, 0), (.14, .06), (.22, .26)], [MA2, MA], 8); bx(k, MA, (0, .26, 0), (.44, .07, .44)); raute(k, (0, .16, .2), .05, T)
    with k.at((.1, 0, .2)): [k.beam(HO2, (math.cos(a) * .48, 0, math.sin(a) * .42), (0, 1.45, 0), .06, .06, 0) for a in (.5, 2.6, 4.7)]; k.rod(ROPE, (0, 1.4, 0), (0, .6, 0), .012, 4); bx(k, MA, (0, .32, 0), (.34, .28, .28)); k.cyl(HO, (0, 1.28, -.05), .07, .1, 7, 1, (PI / 2, 0, 0))
    lt(k, (-.55, 0, .45), 1., KS2, 1, 2); axe(k, (-.95, 0, .75), .2, .35, .5, IRON); flam(k, (-1.98, 0, .35), 1.55); k.mark('spots', (.4, 0, .95), PI)
def boot26(k, p, ry=0, s=1.):
    """Kleines Handelsboot mit Lateinersegel"""
    with k.at(p, ry, s):
        U = [(-.72, .08, .4), (-.45, .22, .2), (0, .26, .15), (.42, .2, .19), (.74, .04, .44)]; V = []
        for z, w, y in U: V += [(-w, y, z), (w, y, z), (-w * .5, -.12, z * .82), (w * .5, -.12, z * .82)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a + 2, a + 3, a + 7, a + 6))] + [(0, 1, 3, 2), (16, 18, 19, 17)], 0x9a5f38, jit=.05); k.add([(e * w * .9, y - .07, z) for z, w, y in U for e in (-1, 1)], [(i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) for i in range(4)], HO3); [k.tube(T, [(e * w, y + .01, z) for z, w, y in U], .024, 4, 't') for e in (1, -1)]
        k.rod(HO, (0, .08, .12), (0, 1.0, .16), .024, 5); k.rod(HO2, (0, .42, .68), (0, 1.3, -.4), .016, 4); E.zwei(k, [(0, .46, .62), (0, 1.27, -.36), (.42, .4, -.3)], T); [amp(k, (x, .1, -.28), .55) for x in (-.08, .08)]
def n26_harbor_0(k):                                                    # Goldenes Horn: Kai aus Streifenmauerwerk, Lagerhalle, Leuchtturm, Boote, Sperrkette
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, ERD)
    see(k); mw(k, (0, -.45, -.25), 4.35, .65, 1.05, 0, .22, sockel=False, seiten=(0, 1, 3)); bx(k, MA2, (0, .2, -.25), (4.32, .03, 1.02)); [steg(k, x, .7, .25, 2.7, (HO3, HO2), HO) for x in (-1.45, .45)]; stu(k, (1.5, -.45, .55), .5, 5, .1, .13, KS2)
    haus(k, (-.85, 0, -1.8), 2.3, .95, .95, 0, None, (), .46, 0, None, .3, .14, 1, (.15, .5, .85)); [bog(k, -.85 + x, 0, -1.31, .44, .66, DUNK, t=.07) for x in (-.72, 0, .72)]; [fg(k, (-.85 + x, .35, -1.325), 1, .11, .28) for x in (-.36, .36)]
    with k.at((1.45, 0, -1.7)): mw(k, (0, 0, 0), .85, 1.25, .85, 0); gesims(k, (0, 1.25, 0), .85, .85, KS, True); zi(k, .9, .9, 1.3, h=.16, sp=.3); mw(k, (0, 1.3, 0), .5, .6, .5, 0, .2, sockel=False); gesims(k, (0, 1.9, 0), .5, .5); [sl(k, (x * .17, 1.95, z * .17), .3, .025, MA, 5) for x in (1, -1) for z in (1, -1)]; k.ball(EMBER, (0, 2.05, 0), .09, 0, .1, m='g'); k.mark('fire', (0, 2.08, 0)); kup(k, (0, 2.25, 0), .28, .2, 0, 0, 10, (GOM, GOM2), .6, 3, False); tuer(k, (0, 0, .425), .3, .56); fg(k, (0, .82, .425), 2, .12, .24)
    boot26(k, (-.5, .0, 1.35), .05, 1.15); boot26(k, (1.35, .0, 1.95), -.05, .95); ampst(k, (-.45, .23, -.4), 4); [ballen(k, (x, .23, -.45), .95, MA) for x in (.35, .65)]; [k.ball(IRON, (1.0 + i * .15, .28 + .03 * (i % 2), .16), (.07, .03, .045), 0) for i in range(6)]; net(k, (-1.75, .23, -.5), .7, .55, 0, 0xc9b07a, T); [flam(k, (x, .22, .08), 1.65, .6, .42) for x in (-2.02, 2.02)]; lt(k, (.45, .22, .1), 0); k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n26_walls_c(k):                                                     # Pfosten: eckiger Mauerturm mit Zinnen und Wimpel
    k.ao = .6; k.aos = .5; mw(k, (0, 0, 0), .74, 1.12, .74, 0, .22, fein=(0, 2), bl=.37); gesims(k, (0, 1.12, 0), .7, .7, KS, True); zi(k, .74, .74, 1.17, h=.2, sp=.3); bog(k, 0, .66, .378, .12, .28, DUNK, seg=4, t=.04)
    with k.at((0, 0, 0), PI): bog(k, 0, .66, .378, .12, .28, DUNK, seg=4, t=.04)
    k.rod(HO, (0, 1.15, 0), (0, 1.8, 0), .018, 4); k.add([(0, 1.78, 0), (.26, 1.69, 0), (0, 1.58, 0)], [(0, 1, 2), (2, 1, 0)], T, 't', jit=0)
def n26_walls_a(k):                                                     # Mauerstück: Kalkstein und Ziegel im Wechsel, Zinnen
    k.ao = .6; k.aos = .35; mw(k, (.375, 0, 0), .75, .72, .5, 0, .24, seiten=(0, 2), fein=(0, 2), bl=.25, sockel=False); bx(k, KS3, (.375, 0, 0), (.75, .08, .55)); bx(k, T, (.375, .67, 0), (.75, .05, .53)); bx(k, KS, (.375, .72, 0), (.75, .04, .56))
    with k.at((.375, 0, 0)): zi(k, .75, .52, .76, 'v', .2, .375); bx(k, KS2, (0, .76, -.21), (.75, .07, .07))
def n26_gates(k):                                                       # Goldenes Tor: zwei hohe Streifentürme, Marmorbogen mit Gold, goldene Flügel, Doppeladler
    bod(k, 4.4, 1.5, ERD, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 1.95, 0, 0)): mw(k, (0, 0, 0), .6, .72, .5, 0, .24, seiten=(0, 2), fein=(0, 2), sockel=False); bx(k, KS3, (0, 0, 0), (.6, .08, .55)); bx(k, T, (0, .67, 0), (.6, .05, .53)); bx(k, KS, (0, .72, 0), (.6, .04, .56)); zi(k, .6, .52, .76, 'v', .2, .3); bx(k, KS2, (0, .76, -.21), (.6, .07, .07))
        turm(k, (s * 1.24, 0, 0), .86, 2.45, 0, stw=2, d=1.16); [behang(k, (s * 1.24, 1.42, e * .585), .36, .74, 0 if e > 0 else PI, 1) for e in (1, -1)]
    [bx(k, MA, (s * .82, 0, 0), (.06, 1.02, 1.0)) for s in (1, -1)]; bog_durch(k, (0, 0, 0), 1.6, 1.02, .98, 1.86, .42, MA, 8)
    for e in (1, -1):
        with k.at((0, 0, 0), 0 if e > 0 else PI): fries(k, 1.6, .49, 1.62, .18, T, GOM, 7); bx(k, GOM, (0, 1.58, .49), (1.62, .035, .03))
    gesims(k, (0, 1.86, 0), 1.6, .98, KS); zi(k, 1.62, 1.0, 1.91, 'vh', .22, .33); mosaik(k, (0, 2.0, .53), .5, .36); kup(k, (0, 1.95, 0), .36, .3, .22, 0, 12, (GOM, GOM2), 1.2, 4, True)
    with k.part('door', (0, 0, 0)): [bx(k, mix(0xc9962f, 0xb07f28, k.R()), (-.66 + i * .19, .04, 0), (.18, 1.18, .07), ohne=()) for i in range(8)]; [bx(k, 0x8a5a24, (0, y, 0), (1.52, .05, .09), ohne=()) for y in (.2, .64, 1.06)]; [k.ball(GOM2, (x, y, e * .042), .028, 0) for x in (-.6, -.24, .24, .6) for y in (.42, .85) for e in (1, -1)]; [raute(k, (e * .42, .64, .05), .13, T) for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_26|fhome_26_\d(_[bc])?|uniq_26|n26_\w+)$', n)}
