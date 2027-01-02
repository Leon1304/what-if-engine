# Bauteile der Völkergruppe Natur (Zulu, Māori, Polynesier, Atlanter, Waldgeister, Zwerge), neuer Bildstil. Setzt auf stilextra_orient.py und stilextra_erfunden.py auf, beide bleiben unverändert
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilextra_erfunden import *
from stilextra_orient import holzhof, steinhof, lagerhof, werkhof, hafenhof, an, kissen, buch, NACHT, schirm
from stilextra_antike import strohdach, rundpferch, grabhuegel, block
WEISS = 0xf6efdd
def streif(k, c, P, w, o=(0, 0, 0), m='v', w2=None):
    """Flaches Band entlang der Punkte P auf einer gewölbten Fläche; zeigt vom Punkt o weg (Seile, Ranken, Ornamente). w2 = Breite am Ende"""
    n = len(P); V = []; P = [Vector(p) for p in P]; o = Vector(o)
    for i, p in enumerate(P): d = P[min(i + 1, n - 1)] - P[max(i - 1, 0)]; s = d.cross(p - o).normalized() * ((w + ((w2 if w2 is not None else w) - w) * i / max(1, n - 1)) / 2); V += [tuple(p - s), tuple(p + s)]
    F = []
    for i in range(n - 1):
        f = (2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2); a, b, q = (Vector(V[f[j]]) for j in (0, 1, 2)); F.append(f if (b - a).cross(q - a).dot(P[i] - o) > 0 else tuple(reversed(f)))
    faces(k, V, F, [rgb(c)] * len(F), m)
def zweis(k, V, F, c, m='v'): faces(k, V, [q for f in F for q in (f, tuple(reversed(f)))], [rgb(c)] * (2 * len(F)), m)
def scheib(k, p, r, c, ry=0, n=12, m='v', rz=None): flach_r(k, [(math.sin(i / n * TAU) * r, math.cos(i / n * TAU) * (rz or r)) for i in range(n)], c, p, ry, m)
def flach_r(k, O, c, p, ry=0, m='v'):
    """Beliebiges flaches Vieleck (Umriss in x/y) auf einer Wand, von vorn zu sehen"""
    A = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(O, O[1:] + O[:1]))
    with k.at(p, ry): faces(k, [(x, y, 0) for x, y in O], [tuple(range(len(O))) if A > 0 else tuple(reversed(range(len(O))))], [rgb(c)], m)
def ufer(k, w, d, c, n=16, z=0.): platz(k, (0, 0, z), w, d, c, n=n)
def pfahl(k, p, h, r=.07, c=0x7a5230, spitz=.2, n=6): dreh(k, [c, c, 0xd9b27c], [(r * 1.08, 0), (r, h * .5), (r * .94, h), (0, h + spitz)], n, p=p)
def speer_(k, a, b, c=0xaeb8c4): k.rod(EICHE2, a, b, .022, 4); d = (Vector(b) - Vector(a)).normalized(); k.rod(c, b, tuple(Vector(b) + d * .2), .045, 4, .01)
# ---------- Südsee: Bauteile für Māori (59) und Polynesier (67) ----------
def farnbaum(k, x, z, s=1., g=(0x5d8a3a, 0x6f9c44, 0x4f7a34)):
    """Baumfarn: dunkler schuppiger Stamm, Schirm aus Wedeln"""
    with k.at((x, 0, z), k.R(0, TAU), s): k.tube(0x4a3426, [(0, 0, 0), (.03, .45, 0), (0, .95, .02)], [.085, .06, .07], 7); blattkranz(k, (0, .92, 0), .03, .6, 0, -.02, 9, .22, g, bogen=.3); blattkranz(k, (0, .96, 0), .02, .38, .02, .18, 6, .17, g, ph=.4, bogen=.2)
def spirale(k, p, r, c, ry=0, w=.28, um=1.6, n=14, s=1, m='v', start=0.):
    """Koru: flache Spirale auf einer Wand, rollt sich nach innen ein. s = Drehsinn"""
    with k.at(p, ry):
        V = []
        for i in range(n + 1): t = i / n; a = start + s * t * um * TAU; q = r * (1 - .8 * t); d = r * w * (1 - .45 * t) / 2; V += [(math.cos(a) * (q + d), math.sin(a) * (q + d), 0), (math.cos(a) * (q - d), math.sin(a) * (q - d), 0)]
        F = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) if s > 0 else (2 * i + 1, 2 * i + 3, 2 * i + 2, 2 * i) for i in range(n)]; faces(k, V, F, [rgb(c)] * n, m)
def einbaum_(k, p, ry=0, l=1.6, c=0x8a3a28, steven=None, federn=False, w=.15, innen=0x3a2618, rand=None):
    """Kanu aus einem Stamm mit geschlossenem Innenboden; steven = Farbe der hohen Steven vorn und hinten"""
    with k.at(p, ry):
        rohr(k, c, [(-l / 2, .2, 0, .02, .03), (-l * .38, .1, 0, w * .62, .1), (0, .08, 0, w, .12), (l * .38, .1, 0, w * .62, .1), (l / 2, .2, 0, .02, .03)], 8, 1, up=(0, 1, 0)); O = [(-l * .46, 0), (-l * .36, w * .55), (0, w * .86), (l * .36, w * .55), (l * .46, 0), (l * .36, -w * .55), (0, -w * .86), (-l * .36, -w * .55)]; faces(k, [(x, .182, -z) for x, z in O], [tuple(range(8))], [rgb(innen)])
        for e in (1, -1): k.tube(rand or tint(c, 1.25), [(-l * .47, .19, 0), (-l * .36, .188, e * w * .62), (0, .186, e * w * .95), (l * .36, .188, e * w * .62), (l * .47, .19, 0)], .02, 4)
        [k.box(0xa9784a, (x, .18, 0), (.07, .025, w * 1.9), b=0) for x in (-l * .2, 0, l * .2)]
        if steven is not None: k.tube(steven, [(l * .44, .18, 0), (l * .54, .28, 0), (l * .5, .42, 0), (l * .44, .36, 0)], [.045, .04, .03, .012], 5); k.tube(steven, [(-l * .44, .18, 0), (-l * .53, .36, 0), (-l * .5, .62, 0)], [.045, .035, .015], 5)
        if federn: [k.rod(WEISS, (-l * .5, .6 - i * .09, 0), (-l * .5 - .12, .5 - i * .09, .02), .016, 4, .004) for i in range(4)]
def umu(k, x, z, r=.17, feuer=True):
    """Erdofen: Steinkranz mit Glut"""
    herdstelle(k, (x, 0, z), r, False, feuer, (0x6a6460, 0x7d7670, 0x565250))
def rasenwall(k, p, R, c=(0x9a7858, 0x6f9a46), n=20, zu=.12):
    """Terrassenhügel: R = Liste (Radius, Höhe) je Absatz von unten, Böschung in Erde, Oberseite Gras. Gibt die Oberkante zurück"""
    y = 0.
    with k.at(p):
        for i, (r, h) in enumerate(R): r1 = R[i + 1][0] if i + 1 < len(R) else 0.; dreh(k, [c[0], tint(c[1], .92), c[1]], [(r, y), (r - zu * .8, y + h * .82), (r - zu, y + h), (max(0., r1 - .02), y + h)], n); y += h
    return p[1] + y
def hafen_(k, speicher, c, kaic, pc=EICHE2, z1=2.72, kran_=True, waren=None, c2=(EICHE2, 0x9a6a3c), tau=ROPE, licht=True):
    """Hafen wie hafenhof, aber mit wählbarer Steglänge und eigenen Waren"""
    platz(k, (0, 0, -1.9), 4.3, 2.2, c, n=14); kai(k, *kaic); stege(k, pc=pc, z1=z1, c=c2, tau=tau); speicher(k); kran_ and kran(k, (1.55, .18, -.55), .12, 1.75, 1.2, 'kiste', pc)
    if waren: waren(k)
    else: [korb(k, (x, .2, z), .15, 0xc8b38c, w) for x, z, w in ((-1.9, -.4, (0xa9bcc2, 0x8fa4ac)), (-1.55, -.45, (0xb0603c, 0x8a4a5a)), (.1, -.35, (0xa9bcc2, 0x8fa4ac)))]; sack(k, (-1.78, .2, -.12)); kiste(k, (-.95, .2, -.4), .34, .2)
    netz(k, (.6, .1, -.62), .9, .55); fahne(k, (-2.0, .2, .08), 1.6, .55, .36); licht and [mastlaterne(k, (x, .2, z1 - .2), .7, pc) for x in (1.98, -1.98)]; anker(k, 'laterne', (1.0, .2, 0)); anker(k, 'schlot', (-1.4, 1.5, -2.35), 1.4, .14)
# ---------- Truppenteile (Figurenmaße aus stilkit.py) ----------
def _dunkel(c):
    from stilextra_ostasien import schwarzhaar
    schwarzhaar(c)
def dunkelhaar(c=0x241a17): _dunkel(c)
def alterkopf(k, haut, bart=True, c=0xa9a29a):
    """Kopf mit grauem Haar und Bart"""
    import stilkit as K; alt = list(K.S.HAAR); _dunkel(c); K.kopf(k, haut, None, 'voll' if bart else 'schnurr', haare=False); K.S.HAAR[:] = alt
def wicht_(k, f):
    """Zeichnet f() als wichtiges Teil, das auch aus der Ferne bleibt"""
    import stilkit as K
    with K.wichtig(k): f()
def feder2(k, c, c2, a, l=.2, n=.35, y=.14, r=.085, b=.02):
    """Aufrechte Feder mit andersfarbiger Spitze, im Kopfmaß: a = Winkel ab vorn, n = Neigung nach außen"""
    import stilkit as K; s, z = math.sin(a), math.cos(a); P = lambda t, w: (s * (r + n * l * t), y + l * (t - .18 * n * t * t), z * (r + n * l * t), b * w, .007); K.rohr(k, c, [P(0, .35), P(.35, .95), P(.72, 1.1)], 6, 1, K.mt(c), (.85, 1.1), up=(z, 0, -s)); K.rohr(k, c2, [P(.72, 1.1), P(.92, .75), P(1, .1)], 6, 1, K.mt(c2), up=(z, 0, -s))
def puschel_(k, c, p, r=.03, n=8):
    """Federbündel an Waffen"""
    import stilkit as K; K.rohr(k, c, [(p[0], p[1] - r * 2, p[2], r * .7, r * .7), (p[0], p[1] - r * .7, p[2], r, r), (p[0], p[1] + r * .5, p[2], r * .35, r * .35)], n, 1, K.mt(c), (.8, 1.15), fold=lambda t, h: 1 + (1 - t) * .2 * math.cos(h * 6))
def federkragen(k, C, r=.165, y=.4, zack=13):
    """Kragen aus Federreihen, jede Reihe eigene Farbe, unten gezackt"""
    import stilkit as K; n = len(C); R = lambda t: (.1 + (r - .1) * (1 - t) ** .75); Y = lambda t: y + (.508 - y) * t
    for i, c in enumerate(C): a, b = i / n, min(1, (i + 1.25) / n); K.rohr(k, c, [(0, Y(a), .002, R(a) + .004, (R(a) + .004) * .84), (0, Y(b), .002, R(b), R(b) * .84)], 26, 1, K.mt(c), (.84, 1.1), fold=lambda t, h: 1 + (1 - t) * .07 * math.cos(h * zack))
def blattkranz2(k, C=(0x5d8a3a, 0x7aa648), n=12, l=.06, y=.145, r=.095):
    """Blätterkranz um den Kopf"""
    import stilkit as K
    with K.im_kopf(k): [K.platte(k, C[i % len(C)], [(0, l), (l * .28, l * .33), (0, -l * .33), (-l * .28, l * .33)], .006, (math.sin(a) * r, y, math.cos(a) * r * 1.03), (-.3, a, .5 * (-1) ** i), m=K.mt(C[i % len(C)])) for i in range(n) for a in [i / n * TAU]]
def bluetenkranz(k, C, n=10, y=.14, r=.094, d=.02, kopf_=True):
    """Kranz aus Blüten um den Kopf"""
    import stilkit as K
    def f(): K.reifband(k, 0x4f7a34, y - .008, r - .006, .016); [K.kugel(k, C[i % len(C)], (math.sin(a) * r, y, math.cos(a) * r * 1.03), (d, d * .8, d), 7, K.mt(C[i % len(C)])) for i in range(n) for a in [i / n * TAU]]
    with K.im_kopf(k): f()
def lei(k, C, r=.115, n=14, d=.019):
    """Blumenkette auf der Brust"""
    import stilkit as K; [K.kugel(k, C[i % len(C)], (math.sin(a) * r, .5 - .09 * max(0, math.cos(a)) ** 1.3, math.cos(a) * r * .95 + .012), (d, d * .9, d * .8), 7, K.mt(C[i % len(C)])) for i in range(n) for a in [i / n * TAU]]
def band_(k, s=1, c=None, b=.02, o=.014):
    """Schräges Tuchband über der Brust und dem Rücken, auch in Spielerfarbe"""
    import stilkit as K; c = K.T if c is None else c; P = [(s * (.1 - .2 * t), .5 - .2 * t) for t in [i / 5 for i in range(6)]]
    for e in (1, -1): K.rohr(k, c, [(x, y, (e * (K.vorn_z(y) - .004) + (o if e > 0 else -o - .012)) * (1 - .18 * (abs(x) / .1) ** 3), b, .008) for x, y in P], 6, 1, K.mt(c), up=(0, 0, 1))
