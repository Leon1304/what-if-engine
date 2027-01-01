# Volk 60 Portugiesen, frei nach der Geschichte: Häfen und Handelshöfe am Atlantik um 1500. Weiß gekalkte Häuser mit blauem Sockelband und Kachelbildern (Azulejos), orangefarbene Walmdächer mit hellen Graten
# und hochgezogenen Ecken, runde Schornsteine aus dem Süden, gestreifte Fischerhäuser der Küste. Manuelinische Steinmetzarbeit aus hellem Kalkstein: Tauwerk, Steinkugeln, Armillarsphären. Türme in der Art des
# Torre de Belém mit runden Wachtürmchen und schildförmigen Zinnen, die großen Kegelschlote des Palasts von Sintra, schwarz-weißes Wellenpflaster. Zeichen: Armillarsphäre und Schiff, keine Kreuze.
# Bewusst anders als Volk 30 (ocker, Glockengiebel), 40 (Kanal, Backstein) und 7 (Holz, Netze). Die Spielerfarbe liegt in Dachbändern, Türen, Läden, Kuppeln, Zinnenschilden, Markisen und Fahnen.
from imm import *
from nations import qz
from schlank import kiste, stange, schlauch, perle
from kosaken import kanone, kugeln
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
KALK, KALK2 = 0xfbf8ef, 0xe9e4d6                                            # Kalkputz
BLAU, BLAU2, BLAU3 = 0x2a59ac, 0x5f93d6, 0x1f3f7e                            # Kachelblau
LIOZ, LIOZ2, LIOZ3 = 0xe6d9ba, 0xcdbd99, 0xf2e9d2                           # heller Kalkstein
ZI, ZI2, ZI3 = 0xde6f33, 0xc65a28, 0xec8a4a                                 # Dachziegel
HO, HO2, HOD, HOH = 0x9a6a40, 0x6c482c, 0x452f20, 0xc79c66
TAU_, LEI, MES, DU, EIS_ = 0xd9c08a, 0xf6eedb, 0xdca83e, 0x2a2622, 0x5c626c
SW, WS = 0x35383f, 0xf1ede1                                                 # Wellenpflaster
GRU, GRU2, ORA = 0x4d7f45, 0x6d9a4c, 0xf39a26
GND, PFL, PFL2, SAND_ = 0xb7ad72, 0xddd2b6, 0xc9bb99, 0xe2cc98
PFEF, KURK, ZIMT, NELK, ROTP = 0x3a332e, 0xf0b428, 0xa9622f, 0x6e3a2a, 0xc23a2c   # Gewürze
HAUT, HAUT2, HAUT3, HAUT4 = 0xe2ab7e, 0xc48a5c, 0xefc49e, 0x8a5a3a
RO = (0x8a5230, 0xc9c1b6, 0x3a2b24, 0xb87a45, 0xe9e2d5)                      # Pferdefarben
def fl(k, c, P, m=None): k.add(P, [tuple(range(len(P)))], c, m or mt(c), jit=.03)      # eine Seite, Punkte gegen den Uhrzeigersinn
def two_(k, c, P): n = tuple(range(len(P))); k.add(P, [n, n[::-1]], c, mt(c), jit=.03)
def raute(k, p, s, c, ry=0, h=None):
    h = h or s
    with k.at(p, ry): fl(k, c, [(-s, 0, 0), (0, -h, 0), (s, 0, 0), (0, h, 0)])
def rund4(k, f):
    for a in (0, PI / 2, PI, -PI / 2):
        with k.at((0, 0, 0), a): f(a)
def wand(k, W, y0, y1, D, c=KALK):
    """Vier Hauswände, am Rand unterteilt, damit der Schatten in den Ecken bleibt und die Fläche weiß leuchtet"""
    Y = [y0, y0 + .1, y1 - .2, y1]
    for a, w, d in ((0, W, D), (PI, W, D), (PI / 2, D, W), (-PI / 2, D, W)):
        with k.at((0, 0, 0), a): X = [-w / 2, -w / 2 + .17, w / 2 - .17, w / 2]; k.add([(x, y, d / 2) for y in Y for x in X], [(j * 4 + i, j * 4 + i + 1, j * 4 + i + 5, j * 4 + i + 4) for j in range(3) for i in range(3)], c, jit=.02)
# ---------- Zeichen ----------
def sphaere(k, p, r=.14, c=LEI, ry=0, fuss=True, G=None, e=1, n=10, b=None):
    """Armillarsphäre flach, Blick +z: Reif, ovaler Meridian und gewölbter schräger Gleicher (bewusst ohne Kreuzform); G = Abbildung der Punkte (Fahnen, Segel)"""
    G = G or (lambda x, y, o: (x, y, o)); b = b or (MES if c == LEI else c)
    def f(P, o=0., c=c):
        V = [G(x * r, y * r, o) for x, y in P]; fl(k, c, V if e > 0 else V[::-1])
    with k.at(p, ry):
        R = lambda i, q: (math.sin(i / n * TAU) * q, math.cos(i / n * TAU) * q)
        for i in range(n): f([R(i, 1), R(i, .84), R(i + 1, .84), R(i + 1, 1)])
        O = lambda i, q: (math.sin(i / 8 * TAU) * .42 * q, math.cos(i / 8 * TAU) * .88)
        for i in range(8): f([O(i, 1.12), O(i, .8), O(i + 1, .8), O(i + 1, 1.12)], .002)
        B = [(x, .2 * x - .3 * (1 - x * x)) for x in (-.93, -.35, .3, .93)]; [f([(a[0], a[1] - .1), (c_[0], c_[1] - .1), (c_[0], c_[1] + .1), (a[0], a[1] + .1)], .006, b) for a, c_ in zip(B, B[1:])]
        f([(-.1, 1.), (.1, 1.), (0, 1.32)])
        if fuss: f([(-.09, -1.42), (.09, -1.42), (.06, -.98), (-.06, -.98)]); f([(-.3, -1.5), (.3, -1.5), (.3, -1.36), (-.3, -1.36)])
def armillar(k, p, s=.2, c=MES, kern=T, fuss=0.):
    """Armillarsphäre aus Reifen mit Kugel in der Mitte; p = Mitte"""
    with k.at(p, .5, s, .0, .32):
        for q, w, r, ph in ((0, .07, 1., 0), (PI / 2, .07, .97, 0), (0, .0, 1.02, 1)):
            n = 12; V = []; w = w or .14
            for i in range(n):
                a = i / n * TAU; x, y = math.cos(a) * r, math.sin(a) * r
                for e in (1, -1): V.append((x, e * w, y) if ph else (x * math.cos(q) + e * w * math.sin(q), y, x * math.sin(q) - e * w * math.cos(q)))
            F = [(2 * i, 2 * i + 1, (2 * i + 3) % (2 * n), (2 * i + 2) % (2 * n)) for i in range(n)]; k.add(V, F + [f[::-1] for f in F], c if not ph else tint(c, 1.15), jit=.02)
        k.rod(tint(c, .8), (0, -1.12, 0), (0, 1.16, 0), .05, 4); kern and k.ball(kern, (0, 0, 0), .34, 0, 0, m=mt(kern))
    fuss and stange(k, LIOZ, (p[0], p[1] - s - fuss, p[2]), (p[0], p[1] - s * .95, p[2]), s * .22, 6, .6)
def schiffbild(k, p, s=.2, c=BLAU, ry=0, segel=None, wellen_=True):
    """Kleine Karavelle als Bildzeichen"""
    with k.at(p, ry): f = lambda C, P, o=0.: fl(k, C, [(x * s, y * s, o) for x, y in P]); f(c, [(-.8, -.15), (-.55, -.55), (.6, -.55), (.95, -.05), (.5, -.22), (-.4, -.22)]); f(segel or c, [(-.62, .0), (.12, -.1), (-.12, .85)]); f(segel or c, [(.18, -.08), (.72, -.02), (.4, .72)]); wellen_ and [f(BLAU2, [(x, -.78), (x + .2, -.86), (x + .4, -.78), (x + .2, -.68)]) for x in (-.95, -.4, .15, .62)]
def kachel(k, p, w, h, ry=0, motiv='schiff', rahmen=True):
    """Kachelbild (Azulejo): blauer Rahmen, weißes Feld, Schiff, Sphäre oder Rautenmuster; p = Mitte unten in der Wandfläche"""
    with k.at(p, ry):
        rahmen and qd(k, BLAU, (0, -.02, .006), (w + .05, h + .04)); qd(k, LEI, (0, .01, .011), (w - .02, h - .02)); s = min(w, h)
        if motiv == 'schiff': schiffbild(k, (0, h * .5, .016), s * .5)
        elif motiv == 'sphaere': sphaere(k, (0, h * .56, .015), s * .34, BLAU, n=8)
        else:
            nx, ny = max(1, round(w / .13)), max(1, round(h / .13)); [raute(k, ((i + .5) / nx * w - w / 2, (j + .5) / ny * h, .016), w / nx * .42, BLAU if (i + j) % 2 else BLAU2, 0, h / ny * .42) for i in range(nx) for j in range(ny)]
def tau(k, a, b, r=.03, m=6, c=LIOZ3, c2=LIOZ2, n=4):
    """Steinernes Tauwerk: Wulste im Wechsel"""
    A, B = V3(a), V3(b); N = 2 * m; schlauch(k, [c, c2] * m, [tuple(A.lerp(B, i / N)) for i in range(N + 1)], [r * (1.12 if i % 2 else .74) for i in range(N + 1)], n)
def kugel(k, p, r=.07, c=LIOZ3):
    """Steinkugel auf kleinem Sockel"""
    x, y, z = p; bx(k, LIOZ2, p, (r * 1.5, r * .6, r * 1.5)); k.ball(c, (x, y + r * 1.4, z), r, 1 if r > .1 else 0, 0, jit=.02)
# ---------- Dach, Öffnungen, Schornstein ----------
def ziegel(k, p, w, d, h, ry=0, over=.12, band=(0,), walm=1., n=3, grat=True, knauf=True, farben=(ZI, ZI2, ZI3), giebel=KALK):
    """Ziegeldach in Lagen, First entlang x: unten flacher, Ecken hochgezogen, helle Grate; walm 1 = Walmdach, 0 = Satteldach mit gekalktem Giebel"""
    with k.at(p, ry):
        W, D = w / 2 + over, d / 2 + over; U = [i / n for i in range(n + 1)]; Y = [-.05 + (h + .05) * (.82 * u + .18 * u ** 2) for u in U]; hw = lambda u: max(.012, W - walm * D * u); E = [.02 if walm else 0.] + [0.] * n
        R = lambda i, o=0.: [(e * (hw(U[i]) + (o if walm else 0)), Y[i] + E[i] - o * .2, f * (D * (1 - U[i]) + o)) for e, f in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
        for i in range(n):
            c = T if i in band else farben[i % 3]; A, B = R(i, .028 if i else 0.), R(i + 1); V = A + B; F = [(0, 1, 5, 4), (2, 3, 7, 6)] + ([(1, 2, 6, 5), (3, 0, 4, 7)] if walm else [(1, 2, 6, 5), (3, 0, 4, 7)][:0]); F = [q if i < n - 1 or j > 1 else q for j, q in enumerate(F)]; k.add(V, F, c, mt(c), jit=.03)
        A = R(0); k.add(A, [(3, 2, 1, 0)], tint(LIOZ2, .8)); k.add(A + [(x * .985, y - .05, z * .985) for x, y, z in A], [(4, 5, 1, 0), (5, 6, 2, 1), (6, 7, 3, 2), (7, 4, 0, 3)], LIOZ3, jit=.02)
        if not walm:
            for e in (1, -1): x = e * w / 2; P = [(x, 0, d / 2)] + [(x, Y[i] - .012, D * (1 - U[i]) if i else d / 2) for i in range(1, n + 1)] + [(x, Y[i] - .012, -D * (1 - U[i])) for i in range(n - 1, 0, -1)] + [(x, 0, -d / 2)]; fl(k, giebel, P if e > 0 else P[::-1]); [k.beam(LIOZ3, (x + e * over * .9, Y[i] + .02, f * D * (1 - U[i])), (x + e * over * .9, Y[i + 1] + .02, f * D * (1 - U[i + 1])), .05, .06, 0) for i in range(n) for f in (1, -1)]
        t = hw(1); y = h + .015; stange(k, LIOZ3, (-t - .02, y, 0), (t + .02, y, 0), .04, 5, anfang=True, ende=True)
        if grat and walm: [schlauch(k, LIOZ3, [(e * (hw(U[i])), Y[i] + E[i] + .018, f * D * (1 - U[i])) for i in range(n + 1)], [.024] * (n + 1), 3) for e in (1, -1) for f in (1, -1)]
        knauf and [(stange(k, LIOZ, (e * t, h, 0), (e * t, h + .1, 0), .025, 4), k.ball(LIOZ3, (e * t, h + .13, 0), .045, 0, 0)) for e in ((1, -1) if t > .1 else (1,))]
def fen(k, p, w=.2, h=.3, ry=0, laden=T, rahmen=LIOZ3, rund=False, sims=True):
    """Fenster mit Steinrahmen, hellem Kreuz und Läden; p = Unterkante in der Wandfläche"""
    with k.at(p, ry):
        g = lambda a, y0, y1: [(-a, y0), (a, y0)] + ([(math.cos(i / 5 * PI) * a, y1 - a + math.sin(i / 5 * PI) * a) for i in range(6)] if rund else [(a, y1), (-a, y1)]); fl(k, rahmen, [(x, y, .006) for x, y in g(w / 2 + .035, -.03, h + .035)]); fl(k, DU, [(x, y, .012) for x, y in g(w / 2, 0, h)]); qd(k, LEI, (0, 0, .016), (.02, h * .98)); qd(k, LEI, (0, h * .5, .017), (w * .96, .02))
        sims and bx(k, rahmen, (0, -.065, .03), (w + .12, .04, .06), ohne=(3,)); laden and [bx(k, laden, (q * (w * .5 + .075), -.01, .012), (.08, h + .02, .018), ohne=(0, 3)) for q in (1, -1)]
def tuer(k, p, w=.32, h=.6, ry=0, c=T, tauw=True, stufe=True):
    """Rundbogentür im Steinrahmen, darüber Tauwerk mit Kugeln"""
    with k.at(p, ry):
        g = lambda a, y1: [(-a, 0), (a, 0)] + [(math.cos(i / 6 * PI) * a, y1 - a + math.sin(i / 6 * PI) * a) for i in range(7)]; fl(k, LIOZ, [(x, y, .012) for x, y in g(w / 2 + .07, h + .07)]); fl(k, c, [(x, y, .02) for x, y in g(w / 2, h)]); qd(k, tint(HO2, .8), (0, 0, .024), (.014, h * .98)); [qd(k, MES, (0, y, .023), (w * .86, .025)) for y in (h * .2, h * .58)]; perle(k, MES, (.045, h * .42, .035), .02)
        if tauw: a = w / 2 + .055; schlauch(k, [LIOZ3, LIOZ2] * 5, [(math.cos(PI - i / 10 * PI) * a, h - w / 2 + math.sin(i / 10 * PI) * a, .03) for i in range(11)], [.034 if i % 2 else .022 for i in range(11)], 4); [k.ball(LIOZ3, (q * a, h - w / 2 - .03, .035), .04, 0, 0) for q in (1, -1)]
        stufe and bx(k, LIOZ2, (0, 0, .11), (w + .22, .05, .22))
def tor(k, p, w=.66, h=.8, ry=0, c=T):
    """Zweiflügliges Lagertor, blauer Rahmen"""
    with k.at(p, ry): bx(k, LIOZ, (0, 0, 0), (w + .16, h + .09, .03), ohne=(0, 3)); [(bx(k, c, (q * w / 4, 0, .012), (w / 2 - .015, h, .025), ohne=(0, 3)), [bx(k, HOH, (q * w / 4, y, .034), (w / 2 - .04, .05, .012), ohne=(3,)) for y in (h * .16, h * .7)]) for q in (1, -1)]
def schlotrund(k, p, h=.55, r=.1):
    """Runder verzierter Schornstein des Südens: Schlitze, Kegelhut"""
    x, y, z = p; lat(k, [(r * 1.1, -.2), (r, h * .5), (r * 1.25, h * .55), (r * 1.25, h * .62), (r, h * .66), (r, h * .9), (r * 1.3, h * .93), (.02, h * 1.2)], [KALK, BLAU, BLAU, KALK, KALK, KALK2, KALK], 7, p, cap=False); [k.box(DU, (x + math.sin(a) * r * .93, y + h * .77, z + math.cos(a) * r * .93), (.03, h * .17, .02), (0, a, 0), b=0) for a in [(i + .5) / 7 * TAU for i in range(0, 7, 2)]]; k.mark('smoke', (x, y + h * 1.25, z))
def band_(k, W, D, h, y=0., m=None, muster=True, ecken=LIOZ, H=1.):
    """Blaues Kachelband rund ums Haus, vorn weiße Rauten; helle Eckquader"""
    bx(k, BLAU, (0, y, 0), (W + .03, h, D + .03)); bx(k, LEI, (0, y + h, 0), (W + .036, .028, D + .036)); 
    if muster:
        for e, w, d in ((0, W, D), (PI, W, D), (PI / 2, D, W), (-PI / 2, D, W)):
            with k.at((0, 0, 0), e): m_ = max(2, round(w / .24)); [raute(k, ((i + .5) / m_ * w - w / 2, y + h * .54, d / 2 + .021), h * .3, LEI) for i in range(m_)]
    ecken and [bx(k, ecken, (a * (W / 2 - .025), 0, b * (D / 2 - .025)), (.1, H, .1), ohne=(0, 1)) for a in (1, -1) for b in (1, -1)]
def haus(k, p, W=1.2, D=.9, h=.8, dh=.55, ry=0, st=1, tv=(0,), fv=(), fo=(), fh=(0,), fs=(0,), bl=.2, rauch=None, walm=1., band=(0,), tc=T, laden=T, muster=True, over=.12, bild=None, n=3, tauw=True, grat=True, lo=None):
    """Weißes Haus: blaues Kachelband, Eckquader, Gesims mit Tau, Walmdach. st = Geschosse je h hoch · tv, fv = Türen und Fenster vorn unten · fo = Fenster oben · fh hinten · fs an den Seiten (je Geschoss) · rauch = (x, z)"""
    with k.at(p, ry):
        H = h * st; wand(k, W, bl, H, D); band_(k, W, D, bl, 0, None, muster, LIOZ, H); bx(k, LIOZ, (0, H - .07, 0), (W + .1, .07, D + .1), ohne=()); lo = laden if lo is None else lo
        if st > 1: bx(k, BLAU, (0, h - .035, 0), (W + .03, .07, D + .03), ohne=()); bx(k, LEI, (0, h - .012, 0), (W + .037, .024, D + .037), ohne=(0, 1))
        [tuer(k, (x, 0, D / 2 + .018), .3, min(.6, h - .17), 0, tc, tauw) for x in tv]; [fen(k, (x, h * .4, D / 2 + .002), .18, min(.28, h * .34), 0, laden) for x in fv]
        for s in range(1, st): [fen(k, (x, h * s + h * .3, D / 2 + .002), .18, .32 if h > .7 else .26, 0, lo, rund=lo is None) for x in fo]
        for s in range(st): [fen(k, (x, h * s + h * .38, -D / 2 - .002), .17, min(.28, h * .36), PI, laden) for x in fh]; [fen(k, (q * (W / 2 + .002), h * s + h * .38, z), .17, min(.28, h * .36), q * PI / 2, laden, sims=False) for z in fs for q in (1, -1)]
        bild and kachel(k, (bild[0], bild[1], D / 2 + .004), bild[2], bild[3], 0, bild[4]); ziegel(k, (0, H, 0), W, D, dh, 0, over, band, walm, n, grat)
        if rauch: x, z = rauch; schlotrund(k, (x, H + dh * max(.1, 1 - abs(z) / (D / 2 + over)) * .75, z))
# ---------- Steinwerk ----------
def bogen(k, p, w, h, ry=0, c=DU, rand=LIOZ3):
    with k.at(p, ry): g = lambda r, y0: [(-r, 0), (r, 0)] + [(math.cos(i / 6 * PI) * r, y0 + math.sin(i / 6 * PI) * r) for i in range(7)]; fl(k, rand, [(x, y, .006) for x, y in g(w / 2 + .045, h - w / 2)]); fl(k, c, [(x, y, .012) for x, y in g(w / 2, h - w / 2)])
def arkade(k, p, L, h, n, ry=0, tief=.32, c=LIOZ, kn=T):
    """Bogengang auf gedrehten Säulen, p = Mitte unten der Vorderkante"""
    with k.at(p, ry):
        u = L / n; r = u / 2 - .05; ys = h - r - .1; sg = 6
        for i in range(n):
            x = -L / 2 + (i + .5) * u; A = [(math.cos(PI - j / sg * PI) * r + x, ys + math.sin(j / sg * PI) * r) for j in range(sg + 1)]; [k.add([(*A[j], 0), (*A[j + 1], 0), (A[j + 1][0], h, 0), (A[j][0], h, 0)], [(0, 1, 2, 3)], c) for j in range(sg)]; k.add([(x_, y_, z) for z in (0, -.1) for x_, y_ in A], [(j + 1, j, sg + 1 + j, sg + 2 + j) for j in range(sg)], tint(c, .85))
        for i in range(n + 1):
            x = -L / 2 + i * u; a, b = max(x - .05, -L / 2), min(x + .05, L / 2); fl(k, c, [(a, ys, 0), (b, ys, 0), (b, h, 0), (a, h, 0)]); x_ = min(max(x, -L / 2 + .05), L / 2 - .05); schlauch(k, [LIOZ2, LIOZ3, LIOZ2, LIOZ3, kn], [(x_, ys * q, -.05) for q in (0, .22, .42, .62, .82, 1.)], [.062, .04, .05, .04, .045, .07], 6)
        bx(k, c, (0, h, -tief / 2), (L + .04, .06, tief + .04), ohne=())
def zinne(k, x, y, z, b=.2, h=.24, c=LIOZ3, ry=0, t=.07, feld=T):
    """Schildförmige Zinne mit farbigem Feld"""
    with k.at((x, y, z), ry):
        O = [(-b * .3, 0), (b * .3, 0), (b * .5, h * .42), (b * .5, h), (-b * .5, h), (-b * .5, h * .42)]; m = len(O); k.add([(a, q, e * t / 2) for e in (1, -1) for a, q in O], [tuple(range(m)), tuple(range(m, 2 * m))[::-1]] + [(i + m, (i + 1) % m + m, (i + 1) % m, i) for i in range(1, m)], c, jit=.03)
        if feld: [fl(k, feld, [(s * x_, y_, s * (t / 2 + .006)) for x_, y_ in ((0, h * .2), (b * .3, h * .5), (b * .3, h * .84), (-b * .3, h * .84), (-b * .3, h * .5))]) for s in (1, -1)]
def zinnen(k, a, b, y, n, h=.24, t=.07, feld=T, c=LIOZ3):
    """n Schildzinnen von a nach b (x, z)"""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); ry = -math.atan2(b[1] - a[1], b[0] - a[0]); [zinne(k, a[0] + (b[0] - a[0]) * (i + .5) / n, y, a[1] + (b[1] - a[1]) * (i + .5) / n, L / n * .78, h, c, ry, t, feld) for i in range(n)]
def kranz(k, w, d, y, n, m, h=.24, feld=T):
    """Schildzinnen rings um ein Rechteck w × d"""
    a, b = w / 2, d / 2; zinnen(k, (-a, b), (a, b), y, n, h, feld=feld); zinnen(k, (a, -b), (-a, -b), y, n, h, feld=feld); zinnen(k, (a, b), (a, -b), y, m, h, feld=feld); zinnen(k, (-a, -b), (-a, b), y, m, h, feld=feld)
def garita(k, p, r=.17, h=.3, c=T, c2=LIOZ3, a=0., n=8, unten=True):
    """Rundes Wachtürmchen auf Kragstein, gerippte Haube in zwei Farben"""
    with k.at(p, a):
        unten and lat(k, [(.02, -r * 1.7), (r * .7, -r * .7), (r * 1.12, 0)], [LIOZ2, LIOZ], n, cap=False); lat(k, [(r * 1.12, 0), (r * 1.12, .05), (r, .05), (r, h), (r * 1.2, h + .01)], [LIOZ3, LIOZ3, LIOZ, LIOZ3], n, cap=False)
        [k.box(DU, (math.sin(b) * r * .93, h * .62, math.cos(b) * r * .93), (r * .3, h * .42, .03), (0, b, 0), b=0) for b in (TAU / 16 * 1, TAU / 16 * 5, TAU / 16 * 9, TAU / 16 * 13)]
        P = [(r * 1.22, h), (r * 1.16, h + r * .55), (r * .7, h + r * 1.1), (.012, h + r * 1.36)]
        for i in range(n):
            f = c if i % 2 else c2; V = [(math.sin(q / n * TAU) * R, y, math.cos(q / n * TAU) * R) for R, y in P for q in (i, i + 1)]; k.add(V, [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6)], f, mt(f), jit=.02)
        k.ball(LIOZ3, (0, h + r * 1.5, 0), r * .24, 0, 0)
def belem(k, p, w=1., h1=1.5, h2=.8, ry=0, balkon=True, tuer_=True, zn=3, seil=True, ga=.17, spitze=True):
    """Turm in der Art des Torre de Belém: glatter Schaft mit Tauband, Balkon, Schildzinnen, vier runde Wachtürmchen, zurückgesetztes Obergeschoss"""
    with k.at(p, ry):
        stumpf(k, LIOZ2, (0, 0, 0), w * 1.14, w * 1.14, w * 1.04, w * 1.04, .2); bx(k, LIOZ, (0, .2, 0), (w, h1 - .2, w), ohne=(0, 1)); y = h1 * .5; z = w / 2
        def seite(a):
            if seil: tau(k, (-z - .02, y, z + .02), (z + .02, y, z + .02), .04, max(4, round(w * 5)))
            bogen(k, (0, h1 * .62, z + .002), w * .2, h1 * .24) if a else None; [qd(k, DU, (q * w * .28, h1 * .28, z + .006), (.05, .18)) for q in ((1, -1) if a else ())]; [bx(k, LIOZ2, ((i - 1.5) * w * .27, h1 - .12, z + .04), (.08, .12, .1), ohne=(1, 3)) for i in range(4)]
        rund4(k, seite); W = w + .2; bx(k, LIOZ3, (0, h1, 0), (W, .08, W), ohne=()); kranz(k, W - .08, W - .08, h1 + .08, zn, zn, .22)
        tuer_ and tuer(k, (0, 0, z * 1.14 + .004), .32, .56)
        if balkon:
            b = w * .72; yb = h1 * .6; bx(k, LIOZ3, (0, yb, z + .12), (b, .06, .26), ohne=()); [stumpf(k, LIOZ2, (q * b * .32, yb - .14, z + .05), .06, .06, .08, .2, .14) for q in (1, -1)]; bx(k, LIOZ, (0, yb + .06, z + .225), (b, .12, .03)); qd(k, T, (0, yb + .075, z + .243), (b * .9, .08)); arkade(k, (0, yb + .06, z + .22), b, h1 * .28, 3, 0, .22, LIOZ3); ziegel(k, (0, yb + .12 + h1 * .28, z + .1), b, .24, .12, 0, .05, (), 1., 1, False, False, (T, T, T)); sphaere(k, (0, y * .74, z + .008), w * .11, T)
        w2 = w * .66; bx(k, LIOZ, (0, h1 + .08, 0), (w2, h2, w2), ohne=(0, 1)); rund4(k, lambda a: (bogen(k, (0, h1 + h2 * .34, w2 / 2 + .002), w2 * .26, h2 * .44))); y2 = h1 + .08 + h2; bx(k, LIOZ3, (0, y2, 0), (w2 + .14, .07, w2 + .14), ohne=()); kranz(k, w2 + .07, w2 + .07, y2 + .07, 2, 2, .19)
        c = W / 2 - .06; [garita(k, (a * c, h1 + .06, b * c), ga, .34) for a in (1, -1) for b in (1, -1)]
        if spitze: ziegel(k, (0, y2 + .07, 0), w2 - .1, w2 - .1, .34, 0, .0, (0, 1, 2), 1., 2, True, False); armillar(k, (0, y2 + .6, 0), .13)
def ringmauer(k, a, b, h=.95, t=.26, n=None, y=.0):
    """Kalksteinmauer von a nach b (x, z) mit Schildzinnen außen und innen Wehrgang"""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); ry = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), ry): stumpf(k, LIOZ2, (0, 0, 0), L, t + .16, L, t, .2); bx(k, LIOZ, (0, .2, 0), (L, h - .2, t)); bx(k, LIOZ3, (0, h, 0), (L, .05, t + .08), ohne=()); m = n or max(2, round(L / .33)); zinnen(k, (-L / 2, t / 2 - .02), (L / 2, t / 2 - .02), h + .05, m, .22); [stange(k, LIOZ3, (-L / 2, h * .74, e * (t / 2 + .008)), (L / 2, h * .74, e * (t / 2 + .008)), .028, 4) for e in (1, -1)]; [k.box(LIOZ2 if i % 2 else LIOZ3, ((i + .5) / 4 * L - L / 2, h * (.3 + .22 * (i % 2)), e * (t / 2)), (.18, .1, .03), b=0) for i in range(4) for e in (1, -1)]
# ---------- Pflaster, Pflanzen, Leute, Fracht ----------
def wellen(k, p, w, d, ry=0, ab=.25, A=.05):
    """Wellenpflaster: helle Fläche mit schwarzen Wellenbändern quer"""
    with k.at(p, ry):
        X, Z = [[-q / 2, 0, q / 2] for q in (w, d)]; k.add([(x, .068, z) for z in Z for x in X], [(j * 3 + i + 3, j * 3 + i + 4, j * 3 + i + 1, j * 3 + i) for j in (0, 1) for i in (0, 1)], WS, jit=.02); n = max(4, round(w / .19)); m = max(2, round((d - .1) / ab))
        for j in range(m): z0 = (j + .5) / m * d - d / 2; z = lambda i: z0 + A * (1 if i % 2 else -1); x = lambda i: i / n * w - w / 2; k.add([(x(i), .078, z(i) + q) for i in range(n + 1) for q in (.045, -.045)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], SW, jit=.03)
        for e in (1, -1): bx(k, LIOZ2, (e * (w / 2 + .03), 0, 0), (.06, .08, d + .12)); bx(k, LIOZ2, (0, 0, e * (d / 2 + .03)), (w, .08, .06))
def windrose(k, p, r=.6, ry=0):
    """Windrose aus Steinplatten im Boden, acht Strahlen"""
    with k.at(p, ry):
        n = 16; k.add([(math.sin(i / n * TAU) * r, .062, math.cos(i / n * TAU) * r) for i in range(n)], [tuple(range(n))], WS, jit=.02); k.add([(math.sin(i / n * TAU) * r * q, .068, math.cos(i / n * TAU) * r * q) for i in range(n) for q in (1, .9)], [(2 * i, (2 * i + 2) % (2 * n), (2 * i + 3) % (2 * n), 2 * i + 1) for i in range(n)], BLAU, jit=.02)
        for L, o, c, c2, y in ((.6, PI / 4, BLAU2, BLAU, .073), (.86, 0, T, SW, .08)):
            for i in range(4):
                a = o + i * PI / 2; q = .17 * r; P = lambda b, l: (math.sin(b) * l, y, math.cos(b) * l); k.add([(0, y, 0), P(a, L * r), P(a - PI / 4, q), P(a + PI / 4, q)], [(0, 2, 1), (0, 1, 3)][:1], c, mt(c), jit=0); k.add([(0, y, 0), P(a, L * r), P(a + PI / 4, q)], [(0, 1, 2)], c2, mt(c2), jit=0)
def orange(k, p, s=1., topf_=True):
    """Orangenbaum im blau-weißen Kübel"""
    with k.at(p, k.R(0, 3), s): topf_ and lat(k, [(.1, 0), (.14, .17), (.15, .2)], [KALK, BLAU], 8, cap=0x5a4028); y = .18 if topf_ else 0; stange(k, HO2, (0, y, 0), (0, y + .3, 0), .024, 5); k.blob(GRU, (0, y + .46, 0), (.21, .2, .21), 1, .08); [perle(k, ORA, (math.sin(a) * .19, y + h, math.cos(a) * .19), .036) for a, h in ((.3, .42), (1.5, .52), (2.6, .38), (3.8, .5), (5.1, .43))]; perle(k, ORA, (.05, y + .65, .04), .036)
def zypresse(k, p, s=1.):
    with k.at(p, 0, s): stange(k, HO2, (0, 0, 0), (0, .3, 0), .045, 5); lat(k, [(.05, .18), (.17, .45), (.16, .9), (.09, 1.35), (0, 1.7)], [0x3f6b3c, 0x487a42, 0x3f6b3c, 0x558a4b], 7, jit=.1)
def blumen(k, p, w=.5, n=4, ry=0):
    with k.at(p, ry): bx(k, KALK, (0, 0, 0), (w, .11, .16)); bx(k, BLAU, (0, .03, 0), (w + .012, .035, .172), ohne=(0, 1)); [k.ball((GRU, T, GRU2, ROTP)[i % 4], ((i + .5) / n * w - w / 2, .14, 0), (.07, .06, .07), 0, .1, m=mt((GRU, T, GRU2, ROTP)[i % 4])) for i in range(n)]
def lt(k, p, ry=0, c=T, art='barett', s=1., haut=HAUT, haar=0x3a261a):
    """Zierfigur: barett · stroh = Strohhut · tuch = Kopftuch und Schürze · morion = Wache · muetze = Zipfelmütze der Fischer · bar"""
    with k.at(p, ry, s):
        leute(k, (0, 0, 0), 0, c, haut); lat(k, [(.093, .185), (.09, .215)], HO2 if c == T else T, 6, cap=False); art not in ('bar', 'tuch') and k.ball(haar, (0, .42, -.014), .054, 0)
        if art == 'tuch': lat(k, [(.063, .39), (.052, .45), (0, .475)], T if c != T else LEI, 6, (0, 0, -.012)); two_(k, T if c != T else LEI, [(-.05, .42, -.05), (.05, .42, -.05), (0, .3, -.09)]); k.box(LEI if c != LEI else BLAU, (0, .06, .078), (.08, .15, .012), (-.12, 0, 0), b=0)
        elif art == 'stroh': lat(k, [(.125, .435), (.06, .432), (.055, .49), (0, .5)], [0xe0c072, T, 0xe0c072], 8)
        elif art == 'barett': lat(k, [(.058, .43), (.088, .455), (.07, .485), (0, .49)], [HO2 if c == T else T] * 3, 8)
        elif art == 'morion': lat(k, [(.1, .425), (.06, .435), (.052, .48), (0, .505)], [STEEL, STEEL, T], 8); two_(k, T, [(0, .47, .07), (0, .47, -.07), (0, .54, -.03), (0, .54, .03)])
        elif art == 'muetze': k.rod(T if c != T else ROTP, (0, .43, 0), (.06, .52, -.03), .058, 6, .2, m=mt(T if c != T else ROTP))
        else: k.ball(haar, (0, .425, -.012), .056, 0)
def fahne(k, p, h=1.6, w=.6, l=.42, zeichen_=True):
    """Fahne in Spielerfarbe mit heller Armillarsphäre, beidseitig"""
    ry = PI if p[0] > .95 else 0
    with k.at(p, ry):
        stange(k, HO2, (0, 0, 0), (0, h, 0), .026, 6, .75); k.ball(MES, (0, h + .03, 0), .045, 0, 0); U = [0, .25, .5, .75, 1.]; z = [0, .035, -.01, -.045, .01]; y0 = h - .05 - l; N = 4
        def zu(x): u = min(.9999, max(0, x / w)) * N; i = int(u); return z[i] + (z[i + 1] - z[i]) * (u - i)
        k.add([(u * w, y0 + q * l - .03 * u + (.04 if j == 4 and q else -.0), z[j]) for j, u in enumerate(U) for q in (0, 1)], [f for i in range(N) for f in ((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1), (2 * i + 1, 2 * i + 3, 2 * i + 2, 2 * i))], T, 't', jit=.02)
        if zeichen_: [sphaere(k, (0, 0, 0), l * .37, LEI, 0, False, lambda x, y, o, e=e: (x + w * .47, y + y0 + l * .5 - .014, zu(x + w * .47) + e * (.012 + o)), e, 8) for e in (1, -1)]
def gewuerz(k, p, c=KURK, s=1.):
    """Offener Sack mit gehäuftem Gewürz"""
    lat(k, [(.1, 0), (.14, .09), (.12, .2), (.15, .235), (.12, .225)], [0xd8c299, 0xcdb487, 0xe0cda6, 0xcdb487], 7, p, k.R(), False, s=s); lat(k, [(.125, .215), (.07, .28), (0, .32)], c, 7, p, cap=False, s=s)
def kistenstapel(k, p, n=3, ry=0, s=.3):
    """Gestapelte Frachtkisten mit Eisenband, eine mit Spielerfarbe"""
    with k.at(p, ry): [(bx(k, (HO, HOH, HO)[i % 3], (x, y, z), (s, s * .8, s)), bx(k, T if i == 1 else HO2, (x, y + s * .3, z), (s * 1.05, .05, s * 1.05), ohne=(0,))) for i, (x, y, z) in enumerate(((0, 0, 0), (s * 1.15, 0, .03), (s * .55, s * .8, 0), (-s * 1.1, 0, .05), (-s * .5, s * .8, .03))[:n])]
def fass(k, p, s=1.): bar(k, p, s, HO)
def kran(k, p, ry=0, h=1.5, a=.95, last='ballen', rad=True, s=1.):
    """Hafenkran: drehbarer Mast, schräger Ausleger, Tretrad, Last am Seil"""
    with k.at(p, ry, s):
        bx(k, LIOZ2, (0, 0, 0), (.42, .12, .42)); [k.beam(HO2, (q * .17, .12, e * .17), (q * .05, h * .62, e * .05), .06, .06, 0) for q in (1, -1) for e in (1, -1)]; stange(k, HO2, (0, .12, 0), (0, h, 0), .055, 6, .85, ende=True); k.beam(HO, (0, h * .72, -.3), (0, h * 1.12, a), .08, .09, 0); k.beam(HO2, (0, h * .45, .02), (0, h * .92, a * .45), .055, .055, 0); bx(k, T, (0, h * .62, 0), (.16, .13, .16), ohne=()); k.cyl(EIS_, (-.045, h * 1.1, a), .055, .09, 8, 1, (0, 0, -PI / 2)); yl = .34; k.rod(ROPE, (0, h * 1.08, a + .05), (0, yl + .22, a + .05), .012, 3)
        if rad: lat(k, [(.33, -.08), (.33, .08)], HO, 12, (.27, .5, 0), rz=PI / 2, cap=False); lat(k, [(.28, .08), (.28, -.08)], HO2, 12, (.27, .5, 0), rz=PI / 2, cap=False); [k.beam(HOH, (.27, .5 - math.cos(b) * .31, -math.sin(b) * .31), (.27, .5 + math.cos(b) * .31, math.sin(b) * .31), .035, .04, 0) for b in (0, PI / 3, 2 * PI / 3)]; stange(k, EIS_, (.0, .5, 0), (.38, .5, 0), .03, 5, ende=True)
        if last == 'ballen': ballen(k, (0, yl, a + .05), .95)
        elif last == 'kiste': bx(k, HOH, (0, yl, a + .05), (.26, .2, .24), ohne=()); bx(k, T, (0, yl + .08, a + .05), (.27, .045, .25), ohne=())
        elif last == 'stein': bx(k, LIOZ3, (0, yl, a + .05), (.28, .22, .24), ohne=())
def padrao(k, p, s=1.):
    """Wegsäule: runder Schaft auf Stufen, Tauring, darauf ein schlichter Würfel"""
    with k.at(p, 0, s): bx(k, LIOZ2, (0, 0, 0), (.52, .1, .52)); bx(k, LIOZ, (0, .1, 0), (.36, .1, .36)); lat(k, [(.11, .2), (.085, .28), (.08, 1.0), (.12, 1.06), (.12, 1.12)], [LIOZ2, LIOZ3, LIOZ2, LIOZ3], 9); lat(k, [(.084, .6), (.1, .635), (.084, .67)], T, 9, cap=False); bx(k, LIOZ3, (0, 1.12, 0), (.25, .25, .25), (0, PI / 4, 0), ohne=()); rund4(k, lambda a: None)
def boot(k, p, ry=0, s=1., segel=False, leer=False):
    """Fischerboot mit hohem spitzem Bug, bunt gestreift, Auge am Bug; wahlweise mit Lateinersegel"""
    with k.at(p, ry, s):
        S = [(-.72, .06, .2), (-.5, .19, .1), (-.1, .25, .05), (.3, .22, .1), (.62, .1, .26), (.84, .012, .52)]; V = []; [V.extend([(-w, .22 + y, z), (-w * .93, .12 + y * .8, z), (-w * .55, -.06 + y * .5, z), (w * .55, -.06 + y * .5, z), (w * .93, .12 + y * .8, z), (w, .22 + y, z)]) for z, w, y in S]; n = len(S)
        for c, I in ((T, (0, 4)), (LEI, (1, 3)), (BLAU, (2,))): F = [(j * 6 + i, j * 6 + i + 1, j * 6 + i + 7, j * 6 + i + 6) for j in range(n - 1) for i in I]; k.add(V, F, c, mt(c), jit=.03); k.add(V, [f[::-1] for f in F], HO, jit=.05)
        k.add(V[:6], [(5, 4, 3, 2, 1, 0), (0, 1, 2, 3, 4, 5)], HO); [schlauch(k, HO2, [(q * w, .23 + y, z) for z, w, y in S], [.02] * n, 3) for q in (1, -1)]; [bx(k, HOH, (0, .15, z), (.4, .03, .1), ohne=()) for z in (-.32, .1)]; [perle(k, LEI, (q * .13, .33, .56), .03) for q in (1, -1)]
        if segel: stange(k, HO2, (0, .05, .1), (0, 1.0, .1), .025, 5, .7); a, b = (.03, .42, .62), (.03, 1.38, -.38); k.rod(HO, a, b, .018, 4, .6); c = (.1, .34, -.52); m = lambda u, q: tuple(a[i] + (b[i] - a[i]) * u + (c[i] - (a[i] + (b[i] - a[i]) * u)) * q for i in range(3)); [two_(k, T if j == 1 else LEI, [m(0, 0), m(j / 3, 0), m((j + 1) / 3, 0)] if 0 else [m(j / 3, 0), m((j + 1) / 3, 0), tuple(a[i] + (c[i] - a[i]) * (1 - (1 - (j + 1) / 3)) for i in range(3)), tuple(a[i] + (c[i] - a[i]) * (j / 3) for i in range(3))]) for j in range(3)]
        elif not leer: [k.rod(HOH, (q * .08, .2, -.5), (q * .16, .3, .45), .014, 4) for q in (1, -1)]
def stand(k, p, ry=0, art=0, w=.98):
    """Marktstand mit gestreifter Markise: 0 Gewürze, 1 Fisch, 2 blau-weiße Kacheln und Krüge, 3 Orangen und Tuch"""
    with k.at(p, ry):
        bx(k, KALK, (0, 0, .06), (w, .27, .44)); bx(k, BLAU, (0, .07, .06), (w + .014, .12, .454), ohne=(0, 1)); [raute(k, ((i + .5) / 5 * w - w / 2, .13, .291), .04, LEI) for i in range(5)]; bx(k, HOH, (0, .27, .06), (w + .05, .035, .5), ohne=()); [k.rod(HO2, (q * w * .47, 0, z), (q * w * .47, 1.0 if z < 0 else .86, z), .022, 5) for q in (1, -1) for z in (-.28, .36)]; awn(k, (0, 1.0, -.29), w + .14, .72, .15, 6); y = .305
        if art == 0: [gewuerz(k, (x, y - .02, .06), c, .72) for x, c in ((-.36, KURK), (-.12, ROTP), (.12, PFEF), (.36, ZIMT))]
        elif art == 1: bx(k, 0xbfe0ea, (0, y, .06), (w * .9, .03, .38)); [(k.blob((0x9fb4c4, 0x7e98b0, 0xe08a6a)[i % 3], (-.34 + i * .17, y + .055, .06 + .05 * (i % 2)), (.035, .03, .13), 0, .02), two_(k, 0x7e98b0, [(-.34 + i * .17, y + .055, -.05 + .05 * (i % 2)), (-.38 + i * .17, y + .06, -.12 + .05 * (i % 2)), (-.3 + i * .17, y + .06, -.12 + .05 * (i % 2))])) for i in range(5)]
        elif art == 2: [topf(k, (x, y, .06 + z), .62, BLAU if i % 2 else LEI, LEI if i % 2 else BLAU, 1) for i, (x, z) in enumerate(((-.36, 0), (-.16, .08), (.3, .02)))]; kachel(k, (.08, y, .16), .2, .2, 0, 'schiff')
        else: [korb(k, (x, y, .08), .85, c) for x, c in ((-.33, ORA), (-.06, ORA), (.2, 0xf2d94a))]; bx(k, T, (.4, y, .05), (.15, .12, .3))
def moinho(k, p, r=.5, h=1.25, ry=0, flg=.8):
    """Weiße Rundmühle mit blauem Sockel, Kegeldach und vier dreieckigen Tuchsegeln"""
    with k.at(p, ry):
        lat(k, [(r * 1.08, 0), (r * 1.05, .24), (r * 1.05, .27), (r * .88, h)], [BLAU, LEI, KALK], 14, cap=False); lat(k, [(r * 1.04, h - .02), (r * .55, h + .34), (.02, h + .58)], [T, ZI], 14, cap=False); tuer(k, (0, 0, r * 1.05), .28, .5, 0, T, False); [fen(k, (math.sin(a) * r * .95, h * .55, math.cos(a) * r * .95), .15, .2, a, None) for a in (PI / 2, PI, -PI / 2)]; y = h + .14; z = r + .16; stange(k, HO2, (0, y, 0), (0, y, z + .1), .05, 6, ende=True)
        for i in range(4):
            a = PI / 4 + i * PI / 2; f = lambda b, l, o=0.: (math.sin(b) * l, y + math.cos(b) * l, z + o); k.rod(HO, f(a, 0), f(a, flg), .017, 4); two_(k, T if i % 2 else LEI, [f(a, .1, .01), f(a, flg * .97, .01), f(a + .62, flg * .66, .06)]); [k.rod(ROPE, f(a, flg), f(a + PI / 2, flg), .006, 3)]
def pergola(k, p, w=1., d=.7, h=.72, ry=0):
    """Weinlaube auf weißen Pfeilern"""
    with k.at(p, ry): [bx(k, KALK, (q * (w / 2 - .06), 0, e * (d / 2 - .06)), (.11, h, .11)) for q in (1, -1) for e in (1, -1)]; [bx(k, BLAU, (q * (w / 2 - .06), .0, e * (d / 2 - .06)), (.125, .13, .125)) for q in (1, -1) for e in (1, -1)]; [k.beam(HO2, (-w / 2, h + .02, e * (d / 2 - .06)), (w / 2, h + .02, e * (d / 2 - .06)), .05, .05, 0) for e in (1, -1)]; m = 5; [k.beam(HO, ((i + .5) / m * w - w / 2, h + .06, -d / 2 - .05), ((i + .5) / m * w - w / 2, h + .06, d / 2 + .05), .04, .04, 0) for i in range(m)]; [k.blob((GRU, GRU2)[i % 2], (x * w, h + .12, z * d), (.17, .07, .15), 0, .2) for i, (x, z) in enumerate(((-.3, .1), (0, -.15), (.28, .15), (.05, .3), (-.2, -.35)))]; [k.cone(0x6a3a7a, (x * w, h, z * d), .04, -.13, 5) for x, z in ((-.2, .2), (.12, -.1), (.32, .3))]
def amboss(k, p): x, y, z = p; k.cyl(HO2, p, .12, .22, 7); bx(k, EIS_, (x, y + .22, z), (.13, .1, .26)); k.cone(EIS_, (x, y + .27, z + .12), .045, .12, 5, (PI / 2, 0, 0))
def nasenbrunnen(k, p, r=.34, h=.55, s=1.):
    """Brunnen: achteckiges Kachelbecken, gedrehte Säule, Armillarsphäre"""
    with k.at(p, 0, s): lat(k, [(r * 1.08, 0), (r * 1.08, .06), (r, .06), (r, .24), (r * 1.06, .25), (r * 1.06, .29), (r * .84, .29), (r * .84, .2)], [LIOZ2, LIOZ2, BLAU, LIOZ3, LIOZ3, LIOZ3, 0x66b0cc], 8, cap=0x66b0cc, ph=PI / 8); ap = r * math.cos(PI / 8); [raute(k, (math.sin(a) * (ap + .004), .15, math.cos(a) * (ap + .004)), .055, LEI, a) for a in [i * TAU / 8 for i in range(8)]]; schlauch(k, [LIOZ3, LIOZ2, LIOZ3], [(0, .15, 0), (0, .3, 0), (0, .42, 0), (0, h, 0)], [.07, .045, .06, .08], 6, ende=True); armillar(k, (0, h + .15, 0), .14)
# ====================================================================== Haupthallen
def hall_0_60(k):                                                       # Lager: Landungsplatz an der Küste. Langes weißes Haus mit Vorlaube, kleiner Steinturm mit Wachtürmchen, aufs Land gezogenes Boot, gestreifte Hütte, Wegsäule
    bod(k, 5.85, 5.85, GND); sand(k, (0, 0, 1.15), 2.3, 2.9, SAND_)
    haus(k, (-.35, 0, -1.75), 3.0, 1.25, 1.0, .85, 0, 1, (0,), (-1.0, 1.0), (), (-1., 0, 1.), (0,), rauch=(-1.0, -.15), band=(0,)); arkade(k, (-.35, 0, -.76), 2.9, .78, 5, 0, .36); ziegel(k, (-.35, .84, -.95), 2.95, .38, .16, 0, .05, (), 1., 1, False, False)
    with k.at((2.05, 0, -1.55)): stumpf(k, LIOZ2, (0, 0, 0), 1.1, 1.1, 1., 1., .2); bx(k, LIOZ, (0, .2, 0), (.95, 1.35, .95)); tuer(k, (0, 0, .555), .3, .55); rund4(k, lambda a: (bogen(k, (0, .9, .477), .16, .32), tau(k, (-.47, .74, .485), (.47, .74, .485), .035, 6))); bx(k, LIOZ3, (0, 1.55, 0), (1.12, .07, 1.12), ohne=()); kranz(k, 1.04, 1.04, 1.62, 3, 3, .2); garita(k, (-.46, 1.62, .46), .19, .36); garita(k, (.46, 1.62, -.46), .19, .36)
    streifenhaus(k, (-2.15, 0, .55), .95, .95, .62, .6, PI / 2); boot(k, (1.85, .06, .95), -.5, 1.05); [k.beam(HO2, (1.85 + q * .28, 0, .95 + e), (1.85 + q * .1, .16, .95 + e), .05, .05, 0) for q in (1, -1) for e in (.25, -.25)]
    padrao(k, (-.95, 0, .95), 1.1); net(k, (-2.1, 0, 1.75), .95, .55, PI / 2 + .3); [ringstueck(k, (q * 1.75, 0, 2.62), 1.75) for q in (1, -1)]; [(bx(k, LIOZ, (q * .74, 0, 2.62), (.26, .95, .28)), bx(k, LIOZ3, (q * .74, .95, 2.62), (.34, .06, .36), ohne=()), kugel(k, (q * .74, 1.01, 2.62), .12)) for q in (1, -1)]
    kistenstapel(k, (1.0, 0, .05), 3, .2); fass(k, (.62, 0, -.1)); gewuerz(k, (.95, 0, .5), KURK); gewuerz(k, (1.2, 0, .58), ROTP); lt(k, (-.25, 0, .35), .3, T, 'barett'); lt(k, (.55, 0, 1.3), -.9, LEI, 'tuch', 1, HAUT3); lt(k, (1.05, 0, 1.55), 2.2, BLAU, 'muetze', 1, HAUT2); feuerstelle(k, (-.15, 0, 1.55), .75); [fahne(k, (x, 0, z), 2.0) for x, z in ((-2.65, -2.5), (2.65, -.7))]; k.mark('spots', (0, 0, 2.1), PI)
def ringstueck(k, p, L, h=.42, ry=0):
    """Niedrige weiße Hofmauer mit blauem Band und Ziegelkrone"""
    with k.at(p, ry): bx(k, KALK, (0, 0, 0), (L, h, .17), ohne=(0, 1)); bx(k, BLAU, (0, .0, 0), (L + .01, .13, .185)); ziegel(k, (0, h, 0), L, .17, .1, 0, .05, (0,), 0., 1, False, False)
def streifenhaus(k, p, B=.9, L=.9, h=.6, dh=.6, ry=0, tv=True):
    """Fischerhaus der Küste: Bretterwände in Spielerfarbe und Weiß senkrecht gestreift, steiles Satteldach, Giebel nach +z"""
    with k.at(p, ry):
        bx(k, HO2, (0, 0, 0), (B + .08, .1, L + .08)); n = max(5, round(B / .14) | 1); H = lambda x: h + dh * (1 - abs(x) / (B / 2)); X = [i / n * B - B / 2 for i in range(n + 1)]
        for i in range(n):
            a, b = X[i], X[i + 1]; c = T if i % 2 == 0 else LEI
            for e in (1, -1): V = [(a, .1, e * L / 2), (b, .1, e * L / 2), (b, H(b), e * L / 2)] + ([(0, h + dh, e * L / 2)] if a < 0 < b else []) + [(a, H(a), e * L / 2)]; fl(k, c, V[::e])
        m = max(5, round(L / .14) | 1)
        for i in range(m): a, b = i / m * L - L / 2, (i + 1) / m * L - L / 2; c = T if i % 2 == 0 else LEI; [fl(k, c, [(e * B / 2, .1, b), (e * B / 2, .1, a), (e * B / 2, h, a), (e * B / 2, h, b)][::e]) for e in (1, -1)]
        for e in (1, -1):
            o = .11; s = dh / (B / 2); V = [(e * (B / 2 + o), h - s * o + .02, L / 2 + .1), (e * (B / 2 + o), h - s * o + .02, -L / 2 - .1), (0, h + dh + .03, -L / 2 - .1), (0, h + dh + .03, L / 2 + .1)]; fl(k, ZI if e > 0 else ZI2, V[::e]); fl(k, HO2, [(x, y - .035, z) for x, y, z in V][::-e])
            for z in (1, -1): k.beam(LEI, (e * (B / 2 + o), h - s * o, z * (L / 2 + .1)), (0, h + dh + .01, z * (L / 2 + .1)), .04, .07, 0)
        stange(k, LIOZ3, (0, h + dh + .035, -L / 2 - .12), (0, h + dh + .035, L / 2 + .12), .035, 5, anfang=True, ende=True); tv and tuer(k, (0, .04, L / 2 + .008), .24, .46, 0, BLAU, False, False); fen(k, (0, h + dh * .1, L / 2 + .004), .13, .17, 0, None, LEI, sims=False); [fen(k, (e * (B / 2 + .003), .3, 0), .15, .2, e * PI / 2, None, LEI, sims=False) for e in (1, -1)]; fen(k, (0, .3, -L / 2 - .003), .16, .22, PI, None, LEI, sims=False)
def hall_1_60(k):                                                       # Marktflecken: Rathaus mit Bogengang und Kachelwand, seitlich ein Turm mit Wachtürmchen, zwei Bürgerhäuser, Wellenpflaster, Brunnen
    bod(k, 5.88, 5.88, GND); wellen(k, (0, 0, 1.05), 2.3, 2.9)
    with k.at((-.35, 0, -1.7)):
        W, D = 3.0, 1.35; wand(k, W, .2, 1.75, D); band_(k, W, D, .2, 0, None, True, LIOZ, 1.75); arkade(k, (0, 0, D / 2 + .36), W, .86, 5, 0, .38); bx(k, KALK, (0, .92, D / 2 + .18), (W, .83, .36), ohne=(0, 1)); bx(k, LIOZ, (0, 1.68, .18), (W + .1, .07, D + .46), ohne=()); tuer(k, (0, 0, D / 2 + .02), .4, .66, 0, T, False, False); z = D / 2 + .362; [fen(k, (x, 1.08, z), .2, .38, 0, T, LIOZ3, True) for x in (-1.2, -.6, .6, 1.2)]; kachel(k, (0, 1.0, z), .52, .6, 0, 'schiff'); [fen(k, (x, y, -D / 2 - .002), .19, .3, PI, T) for x in (-1.05, 0, 1.05) for y in (.42, 1.15)]; [fen(k, (-W / 2 - .002, y, z_), .19, .3, -PI / 2, T, sims=False) for y in (.42, 1.15) for z_ in (-.3, .3)]; ziegel(k, (0, 1.75, .18), W, D + .36, .95, 0, .14, (0,), 1.); schlotrund(k, (-.7, 2.3, -.35), .6)
    belem(k, (1.95, 0, -1.6), 1.05, 1.95, .75, 0, True, True, 3)
    haus(k, (-2.1, 0, .75), 1.7, 1.05, .74, .6, PI / 2, 2, (-.4,), (.35,), (-.42, .35), (-.4, .4), (0,), rauch=(.35, -.1)); haus(k, (2.1, 0, .75), 1.7, 1.05, .74, .6, -PI / 2, 2, (.4,), (-.35,), (-.35, .42), (-.4, .4), (0,), band=(1,), rauch=(-.35, -.1))
    nasenbrunnen(k, (0, 0, .85), .4, .62); [orange(k, (q * 1.05, 0, 2.35), .9) for q in (1, -1)]; [fahne(k, (q * 1.45, 0, 2.62), 1.9) for q in (1, -1)]; lt(k, (-.6, 0, 1.45), .4, T, 'barett'); lt(k, (.6, 0, 1.75), -.7, LEI, 'tuch', 1, HAUT3); lt(k, (.75, 0, .2), -.4, BLAU, 'barett', 1, HAUT4); lt(k, (-.75, 0, 2.3), 1.2, ROTP, 'stroh', 1, HAUT2); k.mark('spots', (0, 0, 2.3), PI)
def kegelschlot(k, p, r=.55, h=2.6):
    """Großer weißer Kegelschlot der Palastküche von Sintra"""
    lat(k, [(r, 0), (r * .92, h * .2), (r * .62, h * .55), (r * .36, h * .86), (r * .42, h * .88), (r * .42, h * .93), (r * .33, h * .95), (r * .33, h)], [KALK, KALK, KALK, BLAU, LIOZ3, LIOZ3, KALK], 14, p, cap=DU, jit=.02); k.mark('smoke', (p[0], p[1] + h + .08, p[2]))
def hall_2_60(k):                                                       # Königsstadt: Uferpalast. Mittelturm in der Art von Belém, Flügel mit Bogengängen und Kachelbildern, dahinter die zwei Kegelschlote, Ecktürme, Platz mit Wellenpflaster und Sphärenbrunnen
    bod(k, 5.9, 5.9, GND); wellen(k, (0, 0, 1.3), 2.5, 2.7); belem(k, (0, 0, -1.0), 1.3, 2.25, .95, 0, True, True, 4, True, .2)
    for q in (1, -1):
        with k.at((q * 1.5, 0, -1.45)):
            W, D = 1.75, 1.2; wand(k, W, .2, 1.7, D); band_(k, W, D, .2, 0, None, True, LIOZ, 1.7); arkade(k, (0, 0, D / 2 + .34), W, .84, 3, 0, .36); bx(k, KALK, (0, .9, D / 2 + .17), (W, .8, .34), ohne=(0, 1)); z = D / 2 + .342; kachel(k, (q * .1, 1.02, z), .4, .48, 0, 'schiff' if q < 0 else 'sphaere'); [fen(k, (q * .1 + e * .52, 1.05, z), .18, .38, 0, T, LIOZ3, True) for e in (1, -1)]; [fen(k, (x, y, -D / 2 - .002), .19, .3, PI, T) for x in (-.5, .3) for y in (.42, 1.12)]; [fen(k, (q * (W / 2 + .002), y, z_), .19, .3, q * PI / 2, T, sims=False) for y in (.42, 1.12) for z_ in (-.25, .25)]; bx(k, LIOZ, (0, 1.63, .17), (W + .1, .07, D + .44), ohne=()); tau(k, (-W / 2, 1.6, z + .02), (W / 2, 1.6, z + .02), .034, 10); ziegel(k, (0, 1.7, .17), W, D + .34, .78, 0, .13, (0,), 1.)
        haus(k, (q * 2.2, 0, .55), 1.7, 1.0, .72, .55, -q * PI / 2, 2, (0,), (-.5, .5), (-.5, 0, .5), (-.5, .5), (0,), band=(1,), rauch=(q * .3, -.1)); kegelschlot(k, (q * .72, 0, -2.3), .52, 2.85)
        with k.at((q * 2.35, 0, 2.3)): lat(k, [(.44, 0), (.38, .18), (.36, .95), (.46, 1.05), (.46, 1.12)], [LIOZ2, LIOZ, LIOZ2, LIOZ3], 10, cap=LIOZ2); [zinne(k, math.sin(a) * .4, 1.12, math.cos(a) * .4, .19, .2, LIOZ3, a) for a in [(i + .5) / 8 * TAU for i in range(8)]]; [k.box(DU, (math.sin(a) * .35, .55, math.cos(a) * .35), (.06, .24, .04), (0, a, 0), b=0) for a in (0, PI / 2, PI, -PI / 2)]; garita(k, (0, 1.12, 0), .22, .42, unten=False)
        ringstueck(k, (q * 1.45, 0, 2.55), 1.05); orange(k, (q * 1.42, 0, 1.0), .85); fahne(k, (q * .85, 0, 2.7), 2.0)
    nasenbrunnen(k, (0, 0, 1.15), .48, .75); lt(k, (-.75, 0, 1.75), .5, T, 'barett'); lt(k, (.75, 0, .55), -.7, LEI, 'tuch', 1, HAUT3); lt(k, (.8, 0, 2.05), 2.4, BLAU, 'barett', 1, HAUT4); [lt(k, (q * .52, 0, .05), 0, T, 'morion', 1, h) for q, h in ((1, HAUT2), (-1, HAUT))]; k.mark('spots', (0, 0, 2.3), PI)
# ====================================================================== Wohnhäuser
def fhome_60_0(k):                                                      # a: kleines weißes Landhaus mit Kachelband und rundem Schornstein, Orangenbaum
    bod(k, 2.85, 2.85, GND); haus(k, (-.1, 0, -.35), 1.75, 1.05, .82, .6, 0, 1, (-.2,), (.42,), (), (-.45, .45), (0,), rauch=(.5, -.12)); bx(k, KALK, (-.72, 0, .42), (.42, .16, .22)); orange(k, (.95, 0, .75), 1.05, False); lt(k, (.2, 0, .8), .3, LEI, 'tuch', 1, HAUT3); topf(k, (-.95, 0, .75), 1.1, BLAU, LEI, 0); topf(k, (-.72, 0, .9), .8, ZI2, ZI3, 1); fahne(k, (-1.22, 0, 1.1), 1.35, .5, .35)
def fhome_60_0_b(k):                                                    # b: gestreiftes Fischerhaus, Boot, Netz
    bod(k, 2.85, 2.85, SAND_); streifenhaus(k, (-.55, 0, -.4), 1.1, 1.35, .72, .75); boot(k, (.78, .05, .3), .25, .82, True); net(k, (-.75, 0, 1.1), .85, .5, .15); fass(k, (.35, 0, -1.0), .9); korb(k, (.1, 0, .85), .95, 0x9fb4c4); lt(k, (.12, 0, .5), .9, BLAU, 'muetze', 1, HAUT2); fahne(k, (1.2, 0, -1.05), 1.5, .5, .35)
def fhome_60_0_c(k):                                                    # c: Winzerhof: langes niedriges Haus, Weinlaube, Fässer
    bod(k, 2.85, 2.85, GND); haus(k, (0, 0, -.7), 2.2, .85, .72, .52, 0, 1, (-.55,), (.1, .7), (), (-.6, 0, .6), (0,), rauch=(-.85, -.1), band=(1,)); pergola(k, (.45, 0, .45), 1.35, .9, .68); bx(k, HO, (.45, .24, .45), (.6, .04, .3), ohne=()); [bx(k, HO2, (.45 + q * .22, 0, .45), (.05, .24, .22)) for q in (1, -1)]; topf(k, (.5, .28, .45), .5, BLAU, LEI, 1); [fass(k, p, .95) for p in ((-1.05, 0, .35), (-.78, 0, .42), (-.95, 0, .65))]; lt(k, (-.3, 0, .55), .8, T, 'stroh', 1, HAUT2); fahne(k, (-1.2, 0, 1.1), 1.35, .5, .35)
def fhome_60_1(k):                                                      # a: zweistöckiges Stadthaus mit Kachelbild, Balkon und Anbau
    bod(k, 2.9, 2.9, GND); haus(k, (-.35, 0, -.35), 1.35, 1.15, .76, .62, 0, 2, (-.3,), (.32,), (-.32,), (-.35, .35), (0,), bild=(.32, .98, .32, .38, 'schiff'), rauch=(.35, -.15)); balkon(k, (-.32, .82, .23), .62); haus(k, (.85, 0, -.5), .95, .85, .68, .45, 0, 1, (0,), (), (), (0,), (0,), band=(1,)); orange(k, (.95, 0, .55), .85); blumen(k, (-.95, 0, .85), .55, 4); lt(k, (.15, 0, .85), .4, T, 'barett'); fahne(k, (1.25, 0, 1.15), 1.6, .5, .36)
def balkon(k, p, w=.6, ry=0, t=.2):
    """Kleiner Balkon mit Gitter in Spielerfarbe"""
    with k.at(p, ry): bx(k, LIOZ3, (0, 0, t / 2), (w, .05, t), ohne=()); [bx(k, T, (q * (w / 2 - .02), .05, t / 2), (.03, .19, t)) for q in (1, -1)]; bx(k, T, (0, .22, t - .015), (w, .035, .035), ohne=()); m = max(3, round(w / .11)); [bx(k, EIS_, ((i + .5) / m * w - w / 2, .05, t - .015), (.02, .17, .02), ohne=(0, 1)) for i in range(m)]
def fhome_60_1_b(k):                                                    # b: Werkstatt des Kachelmalers: Haus voller Kacheln, Brennofen, Bilder zum Trocknen
    bod(k, 2.9, 2.9, GND); haus(k, (-.5, 0, -.45), 1.5, 1.1, .92, .66, 0, 1, (-.32,), (), (), (-.4, .4), (0,), bild=(.3, .3, .55, .5, 'muster'), band=(1,)); lat(k, [(.42, 0), (.44, .32), (.3, .6), (.13, .74), (.12, 1.05)], [KALK, BLAU, KALK, LIOZ2], 10, (.92, 0, -.75), cap=DU); bx(k, EMBER, (.92, .06, -.34), (.2, .2, .05), m='g'); k.mark('smoke', (.92, 1.12, -.75)); k.mark('fire', (.92, .2, -.3))
    for i, (x, m) in enumerate(((-.7, 'schiff'), (-.12, 'sphaere'), (.46, 'muster'))):
        with k.at((x, 0, .75), .08 * (i - 1)): k.beam(HO2, (-.16, 0, .06), (-.1, .62, -.04), .035, .035, 0); k.beam(HO2, (.16, 0, .06), (.1, .62, -.04), .035, .035, 0); k.beam(HO2, (0, 0, -.2), (0, .56, -.05), .035, .035, 0); bx(k, HO, (0, .16, .055), (.42, .4, .025), ohne=()); kachel(k, (0, .18, .069), .36, .36, 0, m)
    lt(k, (.95, 0, .35), -.8, LEI, 'barett', 1, HAUT4); topf(k, (1.1, 0, .8), .8, BLAU, LEI, 2); topf(k, (1.12, 0, .55), .8, LEI, BLAU, 0); fahne(k, (1.28, 0, 1.15), 1.6, .5, .36)
def fhome_60_1_c(k):                                                    # c: Haus des Lotsen: Dachterrasse mit Fernrohr, Außentreppe
    bod(k, 2.9, 2.9, GND)
    with k.at((-.3, 0, -.4)): W, D, H = 1.6, 1.2, .95; wand(k, W, .2, H, D); band_(k, W, D, .2, 0, None, True, LIOZ, H); bx(k, LIOZ2, (0, H, 0), (W + .08, .06, D + .08), ohne=()); [(bx(k, KALK, (0, H + .06, e * (D / 2 - .02)), (W, .2, .08)), bx(k, T, (0, H + .26, e * (D / 2 - .02)), (W + .04, .05, .13), ohne=())) for e in (1, -1)]; [(bx(k, KALK, (e * (W / 2 - .02), H + .06, 0), (.08, .2, D - .12)), bx(k, T, (e * (W / 2 - .02), H + .26, 0), (.13, .05, D - .15), ohne=())) for e in (1, -1)]; [kugel(k, (a * (W / 2 - .02), H + .31, b * (D / 2 - .02)), .07) for a in (1, -1) for b in (1, -1)]; tuer(k, (-.35, 0, D / 2 + .018)); fen(k, (.25, .38, D / 2 + .002)); [fen(k, (x, .38, -D / 2 - .002), .18, .28, PI) for x in (-.4, .4)]; fen(k, (-W / 2 - .002, .38, 0), .18, .28, -PI / 2); haus(k, (-.35, H + .06, -.2), .7, .6, .5, .38, 0, 1, (0,), (), (), (0,), (), .05, muster=False, band=(0,), n=2, tauw=False); k.beam(HO2, (.42, H + .06, .15), (.42, H + .4, .15), .04, .04, 0); k.rod(MES, (.42, H + .37, 0), (.42, H + .52, .42), .035, 6, 1.35); lt(k, (.42, H + .06, -.2), 0, T, 'barett', .95, HAUT2)
    [bx(k, LIOZ2, (.72, 0, .32 - i * .15), (.4, .13 * (i + 1), .15)) for i in range(7)]; orange(k, (.95, 0, .85), .8); lt(k, (.25, 0, .8), .5, LEI, 'tuch', 1, HAUT3); topf(k, (-1.0, 0, .75), 1., BLAU, LEI, 0); fahne(k, (1.26, 0, -1.1), 1.8, .5, .36)
def fhome_60_2(k):                                                      # a: Kaufmannshaus: ganze Fassade in Kacheln, Bogengang im Erdgeschoss
    bod(k, 2.95, 2.95, GND)
    with k.at((0, 0, -.45)):
        W, D = 1.95, 1.2; wand(k, W, .18, 1.65, D); band_(k, W, D, .18, 0, None, True, LIOZ, 1.65); arkade(k, (0, 0, D / 2 + .32), W, .78, 3, 0, .34); bx(k, KALK, (0, .84, D / 2 + .16), (W, .81, .32), ohne=(0, 1)); z = D / 2 + .322; tuer(k, (0, 0, D / 2 + .018), .34, .6, 0, T, False, False); [fen(k, (x, 1.0, z + .012), .2, .36, 0, T, LIOZ3, True) for x in (-.62, 0, .62)]; [kachel(k, (x, .92, z), .17, .58, 0, 'muster', False) for x in (-.31, .31)]; [fen(k, (x, y, -D / 2 - .002), .19, .28, PI) for x in (-.55, .55) for y in (.36, 1.05)]; [fen(k, (q * (W / 2 + .002), y, 0), .19, .28, q * PI / 2, sims=False) for q in (1, -1) for y in (.36, 1.05)]; bx(k, LIOZ, (0, 1.58, .16), (W + .1, .07, D + .42), ohne=()); ziegel(k, (0, 1.65, .16), W, D + .32, .75, 0, .13, (0,)); schlotrund(k, (.55, 2.05, -.3), .55)
    kistenstapel(k, (-1.0, 0, .85), 3, .1, .27); gewuerz(k, (-.45, 0, .95), KURK); gewuerz(k, (-.2, 0, 1.05), ZIMT); lt(k, (.3, 0, .95), .3, T, 'barett', 1, HAUT2); orange(k, (.98, 0, .75), .75); fahne(k, (1.3, 0, 1.15), 1.6, .52, .38)
def fhome_60_2_b(k):                                                    # b: Landgut mit rundem Eckturm und Kachelbank
    bod(k, 2.95, 2.95, GND); haus(k, (.2, 0, -.5), 1.9, 1.15, .78, .65, 0, 2, (0,), (-.5, .55), (-.5, 0, .55), (-.5, .5), (0,), rauch=(.55, -.2))
    with k.at((-.95, 0, .1)): lat(k, [(.44, 0), (.42, .2), (.42, .23), (.38, .23), (.36, 1.75), (.44, 1.82)], [BLAU, LEI, LEI, KALK, LIOZ3], 12, cap=False); [fen(k, (math.sin(a) * .37, y, math.cos(a) * .37), .14, .24, a, None) for a in (0, PI / 2 * 3, PI) for y in (.5, 1.2)]; lat(k, [(.47, 1.8), (.3, 2.12), (.02, 2.42)], [T, ZI], 12, cap=False); armillar(k, (0, 2.53, 0), .1)
    bx(k, KALK, (.75, 0, .5), (.8, .2, .2)); bx(k, KALK, (.75, 0, .42), (.8, .42, .06)); kachel(k, (.75, .22, .452), .72, .16, 0, 'muster'); lt(k, (.6, .0, .75), .2, LEI, 'tuch', 1, HAUT3); lt(k, (.05, 0, .85), .4, T, 'barett', 1, HAUT); orange(k, (-.35, 0, .95), .75); zypresse(k, (1.22, 0, -.1), .85); fahne(k, (1.28, 0, 1.15), 1.6, .52, .38)
def fhome_60_2_c(k):                                                    # c: Seemannsschenke: zwei Häuser, Weinlaube mit Tischen, Schiffsschild
    bod(k, 2.95, 2.95, GND); haus(k, (-.6, 0, -.55), 1.35, 1.1, .74, .6, 0, 2, (.25,), (-.32,), (-.35, .3), (-.3, .3), (0,), rauch=(-.35, -.15)); haus(k, (.75, 0, -.65), 1.1, .95, .85, .52, 0, 1, (), (.0,), (), (0,), (0,), band=(1,)); pergola(k, (.7, 0, .45), 1.2, .85, .72)
    for x in (.42, 1.0): bx(k, HO, (x, .25, .5), (.36, .045, .34), ohne=()); bx(k, HO2, (x, 0, .5), (.09, .25, .09)); topf(k, (x, .295, .5), .45, BLAU, LEI, 1)
    k.rod(EIS_, (-.02, .82, 0), (-.02, .82, .32), .015, 4); [schiffbild(k, (-.02 + e * .014, .62, .17), .2, BLAU, e * PI / 2, LEI, False) for e in (1, -1)]; bx(k, T, (-.02, .46, .17), (.024, .32, .36), ohne=()); [fass(k, p, .95) for p in ((-1.1, 0, .5), (-.85, 0, .6), (-1.0, 0, .85))]; lt(k, (.7, 0, .82), PI, BLAU, 'muetze', 1, HAUT2); lt(k, (-.3, 0, .75), .5, T, 'barett', 1, HAUT4); fahne(k, (1.3, 0, 1.2), 1.7, .52, .38)
# ====================================================================== Volksbau: Feitoria, der befestigte Handelshof
def uniq_60(k):                                                         # Mauerhof mit Torbogen, Kontor in Kacheln, Lagerhalle mit offenen Toren, Kran mit Tretrad, Gewürzsäcke, Kisten, Wegsäule, Eckturm mit Kanone
    bod(k, 4.45, 4.45, GND); wellen(k, (.05, 0, .55), 1.7, 2.1); A = 2.02
    ringmauer(k, (A, -1.2), (A, A - .3), .62, .2, 7); ringmauer(k, (A - .1, A), (.62, A), .62, .2, 4); ringmauer(k, (-.52, A), (-1.6, A), .62, .2, 3); ringmauer(k, (-A, 1.6), (-A, -1.0), .62, .2, 8)
    for q in (1, -1):
        with k.at((.05 + q * .58, 0, A)): bx(k, LIOZ, (0, 0, 0), (.3, 1.05, .34)); bx(k, LIOZ3, (0, 1.05, 0), (.38, .06, .42), ohne=()); tau(k, (.0, .12, .19), (.0, .98, .19), .04, 5); kugel(k, (0, 1.11, 0), .12)
    with k.at((.05, 0, A)):                                              # Torbogen mit Armillarsphäre
        n = 8; r = .43; P = [(math.cos(PI - i / n * PI) * r, .72 + math.sin(i / n * PI) * r) for i in range(n + 1)]; [k.add([(*P[i], e * .12) for e in (1, -1)] + [(*P[i + 1], e * .12) for e in (1, -1)] + [(P[i][0], 1.32, e * .12) for e in (1, -1)] + [(P[i + 1][0], 1.32, e * .12) for e in (1, -1)], [(0, 2, 6, 4), (3, 1, 5, 7), (2, 0, 1, 3)], LIOZ) for i in range(n)]; bx(k, LIOZ3, (0, 1.32, 0), (1.0, .07, .34), ohne=()); [schlauch(k, [LIOZ3, LIOZ2] * 5, [(math.cos(PI - i / 10 * PI) * .45, .72 + math.sin(i / 10 * PI) * .45, e * .13) for i in range(11)], [.036 if i % 2 else .024 for i in range(11)], 4) for e in (1, -1)]; armillar(k, (0, 1.66, 0), .22, fuss=.08); [zinne(k, q * .38, 1.39, 0, .2, .2) for q in (1, -1)]
    with k.at((-.55, 0, -1.5)):                                          # Lagerhalle
        W, D, H = 2.7, 1.05, 1.15; wand(k, W, .2, H, D); band_(k, W, D, .2, 0, None, True, LIOZ, H); bx(k, LIOZ, (0, H - .07, 0), (W + .1, .07, D + .1), ohne=()); tau(k, (-W / 2, H - .1, D / 2 + .05), (W / 2, H - .1, D / 2 + .05), .034, 14)
        for i, x in enumerate((-.88, 0, .88)): bogen(k, (x, 0, D / 2 + .022), .52, .82, 0, DU, LIOZ); [bx(k, T, (x + q * .36, 0, D / 2 + .035), (.2, .62, .03), (0, 0, 0), ohne=(0, 3)) for q in (1, -1)]; [bx(k, (HOH, HO, HOH)[j], (x + (-.12, .12, 0)[j], (0, 0, .2)[j], D / 2 - .0), (.22, .2, .1), ohne=(0, 3)) for j in range(3)] if i != 1 else [gewuerz(k, (x + u, 0, D / 2 + .08), c, .8) for u, c in ((-.13, KURK), (.12, ROTP))]
        [kachel(k, (x, .5, D / 2 + .004), .22, .34, 0, m) for x, m in ((-.44, 'sphaere'), (.44, 'schiff'))]; [fen(k, (x, .5, -D / 2 - .002), .2, .28, PI) for x in (-.9, 0, .9)]; fen(k, (-W / 2 - .002, .5, 0), .2, .28, -PI / 2); ziegel(k, (0, H, 0), W, D, .72, 0, .13, (0,)); schlotrund(k, (-.9, H + .3, -.1), .5)
    haus(k, (-1.5, 0, .32), 1.5, .85, .72, .5, PI / 2, 2, (.0,), (-.45, .45), (-.45, .45), (-.4, .4), (0,), bild=(0, .84, .4, .42, 'schiff'), band=(1,), rauch=(.4, -.1))      # Kontor
    with k.at((1.5, 0, -1.5)):                                           # Eckturm mit Kanone
        w, h = 1.15, 2.15; stumpf(k, LIOZ2, (0, 0, 0), w * 1.14, w * 1.14, w * 1.02, w * 1.02, .24); bx(k, LIOZ, (0, .24, 0), (w, h - .24, w), ohne=(0, 1)); rund4(k, lambda a: (tau(k, (-w / 2 - .02, h * .52, w / 2 + .02), (w / 2 + .02, h * .52, w / 2 + .02), .042, 8), bogen(k, (0, h * .64, w / 2 + .002), .22, .42), [bx(k, LIOZ2, ((i - 1.5) * .3, h - .13, w / 2 + .04), (.09, .13, .1), ohne=(1, 3)) for i in range(4)])); tuer(k, (0, 0, w * .57 + .004), .32, .58); sphaere(k, (0, .88, w / 2 + .008), .13, T); W = w + .22; bx(k, LIOZ3, (0, h, 0), (W, .09, W), ohne=()); kranz(k, W - .08, W - .08, h + .09, 3, 3, .2); c = W / 2 - .06; [garita(k, (a * c, h + .07, b * c), .19, .4) for a, b in ((1, 1), (-1, 1), (1, -1), (-1, -1))]; kanone(k, (0, h + .09, .1), 0, .95); fahne(k, (-.28, h + .09, -.3), 1.35, .62, .44)
    kran(k, (1.28, 0, .3), -PI / 2 - .35, 1.65, .85, 'ballen'); padrao(k, (.98, 0, -.42), .95); kistenstapel(k, (1.55, 0, 1.25), 3, .3, .28); [fass(k, p, .9) for p in ((1.72, 0, .75), (1.6, 0, 1.68), (1.35, 0, 1.72))]
    [gewuerz(k, p, c) for p, c in (((-.72, 0, 1.45), KURK), ((-.98, 0, 1.55), PFEF), ((-.7, 0, 1.72), ROTP), ((-1.25, 0, 1.45), ZIMT), ((-1.0, 0, 1.8), NELK))]; ballen(k, (-1.55, 0, 1.6)); ballen(k, (-1.7, 0, 1.35), .9); bx(k, HO, (.45, .24, -.55), (.5, .04, .26), ohne=()); [bx(k, HO2, (.45 + q * .2, 0, -.55), (.05, .24, .2)) for q in (1, -1)]; bx(k, MES, (.45, .28, -.55), (.05, .14, .05)); k.beam(MES, (.3, .42, -.55), (.6, .42, -.55), .025, .025, 0); [k.cyl(MES, (.45 + q * .14, .32, -.55), .05, .02, 7) for q in (1, -1)]
    lt(k, (.45, 0, -.3), PI, BLAU, 'barett', 1, HAUT4); lt(k, (-.25, 0, .3), 1.1, T, 'barett', 1, HAUT); lt(k, (.5, 0, .75), -1.4, LEI, 'stroh', 1, HAUT2); lt(k, (-.45, 0, 1.25), .3, ROTP, 'tuch', 1, HAUT3); fahne(k, (-A + .02, 0, 1.95), 1.7); k.mark('spots', (.05, 0, 1.65), PI)
# ====================================================================== Militär
def puppe(k, p, ry=0):
    with k.at(p, ry): stange(k, HO2, (0, 0, 0), (0, .55, 0), .035, 5); k.blob(0xd8bf78, (0, .4, 0), (.1, .15, .08), 0, .1); k.ball(0xd8bf78, (0, .62, 0), .07, 0); k.rod(HO2, (-.22, .48, 0), (.22, .48, 0), .024, 4); k.cyl(T, (0, .34, 0), .108, .06, 7, m='t'); lat(k, [(.11, .65), (.072, .66), (.06, .72), (0, .75)], EIS_, 8)
def klingen(k, p, ry=0, n=4):
    """Ständer mit Entermessern"""
    with k.at(p, ry): [stange(k, HO2, (q * .42, 0, 0), (q * .42, .6, 0), .028, 5, ende=True) for q in (1, -1)]; [k.beam(HO, (-.46, y, 0), (.46, y, 0), .04, .06, 0) for y in (.2, .54)]; [(two_(k, STEEL, [(x + a, y, .045) for a, y in ((-.02, .22), (.02, .22), (.05, .5), (.04, .64), (-.01, .68), (-.02, .5))]), k.box(MES, (x, .19, .045), (.09, .03, .04), b=0), k.rod(HO2, (x, .19, .045), (x, .1, .045), .013, 4)) for x in [(i + .5) / n * .8 - .4 for i in range(n)]]
def n60_barracks_0(k):                                                  # Wache der Seesoldaten: weißes Wachhaus mit Laube, Übungsplatz, kleiner Wachturm
    bod(k, 4.45, 4.45, GND); sand(k, (0, 0, .8), 2.6, 2.2, SAND_); haus(k, (.25, 0, -1.35), 2.6, 1.1, .95, .7, 0, 1, (0,), (-.8, .8), (), (-.8, 0, .8), (0,), rauch=(.8, -.1)); garitaturm(k, (-1.55, 0, -1.4), .36, 1.25)
    [puppe(k, (x, 0, .75), a) for x, a in ((-1.0, .3), (-.3, -.1))]; klingen(k, (1.3, 0, .1), -.4); stand_(k, (1.6, 0, 1.0), -.7, .9, 'spear', 4); lt(k, (-.75, 0, 1.35), PI, T, 'morion'); lt(k, (-.0, 0, 1.4), PI + .4, T, 'morion', 1, HAUT4); lt(k, (.65, 0, .8), -.8, LEI, 'morion', 1, HAUT3); [fahne(k, (q * 2.0, 0, 2.0), 1.6) for q in (1, -1)]; kugeln(k, (-1.85, 0, .4)); fass(k, (-1.85, 0, -.35)); k.mark('spots', (.1, 0, 1.9), PI)
def garitaturm(k, p, r=.4, h=1.4, a=.34):
    """Runder Kalksteinturm mit Schildzinnen und Haube"""
    with k.at(p):
        lat(k, [(r * 1.18, 0), (r * 1.04, .2), (r, h - .12), (r * 1.25, h), (r * 1.25, h + .07)], [LIOZ2, LIOZ, LIOZ2, LIOZ3], 12, cap=LIOZ2); [lat(k, [(r * 1.0, h * q), (r * 1.07, h * q + .035), (r * 1.0, h * q + .07)], LIOZ3, 12, cap=False) for q in (.42,)]; [k.box(DU, (math.sin(b) * r * .97, h * .56, math.cos(b) * r * .97), (.07, .26, .05), (0, b, 0), b=0) for b in (0, PI / 2, PI, -PI / 2)]; m = 8; R = r * 1.14; [zinne(k, math.sin(b) * R, h + .07, math.cos(b) * R, TAU * R / m * .78, .2, LIOZ3, b) for b in [(i + .5) / m * TAU for i in range(m)]]; garita(k, (0, h + .07, 0), r * .62, a, unten=False)
def n60_barracks_1(k):                                                  # Kaserne der Seesoldaten: zweistöckiger Bau mit Bogengang und Kachelbild, Belém-Turm, Flügel
    bod(k, 4.45, 4.45, GND); wellen(k, (.1, 0, .85), 2.3, 1.9)
    with k.at((.45, 0, -1.4)):
        W, D = 2.7, 1.05; wand(k, W, .2, 1.65, D); band_(k, W, D, .2, 0, None, True, LIOZ, 1.65); arkade(k, (0, 0, D / 2 + .32), W, .8, 5, 0, .34); bx(k, KALK, (0, .86, D / 2 + .16), (W, .79, .32), ohne=(0, 1)); z = D / 2 + .322; tuer(k, (0, 0, D / 2 + .018), .36, .62, 0, T, False, False); [fen(k, (x, 1.03, z), .19, .34, 0, T, LIOZ3, True) for x in (-1.08, -.56, .56, 1.08)]; kachel(k, (0, .96, z), .46, .52, 0, 'schiff'); [fen(k, (x, y, -D / 2 - .002), .19, .28, PI) for x in (-.9, 0, .9) for y in (.38, 1.06)]; [fen(k, (W / 2 + .002, y, 0), .19, .28, PI / 2, sims=False) for y in (.38, 1.06)]; bx(k, LIOZ, (0, 1.58, .16), (W + .1, .07, D + .42), ohne=()); ziegel(k, (0, 1.65, .16), W, D + .32, .8, 0, .13, (0,)); schlotrund(k, (.7, 2.05, -.3), .5)
    belem(k, (-1.5, 0, -1.4), .92, 1.75, .6, 0, False, True, 3, True, .16); haus(k, (-1.65, 0, .65), 1.7, .85, .82, .5, PI / 2, 1, (0,), (-.5, .5), (), (-.4, .4), (0,), band=(1,))
    puppe(k, (-.3, 0, .95), .2); puppe(k, (.45, 0, 1.05), -.2); klingen(k, (1.75, 0, .3), -.7); lt(k, (-.3, 0, 1.55), PI, T, 'morion'); lt(k, (.48, 0, 1.6), PI, T, 'morion', 1, HAUT4); lt(k, (1.2, 0, .55), .4, LEI, 'barett', 1, HAUT3); kanone(k, (1.6, 0, 1.25), -.2, .8); kugeln(k, (1.2, 0, 1.6)); [fahne(k, (x, 0, 2.05), 1.65) for x in (-1.0, 2.0)]; k.mark('spots', (.15, 0, 1.95), PI)
def n60_range_0(k):                                                     # Schießplatz der Armbrustschützen
    bod(k, 4.45, 4.45, GND); sand(k, (.5, 0, .2), 2.7, 3.2, SAND_); haus(k, (-1.4, 0, -.5), 1.9, 1.05, .85, .6, PI / 2, 1, (0,), (-.6, .6), (), (-.5, .5), (0,), rauch=(.55, -.1)); [target(k, (x, 0, -1.4), 0) for x in (0, .8, 1.6)]; ringstueck(k, (.8, 0, -1.95), 2.5, .6); stand_(k, (-.2, 0, 1.5), .3, .8, 'bow', 3); [lt(k, (x, 0, 1.0), PI, c, a, 1, h) for x, c, a, h in ((.3, T, 'morion', HAUT), (1.15, LEI, 'stroh', HAUT2))]; ballen(k, (1.75, 0, 1.4)); kistenstapel(k, (1.75, 0, .5), 2, PI / 2, .26); [fahne(k, (x, 0, 2.02), 1.55) for x in (2.02, -.75)]; orange(k, (-1.75, 0, 1.2), .8); k.mark('spots', (.4, 0, 1.9), PI)
def n60_range_1(k):                                                     # Büchsenschule: Schießhalle mit Bögen, Rundturm, Brustwehr mit Schildzinnen
    bod(k, 4.45, 4.45, GND); sand(k, (.55, 0, .3), 2.7, 2.9, SAND_); haus(k, (-1.45, 0, .1), 2.3, 1.1, .74, .6, PI / 2, 2, (0,), (-.7, .7), (-.7, 0, .7), (-.6, .6), (0,), rauch=(-.5, -.1), bild=None); garitaturm(k, (-1.5, 0, -1.65), .42, 1.75)
    [k.add([(.75 + x, y, -1.95 - e * .08) for y in (.16, .3, .8, .95) for x in [e * -q for q in (-1.3, -1.12, 1.12, 1.3)]], [(j * 4 + i, j * 4 + i + 1, j * 4 + i + 5, j * 4 + i + 4) for j in range(3) for i in range(3)], KALK, jit=.02) for e in (1, -1)]; bx(k, KALK, (.75, .9, -1.95), (2.6, .05, .158)); bx(k, BLAU, (.75, 0, -1.95), (2.61, .16, .18)); [fen(k, (.75 + x, .4, -2.032), .17, .26, PI) for x in (-.85, 0, .85)]; [bx(k, LIOZ, (.75 + q * 1.27, 0, -1.95), (.13, .94, .19)) for q in (1, -1)]; arkade(k, (.75, 0, -1.2), 2.6, .85, 4, 0, .3); ziegel(k, (.75, .91, -1.55), 2.6, .8, .42, 0, .1, (0,)); [target(k, (x, 0, -1.6), 0, .95) for x in (0, .75, 1.5)]
    ringmauer(k, (-.4, .75), (1.7, .75), .32, .16, 7); [lt(k, (x, 0, 1.1), PI, c, a, 1, h) for x, c, a, h in ((-.1, T, 'morion', HAUT4), (.6, LEI, 'barett', HAUT3), (1.25, T, 'morion', HAUT2))]; [(k.rod(HO2, (x, .58, 1.05), (x, .6, .72), .02, 4), k.rod(EIS_, (x, .6, .85), (x, .62, .45), .014, 5)) for x in (-.03, .67, 1.32)]; stand_(k, (1.8, 0, 1.5), -.5, .8, 'bow', 3); kugeln(k, (-.55, 0, 1.6)); [fahne(k, (x, 0, 2.02), 1.65) for x in (2.02, -.8)]; k.mark('spots', (.4, 0, 1.9), PI)
def boxen(k, W, D, h, n, cs):
    """Offene Pferdeboxen in der Vorderwand (+z): dunkle Bögen, Halbtür in Spielerfarbe, Pferdeköpfe"""
    from nations import roskopf
    for i in range(n):
        x = (i + .5) / n * W - W / 2; w = W / n - .2; bogen(k, (x, .0, D / 2 + .02), w, h - .16, 0, DU, LIOZ); bx(k, T, (x, 0, D / 2 + .035), (w, .3, .03), ohne=(0, 3)); bx(k, LEI, (x, .26, D / 2 + .05), (w, .04, .02), ohne=(3,)); c = cs[i % len(cs)]
        if c: roskopf(k, (x, .33, D / 2 - .01), c, .82)
def n60_stable_0(k):                                                    # Pferdestall mit Bogenboxen und Koppel
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.35), 3.5, 1.1, .95, .65, 0, 1, (), (), (), (-1.2, -.4, .4, 1.2), (0,))
    with k.at((0, 0, -1.35)): boxen(k, 3.3, 1.1, .92, 5, (RO[0], None, RO[1], RO[3], RO[2]))
    zaun(k, ((.35, .1), (2.0, .1), (2.0, 1.75), (.35, 1.75), (.35, .1))); nag(k, (1.2, 0, .95), 1.9, RO[1], .85, False, 0xf0ece2); trough(k, (-.55, 0, .2), 0, .8); ballen(k, (-1.75, 0, .1), 1.2, STRAW); ballen(k, (-1.6, 0, .4), 1.1, STRAW); lt(k, (-.6, 0, .7), PI, T, 'stroh', 1, HAUT2); lt(k, (-1.2, 0, 1.3), .6, LEI, 'barett', 1, HAUT4); nag(k, (-.55, 0, 1.35), -.7, RO[0], .85); [fahne(k, (q * 2.02, 0, 2.05), 1.55) for q in (1, -1)]; k.mark('spots', (-.2, 0, 1.85), PI)
def zaun(k, P, h=.42):
    """Koppelzaun: weiße Pfeiler mit Kugeln, zwei Holme"""
    j = 0
    for (a, b), (c, d) in zip(P, P[1:]):
        L = math.hypot(c - a, d - b); m = max(1, round(L / .8))
        for i in range(m): t = i / m; x, z = a + (c - a) * t, b + (d - b) * t; bx(k, KALK, (x, 0, z), (.11, h, .11)); bx(k, T if j % 2 else BLAU, (x, h, z), (.13, .045, .13), ohne=()); j += 1
        [k.beam((HOH, HO)[i], (a, h * (.42 + .4 * i), b), (c, h * (.42 + .4 * i), d), .035, .05, 0) for i in (0, 1)]
def n60_stable_1(k):                                                    # Reitschule: Reithalle mit Kachelbild, zwei Stallflügel, Reitbahn
    bod(k, 4.45, 4.45, GND); sand(k, (0, 0, .75), 1.8, 2.4, SAND_); haus(k, (0, 0, -1.4), 3.7, 1.25, 1.25, .85, 0, 1, (), (-1.5, -.95, .95, 1.5), (), (-1.2, -.4, .4, 1.2), (-.25, .25), band=(0,)); tor(k, (0, 0, -.765), .72, .8); kachel(k, (0, .92, -.773), .9, .22, 0, 'muster'); armillar(k, (0, 2.32, -1.4), .17)
    for q in (1, -1):
        haus(k, (q * 1.6, 0, .55), 2.0, .85, .82, .5, -q * PI / 2, 1, (), (), (), (-.5, .5), (0,), band=(1,))
        with k.at((q * 1.6, 0, .55), -q * PI / 2): boxen(k, 1.85, .85, .8, 3, ((RO[4], None, RO[0]), (RO[3], RO[1], None))[q > 0])
    nag(k, (-.15, 0, .5), .5, RO[4], .9, True, 0xfaf6ee); lt(k, (.4, 0, .95), -1.2, T, 'barett', 1, HAUT2); lt(k, (-.5, 0, 1.45), .6, LEI, 'stroh', 1, HAUT4); [(bx(k, LIOZ, (q * .62, 0, 1.95), (.2, .7, .2)), kugel(k, (q * .62, .7, 1.95), .1)) for q in (1, -1)]; [fahne(k, (q * .95, 0, 2.08), 1.75) for q in (1, -1)]; k.mark('spots', (0, 0, 1.7), PI)
def n60_market_0(k):                                                    # Hafenmarkt: kleine Halle mit Bogengang, drei Stände, Brunnen
    bod(k, 4.45, 4.45, GND); sand(k, (0, 0, .7), 3.6, 2.7, PFL); haus(k, (0, 0, -1.55), 2.9, .95, .95, .62, 0, 1, (-.7, .7), (0,), (), (-.9, 0, .9), (0,), rauch=(1.0, -.1)); arkade(k, (0, 0, -.72), 2.85, .74, 5, 0, .34); ziegel(k, (0, .8, -.9), 2.9, .36, .14, 0, .05, (), 1., 1, False, False, (ZI2,) * 3)
    stand(k, (-1.62, 0, .2), PI / 2, 0); stand(k, (1.62, 0, .2), -PI / 2, 1); stand(k, (-1.62, 0, 1.4), PI / 2, 3); nasenbrunnen(k, (1.45, 0, 1.45), .32, .5); lt(k, (-.6, 0, .55), -1.2, T, 'tuch', 1, HAUT3); lt(k, (.6, 0, .4), 1.2, LEI, 'stroh', 1, HAUT2); lt(k, (-.35, 0, 1.45), -.9, BLAU, 'barett', 1, HAUT4); gewuerz(k, (.4, 0, 1.3), KURK); korb(k, (.62, 0, 1.5), 1., ORA); [fahne(k, (q * 2.05, 0, 2.05), 1.5) for q in (1, -1)]; k.mark('spots', (.1, 0, 1.95), PI)
def n60_market_1(k):                                                    # Gewürzmarkt der Stadt: zweistöckige Handelshalle mit Kachelwand, vier Stände, Wellenpflaster, Sphärenbrunnen
    bod(k, 4.45, 4.45, GND); wellen(k, (0, 0, .75), 2.3, 2.5)
    with k.at((0, 0, -1.6)):
        W, D = 3.3, .9; wand(k, W, .2, 1.65, D); band_(k, W, D, .2, 0, None, True, LIOZ, 1.65); arkade(k, (0, 0, D / 2 + .34), W, .82, 6, 0, .36); bx(k, KALK, (0, .88, D / 2 + .17), (W, .77, .34), ohne=(0, 1)); z = D / 2 + .342; [tuer(k, (x, 0, D / 2 + .018), .3, .58, 0, T, False, False) for x in (-1.1, 0, 1.1)]; [kachel(k, (x, .98, z), .42, .46, 0, m) for x, m in ((-1.1, 'schiff'), (0, 'sphaere'), (1.1, 'schiff'))]; [fen(k, (x, 1.03, z), .2, .34, 0, T, LIOZ3, True) for x in (-.55, .55)]; [fen(k, (x, y, -D / 2 - .002), .19, .28, PI) for x in (-1.1, 0, 1.1) for y in (.38, 1.06)]; [fen(k, (q * (W / 2 + .002), y, 0), .19, .28, q * PI / 2, sims=False) for q in (1, -1) for y in (.38, 1.06)]; bx(k, LIOZ, (0, 1.58, .17), (W + .1, .07, D + .44), ohne=()); ziegel(k, (0, 1.65, .17), W, D + .34, .7, 0, .13, (0,)); [garita(k, (q * (W / 2), 1.62, z - .02), .15, .3) for q in (1, -1)]
    [stand(k, p, a, i) for i, (p, a) in enumerate((((-1.68, 0, .1), PI / 2), ((1.68, 0, .1), -PI / 2), ((-1.68, 0, 1.3), PI / 2), ((1.68, 0, 1.3), -PI / 2)))]; nasenbrunnen(k, (0, 0, .75), .38, .6); lt(k, (-.72, 0, .6), -1.2, T, 'tuch', 1, HAUT3); lt(k, (.72, 0, 1.1), .9, LEI, 'barett', 1, HAUT4); lt(k, (.05, 0, 1.6), .3, ROTP, 'barett', 1, HAUT2); [fahne(k, (q * 2.08, 0, 2.08), 1.6) for q in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def kraeuter(k, p, w, d, ry=0): beet(k, p, w, d, max(3, round(w / .25)), ry, (0x8e6bd8, GRU, KURK, 0x7a9a55), LIOZ)
def n60_temple_0(k):                                                    # Haus der Heilerin: weißes Haus mit Kachelbild, Kräutergarten, Laube mit Kessel
    bod(k, 4.45, 4.45, GND); haus(k, (-.5, 0, -1.15), 2.3, 1.25, 1.0, .75, 0, 1, (0,), (-.68, .68), (), (-.7, 0, .7), (0,), rauch=(.65, -.15)); heil(k, (-.5, .78, -.5), .125); kraeuter(k, (-1.3, 0, 1.0), 1.2, .5); kraeuter(k, (-1.3, 0, .3), 1.2, .45); pergola(k, (1.4, 0, .4), 1.15, 1.0, .8); kessel(k, (1.4, 0, .4), .8); k.mark('fire', (1.4, .15, .4)); [topf(k, (1.65 + .02 * i, 0, -.6 + i * -.28), .9, (BLAU, LEI)[i % 2], (LEI, BLAU)[i % 2], i % 2) for i in range(3)]; lt(k, (.75, 0, .75), 1., LEI, 'tuch', 1, HAUT3); lt(k, (.05, 0, .85), .2, T, 'tuch', 1, HAUT4); orange(k, (1.6, 0, 1.55), .85); [fahne(k, (q * 2.0, 0, 2.0), 1.5) for q in (1, -1)]; zypresse(k, (1.75, 0, -1.8), .85); k.mark('spots', (.1, 0, 1.8), PI)
def n60_temple_1(k):                                                    # Hospital: dreiflügliger Bau um einen Kreuzgarten mit Bögen, Kuppelsaal, Heilquelle
    bod(k, 4.45, 4.45, GND); wellen(k, (0, 0, 1.05), 1.3, 1.6)
    with k.at((0, 0, -1.15)):
        W, D = 1.55, 1.5; wand(k, W, .2, 1.45, D); band_(k, W, D, .2, 0, None, True, LIOZ, 1.45); bx(k, LIOZ3, (0, 1.45, 0), (W + .16, .08, D + .16), ohne=()); tuer(k, (0, 0, D / 2 + .018), .42, .72); [kachel(k, (q * .52, .36, D / 2 + .004), .26, .5, 0, 'muster') for q in (1, -1)]; [kugel(k, (a * .72, 1.53, b * .7), .08) for a in (1, -1) for b in (1, -1)]; [fen(k, (x, .5, -D / 2 - .002), .2, .4, PI, T, LIOZ3, True) for x in (-.4, .4)]
        lat(k, [(.7, 1.53), (.7, 1.72), (.75, 1.74), (.74, 1.8)], [KALK, LIOZ3, LIOZ3], 12, cap=False); n = 12; P = [(.75, 1.79), (.71, 2.05), (.52, 2.32), (.2, 2.48)]
        for i in range(n): f = T if i % 2 else LIOZ3; V = [(math.sin(q / n * TAU) * R, y, math.cos(q / n * TAU) * R) for R, y in P for q in (i, i + 1)]; k.add(V, [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6)], f, mt(f), jit=.02)
        lat(k, [(.2, 2.44), (.17, 2.66), (.23, 2.68), (0, 2.86)], [KALK, BLAU, T], 8, cap=False); k.ball(MES, (0, 2.88, 0), .05, 0)
    heil(k, (0, 1.16, -.37), .16)
    for q in (1, -1): haus(k, (q * 1.55, 0, -.3), 2.5, .8, .85, .5, -q * PI / 2, 1, (0,), (-.75, .75), (), (-.7, 0, .7), (0,), band=(1,)); arkade(k, (q * .86, 0, -.05), 1.6, .7, 3, -q * PI / 2, .3); bx(k, KALK, (q * 1.0, .74, -.05), (.32, .05, 1.62), ohne=()); bx(k, T, (q * .99, .79, -.05), (.3, .035, 1.6), ohne=())
    lat(k, [(.42, 0), (.4, .2), (.33, .2), (.33, .12)], [BLAU, LIOZ3, 0x6fc4cc], 10, (0, 0, .95), cap=0x7fd4d8); [k.ball(0xe8f4f2, (x, .42 + y, .95 + z), r, 0) for x, y, z, r in ((0, 0, 0, .07), (.1, .1, .04, .055), (-.08, .16, -.05, .05))]; kraeuter(k, (-1.4, 0, 1.5), 1.05, .5); kraeuter(k, (1.4, 0, 1.5), 1.05, .5); lt(k, (.52, 0, 1.45), -.6, LEI, 'tuch', 1, HAUT3); lt(k, (-.5, 0, .35), .9, T, 'tuch', 1, HAUT4); [fahne(k, (q * .82, 0, 2.08), 1.6) for q in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n60_tower_0(k):                                                     # Wachturm: schlanker weißer Rundturm mit Kachelbändern, Laterne und Wachtürmchen
    bod(k, 2.85, 2.85, GND)
    with k.at((0, 0, -.2)):
        lat(k, [(.62, 0), (.56, .22), (.56, .25), (.44, 1.0), (.44, 1.12), (.4, 1.62), (.62, 1.78), (.62, 1.86)], [LIOZ2, LEI, KALK, BLAU, KALK, LIOZ, LIOZ3], 14, cap=LIOZ2); tuer(k, (0, 0, .575), .3, .55); [fen(k, (math.sin(a) * r, y, math.cos(a) * r), .13, .24, a, None) for a, y, r in ((0, 1.24, .435), (PI / 2, .6, .51), (PI, .6, .51), (PI, 1.24, .435), (-PI / 2, .6, .51))]; m = 10; [zinne(k, math.sin(a) * .56, 1.86, math.cos(a) * .56, .27, .22, LIOZ3, a) for a in [(i + .5) / m * TAU for i in range(m)]]; garita(k, (0, 1.86, 0), .27, .5, unten=False); bx(k, EMBER, (0, 2.12, 0), (.3, .16, .3), (0, .4, 0), m='g'); lt(k, (.02, 1.86, .42), .2, T, 'morion', .85)
    fass(k, (.95, 0, -.75)); kistenstapel(k, (-1.0, 0, -.7), 2, .4, .26); kugeln(k, (.85, 0, .5)); fahne(k, (1.2, 0, 1.0), 1.4, .5, .36); feuerstelle(k, (-.95, 0, .45), .7); k.mark('spots', (0, 0, 1.2), PI)
def n60_tower_1(k):                                                     # Turm in der Art des Torre de Belém mit Vorwerk und Geschütz
    bod(k, 2.85, 2.85, GND); belem(k, (0, 0, -.3), 1.2, 2.0, .8, 0, True, True, 3, True, .19); [ringmauer(k, (q * .45, .92), (q * 1.25, .92), .42, .18, 3) for q in (1, -1)]; kanone(k, (-.95, 0, .55), 0, .62); kugeln(k, (.95, 0, .6)); lt(k, (.32, 0, 1.15), .2, T, 'morion', 1, HAUT2); fahne(k, (1.25, 0, 1.2), 1.5, .5, .36); k.mark('spots', (0, 0, 1.25), PI)
# ====================================================================== Schmiede, Schule, Geschützhof, Burg, Lager
def n60_arms_0(k):                                                      # Helm- und Klingenschmiede: Haus mit offener Esse, Morione und Entermesser am Stand
    bod(k, 2.85, 2.85, GND); haus(k, (-.45, 0, -.6), 1.55, 1.1, .85, .6, 0, 1, (-.3,), (.35,), (), (-.35, .35), (0,), band=(0,)); bx(k, KALK, (.98, 0, -1.02), (.72, .75, .12)); [bx(k, KALK, (.98 + q * .32, 0, -.05), (.1, .72, .1)) for q in (1, -1)]; ziegel(k, (.98, .73, -.52), .74, 1.05, .3, 0, .07, (1,), 1., 2, False, False); lat(k, [(.27, 0), (.25, .4), (.13, .62), (.12, 1.65)], [LIOZ2, LIOZ, KALK], 8, (1.02, 0, -.8), cap=DU); bx(k, EMBER, (1.02, .14, -.58), (.2, .15, .05), m='g'); k.mark('smoke', (1.02, 1.75, -.8)); k.mark('fire', (1.02, .28, -.5)); amboss(k, (.85, 0, -.12)); klingen(k, (-.75, 0, .6), 0, 5)
    bx(k, HO, (.1, .32, .75), (.7, .04, .24), ohne=()); [bx(k, HO2, (.1 + q * .28, 0, .75), (.05, .32, .2)) for q in (1, -1)]; [(lat(k, [(.1, .0), (.06, .015), (.055, .08), (0, .12)], STEEL, 8, (.1 + x, .36, .75)), two_(k, T, [(.1 + x, .45, .83), (.1 + x, .45, .67), (.1 + x, .53, .7), (.1 + x, .53, .8)])) for x in (-.22, 0, .22)]; lat(k, [(.15, 0), (.16, .28)], HO, 8, (1.15, 0, .45), cap=0x5f9fb8); lt(k, (.5, 0, .1), 1.0, LEI, 'bar', 1, HAUT4); lt(k, (.65, 0, .85), -.9, T, 'barett', 1, HAUT2); fahne(k, (1.22, 0, 1.05), 1.4, .5, .36); k.mark('spots', (.1, 0, 1.22), PI)
def n60_know_0(k):                                                      # Seefahrerschule: Haus mit Kartenbild, große Armillarsphäre auf dem Turm, Windrose im Hof
    bod(k, 2.85, 2.85, GND); haus(k, (-.35, 0, -.7), 1.6, 1.0, .95, .62, 0, 1, (-.42,), (), (), (-.4, .4), (0,), bild=(.25, .3, .5, .46, 'schiff'), band=(1,))
    with k.at((.88, 0, -.7)): bx(k, LIOZ2, (0, 0, 0), (.86, .16, .86)); bx(k, LIOZ, (0, .16, 0), (.76, 1.35, .76), ohne=(0, 1)); rund4(k, lambda a: (bogen(k, (0, .85, .382), .2, .42), tau(k, (-.38, .7, .39), (.38, .7, .39), .032, 5))); bx(k, LIOZ3, (0, 1.51, 0), (.94, .07, .94), ohne=()); kranz(k, .86, .86, 1.58, 2, 2, .18); armillar(k, (0, 2.12, 0), .36, fuss=.18)
    windrose(k, (.05, 0, .55), .58); bx(k, HO, (-.92, .26, .5), (.5, .045, .36), (0, .15, 0), ohne=()); [bx(k, HO2, (-.92 + q * .18, 0, .5), (.05, .26, .24)) for q in (1, -1)]; bx(k, LEI, (-.92, .305, .5), (.4, .012, .28), (0, .15, 0)); fl(k, BLAU, [(-1.06, .321, .56), (-.98, .321, .6), (-.88, .321, .52), (-1.0, .321, .44)]); lt(k, (-.92, 0, .22), 0, T, 'barett', 1, HAUT3); lt(k, (.72, 0, .75), -1.1, LEI, 'barett', 1, HAUT4); k.beam(HO2, (.95, 0, .3), (.95, .45, .3), .04, .04, 0); k.rod(MES, (.95, .42, .14), (.95, .58, .5), .032, 6, 1.35); fahne(k, (1.22, 0, 1.05), 1.4, .5, .36); k.mark('spots', (.1, 0, 1.2), PI)
def orgelgestell(k, p, ry=0, s=1.):
    """Orgelgeschütz im Hof: Räderlafette mit Reihe von Läufen"""
    with k.at(p, ry, s): [k.beam(HO2, (q * .16, .3, .2), (q * .12, .05, -.6), .06, .07, 0) for q in (1, -1)]; bx(k, HO, (0, .33, .05), (.66, .06, .36), ohne=()); bx(k, T, (0, .39, -.12), (.68, .09, .05), ohne=()); [stange(k, (MES, 0xb8862e)[i % 2], (-.27 + i * .06, .42, -.12), (-.27 + i * .06, .47, .5), .024, 5, ende=True) for i in range(10)]; bx(k, EIS_, (0, .4, .24), (.68, .09, .03), ohne=()); [rad(k, (q * .4, .26, .05), .26, 0, t=.06) for q in (1, -1)]
def n60_siege_0(k):                                                     # Geschützgießerei: Gießhalle, Schmelzofen, Bronzerohre, Orgelgeschütz
    bod(k, 4.45, 4.45, GND); haus(k, (-.85, 0, -1.4), 2.3, 1.2, 1.1, .75, 0, 1, (), (-.8, .8), (), (-.7, 0, .7), (0,), band=(0,)); tor(k, (-.85, 0, -.78), .68, .78); lat(k, [(.5, 0), (.48, .45), (.3, .8), (.19, .95), (.17, 2.1)], [LIOZ2, KALK, LIOZ2, KALK], 10, (.85, 0, -1.5), cap=DU); lat(k, [(.485, .3), (.485, .38)], BLAU, 10, (.85, 0, -1.5), cap=False); bx(k, DU, (.85, .05, -1.04), (.32, .3, .08)); bx(k, EMBER, (.85, .09, -1.02), (.22, .18, .07), m='g'); k.mark('smoke', (.85, 2.2, -1.5)); k.mark('fire', (.85, .22, -.92))
    with k.at((1.72, 0, -1.2)): [k.beam(HO2, (q * .34, 0, e * .34), (q * .06, 1.35, e * .06), .07, .07, 0) for q in (1, -1) for e in (1, -1)]; bx(k, T, (0, 1.32, 0), (.2, .1, .2), ohne=()); k.rod(ROPE, (0, 1.32, 0), (0, .75, 0), .014, 3); k.rod(MES, (0, .68, -.36), (0, .72, .38), .085, 8, .72)
    kanone(k, (-1.35, 0, .75), .15, 1.05); orgelgestell(k, (.25, 0, .85), -.1, 1.05); kanone(k, (1.45, 0, .8), -.15, .95); [k.rod(MES if i % 2 else 0xb8862e, (-1.95 + i * .02, .08 + .13 * (i // 2), -.25 + .15 * (i % 2)), (-1.2 + i * .02, .08 + .13 * (i // 2), -.25 + .15 * (i % 2)), .065, 7, .75) for i in range(4)]; [fass(k, p) for p in ((1.75, 0, .0), (1.95, 0, .22))]; kugeln(k, (-.55, 0, .9), 1.2); kugeln(k, (.9, 0, 1.3), 1.); lt(k, (-.6, 0, .3), -1.2, T, 'morion'); lt(k, (.65, 0, -.35), .7, LEI, 'bar', 1, HAUT4); lt(k, (.95, 0, .2), -.6, BLAU, 'barett', 1, HAUT3); [fahne(k, (q * 2.05, 0, 2.02), 1.55) for q in (1, -1)]; k.mark('spots', (-.1, 0, 1.9), PI)
def n60_castle_0(k):                                                    # Seefestung: hoher Belém-Turm, vorspringendes Bollwerk mit Geschützen, Schildzinnenmauern, vier Rundtürme, Kommandantenhaus
    bod(k, 6.0, 6.0, GND); A = 2.3; wellen(k, (0, 0, 1.35), 1.4, 2.3); [garitaturm(k, (q * A, 0, z), .5, 1.45 if z > 0 else 1.7, .4) for q in (1, -1) for z in (A, -A)]
    ringmauer(k, (A - .5, -A), (-A + .5, -A)); ringmauer(k, (A, A - .5), (A, -A + .5)); ringmauer(k, (-A, -A + .5), (-A, A - .5)); ringmauer(k, (-A + .5, A), (-.78, A)); ringmauer(k, (.78, A), (A - .5, A))
    with k.at((0, 0, A)):                                                # Torbau
        [(bx(k, LIOZ, (q * .6, 0, 0), (.44, 1.45, .8)), stumpf(k, LIOZ2, (q * .6, 0, 0), .5, .9, .44, .82, .18), tau(k, (q * .6, .2, .42), (q * .6, 1.4, .42), .04, 6)) for q in (1, -1)]; bx(k, LIOZ, (0, .98, 0), (.78, .47, .8), ohne=()); [bx(k, EIS_, (-.29 + i * .145, .42, .1), (.03, .58, .03)) for i in range(5)]; [bx(k, EIS_, (0, y, .1), (.76, .03, .03), ohne=()) for y in (.58, .8)]; [sphaere(k, (0, 1.24, e * .406), .13, T, 0 if e > 0 else PI) for e in (1, -1)]; bx(k, LIOZ3, (0, 1.45, 0), (1.76, .08, .94), ohne=()); kranz(k, 1.66, .84, 1.53, 5, 3, .22); [garita(k, (q * .8, 1.5, .4), .16, .32) for q in (1, -1)]
    belem(k, (-.25, 0, -1.05), 1.55, 2.55, 1.0, 0, True, True, 5, True, .23)
    haus(k, (1.4, 0, -1.2), 1.4, .95, .74, .55, 0, 2, (0,), (), (-.35, .35), (-.35, .35), (), rauch=(.3, -.1), band=(0,)); haus(k, (-1.5, 0, .75), 1.4, .75, .75, .42, PI / 2, 1, (0,), (-.42, .42), (), (), (), band=(1,))
    kanone(k, (1.45, 0, 1.4), 0, .85); kugeln(k, (1.1, 0, 1.45)); kanone(k, (1.45, 0, .55), PI / 2, .8); kistenstapel(k, (1.35, 0, -.25), 2, .2, .27); lt(k, (.0, 0, .55), .1, T, 'morion'); lt(k, (-.85, 0, 1.6), 1., T, 'morion', 1, HAUT4); lt(k, (.6, 0, .25), -.6, LEI, 'barett', 1, HAUT3); [hang(k, (q * 1.45, .88, A + .16), .34, .6) for q in (1, -1)]; [fahne(k, (q * .95, 0, 1.75), 2.0) for q in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def n60_store_0(k):                                                     # Speicherhof: weiße Windmühle mit Tuchsegeln, Vorratshaus, Gewürzsäcke und Fässer
    bod(k, 4.4, 2.9, GND); moinho(k, (1.25, 0, -.45), .56, 1.3, 0, .92); haus(k, (-1.0, 0, -.6), 1.95, 1.1, .9, .62, 0, 1, (), (-.68, .68), (), (-.5, .5), (0,), band=(0,)); tor(k, (-1.0, 0, -.03), .6, .68); [gewuerz(k, p, c) for p, c in (((-.1, 0, .55), KURK), ((.12, 0, .75), ROTP), ((-.35, 0, .72), PFEF), ((-.12, 0, .92), ZIMT))]; karre(k, (.75, 0, .75), .2, None, HO, .9); [sck(k, (.75 + x, .26, .75), .8, LEI) for x in (-.15, .12)]; [fass(k, p) for p in ((-1.8, 0, .4), (-1.55, 0, .55), (-1.75, 0, .72))]; kistenstapel(k, (-1.0, 0, .85), 3, 0, .26); lt(k, (.3, 0, .35), .8, T, 'stroh', 1, HAUT2); lt(k, (-.6, 0, .4), -.4, LEI, 'tuch', 1, HAUT3); fahne(k, (2.0, 0, 1.15), 1.35, .5, .36); k.mark('spots', (0, 0, 1.25), PI)
def n60_wood_0(k):                                                      # Schiffszimmerplatz: Spantengerippe auf der Helling, Sägebock, Holzstapel
    bod(k, 4.4, 2.9, GND)
    with k.at((-.95, 0, -.35), PI / 2):
        k.beam(HO2, (0, .14, -.95), (0, .14, .85), .1, .12, 0); k.beam(HO2, (0, .14, .85), (0, .8, 1.15), .09, .1, 0); k.beam(HO2, (0, .14, -.95), (0, .72, -1.05), .09, .1, 0)
        for i in range(7): z = -.8 + i * .26; w = .5 * (1 - ((i - 2.7) / 5.2) ** 2 * 1.25); h = .55 + .05 * abs(i - 3); [schlauch(k, (HOH, HO)[i % 2], [(0, .2, z), (q * w * .75, .28, z), (q * w, .5, z), (q * w * .95, h + .15, z)], [.04, .038, .034, .03], 4) for q in (1, -1)]
        [[schlauch(k, T if j else HO, [(q * .4, .42 + j * .16, -.82), (q * .53, .4 + j * .16, -.2), (q * .5, .42 + j * .16, .35), (q * .3, .48 + j * .16, .78)], [.03] * 4, 4) for q in (1, -1)] for j in (0, 1)]; [bx(k, HO2, (0, 0, z), (.7, .1, .12)) for z in (-.7, 0, .65)]; [k.beam(HO, (q * .75, 0, z), (q * .52, .42, z), .045, .045, 0) for q in (1, -1) for z in (-.45, .3)]
    stp(k, (1.35, 0, -.85), 4, 5, 1.3, .1, 0, 0x7a5c40, HOH); [k.beam(HO2, (1.2 + q * .34, 0, .3 + e * .16), (1.2 + q * .34, .55, .3 - e * .16), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; k.rod(0x8a6844, (.6, .52, .3), (1.85, .52, .3), .1, 7); bx(k, STEEL, (1.22, .48, .3), (.02, .28, .85), (.25, 0, 0), ohne=()); lt(k, (1.22, 0, .85), PI, T, 'bar', 1, HAUT4); lt(k, (1.22, 0, -.2), 0, LEI, 'stroh', 1, HAUT2); brt(k, (-.6, 0, .85), 4, .5, 1.1, 0, HOH, HO); lt(k, (-1.75, 0, .75), 2.4, BLAU, 'muetze'); axe(k, (.35, 0, .9), .4, .3); k.cyl(0x8a6844, (.35, 0, .87), .15, .22, 8); fahne(k, (2.0, 0, 1.1), 1.35, .5, .36); k.mark('spots', (0, 0, 1.25), PI)
def n60_stone_0(k):                                                     # Steinbruch: heller Kalkstein, Kran, Steinmetz an Kugel und Sphäre
    bod(k, 4.4, 2.9, GND); [k.rock(c, p, d, 13) for c, p, d in ((LIOZ2, (-1.15, .34, -.75), (1.0, .85, .55)), (LIOZ, (-.1, .24, -.95), (.75, .6, .4)), (tint(LIOZ2, .92), (-1.8, .18, -.2), (.42, .5, .4)))]; kran(k, (1.15, 0, -.65), -PI / 2 + .5, 1.6, .95, 'stein')
    [bx(k, LIOZ3 if i % 2 else LIOZ, (1.35 + (i % 3) * .28 - (i // 3) * -.14, .2 * (i // 3), .72), (.26, .19, .24)) for i in range(5)]; bx(k, HO, (-.55, 0, .7), (.45, .2, .4)); sphaerenstein(k, (-.55, .2, .7)); kugel(k, (-1.15, 0, .75), .16); kugel(k, (-1.5, 0, .85), .13); schlauch(k, [LIOZ3, LIOZ2] * 4, [(.2 + i * .09, .1, 1.02) for i in range(9)], [.1 if i % 2 else .075 for i in range(9)], 6, anfang=True, ende=True); lt(k, (-.2, 0, .45), -1.1, T, 'stroh', 1, HAUT2); lt(k, (.6, 0, .65), 1.2, LEI, 'bar', 1, HAUT4); [k.rock(GOLD, p, .09, 9) for p in ((-.75, .06, .1), (.2, .06, -.4))]; fahne(k, (2.05, 0, 1.15), 1.35, .5, .36); k.mark('spots', (.2, 0, 1.25), PI)
def sphaerenstein(k, p): k.ball(LIOZ3, (p[0], p[1] + .2, p[2]), .19, 1, 0); [lat(k, [(.195, -.02), (.205, 0), (.195, .02)], T if i else LIOZ2, 12, (p[0], p[1] + .2, p[2]), cap=False, rx=a, rz=b) for i, (a, b) in enumerate(((0, .4), (PI / 2, 0)))]
def n60_harbor_0(k):                                                    # Tejo-Hafen: Kai mit Wellenpflaster, Zollhaus in Kacheln, Leuchtturm mit Haube, Kran, zwei Boote
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, LIOZ2, (0, -.45, -.25), (4.35, .62, 1.05)); [bx(k, SW if i % 2 else WS, (-2.05 + i * .273, .17, -.25), (.262, .03, 1.07)) for i in range(16)]; [stange(k, LIOZ3, (-2.17, .1, .285), (2.17, .1, .285), .045, 5, anfang=True, ende=True)]; haus(k, (-.8, 0, -1.7), 2.2, 1.2, .78, .7, 0, 2, (0,), (-.65, .65), (-.7, .7), (-.6, .6), (0,), bild=(0, .88, .5, .5, 'schiff'), rauch=(.7, -.1))
    with k.at((1.4, 0, -1.75)): lat(k, [(.52, 0), (.46, .2), (.38, 1.0), (.38, 1.12), (.34, 1.7), (.5, 1.8), (.5, 1.87)], [LIOZ2, KALK, BLAU, KALK, LIOZ, LIOZ3], 12, cap=LIOZ2); tuer(k, (0, 0, .47), .28, .52); [fen(k, (math.sin(a) * .36, 1.25, math.cos(a) * .36), .13, .22, a, None) for a in (0, PI / 2, PI)]; garita(k, (0, 1.87, 0), .25, .45, unten=False); bx(k, 0xffc65a, (0, 2.1, 0), (.28, .16, .28), (0, .4, 0), m='g'); [zinne(k, math.sin(a) * .45, 1.87, math.cos(a) * .45, .24, .16, LIOZ3, a) for a in [(i + .5) / 8 * TAU for i in range(8)]]
    [steg(k, x, .62, .25, 2.1, (HO, HOH), HO2) for x in (-1.35, 1.35)]; boot(k, (.0, -.1, 1.3), .06, 1.1, True); boot(k, (-2.0, -.1, 1.25), -.03, .8); kran(k, (.62, .2, -.35), .12, 1.35, .95, 'kiste', True, .85); net(k, (1.6, .205, -.5), .7, .5, .1); [fass(k, p, .9) for p in ((-2.0, .205, -.5), (-1.78, .205, -.35))]; kistenstapel(k, (-1.05, .205, -.5), 3, 0, .25); [gewuerz(k, p, c, .9) for p, c in (((-.45, .205, -.45), KURK), ((-.2, .205, -.5), ROTP))]
    lt(k, (-1.35, .22, .9), 0, T, 'muetze', 1, HAUT2); lt(k, (1.35, .22, 1.2), .2, LEI, 'stroh', 1, HAUT4); lt(k, (.05, .205, -.05), .6, T, 'barett', 1, HAUT3); fahne(k, (2.02, .19, .1), 1.5); fahne(k, (-2.02, .19, .1), 1.5); k.mark('spots', (.1, .2, .1), 0)
# ====================================================================== Mauern
def n60_walls_c(k):                                                     # Eckturm: Kalkstein mit Tauring, Schildzinnen und Haube
    k.ao = .6; k.aos = .5; lat(k, [(.46, 0), (.4, .16), (.37, .82), (.46, .92), (.46, .98)], [LIOZ2, LIOZ, LIOZ2, LIOZ3], 10, cap=LIOZ2); lat(k, [(.375, .5), (.42, .54), (.375, .58)], LIOZ3, 10, cap=False); [k.box(DU, (math.sin(a) * .37, .62, math.cos(a) * .37), (.06, .16, .04), (0, a, 0), b=0) for a in (0, PI / 2, PI, -PI / 2)]; garita(k, (0, .98, 0), .27, .36, unten=False)
def n60_walls_a(k):                                                     # Mauerstück: Kalkstein, Tauleiste, zwei Schildzinnen
    k.ao = .6; k.aos = .35; k.add([(0, 0, .15), (.75, 0, .15), (.75, .7, .1), (0, .7, .1), (0, 0, -.15), (.75, 0, -.15), (.75, .7, -.1), (0, .7, -.1)], [(0, 1, 2, 3), (5, 4, 7, 6)], LIOZ, jit=.05)
    for e in (1, -1): [k.box(LIOZ3 if i % 2 else LIOZ2, (.16 + i * .22, .2 + .16 * (i % 2), e * (.125 - .02 * (i % 2))), (.17, .1, .03), b=0) for i in range(3)]; stange(k, LIOZ3, (0, .56, e * .115), (.75, .56, e * .115), .03, 4)
    k.add([(x, y, z) for x in (0, .75) for y, z in ((.7, .15), (.77, .15), (.77, -.15), (.7, -.15))], [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], LIOZ3, jit=.03); [zinne(k, x, .77, 0, .29, .26, LIOZ3, 0, .1) for x in (.1875, .5625)]
def n60_gates(k):                                                       # Tor: zwei Türme mit Wachtürmchen, dazwischen manuelinischer Bogen mit Armillarsphäre
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for q in (1, -1):
        with k.at((q * 1.95, 0, 0)): bx(k, LIOZ, (0, 0, 0), (.54, .7, .22)); bx(k, LIOZ3, (0, .7, 0), (.54, .07, .3), ohne=()); [zinne(k, x, .77, 0, .24, .26, LIOZ3, 0, .1) for x in (-.13, .13)]
        with k.at((q * 1.22, 0, 0)):
            stumpf(k, LIOZ2, (0, 0, 0), .92, 1.06, .84, .96, .18); bx(k, LIOZ, (0, .18, 0), (.82, 1.2, .94), ohne=(0, 1)); bx(k, LIOZ3, (0, 1.38, 0), (.98, .08, 1.1), ohne=()); kranz(k, .9, 1.02, 1.46, 3, 3, .2); [garita(k, (a * .42, 1.44, b * .48), .15, .3) for a in (1, -1) for b in (1, -1)]; bx(k, LIOZ, (0, 1.46, 0), (.5, .4, .56), ohne=(0, 1)); ziegel(k, (0, 1.86, 0), .5, .56, .34, 0, .07, (0, 1, 2), 1., 2, True, False)
            for e in (0, PI):
                with k.at((0, 0, 0), e): tau(k, (-.42, .72, .485), (.42, .72, .485), .038, 6); bogen(k, (0, .88, .472), .18, .34); kachel(k, (0, .28, .474), .34, .34, 0, 'schiff')
    [bx(k, LIOZ, (q * .73, 0, 0), (.16, 1.3, .3)) for q in (1, -1)]; bx(k, LIOZ, (0, 1.22, 0), (1.62, .3, .36), ohne=()); bx(k, LIOZ3, (0, 1.52, 0), (1.62, .07, .46), ohne=()); [zinne(k, x, 1.59, 0, .24, .22, LIOZ3, 0, .1) for x in (-.6, -.3, .3, .6)]; armillar(k, (0, 1.94, 0), .24, fuss=.1)
    for e in (0, PI):
        with k.at((0, 0, 0), e): tau(k, (-.7, 1.25, .19), (.7, 1.25, .19), .04, 10); [tau(k, (q * .73, .05, .165), (q * .73, 1.2, .165), .036, 7) for q in (1, -1)]; bx(k, T, (0, 1.34, .185), (1.2, .12, .012), ohne=(3,)); [perle(k, MES, (x, 1.4, .2), .03) for x in (-.45, -.15, .15, .45)]
    with k.part('door', (0, 0, 0)):
        for i in range(6): x = -.525 + i * .21; bx(k, (HO, HOH)[i % 2], (x, .03, 0), (.2, 1.12 if i in (2, 3) else 1.06, .07), ohne=())
        [bx(k, HO2, (0, y, 0), (1.27, .075, .11), ohne=()) for y in (.18, .86)]
        for e in (0, PI):
            with k.at((0, 0, 0), e): [bx(k, T, (q * .31, .3, .036), (.5, .5, .012), ohne=(3,)) for q in (1, -1)]; [sphaere(k, (q * .31, .57, .05), .15, LEI, n=8) for q in (1, -1)]
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_60|fhome_60_\d(_[bc])?|uniq_60|n60_\w+)$', n)}
