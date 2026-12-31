# Volk 41 Saporoger Kosaken, frei nach der Geschichte: ukrainische Steppe am unteren Dnipro. Weiß gekalkte Lehmhäuser mit farbigem Sockel, bemalten Fensterläden und dicken, rundum abgewalmten
# Strohdächern, Holzkirchen aus drei Türmen mit birnenförmigen Kuppeln, Palisaden aus angespitzten Stämmen, Flechtzäune mit Krügen, Ziehbrunnen, Sonnenblumen und Stockrosen, Storchennest,
# Bockwindmühle, Ochsenkarren der Tschumaken. Die Spielerfarbe liegt als gefärbte Strohlage und Firstpolster in den Dächern, auf den Kuppeln, Läden und Fahnen.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen: fhome_41_<stufe>, …_b, …_c), Volksbau Sitsch, alle Bauten, Mauern, Tor.
from imm import *
from nations import qz
from schlank import kiste, stange
from volk_kosaken import zeichen41, rad41
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
KALK, KALK2, SOCK, SOCKB, LEHM41 = 0xf8f3e6, 0xeae0cb, 0xc9763c, 0x3f6d9c, 0xb8895a
ST1, ST2, ST3 = 0xdcb75c, 0xc79f49, 0xeccd7c
HO, HO2, HOD, HOH = 0xa97a4c, 0x7d5735, 0x4b3322, 0xc89a64
SDL, SDL2 = 0x7b6146, 0x65503a                                          # Holzschindeln der Kirchen
ROT, GELB, BLAU, GRUE, LEI, DU, HAUT, GND = 0xb8342c, 0xf0ba38, 0x34558c, 0x4f8a4a, 0xf6eedc, 0x261c17, 0xe0ac82, 0x93a052
FELL, FELLG = 0x2f2a27, 0x8d8880
# ====================================================================== Dächer
def _rund(X, Z, R, n):
    """Rechteckiger Umriss mit runden Ecken (Halbmesser R), n Punkte, gegen den Uhrzeigersinn von oben"""
    m = max(2, n // 4); R = min(R, X, Z); P = []
    for i, (sx, sz) in enumerate(((1, 1), (1, -1), (-1, -1), (-1, 1))): P += [(sx * (X - R) + math.sin(w) * R, sz * (Z - R) + math.cos(w) * R) for j in range(m) for w in [(i + j / (m - 1)) * PI / 2]]
    return P
def stroh(k, p, w, d, h, ry=0, over=.17, rows=5, band=(3,), first=T, n=16, dick=.1, walm=.62, reiter=True):
    """Dickes Strohdach, rundum abgewalmt mit weichen Ecken; p = Mitte auf Traufhöhe. band = Strohlagen in Spielerfarbe, first = Farbe des Firstpolsters, walm = Anteil der Tiefe, um den der First kürzer ist"""
    if d > w: return stroh(k, p, d, w, h, ry + PI / 2, over, rows, band, first, n, dick, walm, reiter)
    n = n // 4 * 4; W, D = w / 2 + over, d / 2 + over; R0 = max(.05, over - .035) / .293; E = max(.02, W - D * walm * 1.35)
    with k.at(p, ry):
        def ring(t, aus=0.): u = t ** 1.08; return _rund(W + (E - W) * u + aus, D + (.05 - D) * u + aus, R0 + (D - R0) * min(1, t * 1.6), n), h * (1 - (1 - t) ** 1.22)
        U, _ = ring(0); V = [(x, -dick * .55, z) for x, z in U] + [(x * .985, .03, z * .985) for x, z in U]; k.add(V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], tint(ST2, .82), jit=.08); I = [(x * .8, -.0, z * .78) for x, z in U]; k.add([(x, -dick * .55, z) for x, z in U] + I, [((i + 1) % n, i, n + i, n + (i + 1) % n) for i in range(n)], tint(ST2, .5), jit=.03)
        for j in range(rows):
            (A, y0), (B, y1) = ring(j / rows, .012 if j else 0), ring((j + 1) / rows); c = T if j in band else (ST1, ST2, ST3)[(j * 2 + 1) % 3]; o = .028 if j in band else .012
            if j: k.add([(x * 1.0, y0 - .035, z) for x, z in A] + [(x + math.copysign(.004, x), y0 + o, z) for x, z in A], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], tint(c, .74), mt(c), jit=.05)
            k.add([(x, y0 + o if j else .03, z) for x, z in A] + [(x, y1 + (0 if j < rows - 1 else .01), z) for x, z in B], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c, mt(c), jit=.1 if c != T else .05)
        k.rod(tint(ST2, .9), (-E - .05, h + .005, 0), (E + .05, h + .005, 0), .085, 6); first and k.rod(first, (-E * .72, h + .02, 0), (E * .72, h + .02, 0), .092, 6, m=mt(first))
        if reiter:
            m = max(2, round(E * 2 / .32))
            for i in range(m + 1): x = -E + 2 * E * i / m; [k.beam(HO2, (x + q * .02, h + .16, -q * .06), (x + q * .02, h - .13, q * .17), .03, .03, 0) for q in (1, -1)]
def strohkegel(k, p, r, h, n=10, rows=4, band=(2,), over=.0, knauf=T):
    """Rundes Strohdach"""
    with k.at(p):
        R = lambda t: (r + over) * (1 - t) ** .92 + .03; Y = lambda t: h * (1 - (1 - t) ** 1.12); lat(k, [(R(0) * .72, .0), (R(0), -.06), (R(0), .02)], [tint(ST2, .5), tint(ST2, .8)], n, cap=False)
        for j in range(rows): c = T if j in band else (ST1, ST2, ST3)[(j * 2 + 1) % 3]; lat(k, [(R(j / rows) + (.03 if j else 0), Y(j / rows) + (-.015 if j else .02)), (R((j + 1) / rows), Y((j + 1) / rows) + .012)], c, n, cap=False, m=mt(c))
        lat(k, [(.07, h - .06), (.085, h + .01), (.03, h + .1), (0, h + .17)], [HO2, knauf, HO2], 7, m=None)
def schindeln(k, prof, n=8, p=(0, 0, 0), ph=PI / 8, c=SDL, c2=SDL2, stufen=0): lat(k, prof, [c if i % 2 == 0 else c2 for i in range(len(prof) - 1)], n, p, ph, cap=False, jit=.08)
BIRNE = [(.86, 0), (1.06, .16), (1.12, .38), (1.0, .62), (.72, .88), (.44, 1.1), (.27, 1.34), (.2, 1.56)]
def birne(k, p, r=.4, s=1., c=T, n=8, kreuz=True, laterne=True):
    """Birnenförmige Kuppel ukrainischer Holzkirchen: voller Bauch, eingezogener Hals, Laterne und kleines Haupt mit Kreuz"""
    with k.at(p):
        lat(k, [(r * .98, -.05), (r * 1.02, .0), (r * .86, .0)], [HOH, HO2], n, ph=PI / n, cap=False); lat(k, [(a * r, y * r * s) for a, y in BIRNE], [c, tint(c, .93) if c != T else T, c, tint(c, .93) if c != T else T, c, c, c], n, ph=PI / n, cap=False, m=mt(c), jit=.05); y = 1.56 * r * s
        for i in range(n): a = (i + .5) / n * TAU; [k.beam(GELB, (math.sin(a) * r * u * 1.0, v * r * s, math.cos(a) * r * u), (math.sin(a) * r * u2, v2 * r * s, math.cos(a) * r * u2), .022, .018, 0) for (u, v), (u2, v2) in zip(BIRNE[1:5:1], BIRNE[2:6])] if r > .3 and i % 2 == 0 else None
        if laterne: lat(k, [(.24 * r, y), (.24 * r, y + .3 * r), (.34 * r, y + .34 * r), (.4 * r, y + .5 * r), (.2 * r, y + .78 * r), (.05 * r, y + 1. * r)], [KALK, GELB, c, c, GELB], 6, m=None); y += 1. * r
        kreuz and kreuz41(k, (0, y - .03, 0), .3 * max(.75, r / .4))
def kreuz41(k, p, h=.3, ry=0, c=GELB):
    x, y, z = p; w = h * .11
    with k.at(p, ry): bx(k, c, (0, 0, 0), (w, h, w), ohne=()); bx(k, c, (0, h * .56, 0), (h * .56, w, w), ohne=()); k.ball(c, (0, 0, 0), w * 1.1, 0)
# ====================================================================== Wände und Öffnungen
def fen(k, p, w=.2, h=.24, ry=0, c=T, bank=True):
    """Fenster mit bemalten Läden, weißem Kreuz und gemalter Blumenranke; p = Mitte unten in der Wandfläche"""
    with k.at(p, ry):
        qd(k, HOH, (0, -.025, .006), (w + .06, h + .05)); qd(k, DU, (0, 0, .011), (w, h)); qd(k, LEI, (0, 0, .015), (.022, h)); qd(k, LEI, (0, h * .55, .016), (w, .022))
        for q in (1, -1):
            if c is not None: bx(k, c, (q * (w * .5 + .075), -.02, .012), (.095, h + .04, .022), ohne=(0, 3)); k.add([(q * (w * .5 + .075) + a * .025, h * .45 + b * .045, .0245) for a, b in ((0, -1), (1, 0), (0, 1), (-1, 0))], [(0, 1, 2, 3)], GELB, jit=0)
        bank and bx(k, HO2, (0, -.055, .02), (w + .1, .03, .05), ohne=(3,))
def tuer(k, p, w=.32, h=.56, ry=0, c=BLAU, sturz=True):
    """Brettertür mit gemaltem Rahmen und Strohkranz"""
    with k.at(p, ry): qd(k, HOH, (0, 0, .006), (w + .1, h + .06)); qd(k, c, (0, 0, .012), (w, h)); [qd(k, tint(c, .7) if c != T else 0x2a1d16, (x, .02, .015), (.012, h - .04)) for x in (-w * .17, w * .17)]; k.ball(GELB, (w * .36, h * .48, .02), .018, 0); bx(k, STONE, (0, 0, .07), (w + .16, .05, .16)); sturz and k.add([(a * .05, h + .13 + b * .05, .01) for a, b in ((0, -1), (1.6, 0), (0, 1), (-1.6, 0))], [(0, 1, 2, 3)], ROT, jit=0)
def tor2(k, p, w=.62, h=.66, ry=0, c=HO2, offen=False):
    """Zweiflügeliges Bohlentor"""
    with k.at(p, ry):
        qd(k, HOD, (0, 0, .006), (w + .1, h + .06)); qd(k, DU, (0, 0, .01), (w, h))
        if not offen: [(bx(k, c, (q * w * .25, 0, .012), (w * .47, h - .02, .02), ohne=(0, 3)), k.beam(tint(c, .7) if c != T else HOD, (q * w * .04, .06, .038), (q * w * .46, h - .08, .038), .035, .015, 0)) for q in (1, -1)]
        else: [bx(k, c, (q * (w * .5 + .02), 0, w * .22), (.03, h - .02, w * .46), (0, q * .25, 0), ohne=()) for q in (1, -1)]
def blume(k, p, h=.62, ry=0, s=1.):
    """Sonnenblume"""
    x, y, z = p
    with k.at(p, ry, s): k.rod(GRUE, (0, 0, 0), (0, h, 0), .018, 4); k.add([(0, h * .4, 0), (.13, h * .55, .03), (.02, h * .5, 0), (0, h * .3, 0), (-.13, h * .44, .03), (-.02, h * .4, 0)], [(0, 1, 2), (2, 1, 0), (3, 4, 5), (5, 4, 3)], 0x5f9a48); disc(k, GELB, (0, h, .025), .1, 8); disc(k, 0x5a3820, (0, h, .032), .052, 6); k.add([(math.sin(i / 8 * TAU) * .1, h + math.cos(i / 8 * TAU) * .1, .02) for i in range(8)], [tuple(range(8))], GRUE)
def rosen(k, p, n=3, h=.55, cs=(0xd84a5a, 0xf0c8d0, 0xc23a78)):
    """Stockrosen an der Hauswand"""
    for i in range(n): x = p[0] + (i - (n - 1) / 2) * .1; q = h * (.8 + .2 * (i * 5 % 3) / 2); k.rod(GRUE, (x, 0, p[2]), (x, q, p[2]), .013, 3); [k.ball(cs[i % len(cs)], (x + .015 * (j % 2 * 2 - 1), q * (.45 + .2 * j), p[2] + .02), .04 - .006 * j, 0) for j in range(3)]
def haus41(k, p, w, h, d, ry=0, sock=SOCK, dach=.6, tueren=(0,), fenster=(), hint=(), seit=True, laden=T, tc=BLAU, band=(3,), over=.17, rows=5, bank=False, wand=KALK, first=T, rauch=None, n=16):
    """Lehmhaus (Chata): gekalkte Wand mit leichtem Anzug, farbiger Sockel, gemaltes Band unter der Traufe, Strohdach. Fenster vorn, hinten (hint) und an den Giebelseiten"""
    with k.at(p, ry):
        W, D = w / 2, d / 2; b = 1.03; k.add([(q * W * b, 0, e * D * b) for q, e in ((-1, 1), (1, 1), (1, -1), (-1, -1))] + [(q * W, h, e * D) for q, e in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], wand, jit=.02)
        bx(k, sock, (0, 0, 0), (w * b + .05, .13, d * b + .05), ohne=(0,)); bx(k, sock, (0, h - .12, 0), (w + .025, .035, d + .025), ohne=())
        z = lambda y: (b + (1 - b) * y / h)
        for x in tueren: tuer(k, (x, 0, D * z(.3) + .012), .3, min(.56, h * .74), 0, tc)
        for x in fenster: fen(k, (x, h * .34, D * z(h * .4) + .006), .19, .23, 0, laden)
        for x in hint: fen(k, (x, h * .36, -D * z(h * .4) - .006), .18, .21, PI, laden)
        if seit: [fen(k, (q * (W * z(h * .4) + .006), h * .36, 0), .18, .21, q * PI / 2, laden) for q in (1, -1)]
        if bank: bx(k, HO, (tueren[0] + bank if tueren else 0, .13, D * b + .13), (.5, .04, .16), ohne=()); [bx(k, HO2, ((tueren[0] + bank if tueren else 0) + q * .2, 0, D * b + .13), (.05, .13, .12)) for q in (1, -1)]
        stroh(k, (0, h, 0), w, d, dach, 0, over, rows, band, first, n)
        if rauch is not None: x, zz = rauch; bx(k, KALK, (x, h + dach * .3, zz), (.2, dach * .92, .2)); bx(k, sock, (x, h + dach * 1.2, zz), (.25, .06, .25), ohne=()); qz(k, DU, (x, h + dach * 1.2 + .061, zz), (.13, .13)); k.mark('smoke', (x, h + dach * 1.2 + .15, zz))
def block(k, p, w, h, d, ry=0, c=HO, c2=HO2, lagen=6):
    """Kantholzwand der Kirchen und Türme, waagerechte Balken, Eckverband"""
    with k.at(p, ry):
        for i in range(lagen): y = h * i / lagen; f = c if i % 2 else tint(c, .88); bx(k, f, (0, y, 0), (w + (.02 if i % 2 else 0), h / lagen + .001, d + (.02 if i % 2 else 0)), ohne=(0, 1) if i < lagen - 1 else (0,))
        [bx(k, c2, (q * w / 2, 0, e * d / 2), (.09, h, .09)) for q in (1, -1) for e in (1, -1)]
def pfosten(k, x, z, h, r=.075, c=HO): lat(k, [(r, 0), (r * .95, h), (0, h + r * 1.9)], [c, HOH], 5, (x, 0, z), k.R(0, 1), jit=.1)
def palis41(k, a, b, h=.8, r=.075, leiste=True):
    """Palisade aus angespitzten Eichenstämmen, innen mit Querbalken verbunden"""
    L = math.dist(a, b); n = max(2, round(L / (r * 1.95)))
    for i in range(n): f = (i + .5) / n; pfosten(k, a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, h * k.R(.94, 1.07), r, mix(HO, HO2, k.R(0, .9)))
    if leiste: dx, dz = (b[1] - a[1]) / L * r * .9, -(b[0] - a[0]) / L * r * .9; [k.beam(HOD, (a[0] + dx * q, h * .66, a[1] + dz * q), (b[0] + dx * q, h * .66, b[1] + dz * q), .05, .035, 0) for q in (1, -1)]
def flecht(k, P, h=.34, kruege=0, lagen=4):
    """Flechtzaun (Tyn) aus Weidenruten durch die Punkte P (x, z); kruege = Zahl der Tonkrüge auf den Pfosten"""
    g = 0
    for (a, b), (c, d) in zip(P, P[1:]):
        L = math.hypot(c - a, d - b); n = max(1, round(L / .2)); nx, nz = (d - b) / L * .028, -(c - a) / L * .028; q = lambda i, s: (a + (c - a) * i / n + nx * s, b + (d - b) * i / n + nz * s)
        for i in range(n + 1):
            x, z = q(i, 0); k.rod(HO2, (x, 0, z), (x, h + .07 + .03 * (i % 2), z), .022, 4)
            if g < kruege and i % 2 == 1: jug(k, (x, h + .07, z), .5, (0xb5623a, 0x5a3a28, 0xd9a55a)[g % 3]); g += 1
        for j in range(lagen):
            y0, y1 = .03 + (h - .04) * j / lagen, .03 + (h - .04) * (j + .86) / lagen; cc = (0xb08a58, 0x967045)[j % 2]
            for i in range(n): s0, s1 = (1, -1) if (i + j) % 2 else (-1, 1); (x0, z0), (x1, z1) = q(i, s0), q(i + 1, s1); k.add([(x0, y0, z0), (x1, y0, z1), (x1, y1, z1), (x0, y1, z0)], [(0, 1, 2, 3), (3, 2, 1, 0)], cc, jit=.08)
def ziehbr(k, p, ry=0, s=1.):
    """Ziehbrunnen der Steppe: Blockkranz, Gabelbaum, langer Schwengel mit Eimer"""
    with k.at(p, ry, s):
        for i in range(3): [bx(k, (HO, HO2)[i % 2], (0, .1 * i, e * .2), (.52, .1, .08), ohne=(0,)) for e in (1, -1)]; [bx(k, (HO2, HO)[i % 2], (e * .2, .1 * i, 0), (.08, .1, .44), ohne=(0,)) for e in (1, -1)]
        qz(k, 0x3f8fae, (0, .17, 0), (.34, .34)); k.rod(HO2, (.75, 0, 0), (.75, .95, 0), .045, 5); [k.beam(HO2, (.75, .9, 0), (.75, 1.12, e * .1), .05, .05, 0) for e in (1, -1)]; k.rod(HO, (1.28, .62, 0), (-.05, 1.62, 0), .03, 5, .7); k.ball(STONE, (1.28, .6, 0), .09, 0); k.rod(ROPE, (-.03, 1.6, 0), (-.03, .5, 0), .012, 3); lat(k, [(.055, .36), (.075, .5)], HO, 6, (-.03, 0, 0), cap=0x3f8fae)
def ochs(k, p, ry=0, c=0xd8cfc0, s=1.):
    """Grauer Steppenochse mit weiten Hörnern"""
    with k.at(p, ry, s):
        for x, z in ((.1, .2), (-.1, .2), (.1, -.22), (-.1, -.22)): stange(k, tint(c, .85), (x, .3, z), (x, .0, z), .045, 5, .8)
        k.blob(c, (0, .4, -.02), (.15, .155, .34), 1, .03); k.blob(tint(c, .92), (0, .5, .24), (.12, .14, .14), 0, .05); k.rod(c, (0, .5, .34), (0, .4, .56), .085, 6, .7); [k.tube(LEI, [(q * .05, .55, .38), (q * .17, .58, .4), (q * .22, .72, .42)], [.022, .018, .006], 4) for q in (1, -1)]; k.rod(tint(c, .6), (0, .48, -.34), (0, .15, -.38), .015, 3)
def maza(k, p, ry=0, s=1., last='heu', ochsen=0):
    """Tschumakenkarren: langer Leiterwagen, auf Wunsch mit zwei Ochsen im Joch; fährt nach +z"""
    with k.at(p, ry, s):
        bx(k, HO2, (0, .24, 0), (.42, .05, 1.05), ohne=()); [(k.beam(HO, (q * .22, .28, -.55), (q * .22, .28, .55), .04, .05, 0), k.beam(HO, (q * .33, .56, -.58), (q * .33, .56, .58), .04, .05, 0), [k.beam(HO2, (q * .22, .28, z), (q * .33, .58, z), .025, .025, 0) for z in (-.5, -.25, 0, .25, .5)]) for q in (1, -1)]
        for q in (1, -1):
            for z in (-.36, .36):
                with k.at((q * .36, .23, z)): rad41(k)
        if last == 'heu': k.blob(ST1, (0, .55, 0), (.32, .24, .5), 1, .1); k.rod(T, (-.32, .62, 0), (.32, .62, 0), .02, 4, m='t')
        elif last == 'salz': [sck(k, (x, .29, z), .95, c) for x, z, c in ((-.1, -.35, LEI), (.12, -.1, 0xd9c49a), (-.1, .15, LEI), (.1, .36, 0xd9c49a))]
        elif last == 'fass': [(k.cyl(HO, (x, .29, z), .13, .3, 9, 1), k.cyl(T, (x, .4, z), .136, .05, 9, 1, m='t')) for x, z in ((0, -.33), (0, 0), (0, .33))]
        k.rod(HO2, (0, .24, .5), (0, .3 if ochsen else .06, 1.5 if ochsen else 1.15), .03, 4)
        if ochsen: ochs(k, (.2, 0, 1.0), 0, 0xd8cfc0); ochs(k, (-.2, 0, 1.0), 0, 0xbfb4a4); bx(k, HO2, (0, .6, 1.24), (.62, .06, .07), ohne=())
def heuhaufen(k, p, s=1., c=ST1): lat(k, [(.3, 0), (.36, .18), (.3, .42), (.12, .66), (.03, .74)], [c, ST2, c, ST3], 8, p, jit=.1, s=s); k.rod(HO2, (p[0], p[1] + .6 * s, p[2]), (p[0], p[1] + .92 * s, p[2]), .02, 4)
def storch(k, p, s=1.):
    """Rad mit Storchennest und Storch"""
    with k.at(p, 0, s): lat(k, [(.14, 0), (.2, .07), (.17, .1), (.1, .06)], [HO2, 0x9a7a4c, HO2], 8, cap=ST2); k.rod(ROT, (.02, .06, 0), (.02, .22, 0), .009, 3); k.blob(LEI, (.0, .27, -.02), (.05, .05, .1), 0, .02); k.rod(LEI, (0, .29, .06), (0, .42, .08), .02, 4, .8); k.ball(LEI, (0, .43, .09), .03, 0); k.cone(ROT, (0, .43, .11), .012, .12, 4, (PI / 2 + .25, 0, 0)); k.add([(-.05, .29, -.08), (.05, .29, -.08), (0, .27, -.2)], [(0, 1, 2), (2, 1, 0)], DU)
def lt41(k, p, ry=0, c=T, art='muetze', s=1.):
    """Zierfigur: muetze = Kosak mit Lammfellmütze · schopf = barhäuptig mit Haarschopf · frau = weißes Hemd, Schürze, Kranz · wache = mit Pike · hut = Strohhut"""
    with k.at(p, ry, s):
        if art == 'frau': leute(k, (0, 0, 0), 0, c, HAUT); lat(k, [(.078, .22), (.062, .33)], LEI, 6, cap=False); k.cyl(ROT, (0, .2, 0), .088, .03, 6); k.cyl(0x7a4a28, (0, .42, -.012), .056, .035, 6, .6); k.cyl(ROT, (0, .425, 0), .062, .018, 6)
        else:
            [stange(k, ROT if c != ROT else BLAU, (q * .035, .15, 0), (q * .04, 0, 0), .044, 5, .75) for q in (1, -1)]; lat(k, [(.082, .13), (.088, .2), (.07, .34), (.03, .37)], c, 7, m=mt(c)); k.cyl(ROT if c != ROT else GELB, (0, .18, 0), .091, .035, 7); k.ball(HAUT, (0, .41, 0), .055, 0); bx(k, FELL, (0, .39, .046), (.07, .014, .02), ohne=())
            if art == 'hut': k.cyl(0xe6c468, (0, .44, 0), .1, .014, 8, .95); k.cyl(0xe6c468, (0, .45, 0), .055, .05, 7, .8)
            elif art == 'schopf': k.tube(FELL, [(0, .46, 0), (.035, .47, .01), (.055, .42, .02)], [.014, .012, .004], 4)
            else: k.cyl(FELL if art == 'muetze' else FELLG, (0, .43, 0), .063, .06, 7, 1.02); k.cone(T if c != T else ROT, (0, .485, 0), .058, .055, 7, m='t' if c != T else 'v')
            if art == 'wache': spr(k, (.11, 0, .03), (.11, .95, .0), HO); [k.rod(c, (.07, .31, 0), (.11, .25, .04), .024, 4, m=mt(c))]
def zelt41(k, p, ry=0, s=1., c=LEI):
    """Kleines Lagerzelt aus Segeltuch mit Kante in Spielerfarbe"""
    with k.at(p, ry, s): V = [(-.38, 0, .45), (.38, 0, .45), (0, .62, .45), (-.38, 0, -.45), (.38, 0, -.45), (0, .62, -.45)]; k.add(V, [(1, 4, 5, 2), (3, 0, 2, 5), (4, 3, 5)], c); k.add(V, [(5, 2, 0, 3), (2, 5, 4, 1)], tint(c, .6)); [k.beam(T, (q * .385, .015, .455), (0, .635, .455), .05, .05, 0, m='t') for q in (1, -1)]; k.add([(-.12, 0, .3), (.12, 0, .3), (0, .4, .3)], [(0, 1, 2)], DU); k.rod(HO2, (0, .62, -.5), (0, .62, .52), .018, 4)
def fahne41(k, p, h=1.6): mast(k, p, h, .6, .42)
def buntschuk(k, p, h=1.5):
    """Rossschweif-Feldzeichen mit goldener Kugel"""
    x, y, z = p; k.rod(HO2, p, (x, y + h, z), .026, 5); k.ball(GELB, (x, y + h + .04, z), .06, 0); [k.tube(c, [(x, y + h - .02, z), (x + math.sin(a) * .1, y + h - .1, z + math.cos(a) * .1), (x + math.sin(a) * .09, y + h - .42, z + math.cos(a) * .09)], [.03, .045, .006], 4, mt(c)) for a, c in ((.5, LEI), (2.6, T), (4.7, ROT))]
def kanone(k, p, ry=0, s=1.):
    """Leichte Feldschlange auf Lafette"""
    with k.at(p, ry, s):
        [bx(k, HO2, (q * .075, .13, -.12), (.05, .13, .72), (.16, 0, 0)) for q in (1, -1)]; lat(k, [(.0, -.34), (.05, -.32), (.075, -.24), (.066, .2), (.052, .5), (.066, .52), (.066, .56), (.04, .56), (.038, .5)], [0xc08a42, 0xc08a42, 0xd8a254, 0xc08a42, 0xd8a254, 0xd8a254, 0x3a2a1e, 0x1a1412], 8, (0, .34, .05), cap=False, rx=PI / 2 - .12)
        for q in (1, -1):
            with k.at((q * .17, .2, .06), 0, .85): rad41(k)
def kugeln(k, p, s=1.): [k.ball(0x3f434a, (p[0] + x * .055 * s, p[1] + y * s, p[2] + z * .055 * s), .055 * s, 0) for x, y, z in ((-1, .05, -.8), (1, .05, -.8), (0, .05, .9), (0, .14, -.2))]
def ziel41(k, p, ry=0, s=1.):
    """Scheibe aus Strohgeflecht auf Bock"""
    with k.at(p, ry, s): [k.rod(HO2, (q * .22, 0, 0), (q * .1, .8, -.02), .025, 4) for q in (1, -1)]; k.rod(HO2, (0, 0, -.32), (0, .7, -.04), .025, 4); lat(k, [(.29, 0), (.31, .05), (.28, .09)], [ST2, ST3], 10, (0, .52, 0), rx=PI / 2 - .1, cap=ST1); k.add([(math.sin(i / 10 * TAU) * .285, .52 + math.cos(i / 10 * TAU) * .285, .012) for i in range(10)], [tuple(range(10))], ST2); [disc(k, c, (0, .52, .1 + i * .008), r, 10) for i, (c, r) in enumerate(((T, .22), (LEI, .145), (ROT, .07)))]
def puppe41(k, p, ry=0): x, y, z = p; k.rod(HO2, p, (x, .55, z), .035, 5); k.blob(ST1, (x, .42, z), (.1, .16, .08), 0, .1); k.ball(ST2, (x, .66, z), .07, 0); k.rod(HO2, (x - .22, .5, z), (x + .22, .5, z), .025, 4); k.cyl(T, (x, .36, z), .108, .06, 7, m='t'); k.cyl(FELL, (x, .69, z), .078, .06, 7)
def glocke41(k, p, r=.12): lat(k, [(r * 1.15, 0), (r * .95, r * .35), (r * .7, r * 1.2), (r * .35, r * 1.6), (0, r * 1.7)], [0xd8a640, 0xc08a34, 0xd8a640, 0xd8a640], 9, p, cap=False); lat(k, [(r * 1.12, .004), (0, r * .9)], 0x4a3420, 9, p, cap=False); k.ball(0x3a2a1c, (p[0], p[1] - .005, p[2]), r * .24, 0)
def glockengeruest(k, p, ry=0, s=1., dach=True):
    """Freistehendes Holzgerüst mit drei Glocken unter kleinem Schindeldach"""
    with k.at(p, ry, s):
        for q in (1, -1): [k.rod(HO2, (q * .55, 0, e * .28), (q * .45, 1.35, e * .03), .05, 5, .85) for e in (1, -1)]; k.beam(HO2, (q * .53, .42, -.19), (q * .53, .42, .19), .05, .05, 0)
        bx(k, HO, (0, 1.3, 0), (1.25, .1, .12), ohne=()); bx(k, HO, (0, .1, 0), (1.05, .07, .08), ohne=()); [(k.rod(HOD, (x, 1.3, 0), (x, 1.3 - .05, 0), .02, 4), glocke41(k, (x, 1.25 - r * 1.75, 0), r)) for x, r in ((-.3, .115), (.02, .175), (.32, .09))]; k.rod(ROPE, (.02, .94, .02), (.1, .4, .2), .01, 3)
        if dach: V = [(-.7, 1.42, .21), (.7, 1.42, .21), (.6, 1.66, 0), (-.6, 1.66, 0), (-.7, 1.42, -.21), (.7, 1.42, -.21)]; k.add(V, [(0, 1, 2, 3)], T, 't'); k.add(V, [(5, 4, 3, 2)], T, 't'); k.add(V, [(1, 5, 2), (4, 0, 3), (4, 5, 1, 0)], SDL2); k.rod(HOD, (-.62, 1.67, 0), (.62, 1.67, 0), .035, 5); [k.beam(HOH, (-.7, 1.42, e * .215), (.7, 1.42, e * .215), .04, .05, 0) for e in (1, -1)]; kreuz41(k, (0, 1.69, 0), .24)
def wachturm(k, p, h=1.7, s=1., ry=0, sockel=False):
    """Hoher Wachturm auf vier schrägen Stämmen, Plattform mit Brüstung, Strohdach, Leiter, Alarmkorb"""
    with k.at(p, ry, s):
        a, b = .5, .36
        for q in (1, -1):
            for e in (1, -1): k.rod(HO, (q * a, 0, e * a), (q * b, h, e * b), .06, 6, .85); k.rod(HO2, (q * b, h, e * b), (q * b, h + .72, e * b), .035, 5)
        g = lambda t: a + (b - a) * t
        for t in (.3, .66):
            u = g(t); y = h * t; [k.beam(HO2, (-u, y, e * u), (u, y, e * u), .045, .05, 0) for e in (1, -1)]; [k.beam(HO2, (e * u, y, -u), (e * u, y, u), .045, .05, 0) for e in (1, -1)]
        u, v = g(.3), g(.66); [k.beam(HO2, (-u, h * .3, e * u), (v, h * .66, e * v), .035, .035, 0) for e in (1, -1)]; [k.beam(HO2, (e * u, h * .3, u), (e * v, h * .66, -v), .035, .035, 0) for e in (1, -1)]
        bx(k, HO2, (0, h - .03, 0), (1.06, .07, 1.06), ohne=())
        for e in (1, -1):
            for ry_ in (0, PI / 2):
                with k.at((0, h, 0), ry_): bx(k, HO, (0, .04, e * .49), (1.0, .2, .04), ohne=()); bx(k, T, (0, .24, e * .49), (1.04, .06, .06), ohne=())
        strohkegel(k, (0, h + .7, 0), .68, .56, 10, 4, (2,)); ladder(k, (0, 0, .98), (0, h, .52)); lt41(k, (.1, h + .04, .05), .3, T, 'wache', .95)
def muehle(k, p, s=1., ry=0):
    """Bockwindmühle: Kasten auf Bock, vier Gitterflügel"""
    with k.at(p, ry, s):
        [k.beam(HO2, (math.sin(a) * .42, 0, math.cos(a) * .42), (0, .5, 0), .09, .09, 0) for a in (.78, 2.35, 3.93, 5.5)]; bx(k, HO2, (0, .0, 0), (.14, .6, .14)); block(k, (0, .55, 0), .62, .82, .7, 0, HOH, HO2, 6)
        V = [(-.4, 1.35, .46), (.4, 1.35, .46), (.4, 1.35, -.46), (-.4, 1.35, -.46), (0, 1.82, .42), (0, 1.82, -.42)]; k.add(V, [(1, 2, 5, 4), (3, 0, 4, 5)], T, 't'); k.add(V, [(0, 1, 4), (2, 3, 5), (3, 2, 1, 0)], SDL); fen(k, (0, .8, -.36), .14, .18, PI, None, False); [fen(k, (q * .32, .85, 0), .14, .18, q * PI / 2, None, False) for q in (1, -1)]; k.beam(HO2, (0, .62, -.35), (0, .08, -1.05), .06, .06, 0)
        k.rod(HOD, (0, 1.2, .3), (0, 1.2, .62), .045, 6); m = (0, 1.2, .58)
        for i in range(4):
            a = .5 + i * PI / 2; u = V3((math.sin(a), math.cos(a), 0)); w = V3((u.y, -u.x, 0)); O = V3(m); k.beam(HO2, O, O + u * .98, .035, .035, 0); q = lambda t, b: tuple(O + u * t + w * b + V3((0, 0, .02 + b * .15))); k.add([q(.24, 0), q(.96, 0), q(.96, .2), q(.24, .2)], [(0, 1, 2, 3), (3, 2, 1, 0)], T if i % 2 == 0 else LEI, 't' if i % 2 == 0 else 'v'); [k.beam(HO2, q(t, 0), q(t, .2), .014, .014, 0) for t in (.26, .5, .73, .95)]
        k.ball(GELB, (0, 1.2, .63), .05, 0)
def turmkirche(k, p, r=.5, h=.9, stufen=1, c=T, dk=.42, holz=HO, fenster_=True, s=1.):
    """Achteckiger Kirchturm aus Kantholz: Unterbau, abgestufter Schindelschirm, Tambour, Birnenkuppel"""
    n = 8; ph = PI / 8
    with k.at(p, 0, s):
        lat(k, [(r * 1.03, 0), (r * 1.03, .1)], STONE, n, ph=ph, cap=False); m = 5; [lat(k, [(r * (1 if j % 2 else 1.015), .1 + (h - .1) * j / m), (r * (1 if j % 2 else 1.015), .1 + (h - .1) * (j + 1) / m)], tint(holz, (1, .88)[j % 2]), n, ph=ph, cap=False) for j in range(m)]
        y, q = h, r
        for i in range(stufen): lat(k, [(q * 1.0, y - .02), (q * 1.2, y - .04), (q * .78, y + .3 * r / .5), (q * .74, y + .3 * r / .5)], [HOD, SDL, SDL2], n, ph=ph, cap=False); q *= .74; y += .3 * r / .5; z = .3 * r / .5; lat(k, [(q, y), (q, y + z)], holz, n, ph=ph, cap=False); [fen(k, (math.sin(a) * q * .926, y + z * .2, math.cos(a) * q * .926), .1, z * .6, a, None, False) for a in (0, PI / 2, PI, -PI / 2)] if fenster_ else None; y += z
        birne(k, (0, y, 0), max(dk * r / .5, q * 1.02), .95, c); return y
def ikone(k, p, ry=0, s=.2): 
    with k.at(p, ry): qd(k, GELB, (0, 0, .012), (s * 1.3, s * 1.7)); qd(k, BLAU, (0, s * .12, .016), (s * 1.05, s * 1.45)); disc(k, GELB, (0, s * 1.1, .02), s * .34, 8); disc(k, HAUT, (0, s * 1.08, .025), s * .2, 7); k.add([(-s * .4, s * .16, .02), (s * .4, s * .16, .02), (s * .2, s * .85, .02), (-s * .2, s * .85, .02)], [(0, 1, 2, 3)], ROT)
def kuerbis(k, p, s=1.): k.blob(0xe58a2c, (p[0], p[1] + .07 * s, p[2]), (.1 * s, .075 * s, .1 * s), 1, .05); k.rod(GRUE, (p[0], p[1] + .13 * s, p[2]), (p[0] + .02, p[1] + .18 * s, p[2]), .012, 3)
def garten(k, p, w, d, ry=0):
    """Gemüsegarten: Beete mit Kohl, Kürbissen und Sonnenblumen"""
    with k.at(p, ry):
        for i in range(3): z = -d / 2 + d * (i + .5) / 3; bx(k, 0x7a5a3a, (0, 0, z), (w, .065, d / 3 * .7)); [(k.blob(0x86b45a, (x, .1, z), (.07, .05, .07), 0, .1) if i % 2 else kuerbis(k, (x, .05, z), .7)) for x in [(-.5 + (j + .5) / max(2, round(w / .28))) * w for j in range(max(2, round(w / .28)))]]
def weide(k, p, s=1.):
    """Weide mit hängenden Zweigen"""
    with k.at(p, 0, s): k.rod(0x7a6248, (0, 0, 0), (.04, .7, 0), .08, 6, .7); k.blob(0x8fae52, (.04, 1.0, 0), (.42, .34, .42), 1, .12); [k.tube(0x7f9f46, [(.04 + math.sin(a) * .34, 1.0, math.cos(a) * .34), (.04 + math.sin(a) * .47, .74, math.cos(a) * .47), (.04 + math.sin(a) * .46, .38, math.cos(a) * .46)], [.1, .075, .02], 4) for a in [i * TAU / 7 for i in range(7)]]
def pappel(k, p, s=1.):
    with k.at(p, 0, s): k.rod(0x7a6248, (0, 0, 0), (0, .4, 0), .05, 5); lat(k, [(.05, .28), (.19, .55), (.2, 1.0), (.12, 1.5), (0, 1.9)], [0x5f8a42, 0x6b984a, 0x76a452, 0x82b05a], 7, jit=.1)
def wegplatz(k, p, w, d): sand(k, p, w, d, 0xcdb27c)
# ====================================================================== Haupthallen
def hall_0_41(k):                                                       # Lager: Halle des Hetmans aus Lehm und Stroh, Zelte, Ochsenkarren, Palisade, Ausguck
    bod(k, 5.85, 5.85, GND); wegplatz(k, (0, 0, 1.1), 2.2, 2.6)
    haus41(k, (-.1, 0, -1.35), 3.2, .92, 1.75, 0, SOCK, 1.0, (0,), (-.95, .95), (-.9, 0, .9), over=.22, rows=6, band=(3,), rauch=(1.0, -.3), n=20)
    [k.rod(HO2, (x, 0, -.18), (x, .8, -.18), .045, 6) for x in (-.62, .42)]; stroh(k, (-.1, .8, -.3), 1.2, .5, .32, 0, .08, 3, (1,), None, 12, reiter=False); ikone(k, (-.1, .98, .04), 0, .1)
    for a, b in (((-2.75, 2.65), (-.75, 2.65)), ((.75, 2.65), (2.75, 2.65)), ((-2.75, 2.6), (-2.75, 1.1)), ((2.75, 2.6), (2.75, 1.1))): palis41(k, a, b, .62, .078)
    wachturm(k, (2.05, 0, -1.9), 1.35, .82); zelt41(k, (-1.95, 0, 1.5), .5, 1.1); zelt41(k, (2.0, 0, 1.55), -.6, 1.); maza(k, (2.05, 0, .1), -.5, .85, 'heu'); ziehbr(k, (-1.95, 0, .15), .4, .85)
    feuerstelle(k, (0, 0, 1.25), 1.1); kessel(k, (0, .06, 1.25), .8, g=False); lt41(k, (-.42, 0, 1.45), 1.1, T, 'schopf'); lt41(k, (.45, 0, 1.3), -1.3, ROT); lt41(k, (.1, 0, .75), 0, BLAU, 'hut'); [buntschuk(k, (q * .82, 0, .1), 1.5) for q in (1, -1)]; [fahne41(k, (q * .75, 0, 2.55), 1.5) for q in (1, -1)]; heuhaufen(k, (-2.35, 0, -.9), .85); [blume(k, (x, 0, -.32), .62, 0, .95) for x in (-1.5, -1.3, 1.28, 1.5)]; k.mark('spots', (0, 0, 2.2), PI)
def hall_1_41(k):                                                       # Dorf: Rada-Haus mit Laube und Ecktürmchen, Kapelle, Bauernhof hinter Flechtzaun
    bod(k, 5.85, 5.85, GND); wegplatz(k, (0, 0, 1.35), 2.0, 2.4)
    haus41(k, (0, 0, -1.3), 3.5, 1.02, 1.7, 0, SOCKB, 1.05, (0,), (-1.25, -.72, .72, 1.25), (-1.2, -.4, .4, 1.2), tc=T, over=.24, rows=6, rauch=(-1.15, -.3), n=20)
    # Laube vor dem Eingang: gedrechselte Pfosten, Giebel mit Wappen
    [k.rod(HOH, (q * x, .1, .12), (q * x, .92, .12), .05, 6) for q in (1, -1) for x in (.3, .85)]; bx(k, HO, (0, 0, -.12), (1.95, .1, .62)); bx(k, HO2, (0, .9, .12), (1.95, .09, .1), ohne=()); [bx(k, T, (q * .575, .34, .12), (.5, .05, .05), ohne=()) for q in (1, -1)]; stroh(k, (0, .98, -.18), 1.9, .72, .5, 0, .1, 4, (2,), T, 14, reiter=False)
    with k.at((0, .72, .185), 0, 1.6): rng(k, GELB, (0, 0, 0), .115, .02, 10); disc(k, T, (0, 0, .024), .105, 10); zeichen41_(k, (0, .012, .03), 1.)
    turmkirche(k, (2.05, 0, -.35), .48, .8, 1, T); tuer(k, (2.05, 0, .1), .22, .46, 0, BLAU, False); glockengeruest(k, (-2.05, 0, .35), .55, .82)
    flecht(k, ((-2.75, 2.7), (-.75, 2.7)), .36, 3); flecht(k, ((.75, 2.7), (2.75, 2.7)), .36, 3); flecht(k, ((-2.75, 2.7), (-2.75, 1.3)), .36); flecht(k, ((2.75, 2.7), (2.75, 1.0)), .36); garten(k, (-1.95, 0, 1.85), 1.2, .95); maza(k, (1.95, 0, 1.75), PI / 2 + .25, .85, 'salz'); ziehbr(k, (-.95, 0, 1.0), PI, .85)
    [blume(k, (x, 0, 2.5), .7, 0, 1.) for x in (-2.55, -2.3, -1.2, 1.2, 2.4, 2.6)]; pappel(k, (-2.55, 0, -2.2), 1.05); weide(k, (2.35, 0, -2.2), .95); lt41(k, (.5, 0, 1.3), -.8, T); lt41(k, (.1, 0, 1.55), 1.2, BLAU, 'schopf'); lt41(k, (1.1, 0, 1.0), .2, ROT, 'frau'); [fahne41(k, (q * .72, 0, 2.6), 1.55) for q in (1, -1)]; k.mark('spots', (0, 0, 2.3), PI)
def zeichen41_(k, p, s=1.):
    with k.at(p): zeichen41(k, s)
def hall_2_41(k):                                                       # Stadt: Kathedrale aus Holz mit fünf Birnenkuppeln, Rada-Flügel links und rechts, Mauerkranz mit Türmchen, Kanonen, Hetmansplatz
    bod(k, 5.9, 5.9, GND); pfl(k, (0, 0, 1.55), 3.0, 2.2, 0xd8c49a, 0xc4ae82, .42); bx(k, STONE, (0, 0, -1.05), (3.3, .16, 2.9)); stu(k, (0, 0, .4), 1.1, 2, .16, .08, 0xcabd9f)
    with k.at((0, .16, -1.05)):
        block(k, (0, 0, 0), 1.25, 1.35, 2.5, 0, HO, HO2, 8); block(k, (0, 0, 0), 2.9, 1.15, 1.15, 0, HOH, HO2, 7)
        for r_, L in ((0, 2.95), (PI / 2, 2.55)):
            with k.at((0, 0, 0), r_): b, y = (.72, 1.12) if r_ == 0 else (.78, 1.32); V = [(-L / 2 - .1, y, b), (L / 2 + .1, y, b), (L / 2 - .15, y + .52, 0), (-L / 2 + .15, y + .52, 0), (-L / 2 - .1, y, -b), (L / 2 + .1, y, -b)]; k.add(V, [(0, 1, 2, 3), (5, 4, 3, 2), (1, 5, 2), (4, 0, 3), (4, 5, 1, 0)], SDL, jit=.08); [k.beam(HOH, (-L / 2 - .1, y, e * b), (L / 2 + .1, y, e * b), .05, .06, 0) for e in (1, -1)]; [k.beam(T, (-L / 2 - .02 + (L * .02), y + .2, e * (b * .62) + e * .012), (L / 2 + .02 - L * .02, y + .2, e * (b * .62) + e * .012), .11, .05, 0, m='t') for e in (1, -1)]
        for (x, z), r, y in (((0, 0), .5, 1.55), ((1.12, 0), .33, 1.35), ((-1.12, 0), .33, 1.35), ((0, .84), .35, 1.62), ((0, -.84), .33, 1.6)):
            lat(k, [(r * 1.18, y - .28), (r * 1.1, y - .02), (r * .92, y), (r * .92, y + r * .85)], [SDL2, HOH, KALK], 8, (x, 0, z), PI / 8, cap=False); [fen(k, (x + math.sin(a) * r * .852, y + r * .16, z + math.cos(a) * r * .852), r * .26, r * .5, a, None, False) for a in (0, PI / 2, PI, -PI / 2)]; birne(k, (x, y + r * .88, z), r * 1.02, .95, T)
        tor2(k, (0, 0, 1.262), .46, .72, 0, T); ikone(k, (0, .86, 1.262), 0, .15); [fen(k, (q * 1.05, .36, .587), .2, .36, 0, T) for q in (1, -1)]; [fen(k, (q * x, .4, -.587), .2, .34, PI, T) for q in (1, -1) for x in (1.05,)]; [fen(k, (q * 1.462, .4, 0), .2, .34, q * PI / 2, T) for q in (1, -1)]; fen(k, (0, .45, -1.262), .2, .36, PI, T); [fen(k, (q * .637, .45, .9), .16, .32, q * PI / 2, None) for q in (1, -1)]
    for q in (1, -1):
        haus41(k, (q * 2.25, 0, .55), .98, .86, 1.75, 0, SOCKB, .72, (), (), (), over=.13, rows=4, band=(2,), seit=False, n=14); tuer(k, (q * 1.735, 0, .3), .28, .54, -q * PI / 2, BLAU); fen(k, (q * 1.742, .3, .95), .18, .23, -q * PI / 2); [fen(k, (q * 2.755, .32, z), .18, .22, q * PI / 2) for z in (.15, .95)]; fen(k, (q * 2.25, .3, 1.445), .2, .24, 0); fen(k, (q * 2.25, .3, -.345), .18, .22, PI)
        kanone(k, (q * 1.15, 0, 2.3), q * .12, 1.); kugeln(k, (q * 1.55, .04, 2.35)); buntschuk(k, (q * .68, 0, .72), 1.55); pappel(k, (2.72, 0, -1.85) if q > 0 else (-2.75, 0, -.72), .9); palis41(k, (q * 1.75, 2.72), (q * 2.8, 2.72), .5, .075); fahne41(k, (q * 1.72, 0, 2.7), 1.75); [blume(k, (q * x, 0, 1.72), .55, 0, .9) for x in (2.02, 2.25, 2.48)]
    glockengeruest(k, (-2.1, 0, -1.35), .5, .72); ziehbr(k, (2.0, 0, -1.3), .9, .72); lt41(k, (.3, 0, 1.5), -.6, T); lt41(k, (-.35, 0, 1.7), .8, BLAU, 'schopf'); lt41(k, (.0, 0, 2.35), .1, T, 'wache'); lt41(k, (-.8, 0, 1.25), 1.6, ROT, 'frau'); k.mark('spots', (.6, 0, 2.75), PI)
# ====================================================================== Wohnhäuser
def fhome_41_0(k):                                                      # a: kleine Chata mit Bank, Flechtzaun mit Krügen
    bod(k, 2.85, 2.85, GND); haus41(k, (-.05, 0, -.5), 1.65, .68, 1.05, 0, SOCK, .66, (.0,), (-.52, .52), (-.4, .4), bank=.5, rauch=(.42, -.18)); flecht(k, ((-1.3, 1.25), (-.35, 1.25)), .3, 2); flecht(k, ((.4, 1.25), (1.3, 1.25)), .3, 2); [blume(k, (x, 0, 1.1), .6, 0, .9) for x in (-1.15, -.92, 1.1)]; lt41(k, (.3, 0, .7), .3, T, 'hut'); heuhaufen(k, (-1.05, 0, .45), .55); fahne41(k, (1.2, 0, .35), 1.25)
def fhome_41_0_b(k):                                                    # b: Erdhütte (Semljanka) der Winterlager: Grasdach, Balkengiebel
    bod(k, 2.85, 2.85, GND)
    with k.at((0, 0, -.35)):
        k.add([(-.95, 0, .6), (.95, 0, .6), (.0, 1.0, .45), (-.95, 0, -.9), (.95, 0, -.9), (0, .92, -.75)], [(1, 4, 5, 2), (3, 0, 2, 5), (4, 3, 5)], 0x8aa650, jit=.06); k.add([(-.9, .005, .56), (.9, .005, .56), (0, .96, .42)], [(0, 1, 2)], HO2)
        for i in range(5): y = .16 * i; w = 1.72 * (1 - y / .98); k.rod((HO, HO2)[i % 2], (-w / 2, y + .08, .6 - .15 * y), (w / 2, y + .08, .6 - .15 * y), .08, 6)
        tuer(k, (0, 0, .69), .32, .52, 0, BLAU, False); [k.beam(HOH, (q * 1.0, .0, .68), (0, 1.1, .52), .07, .09, 0) for q in (1, -1)]; k.rod(HO2, (0, 1.03, .62), (0, .94, -.85), .05, 5); [k.beam(T, (q * .68, .34, .56), (q * .68, .34, -.82), .16, .04, 0, m='t') for q in (1, -1)]; fen(k, (0, .22, -.905), .2, .2, PI, None); bx(k, KALK, (.38, .4, -.35), (.18, .62, .18)); k.mark('smoke', (.38, 1.1, -.35))
    [bx(k, T, (x, .5, .345), (.16, .2, .012), ohne=()) for x in ()]; stp(k, (-1.0, 0, .75), 3, 4, .6, .06, PI / 2, HO2, HOH); net(k, (.95, 0, .75), .6, .5, -.3); lt41(k, (.35, 0, .8), 0, T, 'schopf'); fahne41(k, (-1.15, 0, .15), 1.3)
def fhome_41_0_c(k):                                                    # c: Hof mit Storchennest: runder Speicher, Kuh, Heu
    bod(k, 2.85, 2.85, GND); haus41(k, (-.4, 0, -.55), 1.35, .66, .95, 0, SOCKB, .6, (.25,), (-.3,), (0,), rauch=(-.38, -.15)); k.rod(HO2, (-.1, 1.2, -.55), (-.1, 1.36, -.55), .02, 4); storch(k, (.95, 1.32, -.6), .9); k.rod(HO2, (.95, 0, -.6), (.95, 1.34, -.6), .045, 5)
    lat(k, [(.3, .1), (.33, .5)], 0xb08a58, 9, (.9, 0, .25), cap=False); lat(k, [(.31, .22), (.32, .3)], T, 9, (.9, 0, .25), cap=False); [k.rod(HO2, (.9 + math.sin(a) * .24, 0, .25 + math.cos(a) * .24), (.9 + math.sin(a) * .24, .14, .25 + math.cos(a) * .24), .04, 4) for a in (.5, 2.6, 4.7)]; strohkegel(k, (.9, .5, .25), .42, .36, 9, 3, (1,)); ochs(k, (-.7, 0, .75), 1.2, 0x9a5a34, .75); heuhaufen(k, (-1.1, 0, .2), .55); flecht(k, ((-1.3, 1.25), (.3, 1.25)), .3, 2); lt41(k, (.2, 0, .55), .4, ROT, 'frau'); fahne41(k, (1.22, 0, 1.0), 1.25)
def fhome_41_1(k):                                                      # a: Hof der Weberin: Haus mit Laube, Leinwand auf der Leine
    bod(k, 2.9, 2.9, GND); haus41(k, (-.2, 0, -.5), 1.95, .8, 1.15, 0, SOCKB, .78, (0,), (-.62, .62), (-.6, 0, .6), rauch=(.6, -.2)); [k.rod(HOH, (x, 0, .42), (x, .72, .42), .035, 5) for x in (-.55, .15)]; stroh(k, (-.2, .72, .24), .85, .42, .24, 0, .06, 3, (1,), None, 12, reiter=False); bx(k, HO, (-.2, 0, .26), (.95, .07, .42)); [k.rod(HO2, (x, 0, .9), (x, .75, .9), .022, 4) for x in (.45, 1.25)]; k.rod(ROPE, (.45, .73, .9), (1.25, .73, .9), .01, 3); [tuch(k, (x, .73, .88), .34, .46, 0, c, c2, 3) for x, c, c2 in ((.66, T, LEI), (1.04, LEI, ROT))]
    [blume(k, (x, 0, .22), .62, 0, .85) for x in (-1.1, .85)]; lt41(k, (.35, 0, 1.0), .7, T, 'frau'); garten(k, (-.8, 0, .95), .75, .55); fahne41(k, (-1.25, 0, .3), 1.35)
def fhome_41_1_b(k):                                                    # b: Töpferhof: Haus quer, Brennofen, Krüge
    bod(k, 2.9, 2.9, GND); haus41(k, (-.55, 0, -.25), 1.0, .78, 1.75, 0, SOCK, .72, (), (), (), seit=False, rauch=(-.0, -.5)); tuer(k, (-.55, 0, .915), .3, .55, 0, T); [fen(k, (q * .515 - .55, .28, z), .18, .23, q * PI / 2) for q in (1, -1) for z in (-.65, .15)]; fen(k, (-.55, .28, -1.155), .18, .22, PI)
    lat(k, [(.42, 0), (.4, .25), (.26, .48), (.12, .58), (.1, .74)], [LEHM41, 0xa87a4e, LEHM41, KALK], 9, (.65, 0, -.55), cap=DU); qd(k, DU, (.65, 0, -.13), (.24, .24)); bx(k, EMBER, (.65, .02, -.14), (.16, .08, .03), m='g'); k.mark('smoke', (.65, .85, -.55)); bx(k, HO, (.75, .26, .55), (.85, .04, .3), ohne=()); [bx(k, HO2, (.75 + q * .36, 0, .55), (.05, .26, .24)) for q in (1, -1)]; [jug(k, (.45 + i * .16, .3, .55 + .05 * (i % 2)), .62, (0xb5623a, 0x5a3a28, 0xd9a55a, T)[i % 4]) for i in range(5)]; [jug(k, (x, 0, z), 1.05, c) for x, z, c in ((.4, .95, 0xb5623a), (.62, 1.05, 0x5a3a28), (1.1, .2, 0xd9a55a))]; lt41(k, (.2, 0, .55), .8, BLAU, 'schopf'); [blume(k, (x, 0, 1.12), .55, 0, .85) for x in (-1.05, -.15)]; fahne41(k, (1.22, 0, -.1), 1.35)
def fhome_41_1_c(k):                                                    # c: Müllerhof mit kleiner Bockwindmühle
    bod(k, 2.9, 2.9, GND); haus41(k, (-.5, 0, .05), 1.35, .74, 1.0, 0, SOCK, .68, (.2,), (-.35,), (0,), rauch=(-.4, -.15)); muehle(k, (.85, 0, -.7), .82, .15); [sck(k, (x, 0, z), .95, c) for x, z, c in ((.55, .45, LEI), (.75, .35, 0xd9c49a), (.68, .6, LEI))]; maza(k, (.7, 0, 1.0), -PI / 2 - .1, .55, 'salz'); lt41(k, (.1, 0, .85), .4, LEI, 'hut'); rosen(k, (-1.0, 0, .62)); pappel(k, (-1.1, 0, -.95), .7); fahne41(k, (-1.22, 0, .9), 1.35)
def fhome_41_2(k):                                                      # a: Haus des Hauptmanns: Obergeschoss mit Umgang aus geschnitztem Holz
    bod(k, 2.95, 2.95, GND); W, D = 1.9, 1.35
    with k.at((0, 0, -.4)):
        bx(k, SOCKB, (0, 0, 0), (W + .06, .16, D + .06)); bx(k, KALK, (0, .16, 0), (W, .6, D)); bx(k, HO2, (0, .76, .1), (W + .3, .07, D + .5), ohne=()); bx(k, KALK, (0, .83, 0), (W * .94, .66, D * .94)); bx(k, SOCKB, (0, 1.37, 0), (W * .94 + .03, .04, D * .94 + .03), ohne=())
        tuer(k, (0, 0, D / 2 + .03), .32, .58, 0, T); [fen(k, (q * .6, .28, D / 2 + .004), .2, .26) for q in (1, -1)]; [fen(k, (x, 1.0, D * .47 + .004), .18, .26, 0) for x in (-.6, 0, .6)]; [fen(k, (x, y, -z), .18, .25, PI) for x in (-.5, .5) for y, z in ((.3, D / 2 + .004), (1.0, D * .47 + .004))]; [fen(k, (q * (w + .004), y, 0), .18, .25, q * PI / 2) for q in (1, -1) for y, w in ((.3, W / 2), (1.0, W * .47))]
        z = D / 2 + .3; [k.rod(HOH, (x, 0, z), (x, 1.42, z), .04, 5) for x in (-1.02, -.36, .36, 1.02)]; bx(k, HO, (0, 1.05, z), (2.1, .05, .05), ohne=()); [bx(k, T, (x, .84, z), (.09, .2, .03)) for x in [(-1 + i / 5.5) * .95 for i in range(12)]]; stroh(k, (0, 1.49, .1), W + .1, D + .3, .8, 0, .16, 6, (3,), T, 18); bx(k, KALK, (.55, 1.8, -.25), (.2, .68, .2)); bx(k, SOCKB, (.55, 2.45, -.25), (.26, .06, .26), ohne=()); k.mark('smoke', (.55, 2.6, -.25))
    flecht(k, ((-1.35, 1.3), (-.4, 1.3)), .28, 2); flecht(k, ((.4, 1.3), (1.35, 1.3)), .28, 2); [blume(k, (q * 1.15, 0, 1.12), .6, 0, .9) for q in (1, -1)]; lt41(k, (.35, 0, .95), .2, T); fahne41(k, (-1.28, 0, .75), 1.6)
def fhome_41_2_b(k):                                                    # b: Haus des Schreibers mit rundem Eckturm und Birnenhaube
    bod(k, 2.95, 2.95, GND); haus41(k, (-.25, 0, -.35), 1.9, 1.0, 1.3, 0, SOCK, .85, (-.1,), (-.62,), (-.55, .1), tc=T, rows=6, rauch=(-.6, -.2), n=18)
    with k.at((.85, 0, .15)): lat(k, [(.45, 0), (.45, .14), (.42, .14), (.4, 1.45)], [SOCK, SOCK, KALK], 8, ph=PI / 8, cap=False); lat(k, [(.42, 1.0), (.42, 1.05)], SOCK, 8, ph=PI / 8, cap=False); [fen(k, (math.sin(a) * r, y, math.cos(a) * r), .15, .24, a, None, False) for y, r in ((.4, .385), (1.12, .375)) for a in (0, PI / 2)]; birne(k, (0, 1.47, 0), .42, .92, T, kreuz=False); k.ball(GELB, (0, 2.6, 0), .035, 0)
    rosen(k, (-.72, 0, .42), 3); bx(k, HO, (-.9, .2, .85), (.5, .035, .28), ohne=()); [bx(k, HO2, (-.9 + q * .2, 0, .85), (.04, .2, .22)) for q in (1, -1)]; [k.rod(LEI, (-1.05 + i * .12, .26, .78), (-1.05 + i * .12, .26, .95), .025, 6) for i in range(3)]; lt41(k, (-.45, 0, .85), -1.2, BLAU, 'muetze'); lt41(k, (.35, 0, .95), .5, ROT, 'frau'); pappel(k, (-1.15, 0, -1.1), .75); fahne41(k, (1.25, 0, .95), 1.5)
def fhome_41_2_c(k):                                                    # c: Gasthof (Schynok): Querbau mit Einfahrt, Fässer, Tische
    bod(k, 2.95, 2.95, GND); haus41(k, (-.5, 0, -.5), 1.55, .95, 1.25, 0, SOCKB, .8, (.25,), (-.35,), (-.35, .35), seit=False, rauch=(-.45, -.2)); fen(k, (-1.29, .34, -.5), .18, .24, -PI / 2)
    haus41(k, (.8, 0, -.25), .92, .95, 1.75, 0, SOCKB, .72, (), (), (), seit=False, n=14); tor2(k, (.8, 0, .663), .52, .66, 0, T); fen(k, (.8, .34, -1.165), .2, .24, PI); [fen(k, (1.275, .34, z), .18, .24, PI / 2) for z in (-.65, .1)]
    k.rod(HO2, (.22, .78, .2), (.22, .78, .66), .02, 4); k.cyl(HO, (.22, .5, .5), .09, .2, 8, 1); k.cyl(T, (.22, .57, .5), .095, .05, 8, m='t'); k.rod(ROPE, (.22, .7, .5), (.22, .78, .5), .01, 3)
    for x in (-.85, -.05): bx(k, HO, (x, .24, .75), (.5, .04, .3), ohne=()); [bx(k, HO2, (x + q * .18, 0, .75), (.05, .24, .2)) for q in (1, -1)]; jug(k, (x + .1, .28, .75), .5); k.cyl(HO2, (x - .1, .28, .8), .04, .07, 6)
    [bar(k, p, .95) for p in ((-1.2, 0, .3), (-1.15, 0, .55), (.35, 0, 1.15))]; lt41(k, (-.85, 0, 1.05), PI, T, 'schopf'); lt41(k, (-.05, 0, .52), .1, ROT, 'muetze'); fahne41(k, (-1.28, 0, 1.0), 1.5)
# ====================================================================== Volksbau: Sitsch
def uniq_41(k):                                                         # Sitsch: runder Palisadenring auf Erdwall, Torturm, Wachturm, Glockengerüst, Kurin-Hütten um den Platz, Kapelle, Kanonen
    bod(k, 4.45, 4.45, GND); R = 2.02; n = 40; ga = .27
    lat(k, [(1.98, 0), (1.92, .055)], 0xcdb27c, 20, cap=0xcdb27c)
    W = [math.pi * 2 * i / n for i in range(n)]; P = lambda r, a: (math.sin(a) * r, math.cos(a) * r)
    for i in range(n):                                                  # Wall mit Grasböschung, vorn die Lücke des Tors
        a, b = W[i], W[(i + 1) % n]; m = a + PI / n; d = min(m, TAU - m)
        if d < ga - .02: continue
        (x0, z0), (x1, z1) = P(R + .16, a), P(R + .16, b); (x2, z2), (x3, z3) = P(R - .2, a), P(R - .2, b); (x4, z4), (x5, z5), (x6, z6), (x7, z7) = P(R + .07, a), P(R + .07, b), P(R - .1, a), P(R - .1, b); k.add([(x0, 0, z0), (x1, 0, z1), (x5, .2, z5), (x4, .2, z4), (x6, .2, z6), (x7, .2, z7), (x2, 0, z2), (x3, 0, z3)], [(0, 1, 2, 3), (3, 2, 5, 4), (4, 5, 7, 6)], (0x86a24a, 0x7a9644)[i % 2], jit=.06)
    np = 78
    for i in range(np):
        a = (i + .5) / np * TAU; d = min(a, TAU - a)
        if d < ga: continue
        x, z = P(R - .01, a); pfosten(k, x, z, (.88 if i % 2 else .82) + k.R(-.03, .03), .082, mix(HO, HO2, k.R(0, .9)))
    for i in range(n):
        a, b = W[i], W[(i + 1) % n]; m = a + PI / n; d = min(m, TAU - m)
        if d > ga: (x0, z0), (x1, z1) = P(R - .12, a), P(R - .12, b); k.beam(HOD, (x0, .62, z0), (x1, .62, z1), .035, .05, 0)
        if d > .5 and i % 5 == 2: x, z = P(R + .1, m); k.add([(x + math.cos(m) * u, y, z - math.sin(m) * u) for u, y in ((-.13, .42), (.13, .42), (.13, .72), (0, .8), (-.13, .72))], [(0, 1, 2, 3, 4)], T, 't')
    # Torturm: Blockbau über der Einfahrt, offene Laube mit Strohdach
    with k.at((0, 0, R - .02)):
        for q in (1, -1): block(k, (q * .44, 0, 0), .24, .8, .5, 0, HO, HO2, 5); qd(k, T, (q * .44, .3, .262), (.15, .34)); 
        bx(k, HO2, (0, .8, 0), (1.26, .08, .66), ohne=()); [bx(k, HO, (0, .88, e * .3), (1.22, .2, .04), ohne=()) for e in (1, -1)]; [bx(k, HO, (q * .59, .88, 0), (.04, .2, .56), ohne=()) for q in (1, -1)]; [k.rod(HO2, (q * .56, .88, e * .27), (q * .56, 1.36, e * .27), .035, 5) for q in (1, -1) for e in (1, -1)]; stroh(k, (0, 1.38, 0), 1.1, .56, .5, 0, .13, 4, (2,), T, 14, reiter=False)
        with k.at((0, .985, .325), 0, 1.): rng(k, GELB, (0, 0, 0), .13, .02, 10); disc(k, T, (0, 0, .022), .12, 10); zeichen41_(k, (0, .012, .026), 1.05)
        lt41(k, (.0, .88, .02), 0, T, 'wache'); [bx(k, HO, (q * .33, .0, -.3), (.04, .66, .36), (0, q * .3, 0), ohne=()) for q in (1, -1)]
    # Kurine: langgestreckte Hütten der Rotten im Kreis
    for a, w in ((1.62, .98), (-1.42, .98), (2.5, .95)):
        x, z = P(1.32, a)
        with k.at((x, 0, z), a + PI): haus41(k, (0, .04, 0), w, .5, .62, 0, (SOCK, SOCKB, SOCK)[round(a) % 3], .5, (0,), (-.32, .32), (), seit=False, over=.1, rows=4, band=(2,), n=14, laden=T)
    # Kapelle hinten in der Mitte
    with k.at((0, .04, -1.15)): block(k, (0, 0, 0), .7, .6, .74, 0, HO, HO2, 5); lat(k, [(.56, .58), (.34, .92), (.27, .92), (.27, 1.12)], [SDL, SDL2, KALK], 8, ph=PI / 8, cap=False); [fen(k, (math.sin(a) * .25, .95, math.cos(a) * .25), .08, .13, a, None, False) for a in (0, PI / 2, -PI / 2, PI)]; birne(k, (0, 1.13, 0), .31, .95, T); tuer(k, (0, 0, .385), .24, .44, 0, BLAU, False); [fen(k, (q * .362, .2, 0), .14, .2, q * PI / 2, None) for q in (1, -1)]
    wachturm(k, (-1.12, .04, -1.12), 1.62, .8); glockengeruest(k, (.92, .04, .95), -.25, .85); feuerstelle(k, (0, .04, .15), 1.1); kessel(k, (0, .1, .15), .75, g=False)
    kanone(k, (-.72, .05, 1.12), .2, .8); kugeln(k, (-.42, .05, 1.12), .9); buntschuk(k, (-.42, .04, -.62), 1.35); buntschuk(k, (.42, .04, -.62), 1.35); lt41(k, (-.36, .05, .3), 1.2, T, 'schopf'); lt41(k, (.36, .05, .28), -1.2, ROT, 'muetze'); lt41(k, (.1, .05, -.25), 0, BLAU, 'schopf'); lt41(k, (.1, .05, 1.0), 0, T, 'muetze'); [fahne41(k, (q * .75, 0, 2.05), 1.6) for q in (1, -1)]; k.mark('spots', (0, 0, 2.12), PI)
# ====================================================================== Bauten
def n41_barracks_0(k):                                                  # Kurin im Dorf: lange Hütte, Fechtplatz mit Strohpuppen
    bod(k, 4.45, 4.45, GND); haus41(k, (-.2, 0, -1.25), 3.1, .82, 1.35, 0, SOCK, .85, (-.2,), (-1.1, .7), (-1.0, 0, 1.0), over=.2, rows=6, rauch=(1.0, -.25), n=20); wegplatz(k, (.1, 0, .9), 2.6, 1.7); [puppe41(k, (x, 0, .45)) for x in (-.5, .7)]; lt41(k, (-.5, 0, 1.05), PI, T, 'schopf'); lt41(k, (.7, 0, 1.05), PI, ROT, 'schopf'); stand_(k, (1.75, 0, -.35), -.5, .9, 'spear', 5, HO2); palis41(k, (-2.1, 2.05), (-2.1, .1), .7, .078); palis41(k, (-2.05, 2.1), (-1.0, 2.1), .55, .078); flecht(k, ((1.0, 2.1), (2.1, 2.1), (2.1, .6)), .34, 2); kanone(k, (1.6, 0, 1.45), -.3, .85); [fahne41(k, (x, 0, 2.05), 1.5) for x in (-.9, .92)]; k.mark('spots', (0, 0, 1.75), PI)
def n41_barracks_1(k):                                                  # Regimentshof der Stadt: Torhaus mit Kuppel, zwei Flügel, Exerzierplatz
    bod(k, 4.45, 4.45, GND); wegplatz(k, (0, 0, .75), 1.9, 2.5)
    haus41(k, (-1.25, 0, -1.35), 1.7, 1.05, 1.35, 0, SOCKB, .8, (), (-.4, .4), (-.4, .4), seit=False, over=.14, n=16); haus41(k, (1.25, 0, -1.35), 1.7, 1.05, 1.35, 0, SOCKB, .8, (), (-.4, .4), (-.4, .4), seit=False, over=.14, n=16); [fen(k, (q * 2.115, .36, -1.35), .18, .24, q * PI / 2) for q in (1, -1)]
    with k.at((0, 0, -1.2)): bx(k, SOCKB, (0, 0, 0), (1.06, .16, 1.6)); bx(k, KALK, (0, .16, 0), (1.0, 1.5, 1.54)); bx(k, HOH, (0, 1.62, 0), (1.12, .08, 1.66), ohne=()); tor2(k, (0, 0, .802), .56, .84, 0, T); fen(k, (0, 1.12, .772), .22, .3); fen(k, (0, 1.12, -.772), .22, .3, PI); fen(k, (0, .4, -.79), .2, .3, PI); lat(k, [(.86, 1.7), (.5, 2.02), (.38, 2.02), (.38, 2.3)], [SDL, SDL2, KALK], 8, ph=PI / 8, cap=False); [fen(k, (math.sin(a) * .352, 2.06, math.cos(a) * .352), .1, .17, a, None, False) for a in (0, PI / 2, PI, -PI / 2)]; birne(k, (0, 2.31, 0), .44, .9, T)
    for q in (1, -1): haus41(k, (q * 1.72, 0, .55), .78, .74, 1.5, 0, SOCKB, .55, (), (), (), seit=False, over=.12, rows=4, band=(2,), n=14); [fen(k, (q * 1.318, .26, z), .17, .22, -q * PI / 2) for z in (.2, .9)]; [fen(k, (q * 2.122, .26, z), .17, .22, q * PI / 2) for z in (.2, .9)]; fen(k, (q * 1.72, .26, 1.325), .18, .22); fahne41(k, (q * 1.2, 0, 1.75), 1.6); palis41(k, (q * 1.25, 2.1), (q * 2.12, 2.1), .5, .076)
    [puppe41(k, (x, 0, .1)) for x in (-.55, .55)]; lt41(k, (-.55, 0, .7), PI, T, 'schopf'); lt41(k, (.55, 0, .7), PI, BLAU, 'schopf'); [lt41(k, (x, 0, 1.45), 0, T, 'wache') for x in (-.5, 0, .5)]; kanone(k, (.0, 0, .35), 0, .8); k.mark('spots', (0, 0, 1.9), PI)
def schirm(k, p, w=1.0, d=.6, h=.8, ry=0):
    """Schattendach aus Stroh auf vier Stangen"""
    with k.at(p, ry): [k.rod(HO2, (q * w / 2, 0, e * d / 2), (q * w / 2, h, e * d / 2), .035, 5) for q in (1, -1) for e in (1, -1)]; stroh(k, (0, h, 0), w, d, .34, 0, .1, 3, (1,), T, 12, reiter=False)
def n41_range_0(k):                                                     # Schießplatz: Heuwall, drei Strohscheiben, Hütte
    bod(k, 4.45, 4.45, GND); haus41(k, (-1.2, 0, -1.3), 1.5, .72, 1.0, 0, SOCK, .66, (.2,), (-.38,), (0,)); [heuhaufen(k, (x, 0, -1.65 + .1 * (i % 2)), 1.05, (ST1, ST2)[i % 2]) for i, x in enumerate((.2, .75, 1.3, 1.85))]; [ziel41(k, (x, 0, -.95), 0, 1.1) for x in (.25, 1.0, 1.75)]; schirm(k, (.95, 0, 1.15), 1.7, .6, .82); bx(k, HO, (.95, .26, .95), (1.5, .04, .2), ohne=()); [bx(k, HO2, (.95 + q * .65, 0, .95), (.05, .26, .16)) for q in (1, -1)]; [lt41(k, (x, 0, 1.25), PI, c, a) for x, c, a in ((.5, T, 'schopf'), (1.35, ROT, 'muetze'))]; stand_(k, (-1.3, 0, .3), .3, .8, 'bow', 3, HO2); flecht(k, ((-2.1, 2.1), (-.4, 2.1)), .34, 3); flecht(k, ((-2.1, 2.1), (-2.1, .3)), .34); [blume(k, (x, 0, 1.9), .62) for x in (-1.9, -1.65, -1.4)]; [fahne41(k, (x, 0, 2.0), 1.5) for x in (-.3, 2.05)]; k.mark('spots', (0, 0, 1.8), PI)
def n41_range_1(k):                                                     # Schützenhaus der Stadt: Laubengang im Obergeschoss, vier Scheiben, Pulverkammer
    bod(k, 4.45, 4.45, GND); W, D = 3.0, 1.15
    with k.at((-.45, 0, -1.4)):
        bx(k, SOCKB, (0, 0, 0), (W + .06, .15, D + .06)); bx(k, KALK, (0, .15, 0), (W, .72, D)); bx(k, HO2, (0, .87, .12), (W + .2, .07, D + .45), ohne=()); bx(k, KALK, (0, .94, -.05), (W, .6, D - .1)); [k.rod(HOH, (x, 0, .72), (x, 1.5, .72), .045, 6) for x in (-1.5, -.9, -.3, .3, .9, 1.5)]; bx(k, HOH, (0, 1.22, .72), (3.1, .05, .06), ohne=()); [bx(k, T, (-1.2 + i * .6, .94, .72), (.46, .22, .03), ohne=()) for i in range(5)]
        tuer(k, (0, 0, D / 2 + .03), .32, .6, 0, T); [fen(k, (x, .34, D / 2 + .004), .2, .26, 0) for x in (-1.1, -.55, .55, 1.1)]; [fen(k, (x, 1.08, .479), .18, .26, 0, None) for x in (-1.2, -.6, 0, .6, 1.2)]; [fen(k, (x, y, -.579), .18, .26, PI) for x in (-1.0, 0, 1.0) for y in (.34, 1.08)]; [fen(k, (q * 1.504, .36, 0), .2, .26, q * PI / 2) for q in (1, -1)]; stroh(k, (0, 1.56, .08), W + .05, D + .3, .8, 0, .15, 6, (3,), T, 20)
    lat(k, [(.52, 0), (.52, .14), (.5, .14), (.47, .75)], [SOCKB, SOCKB, KALK], 10, (1.6, 0, -1.35), cap=False); strohkegel(k, (1.6, .75, -1.35), .66, .6, 10, 4, (2,)); tuer(k, (1.6, 0, -.86), .26, .5, 0, ROT, False); fen(k, (1.6, .3, -1.85), .14, .18, PI, None, False)
    for i, x in enumerate((-1.55, -.55, .45, 1.45)): ziel41(k, (x, 0, .1), 0, 1.05)
    wegplatz(k, (0, 0, 1.45), 3.6, .7); [lt41(k, (x, 0, 1.45), PI, c, a) for x, c, a in ((-1.05, T, 'muetze'), (0, BLAU, 'schopf'), (1.0, T, 'muetze'))]; bar(k, (1.85, 0, 1.2)); [fahne41(k, (q * 2.02, 0, 1.95), 1.6) for q in (1, -1)]; flecht(k, ((-1.9, 2.1), (-.7, 2.1)), .28, 2); flecht(k, ((.7, 2.1), (1.9, 2.1)), .28, 2); k.mark('spots', (0, 0, 1.85), PI)
RO = (0x7a4a2c, 0x2f2622, 0xd9d2c6, 0xb08a5a)
def n41_stable_0(k):                                                    # Koppel mit offenem Strohstall
    bod(k, 4.45, 4.45, GND)
    with k.at((-.1, 0, -1.4)): bx(k, HO, (0, 0, -.5), (3.3, .8, .08)); [bx(k, HO, (q * 1.62, 0, 0), (.08, .8, 1.05)) for q in (1, -1)]; [k.rod(HO2, (x, 0, .52), (x, .82, .52), .05, 5) for x in (-1.6, -.8, 0, .8, 1.6)]; qz(k, 0xd2b364, (0, .05, 0), (3.1, .95)); [fen(k, (x, .32, -.545), .22, .2, PI, None, False) for x in (-1, 0, 1)]; [bx(k, HO, (x, .3, .52), (.72, .07, .05), ohne=()) for x in (-1.2, .4)]; stroh(k, (0, .84, 0), 3.3, 1.15, .75, 0, .18, 5, (3,), T, 20)
    nag(k, (-1.2, 0, -1.25), .2, RO[0], .9, False); nag(k, (.45, 0, -1.25), -.2, RO[2], .9, False, 0x8d8880); nag(k, (-.7, 0, .55), 1.3, RO[1], 1.); nag(k, (.75, 0, .7), -.6, RO[3], 1.)
    for a, b in (((-2.05, .0), (-2.05, 2.05)), ((-2.05, 2.05), (-.5, 2.05)), ((.5, 2.05), (2.05, 2.05)), ((2.05, 2.05), (2.05, 0.))): n = max(2, round(math.dist(a, b) / .65)); [pfosten(k, a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, .46, .05, HO2) for i in range(n + 1)]; [k.beam(HO, (a[0], y, a[1]), (b[0], y, b[1]), .05, .05, 0) for y in (.2, .38)]
    trough(k, (-1.35, 0, 1.5), .1, .9, HO); heuhaufen(k, (1.6, 0, 1.55), .7); ziehbr(k, (1.45, 0, -.25), PI / 2 + .4, .7); lt41(k, (.1, 0, 1.25), .3, T, 'schopf'); [fahne41(k, (q * .6, 0, 2.05), 1.5) for q in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n41_stable_1(k):                                                    # Gestüt: Reithalle mit Durchfahrt, Boxenflügel, Tränke mit Pferdekopf-Giebeln
    bod(k, 4.45, 4.45, GND); wegplatz(k, (0, 0, .7), 2.0, 2.3); haus41(k, (0, 0, -1.4), 3.7, 1.05, 1.3, 0, SOCK, .95, (), (-1.4, 1.4), (-1.3, -.45, .45, 1.3), over=.17, rows=6, n=20); tor2(k, (0, 0, -.725), .72, .8, 0, T); [boxen(k, (q * .82, 0, -.72), 1, .52, .62, (RO[i],), HO2, HO) for i, q in ((0, 1), (1, -1))]
    for q in (1, -1):
        haus41(k, (q * 1.65, 0, .42), .92, .8, 1.9, 0, SOCK, .6, (), (), (), seit=False, over=.13, rows=4, band=(2,), n=14); [fen(k, (q * 2.13, .3, z), .18, .22, q * PI / 2) for z in (-.1, .9)]; fen(k, (q * 1.65, .3, 1.4), .2, .24)
        with k.at((q * 1.185, 0, .42), -q * PI / 2): boxen(k, (0, 0, .0), 3, 1.6, .58, (RO[2], None, RO[0]) if q > 0 else (None, RO[3], RO[1]), HO2, HO)
        fahne41(k, (q * 1.15, 0, 1.9), 1.65); [k.beam(HOH, (q * 1.42, 1.86, -1.4 + e * .16), (q * 1.42, 2.3, -1.4 - e * .16), .06, .06, 0) for e in (1, -1)]
    nag(k, (-.45, 0, .5), .5, RO[1], 1.05); nag(k, (.5, 0, .9), -.7, RO[2], 1.05, True, 0x8d8880); trough(k, (0, 0, -.35), 0, 1.0, HO); lt41(k, (.05, 0, 1.0), .2, T); lt41(k, (-.8, 0, 1.3), .8, ROT, 'schopf'); k.mark('spots', (0, 0, 1.9), PI)
def stand41(k, p, art=0, ry=0):
    """Marktstand unter gestreiftem Leinen"""
    with k.at(p, ry):
        w, d, h = 1.0, .6, .78; [k.rod(HO2, (q * w / 2, 0, e * d / 2), (q * w / 2, h + (.16 if e < 0 else 0), e * d / 2), .025, 4) for q in (1, -1) for e in (1, -1)]
        for i in range(6): x0, x1 = -w / 2 - .06 + (w + .12) * i / 6, -w / 2 - .06 + (w + .12) * (i + 1) / 6; c = T if i % 2 == 0 else LEI; k.add([(x0, h, d / 2 + .08), (x1, h, d / 2 + .08), (x1, h + .2, -d / 2 - .05), (x0, h + .2, -d / 2 - .05), (x0, h - .1, d / 2 + .1), (x1, h - .1, d / 2 + .1)], [(0, 1, 2, 3), (4, 5, 1, 0), (3, 2, 1, 0), (0, 1, 5, 4)], c, mt(c), jit=.02)
        bx(k, HO2, (0, 0, .1), (.9, .28, .3)); bx(k, HO, (0, .28, .1), (.98, .04, .38), ohne=()); tuch(k, (0, .28, .285), .9, .2, 0, (ROT, BLAU, GELB, LEI)[art % 4], (LEI, GELB, ROT, ROT)[art % 4], 6)
        if art == 0: [jug(k, (-.36 + i * .18, .32, .1), .6, c) for i, c in enumerate((0xb5623a, 0x5a3a28, 0xd9a55a, 0xb5623a, 0x5a3a28))]
        elif art == 1: [k.rod(c, (x, .365, -.03), (x, .365, .24), .045, 6, m=mt(c)) for x, c in ((-.3, ROT), (-.18, T), (-.06, BLAU), (.06, GELB), (.18, T), (.3, LEI))]
        elif art == 2: [kuerbis(k, (x, .32, z), 1.) for x, z in ((-.33, .1), (-.1, .04))]; korb(k, (.12, .32, .1), .9, 0xd0342c); korb(k, (.36, .32, .1), .9, 0x86b45a)
        else: [k.cyl(0xd8a254, (x, .32, z), .085, .06, 9) for x, z in ((-.32, .06), (-.1, .12), (.12, .06))]; sck(k, (.36, .32, .1), .75, LEI)
        lt41(k, (0, 0, -.14), 0, (ROT, BLAU, LEI, T)[art % 4], ('frau', 'muetze', 'hut', 'frau')[art % 4])
def n41_market_0(k):                                                    # Jahrmarkt: drei Stände, Tschumakenkarren mit Salz
    bod(k, 4.45, 4.45, GND); haus41(k, (.0, 0, -1.45), 2.0, .78, 1.0, 0, SOCKB, .72, (0,), (-.6, .6), (-.5, .5)); wegplatz(k, (0, 0, .4), 3.4, 2.4); stand41(k, (-1.5, 0, -.35), 0, .5); stand41(k, (1.5, 0, -.35), 1, -.5); stand41(k, (-1.45, 0, 1.15), 2, .7); maza(k, (1.15, 0, 1.05), PI / 2 + .35, .82, 'salz', 1); ziehbr(k, (-.15, 0, .15), .3, .75); lt41(k, (.25, 0, .85), -.6, T, 'frau'); lt41(k, (-.55, 0, .95), 1.1, ROT, 'schopf'); [fahne41(k, (q * 2.05, 0, 2.0), 1.5) for q in (1, -1)]; [blume(k, (x, 0, -.8), .6) for x in (-.95, .95)]; k.mark('spots', (0, 0, 1.85), PI)
def n41_market_1(k):                                                    # Basarhof der Stadt: Halle mit offenen Lauben und Uhrturm, vier Stände
    bod(k, 4.45, 4.45, GND); pfl(k, (0, 0, .65), 3.9, 2.8, 0xd8c49a, 0xc4ae82, .42); W, D = 3.6, 1.1
    with k.at((0, 0, -1.45)):
        bx(k, SOCK, (0, 0, -.1), (W + .06, .15, D - .15)); bx(k, KALK, (0, .15, -.12), (W, .72, D - .24)); bx(k, HO2, (0, .87, 0), (W + .1, .08, D + .1), ohne=()); bx(k, KALK, (0, .95, 0), (W, .55, D)); bx(k, SOCK, (0, 1.38, 0), (W + .03, .04, D + .03), ohne=()); [bx(k, KALK, (-1.75 + i * .5, 0, .48), (.12, .87, .12)) for i in range(8)]; [qd(k, DU, (-1.5 + i * .5, .15, .322), (.3, .58)) for i in range(7)]; [qd(k, T, (-1.5 + i * .5, .6, .326), (.3, .13)) for i in range(7)]
        [fen(k, (x, 1.06, .554), .18, .25) for x in (-1.45, -.9, .9, 1.45)]; [fen(k, (x, y, -.555), .18, .25, PI) for x in (-1.3, -.45, .45, 1.3) for y in (.34, 1.06)]; [fen(k, (q * 1.804, 1.06, 0), .2, .25, q * PI / 2) for q in (1, -1)]; stroh(k, (0, 1.52, 0), W, D, .72, 0, .14, 5, (3,), T, 20)
        with k.at((0, 0, .1)): bx(k, KALK, (0, .15, .1), (.8, 1.95, .95)); bx(k, SOCK, (0, 1.9, .1), (.84, .05, .99), ohne=()); tor2(k, (0, .0, .578), .44, .72, 0, T, False); rng(k, GELB, (0, 1.5, .577), .22, .03, 12); disc(k, LEI, (0, 1.5, .608), .2, 12); k.beam(DU, (0, 1.5, .62), (0, 1.64, .62), .02, .01, 0); k.beam(DU, (0, 1.5, .62), (.1, 1.46, .62), .02, .01, 0); lat(k, [(.7, 2.08), (.4, 2.32), (.32, 2.32), (.32, 2.55)], [SDL, SDL2, KALK], 8, (0, 0, .1), PI / 8, cap=False); birne(k, (0, 2.56, .1), .37, .9, T)
    stand41(k, (-1.55, 0, .25), 3, .35); stand41(k, (1.55, 0, .25), 1, -.35); stand41(k, (-1.5, 0, 1.45), 0, .6); stand41(k, (1.5, 0, 1.45), 2, -.6); ziehbr(k, (.25, 0, .55), .2, .7); [lt41(k, (x, 0, z), r, c, a) for x, z, r, c, a in ((-.6, .8, .8, T, 'frau'), (.7, 1.2, -.8, BLAU, 'muetze'), (0, 1.55, .3, T, 'schopf'), (-.35, 1.25, 2, ROT, 'frau'))]; [fahne41(k, (q * 2.08, 0, 2.02), 1.6) for q in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def kraeuterbett(k, p, w=.8, d=.45, ry=0): beet(k, p, w, d, 4, ry, (0x8e6bd8, 0xf2b705, 0xd84a5a, 0x86b45a), HO2)
def n41_temple_0(k):                                                    # Haus der Kräuterfrau: runde Chata, Trockengestelle, Badehaus
    bod(k, 4.45, 4.45, GND); lat(k, [(1.12, 0), (1.12, .15), (1.07, .15), (1.02, .85)], [SOCK, SOCK, KALK], 14, (-.35, 0, -.85), cap=False); strohkegel(k, (-.35, .85, -.85), 1.28, 1.05, 14, 6, (3, 4)); tuer(k, (-.35, 0, .235), .34, .6, 0, T); [fen(k, (-.35 + math.sin(a) * 1.04, .34, -.85 + math.cos(a) * 1.04), .2, .24, a) for a in (.75, -.75, PI / 2 + .15, -PI / 2 - .15, PI - .6, PI + .6)]; heil(k, (-.35, 1.02, .42), .2)
    haus41(k, (1.45, 0, -1.2), .95, .62, .85, 0, SOCKB, .5, (0,), (), (0,), over=.1, rows=4, band=(2,), rauch=(.2, -.15), n=12); [kraeuterbett(k, (x, 0, 1.2), .95, .5) for x in (-1.45, 1.35)]; kessel(k, (.95, 0, .35), 1.); k.mark('smoke', (.95, .55, .35)); [k.rod(HO2, (x, 0, .25), (x, .85, .25), .025, 4) for x in (-1.95, -1.25)]; k.rod(HO2, (-2.0, .82, .25), (-1.2, .82, .25), .02, 4); [k.cone(c, (-1.85 + i * .17, .8, .25), .055, -.22, 5) for i, c in enumerate((0x7fae4a, 0x8e6bd8, 0xc8a23a, 0x7fae4a))]; lt41(k, (.45, 0, .75), .8, T, 'frau'); lt41(k, (-.5, 0, .85), -.3, BLAU, 'schopf'); rosen(k, (.35, 0, .2), 3); weide(k, (1.85, 0, -.2), .75); [fahne41(k, (q * .75, 0, 1.95), 1.5) for q in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n41_temple_1(k):                                                    # Dreikuppelkirche mit Spital: Holztürme in einer Reihe, Umgang, Glockengerüst
    bod(k, 4.45, 4.45, GND); y = turmkirche(k, (0, 0, -.95), .78, 1.15, 1, T, .5); [turmkirche(k, (q * 1.18, 0, -.95), .56, .85, 1, T, .48) for q in (1, -1)]
    tuer(k, (0, 0, -.225), .36, .64, 0, BLAU); ikone(k, (0, .82, -.225), 0, .13); [fen(k, (q * 1.18, .28, -.43), .2, .32, 0) for q in (1, -1)]; [fen(k, (x, .3, z), .2, .34, PI) for x, z in ((0, -1.675), (1.18, -1.47), (-1.18, -1.47))]; [fen(k, (q * 1.7, .28, -.95), .2, .32, q * PI / 2) for q in (1, -1)]
    heil(k, (0, 1.32, .05), .2); haus41(k, (-1.5, 0, .85), .98, .68, 1.35, 0, SOCKB, .55, (), (), (), seit=False, over=.12, rows=4, band=(2,), n=14); tuer(k, (-.985, 0, .75), .28, .5, PI / 2, T); [fen(k, (-2.012, .26, z), .17, .22, -PI / 2) for z in (.5, 1.2)]; fen(k, (-1.5, .26, 1.555), .18, .22)
    glockengeruest(k, (1.45, 0, .55), -.35, .85); kraeuterbett(k, (1.4, 0, 1.6), 1.1, .5); kraeuterbett(k, (0, 0, 1.0), .7, .4); [k.rod(LEI, (q * .55, 0, .2), (q * .55, .5, .2), .04, 6) for q in (1, -1)]; [k.cone(GLOW, (q * .55, .5, .2), .03, .1, 5, m='g') for q in (1, -1)]; lt41(k, (.5, 0, 1.35), .4, T, 'frau'); lt41(k, (-.55, 0, 1.4), -.5, BLAU, 'schopf'); [fahne41(k, (q * .85, 0, 2.02), 1.6) for q in (1, -1)]; pappel(k, (1.95, 0, -1.9), .75); pappel(k, (-1.95, 0, -1.9), .75); k.mark('spots', (0, 0, 1.85), PI)
def n41_siege_0(k):                                                     # Geschützhof: Gießhütte, Lafettenbau, Pulverfässer hinter Schanzkörben
    bod(k, 4.45, 4.45, GND); haus41(k, (-1.05, 0, -1.35), 2.05, .95, 1.25, 0, SOCK, .85, (), (-.72, .72), (-.6, .4), rauch=(.5, -.25)); tor2(k, (-1.05, 0, -.69), .6, .7, 0, T); schirm(k, (1.15, 0, -1.0), 1.6, 1.0, .95); kanone(k, (1.15, 0, -.95), 0, 1.1); lat(k, [(.36, 0), (.34, .3), (.18, .55), (.15, 1.15)], [LEHM41, 0xa87a4e, LEHM41], 9, (.18, 0, -.55), cap=DU); bx(k, EMBER, (.18, .05, -.2), (.2, .16, .04), m='g'); k.mark('smoke', (.18, 1.3, -.55)); k.mark('fire', (.18, .2, -.12))
    kanone(k, (-1.3, 0, .75), .2, 1.05); kanone(k, (.2, 0, 1.05), -.1, 1.05); [(lat(k, [(.17, 0), (.18, .36)], 0xb08a58, 9, (x, 0, 1.85), cap=0x7a5a3a), lat(k, [(.186, .12), (.187, .17)], 0x7d5735, 9, (x, 0, 1.85), cap=False)) for x in (-1.6, -1.2, 1.1, 1.5, 1.9)]; [bar(k, p, 1., HO) for p in ((1.55, 0, .35), (1.85, 0, .3), (1.7, 0, .62))]; kugeln(k, (.75, .04, .75), 1.2); stp(k, (-1.9, 0, .1), 3, 4, .8, .07, PI / 2, HO2, HOH); brt(k, (1.55, 0, 1.1), 3, .45, .9, .1, HOH, HO); lt41(k, (-.7, 0, .7), -1.4, T, 'schopf'); lt41(k, (.75, 0, -.25), .6, ROT, 'hut'); [fahne41(k, (q * 2.05, 0, 2.0), 1.55) for q in (1, -1)]; k.mark('spots', (-.3, 0, 1.85), PI)
def n41_tower_0(k):                                                     # Ausguck: hoher Holzturm hinter Palisade
    bod(k, 2.85, 2.85, GND); wachturm(k, (0, 0, -.25), 1.75, 1.1); palis41(k, (-1.15, -1.15), (1.15, -1.15), .5, .075); [palis41(k, (q * 1.15, -1.1), (q * 1.15, .7), .5, .075) for q in (1, -1)]; feuerstelle(k, (.75, 0, .75)); lt41(k, (-.7, 0, .85), .4, T, 'wache'); fahne41(k, (-1.15, 0, 1.0), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n41_tower_1(k):                                                     # Wehrturm: gekalkter Unterbau, vorkragendes Kampfgeschoss aus Holz, Birnenhaube
    bod(k, 2.85, 2.85, GND)
    with k.at((0, 0, -.2)):
        bx(k, SOCK, (0, 0, 0), (1.38, .2, 1.38)); k.add([(q * .65, .2, e * .65) for q, e in ((-1, 1), (1, 1), (1, -1), (-1, -1))] + [(q * .54, 1.55, e * .54) for q, e in ((-1, 1), (1, 1), (1, -1), (-1, -1))], [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], KALK, jit=.02); tuer(k, (0, 0, .7), .34, .58, 0, T, False); [qd_(k, (0, .95, 0), r, .592, .12, .3) for r in (0, PI / 2, PI, -PI / 2)]
        [k.beam(HO2, (q * .48, 1.3, e * .48), (q * .72, 1.58, e * .72), .08, .08, 0) for q in (1, -1) for e in (1, -1)]; block(k, (0, 1.55, 0), 1.42, .58, 1.42, 0, HO, HO2, 4); [bx(k, T, (0, 1.6, e * .725), (1.3, .1, .03), ohne=()) for e in (1, -1)]; [bx(k, T, (e * .725, 1.6, 0), (.03, .1, 1.3), ohne=()) for e in (1, -1)]
        for r in (0, PI / 2, PI, -PI / 2):
            with k.at((0, 1.78, 0), r): [qd(k, DU, (x, 0, .724), (.13, .17)) for x in (-.42, 0, .42)]
        lat(k, [(1.12, 2.08), (1.14, 2.13), (.6, 2.48), (.46, 2.48), (.46, 2.7)], [HOD, SDL, SDL2, HOH], 8, ph=PI / 8, cap=False); birne(k, (0, 2.71, 0), .5, .9, T, kreuz=False); k.ball(GELB, (0, 4.02, 0), .045, 0)
    kanone(k, (.72, 0, .95), .2, .75); kugeln(k, (1.08, .04, .85), .8); [lt41(k, (x, 0, .95), 0, T, 'wache') for x in (-.42,)]; [fahne41(k, (q * 1.18, 0, .45), 1.65) for q in (1, -1)]; k.mark('spots', (0, 0, 1.25), PI)
def qd_(k, p, r, z, w, h):
    with k.at(p, r, 1, -.08): qd(k, HOH, (0, -.03, z + .004), (w + .06, h + .06)); qd(k, DU, (0, 0, z + .008), (w, h))
def n41_arms_0(k):                                                      # Säbelschmiede
    bod(k, 2.85, 2.85, GND); haus41(k, (-.35, 0, -.65), 1.55, .82, 1.0, 0, SOCK, .7, (), (-.42,), (-.4, .4), seit=True); tor2(k, (-.1, 0, -.12), .42, .58, 0, T); schirm(k, (.75, 0, .1), .95, .85, .82); lat(k, [(.3, 0), (.28, .34), (.14, .5), (.12, 1.25)], [STONE, STONE2, KALK], 8, (.95, 0, -.6), cap=DU); bx(k, EMBER, (.95, .12, -.32), (.2, .14, .05), m='g'); k.mark('smoke', (.95, 1.4, -.6)); k.mark('fire', (.95, .25, -.25))
    k.cyl(HO2, (.7, 0, .2), .12, .22, 7); bx(k, IRON, (.7, .22, .2), (.13, .1, .24)); k.cone(IRON, (.7, .27, .31), .045, .12, 5, (PI / 2, 0, 0)); [k.rod(HO2, (x, 0, .85), (x, .72, .85), .025, 4) for x in (-1.1, -.25)]; bx(k, HO, (-.675, .66, .85), (.95, .05, .05), ohne=()); [saebel(k, (-1.0 + i * .16, .14, .88)) for i in range(5)]; kalk = [(-.95, .32, .92)]; k.cyl(HO2, (.1, 0, .85), .15, .28, 8, 1.05); lt41(k, (.45, 0, .45), .9, T, 'schopf'); lt41(k, (-.2, 0, .5), -.3, ROT); fahne41(k, (1.2, 0, 1.05), 1.4); k.mark('spots', (.1, 0, 1.2), PI)
def saebel(k, p):
    x, y, z = p; k.add([(x + a, y + b, z) for a, b in ((-.012, .42), (.012, .42), (.03, .28), (.03, .12), (.0, 0), (.004, .13), (.004, .28))], [(0, 6, 1), (6, 2, 1), (6, 5, 2), (5, 3, 2), (5, 4, 3)], 0xe3e8ec, jit=0); k.add([(x + a, y + b, z - .004) for a, b in ((-.012, .42), (.012, .42), (.03, .28), (.03, .12), (.0, 0), (.004, .13), (.004, .28))], [(1, 6, 0), (1, 2, 6), (2, 5, 6), (2, 3, 5), (3, 4, 5)], 0xc6cdd4, jit=0); bx(k, GELB, (x, y + .42, z), (.08, .02, .03), ohne=()); k.rod(FELL, (x, y + .43, z), (x - .01, y + .52, z), .013, 4)
def n41_know_0(k):                                                      # Bruderschaftsschule: Lehmhaus mit Kuppeltürmchen, Lesepult unter der Weide, Druckerpresse
    bod(k, 2.85, 2.85, GND); haus41(k, (-.15, 0, -.6), 1.95, .92, 1.15, 0, SOCKB, .78, (0,), (-.62, .62), (-.6, 0, .6), tc=T, rows=5)
    with k.at((-.15, 1.62, -.6)): lat(k, [(.25, -.1), (.25, .2)], KALK, 8, ph=PI / 8, cap=False); [fen(k, (math.sin(a) * .233, -.0, math.cos(a) * .233), .09, .14, a, None, False) for a in (0, PI / 2, PI, -PI / 2)]; birne(k, (0, .2, 0), .3, .9, T)
    weide(k, (1.05, 0, .35), .72); bx(k, HO2, (.35, 0, .72), (.06, .36, .06)); bx(k, HO, (.35, .36, .72), (.36, .03, .26), (.35, 0, 0), ohne=()); book(k, (.35, .4, .73), 1., 0, .35, ROT); [lt41(k, (x, 0, z), PI + .1, c, a, .85) for x, z, c, a in ((.2, 1.12, T, 'schopf'), (.55, 1.15, ROT, 'frau'), (-.12, 1.1, BLAU, 'schopf'))]; lt41(k, (.35, 0, .42), 0, FELL, 'muetze'); bx(k, HO2, (-.9, 0, .7), (.4, .34, .3)); bx(k, HOH, (-.9, .34, .7), (.46, .04, .36), ohne=()); [k.rod(HO2, (-.9 + q * .2, .34, .7), (-.9 + q * .2, .82, .7), .025, 4) for q in (1, -1)]; bx(k, HO2, (-.9, .78, .7), (.5, .07, .12), ohne=()); k.rod(IRON, (-.9, .48, .7), (-.9, .82, .7), .025, 5); bx(k, LEI, (-.9, .385, .72), (.26, .01, .2), ohne=()); fahne41(k, (-1.2, 0, 1.1), 1.4); k.mark('spots', (0, 0, 1.25), PI)
def n41_castle_0(k):                                                    # Festung des Hetmans: Sternschanze mit Palisade, vier Holztürme, Palas mit Kirche
    bod(k, 6.0, 6.0, GND); A = 2.42; wegplatz(k, (0, 0, .8), 2.6, 3.0)
    for i, (a, b, l, r) in enumerate(((-A, -A, 2 * A, 0), (A, -A, 2 * A, -PI / 2), (-A, A, 2 * A, PI / 2))):         # Erdwall mit Holzgang und Palisade hinten, rechts, links
        with k.at(((0, 0, -A), (A, 0, 0), (-A, 0, 0))[i], (0, PI / 2, -PI / 2)[i] + PI): L = 2 * A - .7; k.add([(-L / 2, 0, -.42), (L / 2, 0, -.42), (L / 2, .46, -.22), (-L / 2, .46, -.22), (-L / 2, .46, .22), (L / 2, .46, .22), (L / 2, 0, .4), (-L / 2, 0, .4)], [(1, 0, 3, 2), (2, 3, 4, 5), (5, 4, 7, 6)], 0x86a24a, jit=.04); palis41_(k, L, 1.06, .2)
    for q in (1, -1):
        with k.at((q * 1.45, 0, A)): L = 1.3; k.add([(-L / 2, 0, -.4), (L / 2, 0, -.4), (L / 2, .46, -.22), (-L / 2, .46, -.22), (-L / 2, .46, .22), (L / 2, .46, .22), (L / 2, 0, .42), (-L / 2, 0, .42)], [(1, 0, 3, 2), (2, 3, 4, 5), (5, 4, 7, 6)], 0x86a24a, jit=.04); palis41_(k, L, 1.06, .2)
    for q in (1, -1):
        for e in (1, -1):
            with k.at((q * A, 0, e * A)):
                bx(k, SOCK, (0, 0, 0), (1.0, .2, 1.0)); bx(k, KALK, (0, .2, 0), (.92, .85, .92)); [fen(k, (math.sin(a) * .463, .5, math.cos(a) * .463), .13, .24, a, None, False) for a in ((0, PI / 2 * q) if e > 0 else (PI, PI / 2 * q))]; bx(k, HO2, (0, 1.05, 0), (1.14, .07, 1.14), ohne=()); block(k, (0, 1.12, 0), 1.04, .42, 1.04, 0, HO, HO2, 3)
                for r in (0, PI / 2, PI, -PI / 2):
                    with k.at((0, 1.24, 0), r): [qd(k, DU, (x, 0, .535), (.12, .15)) for x in (-.27, .27)]
                lat(k, [(.86, 1.5), (.88, 1.55), (.46, 1.86), (.36, 1.86), (.36, 2.02)], [HOD, SDL, SDL2, HOH], 8, ph=PI / 8, cap=False); birne(k, (0, 2.03, 0), .4, .9, T, kreuz=False, laterne=False); k.ball(GELB, (0, 2.6, 0), .06, 0)
    # Torhaus
    with k.at((0, 0, A)):
        [block(k, (q * .56, 0, 0), .42, 1.0, .85, 0, HO, HO2, 6) for q in (1, -1)]; bx(k, HO2, (0, 1.0, 0), (1.7, .1, 1.0), ohne=()); block(k, (0, 1.1, 0), 1.5, .46, .82, 0, HOH, HO2, 3); [qd(k, DU, (x, 1.24, .425), (.12, .17)) for x in (-.5, .5)]; [qd(k, DU, (x, 1.24, -.425), (-.12, .17)) for x in ()]; stroh(k, (0, 1.56, 0), 1.5, .82, .62, 0, .15, 5, (2, 3), T, 16)
        with k.at((0, 1.32, .43), 0, 1.35): rng(k, GELB, (0, 0, 0), .13, .02, 10); disc(k, T, (0, 0, .022), .12, 10); zeichen41_(k, (0, .012, .026), 1.05)
        [bx(k, HO2, (q * .5, 0, .62), (.05, .82, .5), (0, q * .3, 0), ohne=()) for q in (1, -1)]; [qd(k, T, (q * .56, .3, .438), (.24, .42)) for q in (1, -1)]
    # Palas des Hetmans und Festungskirche
    haus41(k, (-.75, 0, -1.05), 2.1, 1.3, 1.25, 0, SOCKB, .95, (0,), (-.65, .65), (-.6, .6), tc=T, rows=6, rauch=(-.6, -.2), n=20, over=.18); [fen(k, (-.75 + x, .92, -.41), .17, .2, 0) for x in (-.65, 0, .65)]; [k.rod(HOH, (-.75 + q * .42, 0, -.1), (-.75 + q * .42, .78, -.1), .045, 6) for q in (1, -1)]; stroh(k, (-.75, .78, -.2), .95, .5, .26, 0, .07, 3, (1,), None, 12, reiter=False)
    turmkirche(k, (1.15, 0, -1.0), .62, 1.15, 1, T, .5); tuer(k, (1.15, 0, -.415), .3, .56, 0, BLAU); fen(k, (1.15, .4, -1.585), .18, .3, PI); fen(k, (1.735, .4, -1.0), .18, .3, PI / 2); 
    kanone(k, (-1.35, 0, 1.35), .2, .95); kanone(k, (1.35, 0, 1.35), -.2, .95); kugeln(k, (.95, .04, 1.45)); glockengeruest(k, (-1.55, 0, .35), PI / 2 - .5, .75); maza(k, (1.55, 0, .25), .3, .8, 'fass'); buntschuk(k, (-.05, 0, .1), 1.6); lt41(k, (.3, 0, .55), -.5, T); lt41(k, (-.4, 0, .75), .7, ROT, 'schopf'); [lt41(k, (q * .45, 0, 1.75), 0, T, 'wache') for q in (1, -1)]; [fahne41(k, (q * .95, 0, 2.86), 1.95) for q in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
def palis41_(k, L, h, y):
    n = max(2, round(L / .165))
    for i in range(n): lat(k, [(.085, y), (.08, h), (0, h + .15)], [mix(HO, HO2, k.R(0, .9)), HOH], 5, (-L / 2 + L * (i + .5) / n, k.R(-.03, .03), -.06), k.R(0, 1), jit=.1)
    k.beam(HOD, (-L / 2, h * .82, .03), (L / 2, h * .82, .03), .035, .06, 0); m = max(1, round(L / 1.2)); [k.add([(-L / 2 + L * (i + .5) / m + a, b, -.165) for a, b in ((.14, .62), (-.14, .62), (-.14, .92), (0, 1.0), (.14, .92))], [(0, 1, 2, 3, 4)], T, 't', jit=0) for i in range(m)]
def n41_store_0(k):                                                     # Kornspeicher auf Pfosten (Komora), Mieten, Garben
    bod(k, 4.4, 2.9, GND)
    for x, w in ((-1.05, 1.35), (.65, 1.1)):
        with k.at((x, 0, -.5)): [lat(k, [(.08, 0), (.06, .2), (.12, .22), (.12, .26)], STONE, 6, (q * w * .4, 0, e * .35), cap=False) for q in (1, -1) for e in (1, -1)]; block(k, (0, .26, 0), w, .72, .95, 0, HOH, HO2, 5); tuer(k, (0, .26, .487), .3, .5, 0, T, False); fen(k, (0, .5, -.487), .16, .16, PI, None, False); [bx(k, HO, (0, .1 * i, .72 - .07 * i), (.42, .05, .14), ohne=()) for i in (0, 1)]; stroh(k, (0, .98, 0), w, .95, .66, 0, .17, 5, (3,), T, 14)
    heuhaufen(k, (1.7, 0, -.7), 1.05); heuhaufen(k, (1.75, 0, .1), .8, ST2); maza(k, (-.95, 0, .8), PI / 2, .78, 'heu'); [(k.cone(ST1, (x, 0, z), .12, .36, 6), k.cyl(T, (x, .13, z), .085, .035, 6, m='t')) for x, z in ((.45, .75), (.72, .9), (.95, .7))]; [sck(k, (x, 0, z), 1., c) for x, z, c in ((1.3, .85, LEI), (1.52, .95, 0xd9c49a))]; lt41(k, (.15, 0, .75), .4, T, 'hut'); fahne41(k, (2.0, 0, 1.15), 1.35); k.mark('spots', (.1, 0, 1.2), PI)
def n41_wood_0(k):                                                      # Holzplatz: Sägebock, Weidenruten, Bootsspanten
    bod(k, 4.4, 2.9, GND); schirm(k, (-1.2, 0, -.55), 1.5, 1.05, .95); brt(k, (-1.2, 0, -.55), 5, .7, 1.15, 0, HOH, HO); stp(k, (.55, 0, -.75), 4, 5, 1.3, .1, 0, 0x7a5c40, HOH); [k.beam(HO2, (.55 + q * .38, 0, .45 + e * .16), (.55 + q * .38, .55, .45 - e * .16), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; k.rod(0x8a6844, (-.1, .52, .45), (1.25, .52, .45), .11, 7); bx(k, STEEL, (.6, .5, .45), (.02, .28, .9), (.25, 0, 0), ohne=()); lt41(k, (.6, 0, .95), PI, T, 'schopf'); lt41(k, (.6, 0, .02), 0, ROT, 'hut')
    for i in range(4): x = -1.75 + i * .3; k.tube(HO, [(x, .5, .35), (x, .12, .45), (x, .05, .72), (x, .12, .98), (x, .5, 1.08)], .03, 4)                                                                     # Spanten einer Tschaika auf dem Kiel
    k.beam(HO2, (-1.95, .04, .72), (-.6, .04, .72), .08, .08, 0); [k.beam(HOH, (-1.9, .34, z), (-.7, .34, z), .03, .08, 0) for z in (.36, 1.08)]; [k.rod(0xb08a58, (1.7 + math.sin(a) * .1, 0, -.5 + math.cos(a) * .1), (1.7 + math.sin(a) * .16, .85, -.5 + math.cos(a) * .16), .02, 3) for a in [i * TAU / 9 for i in range(9)]]; k.cyl(T, (1.7, .38, -.5), .15, .06, 8, m='t'); axe(k, (1.5, .0, .75), .4, .3); k.cyl(0x8a6844, (1.5, 0, .72), .16, .25, 8); weide(k, (1.9, 0, .1), .62); fahne41(k, (2.0, 0, 1.1), 1.35); k.mark('spots', (0, 0, 1.25), PI)
def n41_stone_0(k):                                                     # Lehm- und Steingrube am Steilufer: Stollen, Haspel, Kalkofen
    bod(k, 4.4, 2.9, GND); [k.rock(c, p, d, 13) for c, p, d in ((0xb0a48c, (-1.0, .32, -.75), (1.05, .8, .55)), (0xa09480, (.1, .22, -.95), (.75, .55, .4)), (0xbcb098, (-1.75, .15, -.35), (.4, .45, .4)))]
    with k.at((-.95, 0, -.12)): bx(k, HO2, (-.3, 0, 0), (.1, .7, .12)); bx(k, HO2, (.3, 0, 0), (.1, .7, .12)); bx(k, HO, (0, .7, 0), (.85, .11, .16), ohne=()); bx(k, DU, (0, 0, -.06), (.52, .7, .06)); bx(k, T, (0, .72, .084), (.4, .07, .01), ohne=())
    lat(k, [(.44, 0), (.42, .4), (.28, .7), (.2, .78)], [STONE2, STONE, KALK], 10, (1.05, 0, -.65), cap=DU); qd(k, DU, (1.05, 0, -.215), (.22, .26)); bx(k, EMBER, (1.05, .02, -.22), (.16, .1, .03), m='g'); k.mark('smoke', (1.05, .95, -.65)); [k.rod(HO2, (.1 + q * .32, 0, .35 + e * .22), (.1 + q * .32, .8, .35), .035, 4) for q in (1, -1) for e in (1, -1)]; k.rod(HO, (-.3, .78, .35), (.52, .78, .35), .06, 6); lat(k, [(.26, 0), (.24, .14)], HO2, 8, (.1, 0, .35), cap=DU); k.rod(ROPE, (.1, .75, .35), (.1, .2, .35), .012, 3)
    maza(k, (-1.35, 0, .72), PI / 2 - .1, .6, None); [k.rock(c, (-1.35 + x, .32, .72 + z), .12, 9) for x, z, c in ((-.15, 0, STONE), (.08, .05, GOLD), (.22, -.03, STONE2))]; [bx(k, KALK, (1.5 + (i % 2) * .26, .14 * (i // 2), .35), (.24, .13, .2), ohne=(0,)) for i in range(5)]; lt41(k, (.55, 0, .6), -1., T, 'schopf'); lt41(k, (-.45, 0, .95), .3, ROT, 'hut'); [k.rock(GOLD, p, .09, 9) for p in ((-.4, .06, .15), (1.75, .06, .75))]; fahne41(k, (2.0, 0, 1.1), 1.35); k.mark('spots', (.2, 0, 1.25), PI)
def boot41(k, p, ry=0, s=1.):
    """Kleine Tschaika im Hafen: Einbaum mit Schilfbündeln an den Seiten"""
    with k.at(p, ry, s):
        n = 7; R = []
        for i in range(n): u = -1 + 2 * i / (n - 1); w = .24 * (1 - abs(u) ** 3.0) + .015; y = .16 + .14 * abs(u) ** 3; R.append([(-w, y, u * .95), (-w * .72, -.1, u * .9), (w * .72, -.1, u * .9), (w, y, u * .95), (w * .7, y - .1, u * .88), (-w * .7, y - .1, u * .88)])
        for a, b in zip(R, R[1:]): k.add(a + b, [(0, 1, 7, 6), (1, 2, 8, 7), (2, 3, 9, 8), (3, 4, 10, 9), (4, 5, 11, 10), (5, 0, 6, 11)], HO, jit=.05)
        [k.tube(0xb9a552, [(q * .13, .17, .8), (q * .285, .1, .45), (q * .3, .09, -.45), (q * .13, .17, -.8)], [.02, .06, .06, .02], 5) for q in (1, -1)]; [bx(k, T, (0, .13, z), (.42, .03, .1), ohne=()) for z in (-.35, .1)]; [k.rod(HOH, (q * .22, .2, -.1), (q * .8, -.05, .05), .016, 4) for q in (1, -1)]
def n41_harbor_0(k):                                                    # Hafen am Dnipro: Speicher am Ufer, Stege, zwei Tschaiki, Netze, Schilf
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, HO2, (0, -.45, -.25), (4.35, .65, 1.05)); [bx(k, mix(HO, HOH, k.R()), (-2.05 + i * .273, .2, -.25), (.25, .035, 1.07), ohne=(0,)) for i in range(16)]
    haus41(k, (-.75, 0, -1.85), 2.3, .9, 1.25, 0, SOCKB, .82, (), (-.85, .85), (-.7, 0, .7), over=.18, rows=5, rauch=(.7, -.2), n=18); tor2(k, (-.75, 0, -1.195), .62, .7, 0, T); wachturm(k, (1.35, 0, -1.95), 1.35, .8); steg(k, -1.35, .62, .25, 2.1, (HO2, HO), HO); steg(k, 1.35, .62, .25, 2.1, (HO2, HO), HO)
    boot41(k, (.0, -.1, 1.25), .06, 1.0); boot41(k, (-2.0, -.1, 1.2), -.04, .8); k.rod(HO2, (.0, -.05, 1.35), (.0, 1.05, 1.35), .026, 5); k.add([(-.36, .98, 1.38), (.36, .98, 1.38), (.3, .35, 1.46), (-.3, .35, 1.46)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't'); k.rod(HO2, (-.4, .99, 1.37), (.4, .99, 1.37), .018, 4)
    net(k, (.75, .235, -.45), .8, .55, .1); [bar(k, p, .9, HO) for p in ((-2.0, .235, -.5), (-1.78, .235, -.35))]; ballen(k, (-.35, .235, -.5)); sck(k, (-.1, .235, -.45), 1., LEI); lt41(k, (-1.35, .24, .9), 0, T, 'schopf'); lt41(k, (1.35, .24, 1.2), .2, ROT, 'hut'); lt41(k, (.2, .235, -.1), .4, BLAU)
    for x, z in ((2.05, .75), (-.65, 2.0), (.75, 1.95)): [k.rod((0x6f8f3e, 0x86a84a)[i % 2], (x + math.sin(i * 2.4) * .1, -.4, z + math.cos(i * 2.4) * .1), (x + math.sin(i * 2.4) * .17, .38 + .1 * (i % 3), z + math.cos(i * 2.4) * .17), .014, 3) for i in range(8)]
    mast(k, (2.0, .2, .1), 1.5, .6, .42); mast(k, (-2.0, .2, .1), 1.5, .6, .42); k.mark('spots', (.1, .2, .1), 0)
def n41_walls_c(k):                                                     # Eckpfosten: Blockkasten mit Strohhaube
    k.ao = .6; k.aos = .5; bx(k, STONE, (0, 0, 0), (.8, .12, .8)); block(k, (0, .12, 0), .66, .88, .66, 0, HO, HO2, 5); [qd(k, T, p, (.26, .34)) if r == 0 else _qr(k, r, .345) for r, p in ((0, (0, .42, .345)), (PI / 2, 0), (PI, 0), (-PI / 2, 0))]; strohkegel(k, (0, 1.0, 0), .56, .4, 8, 2, (1,))
def _qr(k, r, z):
    with k.at((0, 0, 0), r): qd(k, T, (0, .42, z), (.26, .34))
def n41_walls_a(k):                                                     # Mauerstück: angespitzte Stämme auf niedrigem Erdwall, Querbalken in Spielerfarbe
    k.ao = .6; k.aos = .35; k.add([(0, 0, .22), (.75, 0, .22), (.75, .2, .11), (0, .2, .11), (0, 0, -.22), (.75, 0, -.22), (.75, .2, -.11), (0, .2, -.11)], [(0, 1, 2, 3), (5, 4, 7, 6), (3, 2, 6, 7)], 0x86a24a, jit=.05)
    for i in range(5): lat(k, [(.083, .16), (.078, .84 + .05 * (i % 2)), (0, 1.0 + .05 * (i % 2))], [mix(HO, HO2, k.R(0, .9)), HOH], 5, (.075 + i * .15, 0, 0), k.R(0, 1), jit=.1)
    for e in (1, -1): k.add([(0, .56, e * .1), (.75, .56, e * .1), (.75, .66, e * .1), (0, .66, e * .1), (0, .66, e * .05), (.75, .66, e * .05)], [(0, 1, 2, 3), (3, 2, 5, 4)] if e > 0 else [(1, 0, 3, 2), (2, 3, 4, 5)], T, 't', jit=0)
def n41_gates(k):                                                       # Tor: zwei Blocktürme mit Strohdach, Laufgang mit Wappen, hebbares Balkentor
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for q in (1, -1):
        palis41(k, (q * 1.68, 0), (q * 2.2, 0), .9, .08); block(k, (q * 1.22, 0, 0), .8, 1.5, .95, 0, HO, HO2, 7); bx(k, HO2, (q * 1.22, 1.5, 0), (.98, .07, 1.12), ohne=()); [bx(k, HO, (q * 1.22, 1.57, e * .52), (.94, .2, .04), ohne=()) for e in (1, -1)]; [bx(k, HO, (q * 1.22 + e * .45, 1.57, 0), (.04, .2, 1.0), ohne=()) for e in (1, -1)]; [k.rod(HO2, (q * 1.22 + a * .4, 1.57, e * .46), (q * 1.22 + a * .4, 2.08, e * .46), .035, 5) for a in (1, -1) for e in (1, -1)]; stroh(k, (q * 1.22, 2.1, 0), .92, .98, .6, 0, .12, 4, (2,), T, 14, reiter=False)
        for e in (1, -1):
            with k.at((q * 1.22, 0, 0), 0 if e > 0 else PI): qd(k, T, (0, .62, .492), (.34, .5)); qd(k, DU, (0, 1.22, .492), (.14, .18)); zeichen41_(k, (0, .88, .496), 1.3)
    [bx(k, HO2, (q * .74, 0, 0), (.17, 1.24, .3)) for q in (1, -1)]; bx(k, HO2, (0, 1.24, 0), (1.66, .1, .62), ohne=()); [bx(k, HO, (0, 1.34, e * .28), (1.62, .24, .04), ohne=()) for e in (1, -1)]; [bx(k, T, (0, 1.56, e * .28), (1.62, .06, .07), ohne=()) for e in (1, -1)]
    for e in (1, -1):
        with k.at((0, 1.46, e * .302), 0 if e > 0 else PI, 1.1): rng(k, GELB, (0, 0, 0), .13, .02, 10); disc(k, T, (0, 0, .022), .12, 10); zeichen41_(k, (0, .012, .026), 1.05)
    lt41(k, (.4, 1.34, 0), .1, T, 'wache')
    with k.part('door', (0, 0, 0)):
        for i in range(7): x = -.57 + i * .19; k.add([(x + a, y, z) for a, y, z in ((-.09, .03, .06), (.09, .03, .06), (.09, 1.08, .06), (-.09, 1.08, .06), (-.09, .03, -.06), (.09, .03, -.06), (.09, 1.08, -.06), (-.09, 1.08, -.06))] + [(x, 1.18, 0)], [(0, 1, 2, 3), (5, 4, 7, 6), (1, 5, 6, 2), (4, 0, 3, 7), (3, 2, 8), (2, 6, 8), (6, 7, 8), (7, 3, 8)], (HO, HO2, HOH)[i % 3], jit=.05)
        [bx(k, IRON, (0, y, 0), (1.3, .07, .15), ohne=()) for y in (.22, .8)]
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_41|fhome_41_\d(_[bc])?|uniq_41|n41_\w+)$', n)}
