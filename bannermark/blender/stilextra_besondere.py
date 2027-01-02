# Gemeinsame Bauteile der besonderen Völker im neuen Bildstil: Pestärzte (45), Schattenorden (47), Terrakotta-Heer (49), Drachenreiter (50), Himmelsflotte (51), Uhrwerker (52)
#   schiefe Häuser (schraeg), geknickte Hutdächer, Schnabelmasken, Destillen, Glashäuser · Mondzeichen, Spitzbögen, Raben · Tonkrieger, Brennöfen · Drachenschädel, Knochen, Nester · Ballonhüllen, Propeller · Zahnräder, Zifferblätter, Kessel
#   Alles hier ist Zier für stilb_<f>.py, die Zeichen z_… auch für stilf_ und stilg_
import sys, os, contextlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilbaukit import *
from stilextra_nordwest import exerzierhof, schuetzenhof, koppelhof, boxen_, werkhof, holzhof, lagerhof, hafenhof, bruchhof, tor_kern, tuerblatt, rundturm, steine_, leiter_, _balken, _kreis, _teile, z_rabe, standplatz
from stilextra_mittel import schornstein, gaube, frachtschiff
from stilextra_erfunden import segel, haut, stangen, flammen, feuerschale, kruege
from stilextra_altorient import schleifstein
S_, C_ = math.sin, math.cos
WEISS, CREME = 0xf6efdd, 0xf1e6cc
mt = lambda c: 't' if c == T else 'v'
# ---------- Hilfen ----------
@contextlib.contextmanager
def schraeg(k, p=(0, 0, 0), sx=0., sz=0., ry=0):
    """Alles darin lehnt sich: je Meter Höhe um sx nach rechts und sz nach vorn"""
    k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Rotation(ry, 4, 'Y') @ Matrix(((1, sx, 0, 0), (0, 1, 0, 0), (0, sz, 1, 0), (0, 0, 0, 1)))); yield; k.st.pop()
def ringsum(n, r, p=(0, 0, 0), a0=0.): return [(p[0] + S_(a0 + i * TAU / n) * r, p[1], p[2] + C_(a0 + i * TAU / n) * r, a0 + i * TAU / n) for i in range(n)]
def scheibe_(k, c, p, r, ry=0, n=12, m='v', rx=0., d=0.):
    """Runde Fläche, steht aufrecht und zeigt nach ry; d = Wölbung"""
    with k.at(p, ry, 1, rx): dreh(k, c, [(r, 0), (0, max(d, .002))], n, m, r=(PI / 2, 0, 0))
def reifen(k, c, p, r, t=.04, ry=0, n=14, d=.05, rx=0., m='v'):
    """Flacher Ring, aufrecht, von vorn und hinten zu sehen"""
    with k.at(p, ry, 1, rx): dreh(k, [tint(c, .8), c, tint(c, 1.1), tint(c, .75)], [(r - t, -d / 2), (r + t, -d / 2), (r + t, d / 2), (r - t, d / 2), (r - t, -d / 2)], n, m, r=(PI / 2, 0, 0))
def zug(k, c, P, r, n=6, m='v', zu=1.):
    """Rohr aus geraden Stücken durch P, wird zum Ende hin dünner (zu)"""
    q = len(P) - 1; [k.rod(c, a, b, r * (1 - (1 - zu) * i / q), n, (1 - (1 - zu) * (i + 1) / q) / (1 - (1 - zu) * i / q), m=m) for i, (a, b) in enumerate(zip(P, P[1:]))]
def mauerzug(k, a, b, h=.9, t=.34, c=FELS, c2=(FELS2, FELS3), art='block', ck=None, fuss=True, krone=True, gang=None):
    """Gerades Mauerstück von a nach b (x, z) mit Steinen auf beiden Seiten und Zinnen"""
    L = math.dist(a, b); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry):
        kern(k, c, L, h, t); fuss and k.box(tint(c, .84), (0, 0, 0), (L, .16, t + .1), b=0); k.box(tint(c, 1.1), (0, h - .07, 0), (L, .08, t + .07), b=0)
        for q in (0, PI):
            with k.at((0, 0, 0), q): [rel(k, k.pick(c2), (k.R(-.42, .42) * L, k.R(.2, h - .3), t / 2), k.R(.2, .3), .14, .03) for _ in range(max(1, round(L * 2)))]
        if krone: n = max(1, round(L / .42)); [k.box(ck or c2[0], (-L / 2 + L * (i + .5) / n, h, z), (.22, .2, .1), b=0) if art == 'block' else k.cone(ck or c2[0], (-L / 2 + L * (i + .5) / n, h - .02, z), .15, .3, 4, ph=PI / 4) for i in range(n) for z in (t / 2 - .04,)]
def kisten(k, P, c=0xa9743f): [kiste(k, p[:3], p[3] if len(p) > 3 else .3, k.R(-.3, .3), c) for p in P]
# ---------- Zeichen (k, r): flach in der Ebene x-y ----------
def z_maske(k, r, c=WEISS):
    """Schnabelmaske von der Seite: runder Kopf mit Krempe, langer Schnabel, Augenglas"""
    _teile(k, [(-.95, .42), (.55, .42), (.55, .56), (.25, .58), (.18, .98), (-.52, .98), (-.6, .58), (-.95, .56)], r, c); _teile(k, [(-.55, .36), (.3, .36), (.62, .08), (1.05, -.5), (1.0, -.62), (.3, -.2), (.1, -.42), (-.2, -.9), (-.62, -.9), (-.66, -.1)], r, c); _teile(k, [(a * .9 + .0, b * .9 + .1) for a, b in _kreis(0, 0, .17, 7)], r, 0x1c2a1c, .05)
def z_kolben(k, r, c=WEISS, sud=0x7fdc58):
    _teile(k, [(-.16, .95), (-.16, .3), (-.72, -.5), (-.72, -.8), (-.55, -.95), (.55, -.95), (.72, -.8), (.72, -.5), (.16, .3), (.16, .95)], r, c); _teile(k, [(-.42, -.18), (-.6, -.5), (-.58, -.78), (.58, -.78), (.6, -.5), (.42, -.18)], r, sud, .05)
def z_sichel(k, r, c=WEISS, auf=0.):
    """Mondsichel, Öffnung nach rechts oben"""
    n = 9; A = [(C_(t) * .95, S_(t) * .95) for t in [.75 + i / n * 4.6 for i in range(n + 1)]]; B = [(.34 + C_(t) * .74, .3 + S_(t) * .74) for t in [1.0 + i / n * 4.15 for i in range(n + 1)]]; _teile(k, A + B[::-1], r, c)
def z_zahnrad(k, r, c=GOLD, n=8):
    P = []
    for i in range(n):
        for a, q in ((-.3, .72), (-.2, 1), (.2, 1), (.3, .72)): t = (i + a) / n * TAU; P.append((S_(-t) * q, C_(t) * q))
    _teile(k, P, r, c); _teile(k, [(a, b) for a, b in _kreis(0, 0, .3, 8)], r, 0x3a2a20, .05)
def z_drachenkopf(k, r, c=GOLD):
    _teile(k, [(-.9, -.95), (-.5, -.1), (-.95, .2), (-.5, .35), (-.8, .8), (-.2, .6), (-.05, 1.0), (.2, .55), (.75, .3), (1.05, -.05), (.95, -.25), (.35, -.12), (.8, -.45), (.7, -.55), (.1, -.5), (.1, -.95)], r, c); _teile(k, [(.1, .2), (.34, .18), (.2, .34)], r, 0x2a1616, .05)
def z_tonkopf(k, r, c=WEISS):
    """Kriegerkopf von vorn mit seitlichem Haarknoten"""
    _teile(k, [(-.5, .3), (-.42, -.5), (-.16, -.85), (.16, -.85), (.42, -.5), (.5, .3), (.42, .62), (.5, .98), (.2, 1.05), (.1, .72), (-.4, .62)], r, c); [_teile(k, [(e * .28 - .12, .0), (e * .28 + .12, .0), (e * .28 + .12, .09), (e * .28 - .12, .09)], r, 0x3a2018, .05) for e in (1, -1)]; _teile(k, [(-.2, -.42), (.2, -.42), (.2, -.34), (-.2, -.34)], r, 0x3a2018, .05)
def z_fluegel(k, r, c=GOLD):
    """Propeller zwischen zwei Schwingen"""
    for e in (1, -1): Q = [(e * .16, .22), (e * 1.05, .62), (e * .92, .3), (e * .98, .2), (e * .74, .02), (e * .78, -.08), (e * .5, -.22), (e * .16, -.24)]; _teile(k, Q if e < 0 else Q[::-1], r, c)
    _teile(k, _balken((0, -.95), (0, .95), .16), r, c, .05); _teile(k, _kreis(0, 0, .2, 8), r, 0x6b4a2c, .055)
def z_anker(k, r, c=WEISS):
    _teile(k, _balken((0, -.8), (0, .6), .2), r, c); _teile(k, _balken((-.42, .36), (.42, .36), .16), r, c); _teile(k, _kreis(0, .78, .2, 8), r, c)
    for e in (1, -1): _teile(k, _balken((0, -.86), (e * .62, -.5), .2), r, c); _teile(k, [(e * .88, -.55), (e * .82, -.08), (e * .4, -.38)][::-e], r, c)
