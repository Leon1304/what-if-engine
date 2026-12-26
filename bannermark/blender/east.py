# Zwei Völker des Ostens, frei nach der Geschichte: 10 Samurai (Japan der Sengoku-Zeit), 12 Osmanen (15./16. Jahrhundert).
# Haupthallen, Wohnhäuser, Volksbau, alle übrigen Bauten, Mauern und Figuren; Namen und Maße wie in nations.py/tribes2.py/empires.py.
# Aufbau: Werkzeuge (Dächer) · Samurai (Baukasten, Bauten) · Osmanen (Baukasten, Bauten) · Figuren · ALL. Wappen und Muster sind erfunden, keine echten Schriftzeichen.
from common import *
from mathutils import Vector
from nations import stand_, gnd, mt, pl, qd, dg, bx, qz, lat, bar, sck, jug, crt, stp, disc, rng, arrows, nag, trough, book, rad, boxen, beet, karre
from tribes import tier, courses, fishbox, netrack, slipway, jetty, quay, boat, towercrane, shot
from units import HIP, LEA, LEA2, STL, torso, head, arm, spearw, U
from sea import strap, saber, quiver, bowR, bowL, gunR, gunL, musket, arms, idle
from tribes2 import logs_, planks_, saw2, chip
V3 = Vector
GL, PAP, DUN = 0xffe0a0, 0xf6efdc, 0x2a2019
def ori(k, P, c, out=(0, 1, 0), m=None, jit=.03):
    """Fläche, deren Vorderseite nach out zeigt"""
    n = V3((0, 0, 0))
    for a, b in zip(P, P[1:] + P[:1]): n += V3(a).cross(V3(b))
    i = tuple(range(len(P))); k.add(P, [i if n.dot(V3(out)) > 0 else i[::-1]], c, m or mt(c), jit=jit)
def zwei(k, P, c=T, m=None, jit=.02): q = tuple(range(len(P))); k.add(P, [q, q[::-1]], c, m or mt(c), jit=jit)
def grat(k, c, P, w=.1, h=.07):
    """Firstgrat: dreieckiger Wulst entlang der Punkte P"""
    for a, b in zip(P, P[1:]):
        e = V3((b[0] - a[0], 0, b[2] - a[2])).normalized(); s = V3((-e.z, 0, e.x)) * w / 2; a, b, u = V3(a), V3(b), V3((0, h, 0)); [ori(k, [tuple(q) for q in (a + g * s, a + u, b + u, b + g * s)], c, tuple(V3((0, .5, 0)) + g * s * 20)) for g in (1, -1)]
    a, b = V3(P[0]), V3(P[1]); e = V3((b[0] - a[0], 0, b[2] - a[2])).normalized(); s = V3((-e.z, 0, e.x)) * w / 2; ori(k, [tuple(a + s), tuple(a - s), tuple(a + V3((0, h, 0)))], c, tuple(-e))
# ====================================================================== Dächer
KAWA = dict(mid=.36, c=0x56616d, c2=0x6b7783, s=0xb4b9bb, g=0x434c57, u=0x553a27, b=0x8a6240)          # dunkle Dachziegel mit hellen Traufkappen
REET = dict(c=0x9a8350, c2=0xb79d66, s=0x7c6438, g=0x66503a, u=0x4a3424, b=0x7a5a38)          # Reet
ROTZ = dict(c=0xbf6a43, c2=0xd2845c, s=0xa85634, g=0xa55434, u=0x6b4428, b=0x7a5030)          # rote Ziegel
LEAD = dict(c=0x7d95a5, c2=0x93a9b7, s=0x6d8293, g=0x74899a, u=0x5f6f7c, b=0x74899a)          # Bleideckung
def _dach(k, a, b, Y, n, jg, jm, s, S, lift, tb, rip, dick, wall, ga=0., q=(0, 1, 2, 3), lap=.04, rag=0., hips=True):
    """Kern aller Dächer. a(t), b(t) = halbe Länge und Tiefe auf der Höhe Y(t), t 0 Traufe … 1 First; bis Reihe jg abgewalmt, darüber Giebel; tb = Reihen in Spielerfarbe; lift hebt die Ecken"""
    e = 1e-4; ts = [j / n for j in range(n + 1)]
    for i in q:
        A, B, up, (wa, wb) = (a, b, jm, wall) if i % 2 == 0 else (b, a, min(jm, jg), wall[::-1])
        if not up: continue
        H = [A(t) for t in ts[:jg + 1]]; ag = H[-1]; m = max(1, round(2 * ag / s)) if ag > .05 else 0; I = [-ag + 2 * ag * x / m for x in range(1, m)]; X = [-x for x in H] + I + H[::-1] if m else [-x for x in H[:-1]] + [0.] + H[-2::-1]
        pt = lambda x, t, o=0.: (x, Y(t) + lift * (1 - t) ** 2 * min(1, abs(x) / max(.02, A(t))) ** 4 + o, B(t))
        with k.at((0, 0, 0), i * PI / 2):
            for j in range(up):
                t0, t1 = ts[j], ts[j + 1]; own = j in tb or j - jm in tb; l = lap if j and not rip else 0
                if j < jg: E, hi = [x for x in X if abs(x) <= H[j] + e], H[j + 1]
                else: E, hi = [-ag - ga] + I + [ag + ga], 99
                for x0, x1 in zip(E, E[1:]):
                    own = (j in tb or j - jm in tb) and (not S.get('mid') or abs(x0 + x1) / 2 <= S['mid'] * A(0))      # auf Ziegeln nur ein Feld in der Mitte
                    g = k.R(0, rag) / n; tz = max(0, t0 - g); P = [pt(x0, tz, l), pt(x1, tz, l)] + ([pt(x1, t1)] if abs(x0) > hi + e else [pt(x0, t1)] if abs(x1) > hi + e else [pt(x1, t1), pt(x0, t1)]); c = T if own else mix(S['c'], S['c2'], k.R()); k.add(P, [tuple(range(len(P)))], c, mt(c), jit=.03 if own else .06)
                    if l: k.add([pt(x0, tz), pt(x1, tz), P[1], P[0]], [(0, 1, 2, 3)], tint(T, .8) if own else tint(S['c'], .8), 't' if own else 'v')
            if rip:
                for x in X[1:-1]:
                    z = next((r for r in range(jg + 1) if abs(abs(x) - H[r]) < e), None); z = up if z is None or z == jg else min(z, up)
                    for j in range(z): c = T if (j in tb or j - jm in tb) and (not S.get('mid') or abs(x) < S['mid'] * A(0)) else tint(S['c2'], 1.12); (xa, ya, za), (xb, yb, zb) = pt(x, ts[j]), pt(x, ts[j + 1]); w = .038; V = [(xa - w, ya, za), (xa, ya + .05, za), (xa + w, ya, za), (xb - w, yb, zb), (xb, yb + .05, zb), (xb + w, yb, zb)]; k.add(V, [(0, 1, 4, 3), (1, 2, 5, 4)] + ([(0, 2, 1)] if not j else []), c, mt(c), jit=.03)
            E = [x for x in X if abs(x) <= H[0] + e] if jg else [-ag - ga] + I + [ag + ga]; cl = lambda x: max(-wa, min(wa, x))
            for x0, x1 in zip(E, E[1:]): p0, p1 = pt(x0, 0), pt(x1, 0); d0, d1 = (p0[0], p0[1] - dick, p0[2] - .02), (p1[0], p1[1] - dick, p1[2] - .02); k.add([d0, d1, p1, p0, (cl(x0), -.03, wb), (cl(x1), -.03, wb)], [(0, 1, 2, 3)], S['s'], jit=.04); k.add([d0, (cl(x0), -.03, wb), (cl(x1), -.03, wb), d1], [(0, 1, 2, 3)], S['u'], jit=.04)
    if hips and jg: [grat(k, S['g'], [(x * a(t), Y(t) + lift * (1 - t) ** 2, z * b(t)) for t in ts[:min(jg, jm) + 1]]) for x in (1, -1) for z in (1, -1)]
def _Y(h, cur, tw): F = lambda t: t * (1 - cur) + cur * t * t; return lambda t: h * (F(t) - F(tw)) / (1 - F(tw))
def dach(k, p, w, d, h, over=.28, ry=0, s=.38, gi=.5, lift=.13, cur=.35, S=KAWA, tb=(), rip=None, n=None, ga=.1, gf=0xf2ede0, first=True, dick=.06, gold=True, rag=0.):
    """Dach über einem Hauskörper w × d (First entlang x, w ≥ d), p = Mitte auf Wandhöhe. gi None Walmdach, 0 Giebeldach, sonst Fußwalmdach mit Giebel ab diesem Anteil"""
    A, B = w / 2 + over, d / 2 + over; n = n or max(2, round(B / s)); jg = n if gi is None else 0 if gi == 0 else min(n - 1, max(1, round(gi * n))); tg = jg / n; tw = over / B; Y = _Y(h, cur, tw); a = lambda t: A - B * min(t, tg); b = lambda t: B * (1 - t); rip = S is KAWA if rip is None else rip; ga = ga if jg else 0.
    with k.at(p, ry):
        _dach(k, a, b, Y, n, jg, n, s, S, lift if jg else 0, tb, rip, dick, (w / 2, d / 2), ga, (0, 1, 2, 3) if jg else (0, 2), rag=rag); ag = a(tg)
        if jg < n:                                                      # Giebelfelder und Windbretter
            x = ag - .04 if jg else w / 2 - .02; t0 = max(tg, tw); Q = [t0] + [j / n for j in range(n + 1) if j / n > t0 + 1e-3]; R = ag + ga
            for g in (1, -1):
                F = [(g * x, Y(t), b(t)) for t in Q]; ori(k, F + [(g * x, y, -z) for _, y, z in F[-2::-1]], gf, (g, 0, 0)); z0, y0 = b(t0), Y(t0); H_ = h - y0
                for u in (-.45, 0, .45): ori(k, [(g * (x + .012), y0, u * z0 - .025), (g * (x + .012), y0, u * z0 + .025), (g * (x + .012), y0 + H_ * (.92 - abs(u) * 1.35), u * z0 + .025), (g * (x + .012), y0 + H_ * (.92 - abs(u) * 1.35), u * z0 - .025)], S['b'], (g, 0, 0))
                ori(k, [(g * (x + .014), y0, -z0), (g * (x + .014), y0, z0), (g * (x + .014), y0 + .07, z0 * .9), (g * (x + .014), y0 + .07, -z0 * .9)], S['b'], (g, 0, 0))
                for e in (1, -1):
                    for j in range(jg, n): (ya, za), (yb, zb) = [(Y(t), e * b(t)) for t in (j / n, (j + 1) / n)]; ori(k, [(g * R, ya + .02, za), (g * R, yb + .02, zb), (g * R, yb - .1, zb), (g * R, ya - .1, za)], S['b'], (g, 0, 0)); jg or ori(k, [(g * R, ya - .03, za), (g * R, yb - .03, zb), (g * x, yb - .03, zb), (g * x, ya - .03, za)], S['u'], (0, -1, 0))
                gold and ori(k, [(g * (R + .012), h - .02, 0), (g * (R + .012), h - .12, .07), (g * (R + .012), h - .24, 0), (g * (R + .012), h - .12, -.07)], GOLD, (g, 0, 0))
        if first:
            L = ag + ga
            if L > .12: bx(k, S['g'], (0, h - .02, 0), (2 * L, .12, .13)); S is KAWA and [(bx(k, S['g'], (g * (L + .02), h - .03, 0), (.12, .24, .18), (0, 0, -g * .18)), bx(k, S['s'], (g * (L * .5), h + .1, 0), (L * .96, .025, .09))) for g in (1, -1)]
            else: k.cyl(S['g'], (0, h - .05, 0), .1, .1, 6, .7); k.ball(GOLD if gold else S['g'], (0, h + .1, 0), .075, 0)
    return Y
def kranz(k, p, w, d, w2, d2, h, over=.26, n=2, s=.38, lift=.12, cur=.3, S=KAWA, tb=(), rip=None, q=(0, 1, 2, 3), dick=.06, rag=0.):
    """Dachkranz zwischen zwei Geschossen: von w × d hinauf zu w2 × d2"""
    A, B, A2, B2 = w / 2 + over, d / 2 + over, w2 / 2 - .01, d2 / 2 - .01; tw = over / (A - A2)
    with k.at(p): _dach(k, lambda t: A + (A2 - A) * t, lambda t: B + (B2 - B) * t, _Y(h, cur, tw), n, n, n, s, S, lift, tb, S is KAWA if rip is None else rip, dick, (w / 2, d / 2), q=q, rag=rag)
# ====================================================================== Samurai: Baukasten
HOLZ, HOLZ2, HELL, PUTZ, ISHI, ISHI2, LACK, KIES, ERD10 = 0x5a3c27, 0x7d5636, 0xb58a58, 0xf4efe2, 0x8b8a86, 0xa9a69d, 0xcf4a2c, 0xdcd6c6, 0xa69a78
TATA, BAMB, BAMB2, MOOS, ROSA, ROSA2, KIEF, KIEF2 = 0xc6bd7e, 0xc9b26a, 0x9aa04e, 0x6f8a45, 0xf3aec2, 0xfad3dc, 0x3f6e40, 0x5b8a4c
def boden(k, w=4.42, d=4.42, c=ERD10, n=14, tu=4): gnd(k, w, d, c, n, tu, 3, ISHI)
def wappen(k, p, r=.12, ry=0, c=0xfaf3e2):
    """Erfundenes Wappen: helle Scheibe mit Rauten"""
    with k.at(p, ry): disc(k, c, (0, 0, 0), r, 8); [k.add([(0, r * q, z), (-r * q * .8, 0, z), (0, -r * q, z), (r * q * .8, 0, z)], [(0, 1, 2, 3)], f, mt(f), jit=0) for q, z, f in ((.8, .006, T), (.36, .012, c))]
def nob(k, p, h=1.9, w=.36, l=1.25, r=1, ry=0, zier=True):
    """Hochbanner: schmales, langes Tuch in Spielerfarbe an Mast und Querstab"""
    with k.at(p, ry):
        k.rod(HOLZ, (0, 0, 0), (0, h, 0), .032, 4, .8); k.rod(HOLZ, (-r * .05, h - .05, 0), (r * (w + .06), h - .05, 0), .018, 4); k.ball(GOLD, (0, h + .03, 0), .05, 0); m = 3; f = lambda j: (h - .07 - l * j / m, [0, .03, -.015, .035][j]); x0, x1 = sorted((r * .03, r * (w + .03)))
        for j in range(m): (ya, za), (yb, zb) = f(j), f(j + 1); zwei(k, [(x0, yb, zb), (x1, yb, zb), (x1, ya, za), (x0, ya, za)], tint(T, 1 - .05 * (j % 2)), 't')
        for e in (1, -1): y = h - l * .9; ori(k, [(x0, y, e * .012 + .025), (x1, y, e * .012 + .025), (x1, y + .07, e * .012 + .018), (x0, y + .07, e * .012 + .018)], 0xfaf3e2, (0, 0, e)); zier and wappen(k, ((x0 + x1) / 2, h - l * .3, .02 + e * .02), w * .36, 0 if e > 0 else PI)
def noren(k, p, w, h=.36, n=3, ry=0, c=T):
    """Türvorhang in Spielerfarbe, geteilt"""
    with k.at(p, ry): k.rod(HELL, (-w / 2 - .05, h, .02), (w / 2 + .05, h, .02), .018, 4); [zwei(k, [(-w / 2 + w * (i + .06) / n, (i % 2) * .02, .07), (-w / 2 + w * (i + .94) / n, (i % 2) * .02, .07), (-w / 2 + w * (i + .94) / n, h, .03), (-w / 2 + w * (i + .06) / n, h, .03)], c) for i in range(n)]; qd(k, 0xfaf3e2, (0, h * .72, .062), (w * .96, h * .12))
def maku(k, a, b, h=.75, n=6, y0=.08, w2=0xf4eddc):
    """Lagervorhang zwischen Pfosten, Spielerfarbe und Weiß im Wechsel, mit Wappen"""
    L = math.dist(a, b)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])):
        m = max(1, round(L / 1.1)); [(k.rod(HOLZ, (-L / 2 + L * i / m, 0, 0), (-L / 2 + L * i / m, y0 + h + .1, 0), .028, 4)) for i in range(m + 1)]; f = lambda i: .04 * math.sin(i * 1.7)
        for i in range(n): x0, x1 = -L / 2 + L * i / n, -L / 2 + L * (i + 1) / n; t = i % 2 == 0; zwei(k, [(x0, y0, f(i) + .03), (x1, y0, f(i + 1) + .03), (x1, y0 + h, 0), (x0, y0 + h, 0)], T if t else w2); t and [wappen(k, ((x0 + x1) / 2, y0 + h * .55, .02 + e * .03), min(.11, L / n * .34), 0 if e > 0 else PI) for e in (1, -1)]
def toro(k, p, s=1.):
    """Steinlaterne"""
    with k.at(p, 0, s): lat(k, [(.15, 0), (.12, .08), (.055, .1), (.05, .34), (.13, .4), (.12, .45)], ISHI2, 6, cap=False); bx(k, GL, (0, .45, 0), (.14, .13, .14), m='g'); lat(k, [(.2, .57), (.17, .61), (.03, .72), (0, .8)], ISHI, 6); [bx(k, ISHI, (x * .075, .45, z * .075), (.035, .13, .035)) for x in (1, -1) for z in (1, -1)]
def licht(k, p, s=1., c=T):
    """Papierlaterne in Spielerfarbe mit leuchtendem Band"""
    with k.at(p, 0, s): lat(k, [(.035, 0), (.085, .05), (.09, .1)], c, 7, cap=False); lat(k, [(.09, .1), (.09, .17)], GL, 7, cap=False, m='g'); lat(k, [(.09, .17), (.085, .22), (.035, .27)], c, 7, cap=HOLZ)
def pfahll(k, p, h=.95, r=1):
    """Laternenpfahl"""
    x, y, z = p; k.rod(HOLZ, p, (x, y + h, z), .03, 4); k.rod(HOLZ, (x, y + h - .06, z), (x + r * .22, y + h - .06, z), .02, 4); licht(k, (x + r * .2, y + h - .36, z), 1.05)
def feuer10(k, p, s=1.):
    """Feuerkorb auf Dreibein"""
    with k.at(p, 0, s): [k.rod(IRON, (math.sin(a) * .16, 0, math.cos(a) * .16), (-math.sin(a) * .04, .5, -math.cos(a) * .04), .018, 3) for a in (0, 2.1, 4.2)]; lat(k, [(.06, .4), (.14, .54)], IRON, 6, cap=DUN); k.ball(EMBER, (0, .57, 0), .09, 0, .2, m='g'); k.mark('fire', (0, .56, 0))
def kirsch(k, p, s=1., fein=True):
    """Blühender Kirschbaum mit gefallenen Blüten"""
    with k.at(p, k.R(0, 6), s):
        k.tube(0x5a4038, [(0, -.03, 0), (.06, .35, .02), (-.02, .7, .05)], [.1, .075, .055], 5); [k.rod(0x5a4038, (0, .55, .03), (math.cos(a) * .34, .95, math.sin(a) * .34), .04, 4, .5) for a in (.4, 2.5, 4.5)]
        for i, (a, r, y, q) in enumerate(((.4, .34, 1.02, .31), (2.5, .36, .98, .3), (4.5, .34, 1.05, .3), (0, .02, 1.28, .34), (1.5, .4, 1.12, .2), (3.5, .42, 1.1, .21), (5.5, .42, 1.0, .19))): k.blob(mix(ROSA, ROSA2, k.R()), (math.cos(a) * r, y, math.sin(a) * r), (q, q * .74, q), 1 if fein and i < 4 else 0, .13)
        for _ in range(9): x, z, a = k.R(-.6, .6), k.R(-.6, .6), k.R(0, 6); ori(k, [(x + math.cos(a + g) * .035, .062, z + math.sin(a + g) * .035) for g in (0, 1.6, 3.1, 4.7)], ROSA2)
def kiefer(k, p, s=1.):
    """Knorrige Kiefer mit flachen Nadelpolstern"""
    with k.at(p, k.R(0, 6), s): k.tube(0x6a4a34, [(0, -.03, 0), (.1, .3, 0), (-.02, .62, .06), (.08, .95, 0)], [.085, .07, .05, .035], 5); [k.rod(0x6a4a34, (x * .2, y - .12, z * .2), (x, y, z), .03, 4, .6) for x, y, z in ((.32, .55, .1), (-.3, .72, .12))]; [k.blob(mix(KIEF, KIEF2, k.R()), (x, y, z), (r, r * .42, r), int(r > .25), .12) for x, y, z, r in ((.34, .58, .1, .24), (-.32, .76, .12, .25), (.08, 1.02, 0, .3), (-.02, .86, -.24, .2))]
def bambus(k, p, n=5, h=1.3):
    """Bambusgruppe"""
    for i in range(n):
        x, z = p[0] + k.R(-.15, .15), p[2] + k.R(-.15, .15); q = h * k.R(.75, 1.1); t = (x + k.R(-.1, .1), q, z + k.R(-.1, .1)); k.rod(mix(0x7f9a45, 0xa8b85c, k.R()), (x, 0, z), t, .026, 4, .7)
        for j in range(3): a = k.R(0, 6); y = q * (.62 + j * .17); u = (x + (t[0] - x) * y / q, y, z + (t[2] - z) * y / q); zwei(k, [u, (u[0] + math.cos(a - .3) * .13, y + .05, u[2] + math.sin(a - .3) * .13), (u[0] + math.cos(a) * .26, y - .07, u[2] + math.sin(a) * .26), (u[0] + math.cos(a + .3) * .13, y + .05, u[2] + math.sin(a + .3) * .13)], mix(0x6f9a45, 0x9cbc58, k.R()))
def garten(k, p, w, d, ry=0, st=3):
    """Steingarten: geharkter Kies, Felsen auf Moosinseln"""
    with k.at(p, ry):
        bx(k, ISHI, (0, 0, 0), (w + .12, .07, d + .12)); qz(k, KIES, (0, .075, 0), (w, d)); m = max(3, round(d / .16)); [qz(k, 0xbfb8a4, (0, .079, -d / 2 + d * (i + .5) / m), (w * .96, .028)) for i in range(m)]
        for i, (x, z, r) in enumerate(((-.24, -.08, .2), (.22, .16, .15), (.3, -.24, .11))[:st]):
            x, z = x * w, z * d; [ori(k, [(x + math.cos(a / 9 * TAU) * r * q, .083 + o, z + math.sin(a / 9 * TAU) * r * q * .85) for a in range(9)], c) for q, c, o in ((1.75, 0xc9c2ae, 0), (1.45, KIES, .004), (1.12, MOOS, .008))]; k.rock(mix(ISHI, 0x5f6266, k.R(0, .6)), (x, .07, z), (r * .7, r * (1.25 if i == 0 else .7), r * .6), 8)
def bzaun(k, a, b, h=.4):
    """Bambuszaun mit Schnürung"""
    L = math.dist(a, b); n = max(2, round(L / .2)); f = lambda t, y: (a[0] + (b[0] - a[0]) * t, y, a[1] + (b[1] - a[1]) * t)
    for i in range(n + 1): k.rod(mix(BAMB, BAMB2, k.R()), f(i / n, 0), f(i / n, h * k.R(.95, 1.1)), .024, 4)
    for y in (.4, .8): k.rod(BAMB, f(0, h * y), f(1, h * y), .02, 4)
def dobei(k, a, b, h=.62, t=.16, band=True):
    """Gartenmauer: Steinfuß, weißer Putz, Ziegelkappe"""
    L = math.dist(a, b)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])):
        bx(k, ISHI, (0, 0, 0), (L + .04, h * .26, t + .08)); bx(k, PUTZ, (0, h * .25, 0), (L, h * .6, t)); [pl(k, HOLZ, (g_ * L / 2 - g_ * .04, h * .24, 0), (.08, h * .6, t / 2 + .02), r) for g_ in (1, -1) for r in (0, PI)]
        if band: [pl(k, T, (0, h * .62, 0), (L - .16, h * .13, t / 2 + .012), r) for r in (0, PI)]
        kappe(k, L + .06, h * .84, t + .2, h * .24)
def kappe(k, L, y, d, h, rip=True):
    """Ziegelkappe auf einer Mauer entlang x"""
    for g in (1, -1):
        n = max(2, round(L / .2)); [k.add([(-L / 2 + L * i / n, y, g * d / 2), (-L / 2 + L * (i + 1) / n, y, g * d / 2), (-L / 2 + L * (i + 1) / n, y + h, 0), (-L / 2 + L * i / n, y + h, 0)], [(0, 1, 2, 3) if g > 0 else (3, 2, 1, 0)], mix(KAWA['c'], KAWA['c2'], (i % 2) * .8 + k.R(0, .2))) for i in range(n)]; ori(k, [(-L / 2, y, g * d / 2), (L / 2, y, g * d / 2), (L / 2, y, 0), (-L / 2, y, 0)], KAWA['u'], (0, -1, 0)); ori(k, [(-L / 2, y - .0, g * d / 2), (L / 2, y, g * d / 2), (L / 2, y + .035, g * d / 2 + g * .004), (-L / 2, y + .035, g * d / 2 + g * .004)], KAWA['s'], (0, 0, g)); ori(k, [(g * L / 2, y, -d / 2), (g * L / 2, y, d / 2), (g * L / 2, y + h, 0)], KAWA['g'], (g, 0, 0))
    bx(k, KAWA['g'], (0, y + h - .03, 0), (L + .03, .07, .09))
def feld(k, a, x, y, w, h):
    """Wandfeld zwischen zwei Pfosten: s Papierwand, S erleuchtet, H Bretter unten, B Bretter, G Gitterfenster, T Tür mit Vorhang, N Rautenkacheln, W Putz"""
    if a in 'sS':
        qd(k, GL if a == 'S' else PAP, (x, y, .012), (w, h), 'g' if a == 'S' else 'v'); qd(k, HOLZ2, (x, y, .02), (w, h * .24)); [qd(k, HOLZ, (x + w * u, y + h * .24, .02), (.02, h * .76)) for u in (-.25, 0, .25)]; [qd(k, HOLZ, (x, y + h * v, .022), (w, .02)) for v in (.48, .73)]
    elif a == 'B': qd(k, HOLZ2, (x, y, .012), (w, h)); [qd(k, HOLZ, (x + w * u, y, .016), (.016, h)) for u in (-.25, 0, .25)]
    elif a == 'H': qd(k, HOLZ2, (x, y, .012), (w, h * .42)); [qd(k, HOLZ, (x + w * u, y, .016), (.016, h * .42)) for u in (-.25, 0, .25)]
    elif a == 'G': qd(k, HOLZ2, (x, y, .012), (w, h * .3)); qd(k, GL, (x, y + h * .42, .012), (w * .74, h * .4), 'g'); [qd(k, HOLZ, (x + w * .74 * u, y + h * .4, .022), (.034, h * .44)) for u in (-.48, -.24, 0, .24, .48)]; [qd(k, HOLZ, (x, y + h * v, .026), (w * .84, .035)) for v in (.38, .82)]
    elif a == 'T': qd(k, DUN, (x, 0, .03), (w, h + y)); noren(k, (x, y + h * .46, .03), w * .94, h * .5, 3)
    elif a == 'N':
        q = h * .5; qd(k, 0x49525c, (x, y, .012), (w, q)); m = max(1, round(w / q)); u = w / m; [dg(k, 0xf2ede0, (x - w / 2 + u * i, y) if e > 0 else (x - w / 2 + u * (i + 1), y), (x - w / 2 + u * (i + 1), y + q) if e > 0 else (x - w / 2 + u * i, y + q), .026, .022) for i in range(m) for e in (1, -1)]
def haus10(k, p, w, d, h, ry=0, vorn='sTs', seite='HH', hinten=None, c=PUTZ, holz=HOLZ):
    """Ständerbau: Putzkörper, Pfosten, Riegel, Felder"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d))
        for q, code in ((0, vorn), (1, seite), (2, hinten), (3, seite)):
            if not code and (q != 2 or w < 2.3): continue
            code = code or 'W' * round(w / .9)
            W, D = (w, d) if q % 2 == 0 else (d, w); m = len(code); u = W / m
            with k.at((0, 0, 0), q * PI / 2), k.at((0, 0, D / 2)): pl(k, holz, (0, h - .2, 0), (W + .08, .1, .05)); pl(k, holz, (0, 0, 0), (W + .1, .06, .06)); [pl(k, holz, (-W / 2 + u * i, .05, 0), (.08, h - .22, .045)) for i in range(m + 1)]; [feld(k, a, -W / 2 + u * (i + .5), .06, u - .08, h - .26) for i, a in enumerate(code)]
def steg10(k, p, w, d, h=.2, ry=0, n=None, stufe=True):
    """Umlaufende Holzveranda auf Stützen"""
    with k.at(p, ry):
        m = n or max(2, round(d / .22)); bx(k, HOLZ, (0, h - .07, 0), (w, .04, d)); [bx(k, mix(HELL, HOLZ2, k.R(0, .6)), (0, h - .04, -d / 2 + d * (i + .5) / m), (w, .045, d / m * .93)) for i in range(m)]; q = max(2, round(w / 1.1) + 1); [bx(k, HOLZ, (-w / 2 + .06 + (w - .12) * i / (q - 1), 0, z), (.08, h - .05, .08)) for i in range(q) for z in (d / 2 - .06,)]
        if stufe: bx(k, ISHI2, (0, 0, d / 2 + .12), (.7, h * .5, .2))
def sockel(k, p, w, d, h, tap=.14, rows=3, s=.42, sides=(0, 1, 2, 3), top=True, st=1):
    """Schräger Bruchsteinsockel; st = 2 schwingt unten weiter aus"""
    if st > 1: t2 = tap * 1.6; tier(k, p, w, d, h * .5, t2, ISHI, ISHI2, max(1, rows - rows // 2), s, False, sides=sides); tier(k, (p[0], p[1] + h * .5, p[2]), w - 2 * t2, d - 2 * t2, h * .5, tap * .5, ISHI, ISHI2, max(1, rows // 2), s, top, sides=sides)
    else: tier(k, p, w, d, h, tap, ISHI, ISHI2, rows, s, top, sides=sides)
def karahafu(k, p, w, h, t, ry=0, tuch=True):
    """Geschwungener Ziergiebel über dem Eingang: Dach der Tiefe t nach hinten, Vorderseite +z"""
    P = [(-1, .13), (-.8, .03), (-.55, .34), (-.28, .82), (0, 1), (.28, .82), (.55, .34), (.8, .03), (1, .13)]; P = [(x * w / 2, y * h) for x, y in P]
    with k.at(p, ry):
        for (x0, y0), (x1, y1) in zip(P, P[1:]): k.add([(x0, y0, .12), (x1, y1, .12), (x1, y1, -t), (x0, y0, -t)], [(0, 1, 2, 3)], mix(KAWA['c'], KAWA['c2'], k.R())); k.add([(x0, y0 - .11, .12), (x1, y1 - .11, .12), (x1, y1, .12), (x0, y0, .12)], [(0, 1, 2, 3)], GOLD if abs(x0 + x1) < w * .4 else KAWA['s']); k.add([(x0, y0 - .11, .12), (x0, y0 - .11, -t), (x1, y1 - .11, -t), (x1, y1 - .11, .12)], [(0, 1, 2, 3)], KAWA['u'])
        for x, y in P[1:-1]: V = [(x - .035, y, .12), (x, y + .05, .12), (x + .035, y, .12), (x - .035, y, -t), (x, y + .05, -t), (x + .035, y, -t)]; k.add(V, [(0, 1, 4, 3), (1, 2, 5, 4), (0, 2, 1)], tint(KAWA['c2'], 1.1))
        ori(k, [(x * .86, max(-.02, y - .1), .04) for x, y in P[2:-2]] + [(w * .26, -.08, .04), (-w * .26, -.08, .04)], T if tuch else PUTZ, (0, 0, 1)); wappen(k, (0, h * .42, .052), h * .26)
def zwerch(k, p, w, h, t, ry=0, gf=PUTZ):
    """Dreieckiger Ziergiebel auf einem Dachkranz"""
    with k.at(p, ry):
        for g in (1, -1):
            n = max(2, round(t / .28)); [k.add([(g * w / 2, 0, .1 - (t + .1) * i / n), (g * w / 2, 0, .1 - (t + .1) * (i + 1) / n), (0, h, .1 - (t + .1) * (i + 1) / n), (0, h, .1 - (t + .1) * i / n)], [(0, 1, 2, 3) if g > 0 else (3, 2, 1, 0)], mix(KAWA['c'], KAWA['c2'], k.R())) for i in range(n)]; [grat(k, tint(KAWA['c2'], 1.12), [(g * w / 2, 0, z), (0, h, z)], .07, .045) for z in [.07 - (t + .04) * i / n for i in range(n)]]; ori(k, [(g * w / 2, -.02, .11), (0, h - .02, .11), (0, h - .13, .11), (g * (w / 2 - .1), -.02, .11)], HOLZ2, (0, 0, 1))
        ori(k, [(-w / 2 + .06, 0, .02), (w / 2 - .06, 0, .02), (0, h - .06, .02)], gf, (0, 0, 1)); bx(k, KAWA['g'], (0, h - .02, -t / 2 + .06), (.1, .09, t + .16)); wappen(k, (0, h * .34, .035), h * .17)
def shachi(k, p, s=1., g=1):
    """Goldener Dachfisch"""
    with k.at(p, 0, (g * s, s, s)): k.tube(GOLD, [(.05, -.02, 0), (.1, .09, 0), (.04, .22, 0), (-.03, .32, 0)], [.07, .075, .045, .02], 5); zwei(k, [(-.03, .28, 0), (-.16, .42, 0), (-.04, .4, 0), (.05, .47, 0)], GOLD)
def torii(k, p, w=1.5, h=1.7, ry=0, r=.085, c=LACK):
    """Tor aus zwei Säulen und geschwungenem Doppelbalken"""
    with k.at(p, ry):
        for g in (1, -1): k.rod(c, (g * w / 2, 0, 0), (g * (w / 2 - .05), h - .05, 0), r, 7, .9); k.cyl(0x35302e, (g * w / 2, 0, 0), r * 1.25, .16, 7, .95)
        bx(k, c, (0, h * .74, 0), (w * 1.16, .1, .1)); X = [-.82, -.45, 0, .45, .82]; Y_ = [.1, .02, 0, .02, .1]
        for i in range(4): a, b = (X[i] * w, h - .08 + Y_[i], 0), (X[i + 1] * w, h - .08 + Y_[i + 1], 0); k.beam(c, a, b, .12, .1, 0); k.beam(0x35302e, (a[0], a[1] + .1, 0), (b[0], b[1] + .1, 0), .09, .2, 0)
        bx(k, c, (0, h * .76, 0), (.1, h * .2, .1)); rng(k, GOLD, (0, h * .86, .05), .085, .02, 8)
def tawara(k, p, rows=3, n=3, ry=0, l=.36, r=.1):
    """Reisballen im Stapel"""
    with k.at(p, ry):
        for j in range(rows):
            for i in range(n - j): x = (i - (n - j - 1) / 2) * r * 2.02; y = r + j * r * 1.7; k.cyl(mix(STRAW, 0xdcc07a, k.R()), (x, y, -l / 2), r, l, 6, 1, (PI / 2, 0, 0)); [lat(k, [(r * 1.05, 0), (r * 1.05, .05)], T if (i + j) % 3 == 0 else ROPE, 6, (x, y, z), rx=PI / 2, cap=False) for z in (-l * .3, l * .18)]
def sake(k, p, s=1.):
    """Strohumwickeltes Fass mit Band in Spielerfarbe"""
    with k.at(p, 0, s): lat(k, [(.13, 0), (.155, .08)], 0xefe6cf, 8, cap=False); lat(k, [(.155, .08), (.155, .2)], T, 8, cap=False); lat(k, [(.155, .2), (.14, .28)], 0xefe6cf, 8, cap=HELL); disc(k, 0xfaf3e2, (0, .14, .16), .055, 6)
def mann10(k, p, ry=0, s=1.):
    """Übungspuppe: Strohbündel am Pfahl mit Weste in Spielerfarbe und Strohhut"""
    with k.at(p, ry, s): k.rod(HOLZ, (0, 0, 0), (0, .7, 0), .03, 4); lat(k, [(.1, .2), (.13, .32)], STRAW, 7, cap=False); lat(k, [(.135, .3), (.13, .5), (.07, .56)], T, 7, cap=STRAW2); k.rod(HOLZ2, (-.28, .48, 0), (.28, .48, 0), .025, 4); k.ball(STRAW, (0, .64, 0), .08, 0); lat(k, [(.17, .68), (0, .8)], STRAW2, 7); bx(k, ROPE, (0, .36, 0), (.3, .035, .22))
def katanas(k, p, ry=0, n=3, w=.6):
    """Schwertständer mit liegenden Klingen"""
    with k.at(p, ry):
        bx(k, HOLZ, (0, 0, 0), (w * .86, .06, .2)); [bx(k, HOLZ, (g * w * .33, .05, 0), (.045, .5, .09)) for g in (1, -1)]
        for i in range(n): y = .2 + i * .14; P = [(-w / 2, y + .04, .07), (-w * .12, y, .07), (w * .22, y, .07), (w / 2, y + .03, .07)]; k.tube([0x2c2a30, 0x7a2f28, 0x2c2a30][i % 3], P[:3], .018, 4); k.rod(T, P[2], P[3], .02, 4, m='t'); bx(k, GOLD, (P[2][0] - .01, y - .025, .07), (.02, .06, .06))
def ruestung(k, p, ry=0, s=1.):
    """Rüstung auf dem Ständer: Lamellen in Spielerfarbe, Helm mit goldenen Hörnern"""
    with k.at(p, ry, s):
        bx(k, HOLZ, (0, 0, 0), (.3, .07, .24)); k.rod(HOLZ, (0, .05, 0), (0, .5, 0), .03, 4); lat(k, [(.17, .12), (.12, .26)], 0x34343c, 7, cap=False); lat(k, [(.115, .25), (.125, .34)], T, 7, cap=False); lat(k, [(.125, .34), (.12, .42), (.06, .5)], 0x34343c, 7, cap=False); [bx(k, T, (g * .17, .3, 0), (.04, .17, .16), (0, 0, g * .18)) for g in (1, -1)]
        helm10(k, (0, .56, 0), 1.)
def helm10(k, p, s=1., horn=True, c=0x34343c, nack=True):
    """Kabuto: Schale, Nackenschirm in Spielerfarbe, goldene Hörner"""
    with k.at(p, 0, s):
        lat(k, [(.1, 0), (.098, .05), (.06, .105), (0, .12)], c, 8); nack and lat(k, [(.15, -.075), (.102, .015)], T, 8, cap=False); nack and lat(k, [(.102, .015), (.15, -.075)], 0x2a2a30, 8, cap=False); bx(k, c, (0, .0, .1), (.13, .018, .07), (.25, 0, 0))
        if horn: [zwei(k, [(g * .015, .03, .115), (g * .05, .05, .115), (g * .12, .17, .1), (g * .14, .27, .07), (g * .075, .15, .1), (g * .02, .075, .115)], GOLD, jit=0) for g in (1, -1)]; disc(k, GOLD, (0, .045, .118), .028, 6)
def trommel(k, p, s=1., ry=0):
    """Große Trommel auf dem Gestell"""
    with k.at(p, ry, s): k.cyl(0x8f3a26, (0, .42, -.17), .2, .17, 9, 1.12, (PI / 2, 0, 0)); k.cyl(0x8f3a26, (0, .42, 0), .224, .17, 9, .9, (PI / 2, 0, 0)); [disc(k, 0xf2e8d0, (0, .42, .172), .19, 9)]; k.add([(0, .3, .178), (.1, .42, .178), (0, .54, .178), (-.1, .42, .178)], [(0, 1, 2, 3)], T, 't', jit=0); [k.beam(HOLZ, (g * .24, 0, z), (g * .16, .34, -z * .3), .05, .05, 0) for g in (1, -1) for z in (.16, -.16)]; [bx(k, HOLZ, (0, .2, z), (.4, .05, .05)) for z in (.1, -.1)]
def brunnen10(k, p, s=1.):
    """Ziehbrunnen mit Dächlein"""
    with k.at(p, 0, s): tier(k, (0, 0, 0), .56, .56, .32, .02, ISHI, ISHI2, 2, .24, False); qz(k, 0x3f7f95, (0, .325, 0), (.4, .4)); [bx(k, HOLZ, (g * .25, .2, 0), (.06, .75, .06)) for g in (1, -1)]; k.rod(HOLZ2, (-.3, .78, 0), (.3, .78, 0), .03, 5); k.rod(ROPE, (0, .78, 0), (0, .45, 0), .01, 3); lat(k, [(.05, .36), (.065, .46)], HELL, 6, cap=DUN); dach(k, (0, .93, 0), .55, .4, .22, .1, s=.25, gi=0, n=2, tb=(1,), gold=False)
def teich(k, p, rx, rz, bruecke=True, ry=0):
    """Teich mit Steinrand und roter Bogenbrücke"""
    with k.at(p, ry):
        n = 11; O = [(math.cos(i / n * TAU) * rx * k.R(.92, 1.06), math.sin(i / n * TAU) * rz * k.R(.92, 1.06)) for i in range(n)]; ori(k, [(x, .062, z) for x, z in O], 0x3f8aa2); ori(k, [(x * .6, .066, z * .6) for x, z in O], 0x2f7590); [k.rock(mix(ISHI, ISHI2, k.R()), (x * 1.06, .02, z * 1.06), k.R(.08, .12), 6) for x, z in O]; [k.add([(x - .05, .075, z - .02), (x + .06, .075, z), (x - .05, .075, z + .02)], [(2, 1, 0)], c) for x, z, c in ((.25 * rx, .45 * rz, 0xe8632c), (-.4 * rx, .3 * rz, 0xf7efe2), (.5 * rx, -.4 * rz, 0xe8632c))]
        if bruecke:
            m = 6; f = lambda i, o=0.: ((-1 + 2 * i / m) * (rx + .2), .07 + .26 * math.sin(i / m * PI) + o); w = .36
            for i in range(m): (x0, y0), (x1, y1) = f(i), f(i + 1); k.beam(mix(HELL, HOLZ2, k.R()), (x0, y0, 0), (x1, y1, 0), .05, w, 0)
            for g in (1, -1): k.tube(LACK, [(*f(i, .24), g * w / 2) for i in range(m + 1)], .022, 4); [k.rod(LACK, (*f(i), g * w / 2), (*f(i, .28), g * w / 2), .024, 4) for i in (0, 2, 4, 6)]
def kura(k, p, w=1.3, d=1.1, h=1.0, rh=.7, ry=0, tb=(1,), tuer=True, s=.34, seite='NN'):
    """Feuerfester Speicher: weißer Putz, Rautenkacheln, Ziegeldach"""
    with k.at(p, ry):
        bx(k, ISHI, (0, 0, 0), (w + .12, .14, d + .12)); haus10(k, (0, .12, 0), w, d, h, 0, 'NN' if w < 2 else 'NNN', seite, None, PUTZ, 0xe4ddcc); dach(k, (0, .12 + h, 0), w, d, rh, .18, s=s, gi=0, tb=tb, gf=PUTZ)
        if tuer: pl(k, ISHI2, (0, .13, d / 2 + .04), (.52, .66, .05)); qd(k, DUN, (0, .15, d / 2 + .1), (.38, .56)); [pl(k, HOLZ2, (g * .3, .15, d / 2 + .06), (.2, .56, .07)) for g in (1, -1)]; qd(k, T, (0, .55, d / 2 + .105), (.38, .14))
# ---------- Samurai: Haupthallen
def hall_0_10(k):                                                       # Landsitz: großes Reetdachhaus mit Veranda, Speicher, Reisballen, Banner
    boden(k, 5.8, 5.8, ERD10, 18); sockel(k, (.35, 0, -1.0), 4.1, 2.7, .24, .04, 1, .5, (0, 1, 3)); steg10(k, (.35, .22, .28), 3.9, .5, .2); haus10(k, (.35, .24, -1.05), 3.6, 2.1, .98, 0, 'SsTsS', 'HGH', None); dach(k, (.35, 1.22, -1.05), 3.6, 2.1, 1.85, .34, s=.4, gi=.5, lift=.05, cur=-.12, S=REET, tb=(3,), n=5, gf=HOLZ2, dick=.17, rag=.35, gold=False, ga=.14)
    for x in (-1.1, -.55, 0, .55, 1.1): [k.beam(HOLZ, (.35 + x * .78, 3.1, -1.05 + g * .2), (.35 + x * .78, 3.42, -1.05 - g * .12), .06, .06, 0) for g in (1, -1)]
    k.rod(HOLZ2, (-.75, 3.26, -1.05), (1.45, 3.26, -1.05), .05, 5); runnerR(k, (.35, 1.19, -1.05), .62, 1.47, 1.95); k.mark('smoke', (1.3, 3.1, -1.05)); [bx(k, HOLZ, (.35 + g * .62, .42, .5), (.1, .85, .1)) for g in (1, -1)]; dach(k, (.35, 1.25, .42), 1.2, .5, .5, .2, s=.3, gi=0, S=KAWA, tb=(1,))
    kura(k, (-2.1, 0, -.35), 1.15, 1.3, .95, .65, PI / 2); tawara(k, (-2.1, 0, .95), 3, 3); sake(k, (-1.55, 0, .75), 1.); sake(k, (-1.5, 0, 1.12), .9); brunnen10(k, (2.15, 0, 1.0)); kirsch(k, (-1.7, 0, 1.95), .95)
    [nob(k, (g * 1.0 + .35, 0, 1.55), 2.2, .42, 1.5, -g) for g in (1, -1)]; bzaun(k, (-2.7, 2.55), (-.75, 2.62)); bzaun(k, (.95, 2.62), (2.7, 2.55)); [bx(k, HOLZ, (g * .75 + .1, 0, 2.62), (.11, 1.1, .11)) for g in (1, -1)]; bx(k, HOLZ, (.1, 1.05, 2.62), (1.9, .1, .12)); noren(k, (.1, .74, 2.62), 1.3, .3, 4)
    [qz(k, ISHI2, (.2 + k.R(-.08, .08), .058, 2.3 - i * .34), (.4, .22)) for i in range(5)]; feuer10(k, (2.35, 0, 1.95)); beet(k, (1.55, 0, 2.05), .85, .5, 4, cs=(0x7fae4a, 0xf4efe2)); toro(k, (-.55, 0, 1.35), 1.05); k.mark('spots', (.2, 0, 2.0), PI)
def runnerR(k, p, w, d, h, f1=.8, up=.1):
    """Tuchbahn in Spielerfarbe über den First"""
    with k.at(p): [ori(k, [(x, h * (1 - f) + up + o, g * d * f) for x, f in ((-w / 2 + q, 0), (w / 2 - q, 0), (w / 2 - q, f1 - q * .5), (0, f1 + .1 - q * .8), (-w / 2 + q, f1 - q * .5))], c, (0, 1, g)) for g in (1, -1) for c, q, o in ((0xf4eddc, 0, 0), (T, .05, .025))]
def treppe(k, p, w, n, rise, run, ry=0, c=ISHI2, wange=None):
    """Freitreppe: p = Mitte der untersten Vorderkante, steigt nach hinten (−z)"""
    with k.at(p, ry): [bx(k, tint(c, 1 - .03 * (i % 2)), (0, 0, -run * (i + .5) / n), (w, rise * (i + 1) / n, run / n)) for i in range(n)]; wange and [k.add([(g * (w / 2 + .09) + e * .07, y, z) for e in (-1, 1) for z, y in ((.06, 0), (.06, .12), (-run, rise + .12), (-run, 0))], [(0, 1, 2, 3)[::1], (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2)], wange) for g in (1, -1)]
def tor10(k, p, w=1.2, h=1.25, ry=0, tb=(1,), vor=True):
    """Hoftor mit Ziegeldach und Vorhang"""
    with k.at(p, ry): [bx(k, HOLZ, (g * w / 2, 0, 0), (.13, h, .15)) for g in (1, -1)]; bx(k, HOLZ, (0, h - .12, 0), (w + .5, .12, .14)); dach(k, (0, h, 0), w + .3, .3, .34, .2, s=.36, gi=0, tb=tb, n=2, gold=False); vor and noren(k, (0, h - .42, .03), w - .16, .3, 3)
def hall_1_10(k):                                                       # Residenz: zweistufiges Ziegeldach, Ziergiebel über der Vorhalle, Steingarten, Teich mit Brücke
    boden(k, 5.85, 5.85, ERD10, 18); sockel(k, (.1, 0, -1.05), 4.9, 3.0, .32, .05, 1, .55, (0, 1, 3)); y = .32; steg10(k, (.1, y - .04, .35), 4.0, .5, .18, stufe=False); haus10(k, (.1, y, -1.1), 3.9, 2.2, 1.0, 0, 'GsSTSsG', 'HGH'); kranz(k, (.1, y + 1.0, -1.1), 3.9, 2.2, 2.5, 1.3, .62, .4, 3, .4, tb=(1,)); haus10(k, (.1, y + 1.5, -1.1), 2.5, 1.3, .72, 0, 'GSSG', 'G'); dach(k, (.1, y + 2.2, -1.1), 2.5, 1.3, 1.1, .36, s=.36, gi=.4, tb=(1,))
    [k.rod(HOLZ, (.1 + g * .78, .1, .78), (.1 + g * .78, y + 1.02, .78), .065, 6) for g in (1, -1)]; bx(k, HOLZ, (.1, y + .94, .78), (1.85, .12, .12)); karahafu(k, (.1, y + 1.06, .82), 2.1, .62, 1.1); [licht(k, (.1 + g * .56, y + .6, .84), 1.1) for g in (1, -1)]; treppe(k, (.1, 0, 1.12), 1.1, 2, .3, .4)
    [shachi(k, (.1 + g * 1.2, y + 3.36, -1.1), .9, g) for g in (1, -1)]
    garten(k, (-1.85, 0, 1.45), 1.5, 1.15); kiefer(k, (-2.45, 0, .55), 1.1); teich(k, (1.85, 0, 1.5), .62, .55, True, -.5); kirsch(k, (2.45, 0, .5), 1.1); toro(k, (-.75, 0, 1.65), 1.15); toro(k, (.95, 0, 1.9), 1.15); [nob(k, (.1 + g * 1.5, y, .75), 2.15, .4, 1.4, -g) for g in (1, -1)]
    [dobei(k, *q, .6) for q in (((-2.8, 2.6), (-.75, 2.6)), ((.95, 2.6), (2.8, 2.6)), ((-2.8, -2.65), (-2.8, 2.45)), ((2.8, 2.45), (2.8, -2.65)))]; tor10(k, (.1, 0, 2.6), 1.35, 1.35); [qz(k, ISHI2, (.1 + k.R(-.1, .1), .06, 2.2 - i * .34), (.5, .24)) for i in range(3)]; k.mark('spots', (.1, 0, 1.75), PI)
def yagura(k, p, w=.85, h=.62, rh=.55, tb=(1,), c=PUTZ, code='GG', over=.18, n=2, d=None):
    """Eckturm-Aufsatz: Putzkörper mit Schlitzfenstern und geschweiftem Dach"""
    haus10(k, p, w, d or w, h, 0, code, code, None, c); dach(k, (p[0], p[1] + h, p[2]), w, d or w, rh, over, s=.3, gi=None, tb=tb, n=n, lift=.1)
def hall_2_10(k):                                                       # Palastburg: dreigeschossiger Hauptturm auf schrägem Steinsockel, Ecktürme, Freitreppe, Kirschbäume
    boden(k, 5.9, 5.9, ERD10, 18); z = -.8; sockel(k, (0, 0, z), 4.9, 3.9, 1.1, .16, 4, .6, (0, 1, 3), True, 2); y = 1.12
    haus10(k, (0, y, z - .15), 3.3, 2.3, .8, 0, 'GHHTHHG', 'HGH'); kranz(k, (0, y + .8, z - .15), 3.3, 2.3, 2.45, 1.65, .5, .34, 2, .4, tb=(1,)); [zwerch(k, (g * 1.05, y + .84, z + 1.12), 1.0, .62, .75) for g in (1, -1)]
    haus10(k, (0, y + 1.2, z - .15), 2.45, 1.65, .72, 0, 'GSHSG', 'GG'); kranz(k, (0, y + 1.92, z - .15), 2.45, 1.65, 1.7, 1.1, .44, .32, 2, .38, tb=(1,)); karahafu(k, (0, y + 2.0, z + .98), 1.15, .4, .6)
    haus10(k, (0, y + 2.28, z - .15), 1.7, 1.1, .66, 0, 'SSS', 'SS'); [bx(k, LACK, (0, y + 2.46, z - .15 + g * .62), (1.95, .05, .05)) for g in (1,)]; [bx(k, LACK, (x * .32, y + 2.26, z + .47), (.045, .22, .045)) for x in (-3, -1, 1, 3)]; dach(k, (0, y + 2.94, z - .15), 1.7, 1.1, 1.05, .38, s=.36, gi=.35, tb=(1,), lift=.18); [shachi(k, (g * .95, y + 4.04, z - .15), 1.1, g) for g in (1, -1)]
    for g in (1, -1): yagura(k, (g * 1.78, y, .42), .95, .62, .6, code='GG'); dobei(k, *(((1.25, .8), (.62, .8)) if g > 0 else ((-.62, .8), (-1.25, .8))), .42); nob(k, (g * .62, y, .62), 1.75, .34, 1.1, -g)
    treppe(k, (0, 0, 2.15), 1.05, 6, 1.1, 1.45, 0, ISHI2, ISHI); [kirsch(k, (g * 2.1, 0, 1.75), 1.15, g > 0) for g in (1, -1)]; [toro(k, (g * .85, 0, 2.3), 1.2) for g in (1, -1)]; [nob(k, (g * 1.35, 0, 2.45), 2.2, .42, 1.5, -g) for g in (1, -1)]; [dobei(k, *q, .5) for q in (((-2.8, 2.7), (-1.15, 2.7)), ((1.15, 2.7), (2.8, 2.7)))]; [feuer10(k, (g * .62, 0, 2.65)) for g in (1, -1)]; k.mark('spots', (0, 0, 2.5), PI)
# ---------- Samurai: Wohnhäuser
def fhome_10_0(k):                                                      # Bauernhaus mit Reetdach
    boden(k, 2.8, 2.8, ERD10, 13, 4); bx(k, ISHI, (-.1, 0, -.3), (1.9, .12, 1.4)); haus10(k, (-.1, .1, -.35), 1.7, 1.2, .72, 0, 'GTs', 'H'); steg10(k, (-.1, .08, .38), 1.75, .26, .12, 0, 2, False); dach(k, (-.1, .82, -.35), 1.7, 1.2, 1.25, .27, s=.36, gi=.5, lift=.04, cur=-.12, S=REET, tb=(2,), n=4, gf=HOLZ2, dick=.14, rag=.35, gold=False); [k.beam(HOLZ, (-.1 + x * .36, 2.02, -.35 + g * .14), (-.1 + x * .36, 2.26, -.35 - g * .09), .045, .045, 0) for x in (-1, 0, 1) for g in (1, -1)]; k.mark('smoke', (.35, 2.05, -.35))
    beet(k, (.85, 0, 1.02), .75, .42, 4, 0, (0x7fae4a, 0xf4efe2)); tawara(k, (-1.0, 0, .65), 2, 2, PI / 2, .3, .085); [k.rod(BAMB, (x, 0, 1.15), (x, .85, 1.15), .024, 4) for x in (-.95, -.1)]; k.rod(BAMB, (-1.02, .8, 1.15), (-.03, .8, 1.15), .018, 4); zwei(k, [(-.9, .36, 1.17), (-.55, .36, 1.17), (-.55, .81, 1.15), (-.9, .81, 1.15)]); zwei(k, [(-.48, .46, 1.17), (-.18, .46, 1.17), (-.18, .81, 1.15), (-.48, .81, 1.15)], 0xf4eddc); bzaun(k, (1.28, -.9), (1.28, .65), .38)
def fhome_10_1(k):                                                      # Stadthaus: Gitterfront, Vorhang, niedriges Obergeschoss, Laternen
    boden(k, 2.85, 2.85, ERD10, 13, 3); bx(k, ISHI, (-.08, 0, -.35), (2.05, .12, 1.6)); haus10(k, (-.08, .1, -.35), 1.9, 1.45, .74, 0, 'GTG', 'W'); kranz(k, (-.08, .84, -.35), 1.9, 1.45, 1.75, 1.0, .3, .24, 1, .6, lift=.07); haus10(k, (-.08, 1.06, -.35), 1.75, 1.0, .5, 0, 'GSG', None); dach(k, (-.08, 1.56, -.35), 1.75, 1.0, .72, .24, s=.46, gi=0, tb=(1,))
    [licht(k, (-.08 + g * .48, .5, .46), 1.0) for g in (1, -1)]; bambus(k, (1.15, 0, .55), 4, 1.2); sake(k, (-1.0, 0, .8), 1.0); bx(k, HELL, (.3, .14, .9), (.5, .05, .2)); [bx(k, HOLZ, (.3 + g * .18, 0, .9), (.05, .15, .16)) for g in (1, -1)]
def fhome_10_2(k):                                                      # Haus eines Samurai: Fußwalmdach, Mauer mit Tor, Kirschbaum
    boden(k, 2.9, 2.9, ERD10, 13, 3); sockel(k, (0, 0, -.45), 2.15, 1.6, .2, .03, 1, .5, (0, 1, 3)); haus10(k, (0, .2, -.5), 1.85, 1.3, .8, 0, 'GTG', 'W'); bx(k, HOLZ2, (0, .1, .28), (1.9, .1, .28)); dach(k, (0, 1.0, -.5), 1.85, 1.3, 1.1, .3, s=.56, gi=.5, tb=(1,)); zwerch(k, (.24, 1.08, .42), .8, .46, .5)
    [dobei(k, *q, .5, .12) for q in (((-1.3, 1.25), (-.3, 1.25)), ((.68, 1.25), (1.3, 1.25)))]; tor10(k, (.2, 0, 1.25), .8, 1.0, vor=False); kirsch(k, (-.95, 0, .72), .72, False); nob(k, (1.2, 0, .2), 1.85, .3, 1.0, -1, zier=False)
# ---------- Samurai: Volksbau
def uniq_10(k):                                                         # Dojo: offene Übungshalle, Hof mit Strohpuppen, Waffenständer, große Trommel
    boden(k, 4.45, 4.45, ERD10, 16); z = -1.2; sockel(k, (0, 0, z - .05), 4.0, 1.85, .26, .04, 1, .5, (0, 1, 3)); y = .26; bx(k, HELL, (0, y, z + .05), (3.6, .05, 1.6)); [qz(k, HOLZ2, (0, y + .052, z - .7 + i * .22), (3.6, .014)) for i in range(7)]
    haus10(k, (0, y, z - .42), 3.5, .7, 1.05, 0, 'BsSBSsB', None); [haus10(k, (g * 1.5, y, z + .3), .5, .85, 1.05, 0, 'G', 'H') for g in (1, -1)]; [bx(k, HOLZ, (x, y, z + .68), (.11, 1.05, .11)) for x in (-.6, .6)]; bx(k, HOLZ, (0, y + .93, z + .68), (2.6, .13, .12)); qd(k, T, (0, y + .35, z - .02), (.5, .66)); wappen(k, (0, y + .72, z - .0), .17); [katanas(k, (g * .85, y + .05, z + .12), 0, 3, .55) for g in (1, -1)]
    dach(k, (0, y + 1.05, z - .05), 3.5, 1.5, 1.35, .38, s=.4, gi=.5, tb=(2,)); karahafu(k, (0, y + 1.12, z + 1.12), 1.7, .5, .8); [licht(k, (g * 1.0, y + .72, z + .82), 1.05) for g in (1, -1)]; treppe(k, (0, 0, -.02), 1.1, 2, .26, .34)
    bx(k, ISHI2, (0, 0, .95), (2.9, .05, 1.75)); qz(k, 0xd8cba6, (0, .056, .95), (2.72, 1.57)); [qz(k, 0xc4b68f, (0, .06, .3 + i * .33), (2.6, .02)) for i in range(5)]; mann10(k, (-.85, .05, .65), .2, 1.1); mann10(k, (.85, .05, .65), -.2, 1.1); mann10(k, (-.45, .05, 1.35), .1, 1.1); mann10(k, (.5, .05, 1.35), -.15, 1.1)
    stand_(k, (-1.92, 0, .65), PI / 2, .9, 'spear', 4, HOLZ); stand_(k, (1.92, 0, .65), -PI / 2, .9, 'spear', 4, HOLZ); ruestung(k, (-1.72, 0, 1.5), .35, 1.15); trommel(k, (1.72, 0, 1.45), 1.25, -.35); kiefer(k, (2.0, 0, -.1), .75)
    [dobei(k, *q, .46, .12) for q in (((-2.14, 2.1), (-.72, 2.1)), ((.72, 2.1), (2.14, 2.1)))]; tor10(k, (0, 0, 2.08), 1.2, 1.2); [nob(k, (g * 2.02, 0, 1.95), 2.2, .4, 1.45, -g) for g in (1, -1)]; k.mark('spots', (0, 0, 1.0), PI)
# ---------- Samurai: Höfe
def schuppen(k, p, w, d, h, rh, S=REET, tb=(1,), ry=0, n=None, back='B', gi=0, over=.24, **kw):
    """Offenes Schutzdach auf Pfosten, hinten Bretterwand"""
    with k.at(p, ry):
        m = max(2, round(w / 1.3) + 1); [bx(k, HOLZ, (-w / 2 + .08 + (w - .16) * i / (m - 1), 0, g * (d / 2 - .08)), (.1, h, .1)) for i in range(m) for g in (1, -1)]; [bx(k, HOLZ, (0, h - .1, g * (d / 2 - .08)), (w, .1, .11)) for g in (1, -1)]
        if back: bx(k, HOLZ2, (0, 0, -d / 2 + .06), (w - .1, h * .95, .06)); [qd(k, HOLZ, (-w / 2 + w * (i + 1) / (m * 2 + 1), 0, -d / 2 + .1), (.02, h * .9)) for i in range(m * 2)]
        o = dict(lift=.03, cur=-.1, dick=.13, rag=.35, gf=HOLZ2, gold=False) if S is REET else {}; dach(k, (0, h, 0), w, d, rh, over, S=S, tb=tb, gi=gi, n=n, **(o | kw))
def tate(k, p, ry=0):
    """Stellschild aus Bohlen mit Band und Wappen"""
    with k.at(p, ry, 1, -.2): bx(k, HOLZ2, (0, 0, 0), (.42, .62, .04)); qd(k, T, (0, .3, .042), (.42, .24)); wappen(k, (0, .42, .046), .09)
    with k.at(p, ry): k.beam(HOLZ, (0, .5, -.1), (0, 0, -.32), .04, .04, 0)
def platz10(k, p, w, d, h=.05):
    """Geharkter Übungsplatz mit Randbalken"""
    x, y, z = p; bx(k, 0xcdbf98, p, (w, h, d)); [bx(k, HOLZ2, (x, y, z + g * d / 2), (w + .16, .1, .08)) for g in (1, -1)]; [bx(k, HOLZ2, (x + g * w / 2, y, z), (.08, .1, d)) for g in (1, -1)]
def n10_barracks_0(k):                                                  # Feldlager: Reetlanghaus, Lagervorhang um den Übungsplatz, Speere, Stellschilde
    boden(k); haus10(k, (0, 0, -1.4), 3.3, 1.1, .78, 0, 'HsTsH', 'H'); dach(k, (0, .78, -1.4), 3.3, 1.1, 1.0, .26, s=.42, gi=.5, lift=.03, cur=-.12, S=REET, tb=(2,), n=4, gf=HOLZ2, dick=.14, rag=.35, gold=False); k.mark('smoke', (1.0, 1.8, -1.4))
    maku(k, (-2.02, -.55), (-2.02, 1.7), .8, 4); maku(k, (2.02, 1.7), (2.02, -.55), .8, 4); platz10(k, (0, 0, .95), 2.3, 1.4); mann10(k, (-.62, .05, .8), .2, 1.15); mann10(k, (.62, .05, 1.1), -.25, 1.15); stand_(k, (-1.6, 0, .6), PI / 2, .85, 'spear', 4, HOLZ); stand_(k, (1.6, 0, .2), -PI / 2, .7, 'spear', 3, HOLZ)
    [tate(k, (-.75 + i * .5, 0, 2.0), 0) for i in range(4)]; feuer10(k, (1.6, 0, 1.4), 1.1); [nob(k, (g * 1.75, 0, 2.02), 2.0, .4, 1.35, -g) for g in (1, -1)]; k.mark('spots', (0, .05, 1.0), PI)
def n10_barracks_1(k):                                                  # Kasernenhof: Ziegelbau mit Giebel, Seitenflügel, Rüstungen, Trommel
    boden(k); sockel(k, (0, 0, -1.35), 4.1, 1.5, .2, .03, 1, .5, (0, 1, 3)); haus10(k, (0, .2, -1.4), 3.7, 1.15, .9, 0, 'GHsTsHG', 'H'); dach(k, (0, 1.1, -1.4), 3.7, 1.15, 1.15, .3, s=.42, gi=.5, tb=(1,)); zwerch(k, (0, 1.2, -.58), 1.15, .62, .6)
    with k.at((-1.7, 0, .1), PI / 2): haus10(k, (0, 0, 0), 1.5, .75, .75, 0, 'HTH', 'G'); dach(k, (0, .75, 0), 1.5, .75, .6, .2, s=.36, gi=0, tb=(1,))
    platz10(k, (.35, 0, .95), 2.1, 1.35); [mann10(k, (.35 + x, .05, .95 + q), r, 1.15) for x, q, r in ((-.65, -.2, .2), (0, .25, 0), (.65, -.15, -.2))]; ruestung(k, (1.1, .2, -.5), 0, 1.0); ruestung(k, (-.8, .2, -.5), 0, 1.0); stand_(k, (1.92, 0, .75), -PI / 2, 1.0, 'spear', 5, HOLZ); trommel(k, (-1.55, 0, 1.45), 1.15, .4); [dobei(k, *q, .44, .12) for q in (((-2.1, 2.1), (-.5, 2.1)), ((1.2, 2.1), (2.1, 2.1)))]; [nob(k, (x, 0, 2.02), 2.25, .42, 1.5, r) for x, r in ((-.45, -1), (1.15, 1))]; licht(k, (.42, .62, -.72)); licht(k, (-.42, .62, -.72)); k.mark('spots', (.35, .05, 1.0), PI)
def ziel10(k, p, r=.27, ry=0, rx=-.22, staender=True):
    """Strohscheibe mit Ringen in Spielerfarbe und Pfeilen"""
    with k.at(p, ry):
        staender and [k.rod(HOLZ, (g * .22, 0, .04), (g * .08, r * 2 + .38, -.14), .022, 4) for g in (1, -1)]; staender and k.rod(HOLZ, (0, 0, -.36), (0, r * 2 + .3, -.14), .022, 4)
        with k.at((0, r + .2, 0), 0, 1, rx): ori(k, [(math.sin(i / 10 * TAU) * r, math.cos(i / 10 * TAU) * r, -.05) for i in range(10)], STRAW2, (0, 0, -1)); rng(k, STRAW, (0, 0, -.07), r, .07, 10); [disc(k, c, (0, 0, .006 + i * .007), r * q, 10) for i, (c, q) in enumerate(((0xfaf3e2, .93), (T, .78), (0xfaf3e2, .52), (T, .3), (0x22201e, .12)))]; arrows(k, [(.11, .1)])
def schiess(k, rh, S, x=0., w=3.5, n=4, h=.95):
    """Scheibenhaus: langes Dach über einem Sandwall mit Scheiben"""
    z = -1.35; schuppen(k, (x, 0, z), w, 1.05, h, rh, S, (1,) if S is KAWA else (2,), n=3 if S is KAWA else 4, gi=.5 if S is KAWA else .4); k.add([(x - w / 2 + .12, 0, z + .62), (x + w / 2 - .12, 0, z + .62), (x + w / 2 - .12, .62, z - .3), (x - w / 2 + .12, .62, z - .3), (x - w / 2 + .12, 0, z - .3), (x + w / 2 - .12, 0, z - .3)], [(0, 1, 2, 3), (1, 5, 2), (4, 0, 3)], 0xd2bd88)
def bogenst(k, p, ry=0, n=3):
    """Ständer mit langen, unsymmetrischen Bögen und Köcher"""
    with k.at(p, ry):
        w = n * .2 + .1; [bx(k, HOLZ, (g * w / 2, 0, 0), (.05, .62, .16)) for g in (1, -1)]; bx(k, T, (0, .5, .02), (w, .07, .05))
        for i in range(n): x = -w / 2 + .17 + i * .2; k.tube(0x2f2722, [(x, .05, .1), (x, .32, .2), (x, .62, .17), (x, .95, .12), (x, 1.22, .0)], .014, 3); k.rod(0xf0e8d0, (x, .05, .1), (x, 1.22, .0), .006, 3)
        lat(k, [(.05, 0), (.065, .32)], T, 6, (w / 2 + .14, .02, .05), cap=DUN); [k.rod(CUT, (w / 2 + .14 + u, .3, .05), (w / 2 + .14 + u * 1.8, .55, .04), .01, 3) for u in (-.03, 0, .03)]
def n10_range_0(k):                                                     # Bogenplatz: Reetdach über dem Sandwall, vier Scheiben, lange Bögen
    boden(k); schiess(k, .75, REET); [ziel10(k, (-1.2 + i * .8, 0, -.42), .28, 0, -.3, False) for i in range(4)]; [ziel10(k, (x, 0, .55), .3, -x * .1) for x in (-1.45, 1.45)]
    [bx(k, TATA, (-1.05 + i * 1.05, 0, 1.5), (.75, .06, .42)) for i in range(3)]; [[qz(k, HOLZ, (-1.05 + i * 1.05, .064, 1.5 + g * .19), (.75, .035)) for g in (1, -1)] for i in range(3)]; bogenst(k, (-.5, 0, 1.95), 0, 3); bogenst(k, (.75, 0, 1.95), 0, 3); bzaun(k, (-2.1, -.6), (-2.1, 1.5), .4); bzaun(k, (2.1, 1.5), (2.1, -.6), .4); [nob(k, (g * 1.9, 0, 1.95), 1.95, .38, 1.3, -g) for g in (1, -1)]; tate(k, (1.75, 0, .95), -.4); k.mark('spots', (0, 0, 1.5), PI)
def n10_range_1(k):                                                     # Schützenhalle: Ziegeldächer, überdachter Stand, Scheibenwall, Mauer
    boden(k); schiess(k, .85, KAWA, .55, 3.0); [ziel10(k, (-.55 + i * .72, 0, -.42), .27, 0, -.3, False) for i in range(4)]; haus10(k, (-1.55, .1, -.75), 1.1, 1.5, .85, 0, 'GT', 'HGH'); bx(k, ISHI, (-1.55, 0, -.75), (1.25, .12, 1.65)); dach(k, (-1.55, .95, -.75), 1.5, 1.1, .85, .24, PI / 2, .36, .5, tb=(1,)); [ziel10(k, (x, 0, .35), .31, -x * .1) for x in (-.6, .55, 1.6)]
    steg10(k, (.2, 0, 1.45), 3.2, .55, .14, 0, 3, False); [qz(k, TATA, (-.85 + i * 1.05, .15, 1.45), (.8, .4)) for i in range(3)]; bogenst(k, (-.5, 0, 2.0), 0, 3); bogenst(k, (.8, 0, 2.0), 0, 3); dobei(k, (2.12, 1.7), (2.12, -.7), .5, .12); [nob(k, (g * 1.95, 0, 2.0), 2.15, .4, 1.45, -g) for g in (1, -1)]; pfahll(k, (-1.9, 0, 1.2), 1.0); kiefer(k, (-1.75, 0, .55), .8); k.mark('spots', (0, 0, 1.5), PI)
def stall10(k, p, w, n, S, rh, cs=(0x8a5a34, 0xe0d2bc, 0x4a3426, 0xb87a44), gi=0):
    """Stall: offene Boxen unter breitem Dach"""
    x, y, z = p; bx(k, HOLZ2, (x, 0, z - .2), (w, .95, .75)); boxen(k, (x, 0, z + .18), n, w - .1, .85, cs, HOLZ2, HOLZ); [bx(k, HOLZ, (x - w / 2 + w * i / n, 0, z + .62), (.1, .95, .1)) for i in range(n + 1)]; bx(k, HOLZ, (x, .86, z + .62), (w + .1, .11, .12)); o = dict(lift=.03, cur=-.1, dick=.13, rag=.35, gf=HOLZ2, gold=False) if S is REET else {}; dach(k, (x, .95, z), w, 1.3, rh, .22, S=S, gi=gi, tb=(2,) if S is REET else (1,), n=4 if S is REET else 3, **o)
def n10_stable_0(k):                                                    # Pferdestall mit Reetdach, Bambuskoppel
    boden(k); stall10(k, (0, 0, -1.4), 3.6, 4, REET, .95, (0x8a5a34, None, 0x4a3426, 0xb87a44)); R = 2.08; bzaun(k, (-R, -.45), (-R, 2.05), .5); bzaun(k, (-R, 2.05), (-.45, 2.05), .5); bzaun(k, (.55, 2.05), (R, 2.05), .5); bzaun(k, (R, 2.05), (R, -.45), .5); nag(k, (-1.0, 0, .75), 1.1, 0xa86a3c, 1.12); nag(k, (.45, 0, 1.2), -2.1, 0xe6dccb, 1.1); trough(k, (1.65, 0, .6), PI / 2, .95, HOLZ2); [hayb(k, (-1.65, y, z), PI / 2 + r) for y, z, r in ((0, 1.2, 0), (0, 1.55, .1), (.24, 1.38, -.1))]
    [nob(k, (g * 1.95, 0, 2.08), 1.95, .38, 1.3, -g) for g in (1, -1)]; k.mark('spots', (0, 0, .5), PI)
def n10_stable_1(k):                                                    # Reiterhof: Ziegelstall, Sattelkammer, Kirschbaum
    boden(k); stall10(k, (.65, 0, -1.4), 2.8, 3, KAWA, .85, (0xe0d2bc, 0x4a3426, 0xa86a3c)); haus10(k, (-1.5, .08, -1.3), 1.1, 1.3, 1.1, 0, 'GT', 'HG'); bx(k, ISHI, (-1.5, 0, -1.3), (1.25, .1, 1.45)); dach(k, (-1.5, 1.18, -1.3), 1.3, 1.1, .95, .26, PI / 2, .36, .5, tb=(1,)); R = 2.1; dobei(k, (-R, 2.1), (-.6, 2.1), .42, .12); dobei(k, (.6, 2.1), (R, 2.1), .42, .12); bzaun(k, (R, 1.95), (R, -.5), .5); bzaun(k, (-R, -.4), (-R, 1.95), .5)
    nag(k, (-.7, 0, .7), 1.1, 0xa86a3c, 1.12); nag(k, (.55, 0, 1.15), -2.1, 0xe6dccb, 1.1); nag(k, (.85, 0, .15), -1.2, 0x3a2c24, 1.1); trough(k, (1.65, 0, .85), PI / 2, .95, ISHI); kirsch(k, (-1.6, 0, 1.15), .8, False); [(k.box(HOLZ, (-1.35 + i * .36, 0, -.35), (.05, .42, .05), b=0)) for i in range(2)]; bx(k, HOLZ, (-1.17, .4, -.35), (.55, .06, .07)); bx(k, T, (-1.17, .45, -.35), (.4, .06, .28)); [nob(k, (g * .62, 0, 2.08), 2.2, .4, 1.45, g) for g in (1, -1)]; k.mark('spots', (0, 0, .5), PI)
def bude10(k, p, ry=0, w=1.15, art=0):
    """Marktstand: Bambuspfosten, Dach aus Tuchstreifen, Laternen, Ware"""
    with k.at(p, ry):
        [k.rod(BAMB, (g * w / 2, 0, z), (g * w / 2, h, z), .032, 4) for g in (1, -1) for z, h in ((-.32, 1.12), (.38, .92))]; m = 5
        for i in range(m):
            a, b = -w / 2 - .12 + (w + .24) * i / m, -w / 2 - .12 + (w + .24) * (i + 1) / m; t = i % 2 == 0; c = T if t else 0xf4eddc
            zwei(k, [(a, 1.16, -.42), (b, 1.16, -.42), (b, .92, .5), (a, .92, .5)], c); zwei(k, [(a, .92, .5), (b, .92, .5), (b, .8, .52), (a, .8, .52)], c)
        bx(k, HOLZ2, (0, 0, .12), (w - .05, .34, .4)); bx(k, HELL, (0, .34, .12), (w + .04, .04, .48)); qd(k, T, (0, .08, .325), (w * .7, .2)); licht(k, (w / 2 - .05, .58, .5), .75)
        if art == 0: [(k.add([(x - .05, .4, .3), (x + .05, .4, .3), (x + .02, .43, .1), (x + .07, .4, -.06), (x - .07, .4, -.06), (x - .02, .43, .1)], [(0, 1, 2, 5), (5, 2, 3, 4)], mix(0x9fb8c0, 0xe08a70, (i % 2) * .8))) for i, x in enumerate([-.42 + j * .165 for j in range(6)])]
        elif art == 1: [k.ball([0x7fae4a, 0xe8843a, 0xf4efe2][i % 3], (-.4 + (i % 5) * .2, .43, .03 + (i // 5) * .17), .075, 0) for i in range(10)]
        elif art == 2: [lat(k, [(.04, 0), (.085, .08), (.05, .17), (.06, .2)], [0x3f6f88, 0xf4efe2, 0x3f6f88], 6, (-.4 + i * .2, .38, .1 + (i % 2) * .1), cap=DUN) for i in range(5)]
        else: [k.cyl(c, (-.4 + i * .2, .44, -.02), .07, .3, 6, 1, (PI / 2, 0, 0), m=mt(c)) for i, c in enumerate((T, 0xf4eddc, 0x3f6f88, T, 0xe0b040))]
def n10_market_0(k):                                                    # Markt: drei Stände unter Tuchstreifen, Reisballen, Fässer
    boden(k); schuppen(k, (0, 0, -1.5), 3.0, 1.0, .95, .75, REET, (2,), n=4); tawara(k, (-.95, 0, -1.45), 3, 3); sake(k, (.1, 0, -1.4)); sake(k, (.42, 0, -1.5)); sake(k, (.26, .28, -1.45)); tawara(k, (1.05, 0, -1.45), 2, 3)
    bude10(k, (-1.4, 0, .15), .3, 1.1, 0); bude10(k, (1.4, 0, .15), -.3, 1.1, 1); bude10(k, (0, 0, 1.45), 0, 1.15, 2); [nob(k, (g * 1.95, 0, 1.95), 2.0, .4, 1.35, -g) for g in (1, -1)]; pfahll(k, (-.75, 0, .6), 1.05); karre(k, (1.35, 0, 1.45), .5, (0x7fae4a, 0xe8843a), HOLZ2, .85); k.mark('spots', (.1, 0, .9), PI)
def n10_market_1(k):                                                    # Markthalle: zweistöckiges Kaufhaus, Laternenreihen, Stände, Teich mit Brücke
    boden(k); bx(k, ISHI, (0, 0, -1.4), (3.8, .12, 1.4)); haus10(k, (0, .1, -1.45), 3.5, 1.2, .8, 0, 'BTsTB', 'W'); kranz(k, (0, .9, -1.45), 3.5, 1.2, 2.9, .85, .34, .3, 1, .6); haus10(k, (0, 1.14, -1.45), 2.9, .85, .55, 0, 'GSSG', None); dach(k, (0, 1.69, -1.45), 2.9, .85, .8, .26, s=.46, gi=0, tb=(1,), n=3)
    [licht(k, (-1.35 + i * .9, .5, -.6), 1.1, T if i % 3 else LACK) for i in range(4)]; bude10(k, (-1.45, 0, .35), .35, 1.05, 3); bude10(k, (1.45, 0, .35), -.35, 1.05, 0); bude10(k, (-1.15, 0, 1.6), .12, 1.05, 1); bude10(k, (1.15, 0, 1.6), -.12, 1.05, 2); teich(k, (0, 0, .75), .4, .42, True, PI / 2); [nob(k, (g * 2.05, 0, 2.0), 2.2, .4, 1.45, -g) for g in (1, -1)]; k.mark('spots', (.1, 0, 1.6), PI)
def quelle(k, p, rx, rz, n=10):
    """Heilquelle: Felsbecken mit leuchtendem Wasser und Dampf"""
    with k.at(p): O = [(math.cos(i / n * TAU) * rx, math.sin(i / n * TAU) * rz) for i in range(n)]; ori(k, [(x * .95, .13, z * .95) for x, z in O], 0x4fc7a8); [ori(k, [(x * .45 + a, .134, z * .36 + b) for x, z in O[::2]], 0x9fead0, m='g') for a, b in ((.1 * rx, .2 * rz),)]; [k.rock(mix(ISHI, ISHI2, k.R()), (x * 1.08, 0, z * 1.08), (k.R(.13, .18), k.R(.2, .3), k.R(.12, .16)), 7) for x, z in O]; k.mark('smoke', (0, .3, 0))
def lager(k, p, ry=0):
    """Krankenlager mit Decke in Spielerfarbe"""
    with k.at(p, ry): bx(k, HOLZ2, (0, 0, 0), (.44, .1, .9)); bx(k, 0xf7f2e6, (0, .1, 0), (.38, .07, .84)); bx(k, T, (0, .12, .14), (.41, .075, .54)); bx(k, 0xffffff, (0, .16, -.31), (.26, .07, .14))
def kraeuter(k, p, ry=0, w=1.1, h=.95, n=4, c=HOLZ):
    """Gestell mit trocknenden Kräuterbündeln"""
    with k.at(p, ry): [k.rod(c, (g * w / 2, 0, 0), (g * w / 2, h + .06, 0), .028, 4) for g in (1, -1)]; k.rod(c, (-w / 2 - .06, h, 0), (w / 2 + .06, h, 0), .022, 4); [(lat(k, [(.035, 0), (.1, .3)], [0x6f9a48, 0x8a9a4a, 0x4f8a50][i % 3], 5, (-w / 2 + w * (i + .5) / n, h - .02, 0), rx=PI, cap=[0xe8e4f4, 0xb06ad0, 0xf6d23c, 0xf2a8c4][i % 4])) for i in range(n)]; [bx(k, T, (-w / 2 + w * (i + .5) / n, h - .14, 0), (.1, .05, .1)) for i in range(n)]
def wandschirm(k, p, ry=0, n=4, h=.75, w=.34):
    """Gefalteter Wandschirm mit Hügelbild, Rahmen in Spielerfarbe"""
    with k.at(p, ry):
        for i in range(n):
            a = .45 if i % 2 else -.45
            with k.at(((i - (n - 1) / 2) * w * .9, 0, 0), a): bx(k, T, (0, .03, 0), (w, h, .03)); qd(k, 0xf2e2b0, (0, .07, .017), (w * .86, h - .08)); k.add([(-w * .43, .07, .02), (w * .43, .07, .02), (w * .43, .07 + h * (.35 + .12 * (i % 3)), .02), (-w * .43, .07 + h * (.35 + .12 * ((i + 2) % 3)), .02)], [(0, 1, 2, 3)], 0x7fa08c); disc(k, 0xe8843a, (0, h * .78, .021), .05, 6) if i == 1 else None
def n10_temple_0(k):                                                    # Haus der Heilung: Reetpavillon über der Quelle, Kräuterbeete, Lager
    boden(k); bx(k, ISHI, (0, 0, -1.2), (2.7, .16, 1.75)); haus10(k, (0, .14, -1.5), 2.4, 1.0, .85, 0, 'SsTsS', 'sH'); steg10(k, (0, .1, -.72), 2.5, .6, .16, 0, 3, False); [bx(k, HOLZ, (x, .2, -.5), (.09, .8, .09)) for x in (-1.15, -.4, .4, 1.15)]; dach(k, (0, .99, -1.2), 2.4, 1.6, 1.35, .28, s=.42, gi=None, lift=.05, cur=-.1, S=REET, tb=(2,), n=4, dick=.15, rag=.35, gold=False)
    quelle(k, (0, 0, .75), .62, .5); [lager(k, (g * 1.75, 0, .15), g * .12) for g in (1, -1)]; kraeuter(k, (-1.45, 0, 1.15), .3, 1.0); [beet(k, (x, 0, 1.75), w, .48, 5, 0, (0xe8e4f4, 0x7fae4a, 0xb06ad0, 0xf6d23c), ISHI2) for x, w in ((1.1, 1.1), (-.85, .9))]; jug(k, (1.2, 0, .95), 1.1, 0x3f6f88); jug(k, (1.42, 0, .8), .95, 0x8a5a3a); [nob(k, (g * 1.95, 0, 2.0), 1.95, .38, 1.3, -g) for g in (1, -1)]; bambus(k, (1.95, 0, -.9), 4, 1.2); k.mark('spots', (0, 0, 1.45), PI)
def n10_temple_1(k):                                                    # Heilbad: zweistufiges Badehaus, dampfende Becken, Wandschirme, Kirschbaum
    boden(k); sockel(k, (0, 0, -1.15), 3.3, 1.9, .24, .04, 1, .5, (0, 1, 3)); haus10(k, (0, .24, -1.25), 2.7, 1.35, .9, 0, 'SsTsS', 'sS'); kranz(k, (0, 1.14, -1.25), 2.7, 1.35, 1.5, .95, .5, .32, 2, .4, tb=(1,)); haus10(k, (0, 1.52, -1.25), 1.5, .95, .55, 0, 'SSS', 'SS'); dach(k, (0, 2.07, -1.25), 1.5, .95, .85, .32, s=.36, gi=.4, tb=(1,)); treppe(k, (0, 0, .1), .9, 2, .24, .32)
    quelle(k, (-.75, 0, .95), .62, .45); quelle(k, (.75, 0, .75), .5, .4, 9); wandschirm(k, (1.6, 0, .0), -.35, 4); lager(k, (1.7, 0, .75), -.15); lager(k, (-1.8, 0, .1), .12); kraeuter(k, (-1.7, 0, 1.35), .9, .9, .9, 3); [beet(k, (x, 0, 1.8), w, .42, 5, 0, (0xe8e4f4, 0x7fae4a, 0xb06ad0, 0xf6d23c), ISHI2) for x, w in ((1.05, 1.05), (-.75, .9))]; kirsch(k, (1.85, 0, 1.5), .75, False); toro(k, (0, 0, 1.45), .9); [nob(k, (g * 1.95, 0, 2.02), 2.15, .4, 1.4, -g) for g in (1, -1)]; k.mark('spots', (0, 0, 1.5), PI)
# ---------- Samurai: Werkstätten, Türme, Lager
def rad10(k, p, r=.2, rz=0):
    """Scheibenrad in der x-Achse"""
    with k.at(p): k.cyl(HOLZ2, (-.04, r, 0), r, .08, 9, 1, (0, 0, -PI / 2)); [ori(k, [(g * .045, r + math.cos(a) * r * .34, math.sin(a) * r * .34) for a in (0, 1.57, 3.14, 4.71)], IRON, (g, 0, 0)) for g in (1, -1)]
def n10_siege_0(k):                                                     # Belagerungshof: Dachwerk, Rammwagen unter Schilddach, fahrbarer Ausguck mit Stoffwänden
    boden(k); schuppen(k, (-.55, 0, -1.45), 2.9, 1.05, 1.0, .75, KAWA, (1,), n=3); logs_(k, (-1.2, 0, -1.45), 3, 3, 1.2, .1); planks_(k, (.35, 0, -1.4), 4, .5, 1.0); bx(k, HOLZ2, (-.4, .02, -.95), (.9, .42, .3))
    with k.at((-.95, 0, .85), .25):                                     # Rammwagen
        bx(k, HOLZ, (0, .2, 0), (.95, .1, 1.5)); [rad10(k, (g * .5, 0, z), .21) for g in (1, -1) for z in (-.5, .5)]; [bx(k, HOLZ, (g * .4, .28, z), (.08, .5, .08)) for g in (1, -1) for z in (-.62, .62)]; dach(k, (0, .78, 0), 1.5, .85, .42, .12, PI / 2, .34, 0, tb=(1,), S=ROTZ | dict(c=HOLZ2, c2=HOLZ2, s=HOLZ), n=2, gold=False, first=False); bx(k, HOLZ, (0, 1.17, 0), (.1, .08, 1.75)); k.rod(BARK, (0, .52, -.6), (0, .52, 1.0), .1, 7); k.cyl(IRON, (0, .52, .95), .125, .16, 7, .8, (PI / 2, 0, 0)); [k.rod(ROPE, (0, .5, z), (0, .85, z), .018, 3) for z in (-.35, .45)]
    with k.at((1.1, 0, .1)):                                            # Ausguckgerüst
        w = .5; [k.beam(HOLZ, (a * w, .2, b * w), (a * w * .72, 2.35, b * w * .72), .09, .09, 0) for a in (1, -1) for b in (1, -1)]; bx(k, HOLZ, (0, .16, 0), (1.15, .1, 1.15)); [rad10(k, (g * .62, 0, z), .2) for g in (1, -1) for z in (-.42, .42)]
        for y in (.75, 1.3): q = w * (1 - .28 * (y - .2) / 2.15); [bx(k, HOLZ2, (0, y, b * q), (2 * q, .06, .05)) for b in (1, -1)]; [bx(k, HOLZ2, (a * q, y, 0), (.05, .06, 2 * q)) for a in (1, -1)]
        for i in range(4):
            with k.at((0, 0, 0), i * PI / 2): k.beam(HOLZ2, (-.46, .3, .485), (.42, 1.28, .435), .05, .04, 0)
        bx(k, HOLZ2, (0, 1.62, 0), (.98, .06, .98))
        for i in range(4):
            with k.at((0, 0, 0), i * PI / 2): qd(k, T, (0, 1.68, .485), (.96, .36)); ori(k, [(-.48, 1.68, .47), (.48, 1.68, .47), (.48, 2.04, .47), (-.48, 2.04, .47)], HOLZ2, (0, 0, -1)); wappen(k, (0, 1.86, .49), .11); bx(k, HOLZ, (0, 2.03, .48), (1.02, .05, .05))
        dach(k, (0, 2.35, 0), .75, .75, .4, .2, s=.4, gi=None, tb=(1,), n=2, lift=.06); ladder(k, (0, 0, .95), (0, 1.66, .52), .24)
    shot(k, (.35, 0, 1.75), 3, .1, ISHI); tate(k, (1.55, 0, 1.6), -.3); tate(k, (1.05, 0, 1.8), -.1); saw2(k, (-1.95, .02, -.4), .5); chip(k, -.6, .5, -.6, .4, 9); [nob(k, (-1.95, 0, 1.95), 2.1, .4, 1.4, 1), nob(k, (1.98, 0, 1.0), 2.1, .4, 1.4, -1)]; k.mark('spots', (.3, 0, 1.6), PI)
def n10_tower_0(k):                                                     # Wachturm: Steinfuß, offene Plattform, Reetdach
    boden(k, 2.85, 2.85, ERD10, 13, 4); h = 1.65; z = -.1; sockel(k, (0, 0, z), 1.55, 1.55, .62, .12, 2, .42); [k.beam(HOLZ, (a * .56, .55, z + b * .56), (a * .46, h, z + b * .46), .12, .12, 0) for a in (1, -1) for b in (1, -1)]
    for i in range(4):
        with k.at((0, 0, z), i * PI / 2): bx(k, HOLZ2, (0, 1.05, .5), (1.0, .07, .06)); k.beam(HOLZ2, (-.5, .66, .54), (.46, 1.5, .48), .06, .05, 0); bx(k, HOLZ, (0, h + .26, .6), (1.28, .05, .05)); [bx(k, HOLZ, (x, h, .6), (.05, .28, .05)) for x in (-.3, .3)]; zwei(k, [(-.58, h + .02, .615), (.58, h + .02, .615), (.58, h + .22, .615), (-.58, h + .22, .615)])
    bx(k, HOLZ2, (0, h - .07, z), (1.32, .07, 1.32)); [bx(k, HOLZ, (a * .58, h, z + b * .58), (.09, .95, .09)) for a in (1, -1) for b in (1, -1)]; dach(k, (0, h + .92, z), 1.2, 1.2, .95, .26, s=.42, gi=None, S=REET, tb=(2,), n=4, lift=.03, cur=-.1, dick=.13, rag=.35, gold=False); ladder(k, (0, .0, 1.1), (0, h + .05, .62), .26)
    nob(k, (-1.22, 0, 1.15), 1.9, .36, 1.2, 1); feuer10(k, (1.15, 0, 1.0), .95); tawara(k, (-1.1, 0, .15), 2, 2, PI / 2, .3, .085); tate(k, (1.1, 0, .2), -.9); k.mark('spots', (0, h, 0), 0)
def n10_tower_1(k):                                                     # Burgturm: geschweifter Steinsockel, Putzgeschoss, Plattform unter Ziegeldach
    boden(k, 2.85, 2.85, ERD10, 13, 3); h = 2.45; z = -.1; sockel(k, (0, 0, z), 2.1, 2.1, 1.1, .16, 4, .46, st=2, top=False); haus10(k, (0, 1.08, z), 1.3, 1.3, .85, 0, 'GG', 'G', None); kranz(k, (0, 1.93, z), 1.3, 1.3, 1.1, 1.1, .3, .3, 1, .5, tb=(0,)); bx(k, HOLZ, (0, h - .28, z), (1.12, .28, 1.12)); bx(k, HOLZ2, (0, h - .05, z), (1.4, .06, 1.4))
    for i in range(4):
        with k.at((0, 0, z), i * PI / 2): bx(k, LACK, (0, h + .25, .64), (1.36, .05, .05)); [bx(k, LACK, (x, h, .64), (.05, .28, .05)) for x in (-.64, -.2, .2)]
    [bx(k, HOLZ, (a * .5, h, z + b * .5), (.09, .88, .09)) for a in (1, -1) for b in (1, -1)]; [noren(k, (0, h + .48, z + g * .52), .9, .3, 3, 0 if g > 0 else PI) for g in (1,)]; dach(k, (0, h + .86, z), 1.08, 1.08, .8, .34, s=.5, gi=None, tb=(1,), n=3, lift=.15)
    treppe(k, (0, 0, 1.28), .5, 3, .45, .4); qd(k, HOLZ2, (0, .42, .87), (.42, .6)); [nob(k, (g * 1.2, 0, 1.15), 2.0, .36, 1.25, -g) for g in (1, -1)]; k.mark('spots', (0, h, 0), 0)
def n10_arms_0(k):                                                      # Schwertschmiede: Esse unter Reetdach, Klingen, Rüstung
    boden(k, 2.88, 2.88, ERD10, 13, 3); schuppen(k, (-.2, 0, -.75), 1.9, 1.1, 1.0, .85, REET, (2,), n=4); bx(k, ISHI, (.35, 0, -.8), (.75, .4, .6)); bx(k, DUN, (.35, .38, -.75), (.5, .06, .4)); k.ball(EMBER, (.35, .42, -.75), .16, 0, .2, (1.3, .6, 1), m='g'); bx(k, ISHI2, (.35, .4, -1.15), (.75, .55, .28)); bx(k, ISHI2, (.35, .9, -1.15), (.42, 1.2, .3)); bx(k, ISHI, (.35, 2.1, -1.15), (.52, .1, .4)); k.mark('smoke', (.35, 2.25, -1.15)); k.mark('fire', (.35, .46, -.7)); bx(k, HOLZ2, (-.3, .1, -.85), (.4, .34, .6))
    anvil(k, (.35, 0, .2), .3); bx(k, HOLZ, (.95, 0, .25), (.3, .24, .75)); qz(k, 0x3f7f95, (.95, .245, .25), (.22, .66)); katanas(k, (-.75, 0, .35), .15, 3, .75); ruestung(k, (.85, 0, 1.0), -.25, 1.1); bx(k, HOLZ2, (-.15, .02, 1.08), (.7, .28, .28)); [helm10(k, (-.15 + g * .18, .34, 1.08), .85, g > 0) for g in (1, -1)]; nob(k, (-1.25, 0, 1.15), 1.95, .38, 1.25, 1); [k.ball(DUN, (.75 + k.R(-.1, .1), .05, -.2 + k.R(-.1, .1)), .06, 0) for _ in range(5)]; k.mark('spots', (.1, 0, .5), .4)
def rolle(k, p, ry=0, w=.5, h=.85, art=0):
    """Hängerolle mit Landschaftsbild"""
    with k.at(p, ry): bx(k, T, (0, 0, 0), (w, h, .02)); qd(k, 0xf6efdc, (0, h * .14, .013), (w * .78, h * .72)); k.add([(-w * .39, h * .14, .016), (w * .39, h * .14, .016), (w * .39, h * .3, .016), (w * .12, h * .58, .016), (-w * .1, h * .36, .016), (-w * .24, h * .48, .016), (-w * .39, h * .3, .016)], [tuple(range(7))], 0x6f8fa0); k.add([(w * .12, h * .58, .019), (w * .03, h * .485, .019), (w * .12, h * .46, .019), (w * .2, h * .49, .019)], [(0, 1, 2, 3)], 0xffffff); disc(k, 0xe0603c, (-w * .2, h * .7, .018), w * .1, 7); [k.rod(HOLZ, (-w / 2 - .05, y, 0), (w / 2 + .05, y, 0), .025, 5) for y in (0, h)]
def n10_know_0(k):                                                      # Schreibhaus: großes rundes Fenster, Bildrollen, Schreibpult, Steingarten
    boden(k, 2.88, 2.88, ERD10, 13, 3); bx(k, ISHI, (-.1, 0, -.6), (2.3, .14, 1.5)); haus10(k, (-.1, .12, -.65), 2.0, 1.2, .95, 0, None, 'W', None); z = -.04
    [bx(k, HOLZ, (-.1 + x, .14, z), (.08, .85, .07)) for x in (-.98, .1, .98)]; bx(k, HOLZ, (-.1, .78, z), (2.05, .09, .08)); disc(k, HOLZ, (-.55, .5, -.04), .33, 14); disc(k, GL, (-.55, .5, -.025), .28, 14, 'g'); [qd(k, HOLZ, (-.55 + x, .5 - l, -.018), (.022, 2 * l)) for x, l in ((-.12, .24), (0, .27), (.12, .24))]; [qd(k, HOLZ, (-.55, y, -.016), (.5, .022)) for y in (.4, .6)]
    with k.at((.45, .12, -.04)): feld(k, 'T', 0, .06, .6, .68)
    dach(k, (-.1, 1.07, -.65), 2.0, 1.2, 1.05, .3, s=.44, gi=.5, tb=(1,)); [k.rod(HOLZ, (x, 0, .72), (x, 1.12, .72), .03, 4) for x in (.42, 1.28)]; k.rod(HOLZ, (.36, 1.1, .72), (1.34, 1.1, .72), .025, 4); rolle(k, (.85, .18, .74), 0, .6, .88)
    bx(k, TATA, (.05, 0, 1.0), (.7, .05, .6)); bx(k, HOLZ2, (.05, .2, 1.02), (.5, .04, .28)); [bx(k, HOLZ2, (.05 + g * .22, .04, 1.02), (.04, .17, .26)) for g in (1, -1)]; bx(k, 0xfaf6ea, (.02, .24, 1.02), (.3, .012, .2)); bx(k, DUN, (.23, .24, .98), (.07, .03, .1)); garten(k, (-.85, 0, .85), .8, .7, 0, 2); nob(k, (-1.28, 0, .25), 1.9, .34, 1.15, 1); toro(k, (1.15, 0, .2), .8); k.mark('spots', (0, 0, .95), PI)
def n10_castle_0(k):                                                    # Burg: Hauptturm auf hohem Steinsockel, vier Ecktürme, Wehrmauern, Tor
    gnd(k, 5.9, 5.9, ERD10, 18, 3, 2, ISHI); z = -.95; y = 1.35; sockel(k, (0, 0, z), 3.5, 3.1, y, .2, 4, .6, (0, 1, 3), False, 2)
    haus10(k, (0, y, z), 2.35, 1.95, .72, 0, 'GWSWG', 'GG'); kranz(k, (0, y + .72, z), 2.35, 1.95, 1.75, 1.4, .46, .32, 2, .4, tb=(1,)); zwerch(k, (0, y + .74, z + 1.24), 1.15, .66, .75)
    haus10(k, (0, y + 1.1, z), 1.75, 1.4, .66, 0, 'GSG', 'G'); kranz(k, (0, y + 1.76, z), 1.75, 1.4, 1.2, .95, .4, .3, 2, .38, tb=(1,)); karahafu(k, (0, y + 1.82, z + .84), .95, .34, .5)
    haus10(k, (0, y + 2.1, z), 1.2, .95, .6, 0, 'SS', 'S'); dach(k, (0, y + 2.7, z), 1.2, .95, .95, .36, s=.34, gi=.35, tb=(1,), lift=.17); [shachi(k, (g * .68, y + 3.7, z), 1.1, g) for g in (1, -1)]; R = 2.45
    for a in (1, -1):
        for b in (1, -1): sockel(k, (a * R, 0, b * R), 1.2, 1.2, .95, .13, 2, .5, top=False); yagura(k, (a * R, .93, b * R), .88, .6, .55, code='G', c=PUTZ) if b > 0 else yagura(k, (a * R, .93, b * R), .88, .6, .55, code='W')
    def mauer(a, b, st=True):
        L = math.dist(a, b)
        with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])): tier(k, (0, 0, 0), L, .5, .7, .08, ISHI, ISHI2, 2, .55, False, sides=(0, 2) if st else (0,)); bx(k, PUTZ, (0, .68, 0), (L, .36, .18)); pl(k, T, (0, .78, 0), (L, .12, .1)); n = max(2, round(L / .5)); [qd(k, DUN, (-L / 2 + L * (i + .5) / n, .92, .096), (.07, .09)) for i in range(n)]; kappe(k, L, .98, .4, .17)
    mauer((-R + .5, R), (-.72, R)); mauer((.72, R), (R - .5, R)); mauer((R, R - .5), (R, -R + .5), False); mauer((-R, -R + .5), (-R, R - .5), False); mauer((R - .5, -R), (-R + .5, -R), False)
    tor10(k, (0, 0, R), 1.25, 1.3); torii(k, (0, 0, R + .42), 1.45, 1.75); treppe(k, (0, 0, 1.75), .95, 6, y, 1.15, 0, ISHI2, ISHI); [nob(k, (g * .95, 0, 1.95), 2.6, .42, 1.6, g) for g in (1, -1)]; [feuer10(k, (g * 1.5, 0, 1.5), 1.1) for g in (1, -1)]; k.mark('spots', (0, 0, 2.95), PI)
def n10_store_0(k):                                                     # Speicherhof: zwei weiße Lagerhäuser, Reisballen, Fässer, Karren
    boden(k, 4.4, 2.88, ERD10, 13, 4); kura(k, (-1.15, 0, -.5), 1.5, 1.2, 1.0, .75, s=.5, seite='W'); kura(k, (.6, 0, -.65), 1.25, 1.05, .85, .65, s=.5, seite='W'); tawara(k, (1.75, 0, -.5), 3, 3, 0, .55, .13); tawara(k, (-1.0, 0, .75), 2, 2, PI / 2, .45, .12); [sake(k, p, 1.25) for p in ((.75, 0, .6), (1.13, 0, .72))]; nob(k, (2.05, 0, 1.2), 1.95, .38, 1.3, -1); nob(k, (-2.08, 0, 1.2), 1.95, .38, 1.3, 1); k.mark('spots', (.2, 0, .9), PI)
def n10_wood_0(k):                                                      # Sägeplatz: schräg aufgebockter Stamm mit Rahmensäge, Bambusbündel, Bretter
    boden(k, 4.4, 2.88, ERD10, 13, 4); schuppen(k, (-1.0, 0, -.8), 2.0, .95, .95, .75, REET, (2,), n=4); planks_(k, (-1.35, 0, -.8), 6, .5, .95); planks_(k, (-.5, 0, -.8), 4, .5, .8); logs_(k, (1.15, 0, -.95), 3, 4, 1.5, .115)
    k.cyl(BARK, (-.35, .1, .55), .15, 1.75, 8, .9, (0, 0, -1.2)); k.cyl(CUT, (-.35 + 1.75 * math.sin(1.2), .1 + 1.75 * math.cos(1.2), .55), .136, .012, 8, 1, (0, 0, -1.2)); [k.beam(HOLZ, (.95, 0, .55 + g * .28), (.95, .82, .55 - g * .1), .07, .07, 0) for g in (1, -1)]; saw2(k, (.35, .12, .55), 0, 1.0, .42); chip(k, -.6, 1.0, .2, 1.1, 12); bx(k, T, (.95, .5, .55), (.12, .07, .42))
    [k.rod(mix(BAMB, 0x9ab04e, k.R()), (1.75 + (i % 3) * .1, .06 + (i // 3) * .1, 1.15), (1.75 + (i % 3) * .1, .06 + (i // 3) * .1, -.25), .05, 5) for i in range(6)]; [bx(k, T, (1.85, .0, z), (.36, .24, .05)) for z in (.1, .8)]; stp(k, (-1.75, 0, .7), 3, 3, .5, .08, PI / 2); nob(k, (-2.08, 0, 1.2), 1.95, .38, 1.3, 1); k.cyl(BARK, (-.9, 0, 1.1), .15, .26, 7, .95); k.cyl(CUT, (-.9, .26, 1.1), .14, .012, 7); k.rod(HOLZ2, (-.9, .28, 1.1), (-.62, .55, 1.1), .02, 4); bx(k, STEEL, (-.88, .27, 1.1), (.05, .12, .09)); k.mark('spots', (0, 0, 1.0), PI)
def n10_stone_0(k):                                                     # Steinmetzhof: Felswand, Dreibock mit Quader, Steinlaternen, Zugschlitten
    boden(k, 4.4, 2.88, ERD10, 13, 4); [k.rock(mix(ISHI, 0x6c7075, k.R(0, .6)), (x, 0, z), (a, h, b), 10) for x, z, a, h, b in ((-1.6, -.9, .55, 1.25, .42), (-.95, -1.05, .5, .95, .34), (-1.95, -.35, .3, .7, .35), (-1.25, -.45, .26, .4, .24))]; kiefer(k, (-1.25, 1.0, -1.0), .5)
    with k.at((.2, 0, -.35)): [k.rod(HOLZ, a, (0, 1.85, 0), .05, 5) for a in ((-.65, 0, .45), (.65, 0, .45), (0, 0, -.75))]; k.cyl(T, (0, 1.6, 0), .12, .2, 6, m='t'); k.rod(ROPE, (0, 1.75, 0), (0, .95, 0), .018, 3); bx(k, ISHI2, (0, .5, 0), (.5, .36, .42)); [bx(k, ROPE, (x, .49, 0), (.03, .39, .44)) for x in (-.12, .12)]
    with k.at((-.55, 0, .95), .2): [k.beam(HOLZ, (x, .08, -.22), (x, .08, .22), .1, .1, 0) for x in (-.35, 0, .35)]; [k.beam(HOLZ2, (-.6, .16, g * .18), (.6, .16, g * .18), .08, .08, 0) for g in (1, -1)]; bx(k, ISHI2, (0, .2, 0), (.75, .38, .46)); bx(k, T, (.1, .2, 0), (.1, .395, .475)); k.tube(ROPE, [(.6, .16, 0), (.9, .04, .05), (1.2, .04, -.05)], .016, 3)
    schuppen(k, (1.5, 0, -.75), 1.15, .9, .9, .6, KAWA, (1,), n=2); [bx(k, mix(ISHI, ISHI2, k.R()), (1.25 + (i % 2) * .5, (i // 2) * .26, -.75), (.46, .25, .42)) for i in range(4)]; toro(k, (1.15, 0, .4), 1.15); toro(k, (1.65, 0, .55), .95); bx(k, ISHI2, (1.6, 0, 1.05), (.34, .3, .34)); lat(k, [(.12, .3), (.1, .38), (.05, .4), (.05, .55)], ISHI2, 6, (1.6, 0, 1.05)); [k.rock(ISHI2, (k.R(.3, 1.1), 0, k.R(.85, 1.2)), k.R(.04, .08), 5) for _ in range(6)]; nob(k, (2.08, 0, 1.2), 1.95, .38, 1.3, -1); nob(k, (-2.08, 0, 1.2), 1.95, .38, 1.3, 1); k.mark('spots', (-.4, 0, .5), PI)
def segel(k, p, w, h, ry=0, n=5, c2=0xf4eddc, y=.35, bauch=.14):
    """Rahsegel aus senkrechten Bahnen"""
    with k.at(p, ry): k.rod(HOLZ, (0, 0, 0), (0, y + h + .15, 0), .035, 5, .8); [k.rod(HOLZ2, (-w / 2 - .05, yy, .03), (w / 2 + .05, yy, .03), .02, 4) for yy in (y, y + h)]; [zwei(k, [(x0, y, .05), (x1, y, .05), (x1, y + h * .5, .05 + bauch), (x0, y + h * .5, .05 + bauch)], c) or zwei(k, [(x0, y + h * .5, .05 + bauch), (x1, y + h * .5, .05 + bauch), (x1, y + h, .05), (x0, y + h, .05)], c) for i in range(n) for x0, x1, c in ((-w / 2 + w * i / n, -w / 2 + w * (i + 1) / n, T if i % 2 == 0 else c2),)]; wappen(k, (0, y + h * .62, .07 + bauch), w * .16)
def n10_harbor_0(k):                                                    # Werft: weißes Lagerhaus, Boot unter gestreiftem Segel, Netze, Laternen
    k.cull = False; k.ao = .9; k.aos = .62
    with k.at((0, 0, -1.5)): gnd(k, 4.42, 2.95, ERD10, 15, 3, 2, ISHI)
    k.cull = False; quay(k, -2.22, .45, -.6, .62, .22, ISHI, ISHI2); quay(k, 1.5, 2.22, -.6, .62, .22, ISHI, ISHI2); jetty(k, -2.2, -1.42, .62, 3.0, 1, poles=2); jetty(k, 1.54, 2.2, .62, 3.0, 1, poles=2); kura(k, (-1.05, 0, -1.85), 2.1, 1.15, .9, .75, tuer=False, s=.55, seite='W')
    with k.at((-1.05, .12, -1.27)): pl(k, HOLZ, (0, 0, 0), (.6, .66, .05)); feld(k, 'T', 0, .0, .52, .62)
    slipway(k, 1.05, -2.6, .95, .95, True, 0); boat(k, (-.75, -.42, 1.85), .85, .3, .28, PI / 2, HELL, 6, .45); segel(k, (-.75, -.25, 1.75), .85, .8, .25, 5); towercrane(k, (-.35, .2, .0), 1.4, .95, 0, 0, 'sack'); fishbox(k, (-1.8, .22, .25), .15, .4); sake(k, (1.85, .22, .05), 1.1)
    [pfahll(k, (x, .22, 2.8), .9, r) for x, r in ((-1.62, -1), (1.72, 1))]; [nob(k, (x, 0, -.8), 2.1, .4, 1.35, r) for x, r in ((-2.08, 1), (2.06, -1))]; k.mark('spots', (-.6, .22, -.2), 0)
# ---------- Samurai: Mauern und Tor
def spitze10(k, w, y, h, c=T):
    """Ziegelhaube des Pfostens in Spielerfarbe"""
    for i in range(4):
        with k.at((0, 0, 0), i * PI / 2): k.add([(-w / 2, y, w / 2), (w / 2, y, w / 2), (.08, y + h * .55, .08), (-.08, y + h * .55, .08), (0, y + h, 0)], [(0, 1, 2, 3), (3, 2, 4)], c, mt(c)); k.add([(-w / 2, y - .05, w / 2), (w / 2, y - .05, w / 2), (w / 2, y, w / 2), (-w / 2, y, w / 2)], [(0, 1, 2, 3)], KAWA['s'])
    k.add([(-w / 2, y - .05, -w / 2), (w / 2, y - .05, -w / 2), (w / 2, y - .05, w / 2), (-w / 2, y - .05, w / 2)], [(0, 1, 2, 3)], KAWA['u']); k.ball(GOLD, (0, y + h + .01, 0), .04, 0)
def n10_walls_c(k): k.ao = .6; tier(k, (0, 0, 0), .64, .64, .56, .07, ISHI, ISHI2, 2, .34, False); bx(k, PUTZ, (0, .54, 0), (.48, .44, .48)); [bx(k, HOLZ, (a * .22, .54, b * .22), (.08, .44, .08)) for a in (1, -1) for b in (1, -1)]; spitze10(k, .72, .97, .31)
def mauer10(k, x0=0., w=.75):
    """Mauerstück ab x0: Steinsockel, Putz mit Band in Spielerfarbe, Schießscharten, Ziegelkappe"""
    with k.at((x0 + w / 2, 0, 0)):
        for g in (0, PI):
            with k.at((0, 0, 0), g): courses(k, ((-w / 2, 0, .27), (w / 2, 0, .27), (w / 2, .46, .18), (-w / 2, .46, .18)), 2, .36, ISHI, ISHI2, .01, .02); k.add([(-w / 2, .46, .18), (w / 2, .46, .18), (w / 2, .46, 0), (-w / 2, .46, 0)], [(0, 1, 2, 3)], ISHI2); qd(k, PUTZ, (0, .44, .13), (w, .38)); qd(k, T, (0, .5, .137), (w, .13)); qd(k, DUN, (-w * .2, .68, .137), (.08, .08)); k.add([(w * .12, .67, .137), (w * .28, .67, .137), (w * .2, .77, .137)], [(0, 1, 2)], DUN); [ori(k, [(-w / 2, 0, e * q) for q in (0, .26)] + [(-w / 2, .46, e * .17), (-w / 2, .46, 0)], tint(ISHI, .8), (-1, 0, 0)) or ori(k, [(-w / 2, .46, 0), (-w / 2, .46, e * .13), (-w / 2, .86, e * .13), (-w / 2, .96, 0)], PUTZ, (-1, 0, 0)) for e in (1, -1)]
            with k.at((0, 0, 0), 0): s = 1 if g else -1; n = 4; [k.add([(-w / 2 + w * i / n, .79, s * .27), (-w / 2 + w * (i + 1) / n, .79, s * .27), (-w / 2 + w * (i + 1) / n, .99, 0), (-w / 2 + w * i / n, .99, 0)], [(0, 1, 2, 3)[::s]], mix(KAWA['c'], KAWA['c2'], (i % 2) * .8)) for i in range(n)]; ori(k, [(-w / 2, .75, s * .27), (w / 2, .75, s * .27), (w / 2, .79, s * .27), (-w / 2, .79, s * .27)], KAWA['s'], (0, 0, s)); ori(k, [(-w / 2, .75, s * .27), (w / 2, .75, s * .27), (w / 2, .8, 0), (-w / 2, .8, 0)], KAWA['u'], (0, -1, 0))
        bx(k, KAWA['g'], (0, .97, 0), (w, .07, .1))
def n10_walls_a(k): k.ao = .6; mauer10(k)
def n10_gates(k):                                                       # Tor: zwei Türme auf Steinsockeln, dazwischen der geschwungene rote Doppelbalken
    gnd(k, 4.4, 1.4, ERD10, 11, 2, 2, ISHI); k.ao = .9
    for s in (1, -1):
        with k.at((s * 1.955, 0, 0)): mauer10(k, -.295, .59)
        with k.at((s * 1.22, 0, 0)): tier(k, (0, 0, 0), .92, 1.42, 1.15, .06, ISHI, ISHI2, 3, .46, False); haus10(k, (0, 1.13, 0), .76, 1.2, .85, 0, 'G', 'W', None); dach(k, (0, 1.98, 0), 1.2, .76, .78, .17, PI / 2, .4, .4, tb=(1,), n=3, lift=.1)
    for s in (1, -1):
        with k.at((s * 1.22, 0, 0)): [hangbahn(k, (0, .62, g * .735), .44, 1.05, 0 if g > 0 else PI) for g in (1, -1)]; nob(k, (0, 2.62, 0), 1.1, .3, .6, -s, 0, False)
    for z in (1, -1): [k.cyl(LACK, (g * .83, 0, z * .42), .085, 1.95, 7, .92) for g in (1, -1)]; [k.cyl(DUN, (g * .83, 0, z * .42), .105, .2, 7, .95) for g in (1, -1)]; bx(k, LACK, (0, 1.32, z * .42), (1.75, .13, .12)); X = [-1.0, -.55, 0, .55, 1.0]; Y = [.13, .03, 0, .03, .13]; [(k.beam(LACK, (X[i], 1.9 + Y[i], z * .42), (X[i + 1], 1.9 + Y[i + 1], z * .42), .13, .12, 0), k.beam(DUN, (X[i], 2.0 + Y[i], z * .42), (X[i + 1], 2.0 + Y[i + 1], z * .42), .09, .24, 0)) for i in range(4)]; wappen(k, (0, 1.66, z * .48), .17, 0 if z > 0 else PI); [licht(k, (x, 1.04, z * .52), .95) for x in (-.5, .5)]; zwei(k, [(-.74, 1.45, z * .42), (.74, 1.45, z * .42), (.74, 1.86, z * .42), (-.74, 1.86, z * .42)])
    with k.part('door', (0, 0, 0)): bx(k, HOLZ2, (0, .04, 0), (1.5, 1.14, .08)); [bx(k, IRON, (0, y, z * .05), (1.52, .07, .02)) for y in (.14, .62, 1.06) for z in (1, -1)]; [bx(k, HOLZ, (x, .05, z * .05), (.07, 1.13, .03)) for x in (-.7, -.05, .05, .7) for z in (1, -1)]; [pl(k, T, (z * g * .38, .26, z * .042), (.5, .3, .012), 0 if z > 0 else PI) for g in (1, -1) for z in (1, -1)]
def hangbahn(k, p, w, h, ry=0):
    """Hängende Stoffbahn mit Wappen (p = unten Mitte)"""
    x, y, z = p
    with k.at(p, ry): k.rod(HOLZ, (-w / 2 - .05, h, 0), (w / 2 + .05, h, 0), .02, 4); qd(k, T, (0, 0, .02), (w, h)); ori(k, [(-w / 2, 0, .01), (w / 2, 0, .01), (w / 2, h, .01), (-w / 2, h, .01)], T, (0, 0, -1)); qd(k, 0xfaf3e2, (0, h * .12, .026), (w, .05)); wappen(k, (0, h * .62, .028), w * .32)
# ====================================================================== Osmanen: Baukasten
KALK, KALK2, OCK12, PU12, HO12, HO13, BLAU, TUER, WEIS, SAND12, KUPF, ZIER = 0xe6dabd, 0xcdbb97, 0xe2b873, 0xf3ead6, 0x6e4529, 0x8f5f3a, 0x2c62a8, 0x2fa3b0, 0xf5f3ea, 0xcbb78a, 0xc27a44, 0xc8503a
ZYP, ZYP2 = 0x335c3c, 0x48764a
def bod12(k, w=4.42, d=4.42, c=SAND12, n=14, tu=4): gnd(k, w, d, c, n, tu, 3, KALK2)
def platte(k, p, w, d, h=.09, n=None, q=(0, 1)):
    """Gesims mit bleigedeckter Dachfläche in Bahnen"""
    x, y, z = p; bx(k, WEIS, p, (w, h, d)); n = n or max(2, round(w / .42)); u = (w - .16) / n; [qz(k, LEAD['c'] if i % 2 else LEAD['c2'], (x - w / 2 + .08 + u * (i + .5), y + h + .004, z), (u, d - .16)) for i in range(n)]
def alem(k, p, s=1.):
    """Goldener Knauf auf Kuppel und Turm: gestapelte Kugeln"""
    lat(k, [(.03, 0), (.03, .05), (.075, .1), (.03, .16), (.045, .2), (0, .34)], GOLD, 6, p, s=s)
def kuppel(k, p, r, h=None, n=12, tb=(0,), drum=.0, fen=0, S=LEAD, knauf=1., rows=4, spitz=.08, halb=None):
    """Bleigedeckte Kuppel in Bahnen, Reihen tb in Spielerfarbe; drum: Trommel mit fen Bogenfenstern; halb: nur die vordere Hälfte"""
    h = h or r * .86
    with k.at(p):
        if drum:
            lat(k, [(r * 1.04, 0), (r * 1.0, drum)], KALK, n, cap=False); lat(k, [(r * 1.1, drum - .05), (r * 1.1, drum), (r * 1.0, drum + .01)], WEIS, n, cap=False)
            for i in range(fen):
                with k.at((0, 0, 0), (i + .5) * TAU / fen): bogen(k, (0, drum * .16, r * 1.04 * math.cos(PI / n)), r * .28, drum * .62, GL, None, rim=BLAU, m='g')
        P = [(r * 1.0 * math.cos(t * PI / 2), drum + (h * math.sin(t * PI / 2) + (h * spitz if t == 1 else 0))) for t in [j / rows for j in range(rows + 1)]]; P[-1] = (0, P[-1][1]); R = range(n) if not halb else range(-n // 4, n // 4)
        for j in range(rows):
            for i in R: a, b = i * TAU / n, (i + 1) * TAU / n; (q, y), (u, v) = P[j], P[j + 1]; V = [(math.sin(a) * q, y, math.cos(a) * q), (math.sin(b) * q, y, math.cos(b) * q), (math.sin(b) * u, v, math.cos(b) * u), (math.sin(a) * u, v, math.cos(a) * u)]; c = T if j in tb else S['c'] if i % 2 else S['c2']; k.add(V[:3] if u < 1e-3 else V, [(0, 1, 2) if u < 1e-3 else (0, 1, 2, 3)], c, mt(c), jit=.03)
        knauf and alem(k, (0, P[-1][1] - .03, 0), knauf)
def spitzb(w, h, f=.42, m=3):
    """Umriss eines Spitzbogens: rechts unten … Scheitel … links unten"""
    y0 = h - w * f * 1.25; R = [(w / 2, 0), (w / 2, y0)] + [(w / 2 * (1 - (t * .55 + t ** 2.2 * .45)), y0 + (h - y0) * math.sin(t * PI / 2) ** .92) for t in [i / m for i in range(1, m)]]; return R + [(0, h)] + [(-x, y) for x, y in R[::-1]]
def bogen(k, p, w, h, c=DUN, ry=0, rim=None, rim2=None, t=.07, m=None, tief=.0, seg=3):
    """Spitzbogenöffnung auf der Wand mit farbigen Keilsteinen (rim/rim2 im Wechsel)"""
    with k.at(p, 0 if ry is None else ry):
        I = spitzb(w, h, m=seg); k.add([(x, y, .012) for x, y in I], [tuple(range(len(I)))], c, m or mt(c))
        if rim:
            O = spitzb(w + 2 * t, h + t * 1.25, m=seg)
            for i in range(len(I) - 1): (a, b), (d, e) = (I[i], I[i + 1]), (O[i], O[i + 1]); q = rim if i % 2 or not rim2 else rim2; k.add([(a[0], a[1], .03), (d[0], d[1], .03), (e[0], e[1], .03), (b[0], b[1], .03)], [(0, 1, 2, 3)], q, mt(q), jit=.02)
def rueck(k, z, X, y=.35, w=.36, h=.5):
    """Blendbögen in der Rückwand bei z"""
    [bogen(k, (x, y, z), w, h, TUER if i % 2 else BLAU, PI, WEIS, KALK2, .06, seg=2) for i, x in enumerate(X)]
def kachel(k, p, w, h=.14, ry=0, c=BLAU, c2=WEIS, c3=TUER):
    """Kachelfries: weiße Rauten auf Blau"""
    with k.at(p, ry): qd(k, c, (0, 0, .012), (w, h)); n = max(2, round(w / (h * 1.5))); u = w / n; [k.add([(x - u * .36, h / 2, .018), (x, h * .12, .018), (x + u * .36, h / 2, .018), (x, h * .88, .018)], [(0, 1, 2, 3)], c2 if i % 2 == 0 else c3) for i in range(n) for x in [-w / 2 + u * (i + .5)]]
def arkade(k, p, L, h, n, d=.6, ry=0, top=.16, c=KALK, fries=True, hinten=True, rs=.055, r1=ZIER, r2=WEIS, innen=None):
    """Bogengang: Säulen vorn, Spitzbögen mit rot-weißen Keilsteinen, dahinter dunkle Tiefe d"""
    u = L / n; H = h + top
    with k.at(p, ry):
        bw = u - .16; I = spitzb(bw, h - .02, .42, 2); y0 = I[1][1]
        for i in range(n):
            x = -L / 2 + u * (i + .5); Q = [(a, b) for a, b in I[1:-1]]; M = len(Q) // 2
            for g in (1, -1):
                B = [(a, b) for a, b in (Q[:M + 1] if g > 0 else Q[M:][::-1])]; V = [(x + g * u / 2, y0, 0), (x + g * u / 2, H, 0), (x, H, 0)] + [(x + a, b, 0) for a, b in B[::-1]]; ori(k, V, c, (0, 0, 1)); hinten or ori(k, [(a, b, -.14) for a, b, _ in V], c, (0, 0, -1))
                for j in range(len(B) - 1): (a, b), (e, f) = B[j], B[j + 1]; ori(k, [(x + a, b, 0), (x + e, f, 0), (x + e, f, -.14), (x + a, b, -.14)], tint(c, .8), (-g, -.6, 0))
            O = spitzb(bw + .14, h + .07, .42, 2)
            for j in range(1, len(I) - 2): (a, b), (e, f) = (I[j], I[j + 1]), (O[j], O[j + 1]); q = r1 if j % 2 else r2; k.add([(x + a[0], a[1], .02), (x + e[0], e[1], .02), (x + f[0], f[1], .02), (x + b[0], b[1], .02)], [(0, 1, 2, 3)], q, jit=.02)
        for i in range(n + 1): x = -L / 2 + u * i; x += .07 * (i == 0) - .07 * (i == n); lat(k, [(rs * 1.5, 0), (rs, .08), (rs * .95, y0 - .1), (.09, y0)], [KALK2, WEIS, KALK2], 6, (x, 0, -.07), cap=False)
        if hinten: qd(k, tint(innen or 0x8f7a5c, .72), (0, 0, -d), (L, H)); ori(k, [(-L / 2, H, 0), (L / 2, H, 0), (L / 2, H, -d), (-L / 2, H, -d)], c, (0, 1, 0)); ori(k, [(-L / 2, H, 0), (L / 2, H, 0), (L / 2, H, -d), (-L / 2, H, -d)], HO13, (0, -1, 0))
        fries and kachel(k, (0, H - .13, .01), L, .12)
def haus12(k, p, w, d, h, ry=0, vorn='FF', seite='F', hinten=None, c=PU12, fuss=0., fach=False):
    """Putzbau: Steinfuß, Eckpfosten, Fensterreihe (F Fenster, B Bogenfenster leuchtend, T Tür, t Bogentür, . leer, K Kachelfeld)"""
    with k.at(p, ry):
        fuss and bx(k, KALK2, (0, 0, 0), (w + .05, fuss, d + .05)); bx(k, c, (0, 0, 0), (w, h, d))
        for q, code in ((0, vorn), (1, seite), (2, hinten), (3, seite)):
            W, D = (w, d) if q % 2 == 0 else (d, w)
            with k.at((0, 0, 0), q * PI / 2), k.at((0, 0, D / 2)):
                if fach: [pl(k, HO12, (0, y, 0), (W + .08, .07, .05)) for y in (fuss, h - .16)]; m = max(2, round(W / .5)); [pl(k, HO12, (-W / 2 + W * i / m, fuss, 0), (.06, h - fuss - .12, .045)) for i in range(m + 1)]
                for i, a in enumerate(code or ''): fen12(k, a, -W / 2 + W * (i + .5) / len(code), fuss, W / len(code), h - fuss)
def fen12(k, a, x, y, w, h):
    q = min(w * .52, .34)
    if a == 'F': pl(k, HO12, (x, y + h * .28, 0), (q + .08, h * .46, .05)); qd(k, DUN, (x, y + h * .32, .055), (q, h * .37)); [qd(k, HO13, (x + q * v, y + h * .32, .062), (.02, h * .37)) for v in (-.2, .2)]; qd(k, HO13, (x, y + h * .49, .062), (q, .02)); [pl(k, T, (x + g * (q * .5 + .09), y + h * .3, 0), (.11, h * .42, .05)) for g in (1, -1)]
    elif a == 'B': bogen(k, (x, y + h * .24, 0), q, h * .52, GL, None, WEIS, BLAU, .045, 'g')
    elif a == 'K': kachel(k, (x, y + h * .3, 0), w * .7, h * .4)
    elif a == 'T': pl(k, HO12, (x, y, 0), (.5, h * .78, .05)); qd(k, HO13, (x, y, .055), (.38, h * .7)); [qd(k, HO12, (x, y + h * v, .06), (.38, .03)) for v in (.2, .45)]; [k.ball(GOLD, (x + .04, y + h * .36, .07), .025, 0)]
    elif a == 't': bogen(k, (x, y, 0), min(w * .7, .56), h * .78, DUN, None, ZIER, WEIS, .08); zwei(k, [(x - .2, y + h * .3, .05), (x + .2, y + h * .3, .05), (x + .16, y + h * .62, .04), (x - .16, y + h * .62, .04)])
def erker(k, p, w, h, t=.3, ry=0, c=OCK12, tb=(0,)):
    """Fachwerk-Erker auf geschwungenen Streben mit Gitterfenstern und eigenem Dach"""
    with k.at(p, ry):
        bx(k, c, (0, 0, t / 2), (w, h, t)); [pl(k, HO12, (0, y, t), (w + .06, .07, .04)) for y in (0, h * .36, h - .1)]; m = max(2, round(w / .3)); [pl(k, HO12, (-w / 2 + w * i / m, 0, t), (.05, h, .035)) for i in range(m + 1)]
        for i in range(m): x = -w / 2 + w * (i + .5) / m; qd(k, GL if i % 2 else DUN, (x, h * .42, t + .012), (w / m - .07, h * .42), 'g' if i % 2 else 'v'); qd(k, HO13, (x, h * .6, t + .022), (w / m - .07, .022)); qd(k, HO13, (x, h * .42, t + .022), (.02, h * .42))
        for g in (1, -1): pl(k, HO12, (g * w / 2, 0, t / 2), (t, h, .03), g * PI / 2); qd_(k, DUN, (g * (w / 2 + .035), h * .42, t * .5), (t * .6, h * .4), g); k.tube(HO12, [(g * w * .42, -.34, .01), (g * w * .42, -.14, t * .4), (g * w * .42, -.0, t * .95)], .035, 4)
        dach(k, (0, h, t / 2), w, t, .22, .13, s=.4, gi=None, lift=0, cur=0, S=ROTZ, tb=tb, n=1, gold=False, dick=.04)
def qd_(k, c, p, d, g):
    """Rechteck in einer Seitenwand (Blick ±x)"""
    x, y, z = p; w, h = d; ori(k, [(x, y, z - w / 2), (x, y, z + w / 2), (x, y + h, z + w / 2), (x, y + h, z - w / 2)], c, (g, 0, 0))
def dach12(k, p, w, d, h, over=.32, ry=0, gi=None, tb=(1,), s=.42, n=None, S=ROTZ, **kw): dach(k, p, w, d, h, over, ry, s, gi, 0, .06, S, tb, n=n, gold=False, dick=.05, rip=False, **kw)
def zelt(k, p, r=.8, h=.75, rh=.75, n=10, offen=1, ry=0, leinen=True, kn=1.):
    """Prunkzelt: Wandbahnen im Wechsel mit aufgemalten Bögen, Kegeldach in Spielerfarbe, Zackenborte"""
    with k.at(p, ry):
        X = lambda a, q, y: (math.sin(a) * q, y, math.cos(a) * q); R = r * 1.1; CR = 0xf6eeda
        for i in range(n):
            a, b = (i - .5) * TAU / n, (i + .5) * TAU / n; m = (a + b) / 2; c = T if i % 2 else CR
            if offen and i == 0: ori(k, [X(a, r * .96, 0), X(b, r * .96, 0), X(b, r * .98, h), X(a, r * .98, h)], DUN, X(m, 1, 0)); [zwei(k, [X(e, r * 1.02, 0), X(m + (e - m) * .55, r * 1.06, 0), X(m + (e - m) * .3, r * 1.02, h), X(e, r * 1.02, h)]) for e in (a, b)]
            else:
                zwei(k, [X(a, r, 0), X(b, r, 0), X(b, r, h), X(a, r, h)], c); q = CR if i % 2 else T; w = 2 * r * math.sin(PI / n) * .62
                with k.at(X(m, r * math.cos(PI / n) + .008, h * .12), m): I = spitzb(w, h * .62, .5, 2); k.add([(x, y, 0) for x, y in I], [tuple(range(len(I)))], q, mt(q))
            k.add([X(a, R, h - .02), X(b, R, h - .02), X(b, r * .5, h + rh * .42), X(a, r * .5, h + rh * .42)], [(0, 1, 2, 3)], T if i % 2 == 0 else CR, 't' if i % 2 == 0 else 'v', jit=.02); k.add([X(a, r * .5, h + rh * .42), X(b, r * .5, h + rh * .42), (0, h + rh, 0)], [(0, 1, 2)], T, 't', jit=.04); zwei(k, [X(a, R, h), X(a, R * 1.01, h - .1), X(m, R * 1.03, h - .2), X(b, R * 1.01, h - .1), X(b, R, h)], GOLD if i % 2 else BLAU)
            leinen and i % 2 and k.rod(ROPE, X(a, R, h), X(a, r * 1.45, 0), .009, 3)
        ori(k, [X((i + .5) * TAU / n, R, h - .03) for i in range(n)], 0x8a6a4a, (0, -1, 0)); k.rod(HO12, (0, h + rh - .1, 0), (0, h + rh + .12, 0), .03, 4); alem(k, (0, h + rh + .08, 0), .85 * kn)
def tulpe(k, p, s=.1, c=0xfaf3e2, ry=0):
    """Tulpenmotiv aus drei Blättern"""
    with k.at(p, ry): [k.add([(x * s, y * s, z) for x, y in P], [tuple(range(len(P)))], q, mt(q), jit=0) for P, q, z in (([(0, -1), (.75, -.1), (.85, 1.1), (.3, .35), (0, 1.25), (-.3, .35), (-.85, 1.1), (-.75, -.1)], c, 0), ([(0, -.6), (.28, 0), (0, .75), (-.28, 0)], T, .006))]
def sancak(k, p, h=2.0, w=.5, l=1.0, r=1, ry=0):
    """Standarte: Tuch mit spitzem Ende am Querstab, Goldborte, Tulpe"""
    with k.at(p, ry):
        k.rod(HO12, (0, 0, 0), (0, h, 0), .034, 5, .85); alem(k, (0, h - .03, 0), .75); x0, x1 = sorted((r * .04, r * (w + .04))); m = (x0 + x1) / 2; y = h - .08; k.rod(HO12, (x0 - .05, y, 0), (x1 + .05, y, 0), .02, 4)
        for e in (1, -1): z = .012 * e; ori(k, [(x0, y, z), (x1, y, z), (x1, y - l * .74, z + .02), (m, y - l, z + .035), (x0, y - l * .74, z + .02)], T, (0, 0, e)); ori(k, [(x0, y - l * .62, z * 1.6 + .02), (x1, y - l * .62, z * 1.6 + .02), (x1, y - l * .7, z * 1.6 + .022), (m, y - l * .95, z * 1.6 + .037), (x0, y - l * .7, z * 1.6 + .022)], GOLD, (0, 0, e)); ori(k, [(x0, y - l * .66, z * 2.4 + .02), (x1, y - l * .66, z * 2.4 + .02), (x1, y - l * .735, z * 2.4 + .022), (m, y - l * .985, z * 2.4 + .037), (x0, y - l * .735, z * 2.4 + .022)], T, (0, 0, e)); tulpe(k, (m, y - l * .36, .01 + e * .024), w * .24, ry=0 if e > 0 else PI)
def tug(k, p, h=1.5, s=1.):
    """Feldzeichen: Stab mit goldener Kugel und herabhängendem Schweif"""
    with k.at(p, 0, s): k.rod(ZIER, (0, 0, 0), (0, h, 0), .026, 5); lat(k, [(.03, h - .62), (.1, h - .5), (.075, h - .22), (.03, h - .1)], [0x2e2724, 0x2e2724, T], 6, cap=False); alem(k, (0, h - .04, 0), .9)
def teppich(k, p, w=.7, l=1.1, ry=0, y=.066):
    """Teppich: Feld in Spielerfarbe, helle und blaue Borte, Raute"""
    with k.at((p[0], p[1], p[2]), ry): [qz(k, c, (0, y + i * .004, 0), (w - q, l - q)) for i, (c, q) in enumerate(((0xf2e4c0, 0), (BLAU, .08), (0xf2e4c0, .18), (T, .22)))]; [ori(k, [(0, y + .018 + i * .004, l * q), (w * q, y + .018 + i * .004, 0), (0, y + .018 + i * .004, -l * q), (-w * q, y + .018 + i * .004, 0)], c) for i, (q, c) in enumerate(((.26, 0xf2e4c0), (.18, BLAU), (.08, GOLD)))]; [qz(k, 0xf2e4c0, (0, y - .002, g * (l / 2 + .025)), (w * .96, .05)) for g in (1, -1)]
def zypr(k, p, h=1.5, r=.2): x, y, z = p; k.rod(0x6a4a34, p, (x, y + .2, z), .04, 5); lat(k, [(r * .55, .12), (r, h * .34), (r * .72, h * .68), (0, h)], [ZYP, mix(ZYP, ZYP2, .5), ZYP2], 7, p, k.R(), jit=.07)
def obaum(k, p, s=1., frucht=0xf08a2c):
    """Orangenbaum im Kübel"""
    with k.at(p, k.R(0, 6), s): bx(k, KALK, (0, 0, 0), (.3, .24, .3)); bx(k, BLAU, (0, .1, 0), (.31, .07, .31)); k.rod(0x6a4a34, (0, .2, 0), (0, .55, 0), .035, 5); k.blob(0x4f8a3c, (0, .76, 0), (.27, .25, .27), 1, .1); [k.ball(frucht, (math.sin(a) * .25, .72 + .12 * math.sin(a * 2.3), math.cos(a) * .25), .045, 0) for a in (.2, 1.3, 2.4, 3.6, 4.9)]
def tulpen(k, p, w=1., d=.45, n=5, ry=0): beet(k, p, w, d, n, ry, (0xd8402c, 0xf2b705, 0xf4efe2), KALK)
def cesme(k, p, s=1., ry=0):
    """Brunnenhaus: Bogennische mit Kacheln, Becken, breites Dach, kleine Kuppel"""
    with k.at(p, ry, s): bx(k, KALK2, (0, 0, 0), (1.0, .08, .95)); bx(k, KALK, (0, .06, -.1), (.8, .95, .62)); bogen(k, (0, .22, .21), .42, .58, TUER, None, ZIER, WEIS, .07); kachel(k, (0, .86, .21), .8, .13); [kachel(k, (g * .4, .3, -.1), .5, .4, g * PI / 2) for g in (1, -1)]; k.rod(GOLD, (0, .42, .22), (0, .4, .3), .02, 4); bx(k, WEIS, (0, .05, .36), (.62, .2, .3)); qz(k, 0x4fa9c4, (0, .255, .36), (.5, .2)); dach12(k, (0, 1.0, -.1), .8, .62, .26, .24, n=1, tb=(0,)); kuppel(k, (0, 1.14, -.1), .24, .22, 8, (), .06, knauf=.6, rows=2)
def becken(k, p, r=.42, h=.22, strahl=True):
    """Achteckiger Springbrunnen mit Kachelrand"""
    with k.at(p): lat(k, [(r * 1.1, 0), (r * 1.08, h), (r * .88, h), (r * .88, h - .06)], [WEIS, KALK, KALK2], 8, ph=PI / 8, cap=0x45a3c0); [kachel(k, (math.sin(a) * r * 1.08 * math.cos(PI / 8), h * .25, math.cos(a) * r * 1.08 * math.cos(PI / 8)), r * .76, h * .5, a) for a in [i * TAU / 8 for i in range(8)]]; strahl and (lat(k, [(.05, h - .06), (.04, h + .16), (.15, h + .22), (.13, h + .24)], WEIS, 7, cap=0x9fdcec), lat(k, [(.02, h + .22), (.035, h + .36), (0, h + .44)], 0xcdeff6, 5))
def turm12(k, p, r=.3, h=2.0, rh=.8, n=8, c=KALK, band=1, fen=True, S=LEAD, tb=(0,), galerie=False, kn=.9):
    """Schlanker Turm mit Bleikegel; band: Bänder in Spielerfarbe"""
    o = PI / n
    with k.at(p):
        lat(k, [(r * 1.22, 0), (r * 1.15, .16), (r, .2), (r * .95, h)], [KALK2, KALK2, c], n, cap=False, ph=o); ap = math.cos(PI / n)
        for i in range(band): y = h * (.52 - .22 * i); q = r * (1 - .05 * y / h); lat(k, [(q + .012, y), (q + .012, y + .16)], T, n, cap=False, ph=o)
        if fen: [bogen(k, (math.sin(a) * r * .955 * ap, h * .7, math.cos(a) * r * .955 * ap), r * .42, h * .16, DUN, a, WEIS, None, .03, seg=2) for a in [i * TAU / 4 for i in range(4)]]
        lat(k, [(r * .98, h - .06), (r * 1.22, h), (r * 1.22, h + .05)], [KALK2, WEIS], n, cap=WEIS, ph=o)
        for j in range(3):
            q0, q1 = r * 1.25 * (1 - j / 3), r * 1.25 * (1 - (j + 1) / 3); y0, y1 = h + .05 + rh * j / 3, h + .05 + rh * (j + 1) / 3
            for i in range(n): a, b = o + i * TAU / n, o + (i + 1) * TAU / n; V = [(math.sin(a) * q0, y0, math.cos(a) * q0), (math.sin(b) * q0, y0, math.cos(b) * q0), (math.sin(b) * q1, y1, math.cos(b) * q1), (math.sin(a) * q1, y1, math.cos(a) * q1)]; cc = T if j in tb else S['c'] if i % 2 else S['c2']; k.add(V[:3] if j == 2 else V, [(0, 1, 2) if j == 2 else (0, 1, 2, 3)], cc, mt(cc), jit=.03)
        alem(k, (0, h + rh, 0), kn)
def zinne(k, a, b, y, n, w=.2, h=.24, t=.12, c=KALK):
    """Spitze Zinnen von a nach b auf der Höhe y"""
    L = math.dist(a, b)
    with k.at(((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])):
        for i in range(n): x = -L / 2 + L * (i + .5) / n; V = [(x - w / 2, 0), (x + w / 2, 0), (x + w / 2, h * .55), (x, h), (x - w / 2, h * .55)]; k.add([(u, v, t / 2) for u, v in V] + [(u, v, -t / 2) for u, v in V], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (1, 6, 7, 2), (2, 7, 8, 3), (3, 8, 9, 4), (4, 9, 5, 0)], c)
def mauer12(k, a, b, h=.5, t=.16, z=True):
    """Hofmauer mit Kachelband und spitzen Zinnen"""
    L = math.dist(a, b)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])): bx(k, KALK2, (0, 0, 0), (L + .03, .1, t + .06)); bx(k, KALK, (0, .08, 0), (L, h - .08, t)); [pl(k, T, (0, h * .55, 0), (L - .02, h * .2, t / 2 + .012), r) for r in (0, PI)]; bx(k, WEIS, (0, h - .04, 0), (L + .04, .06, t + .06)); z and zinne(k, (-L / 2, 0), (L / 2, 0), h, max(2, round(L / .3)), .17, .18, .09)
def sacks12(k, p, s=1., cs=(0xc8502c, 0xe8b030, 0x8a5a34)):
    """Offene Gewürzsäcke mit Kegeln"""
    with k.at(p, 0, s): [lat(k, [(.1, 0), (.13, .08), (.115, .2), (.1, .2), (0, .32)], [0xd8c090, 0xd8c090, 0xb89a68, c], 7, (x, 0, z)) for c, (x, z) in zip(cs, ((0, 0), (.27, .05), (.13, .24)))]
def kanne(k, p, s=1., c=KUPF): lat(k, [(.07, 0), (.085, .07), (.035, .17), (.045, .22), (0, .28)], c, 7, p, s=s); x, y, z = p; k.rod(c, (x + .06 * s, y + .08 * s, z), (x + .15 * s, y + .2 * s, z), .016 * s, 4)
def musk(k, p, ry=0, n=4, w=.9):
    """Gewehrständer"""
    with k.at(p, ry):
        [k.beam(HO12, (g * w / 2, 0, e * .13), (g * w / 2, .55, 0), .05, .05, 0) for g in (1, -1) for e in (1, -1)]; bx(k, T, (0, .5, 0), (w + .1, .06, .07))
        for i in range(n): x = -w / 2 + w * (i + .5) / n; k.beam(0x7a4426, (x, .02, .17), (x, .34, .08), .05, .04, 0); k.rod(STEEL, (x, .3, .09), (x, .98, -.08), .018, 5); k.rod(GOLD, (x, .6, .015), (x, .64, .005), .025, 5)
def rschild(k, p, r=.18, ry=0, rx=-.3):
    """Runder Schild mit Goldbuckel"""
    with k.at(p, ry, 1, rx): lat(k, [(r, 0), (r * .96, .03), (r * .6, .06), (r * .3, .08), (0, .12)], [GOLD, T, 0xf4ead0, GOLD], 9, rx=PI / 2); ori(k, [(math.sin(a) * r, math.cos(a) * r, 0) for a in [i / 9 * TAU for i in range(9)]], HO12, (0, 0, -1))
def kanone(k, p, ry=0, s=1., rz=.12, c=0xa8763a, raeder=True):
    """Bronzegeschütz mit Goldringen auf Räderlafette"""
    with k.at(p, ry, s):
        with k.at((0, .42, 0), 0, 1, -rz): barr(k, (0, 0, -.5), 1.35, .15, c)
        [k.beam(HO12, (g * .16, .4, .25), (g * .13, .08, -.95), .07, .16, 0) for g in (1, -1)]; bx(k, HO12, (0, .24, -.1), (.36, .07, .12)); bx(k, HO13, (0, .12, -.75), (.28, .06, .14))
        if raeder: [rad(k, (g * .3, .3, .06), .3, t=.08, c=HO12, c2=T) for g in (1, -1)]
def barr(k, p, L, r, c=0xa8763a, n=9, loch=True):
    """Geschützrohr entlang +z (p = Bodenstück)"""
    x, y, z = p; P = [(r * .45, -.08), (r * .5, 0), (r * 1.15, .02), (r * 1.12, L * .34), (r * 1.22, L * .35), (r * 1.22, L * .4), (r * .95, L * .41), (r * .82, L * .88), (r * 1.1, L * .92), (r * 1.1, L)]; lat(k, P, [c, c, c, GOLD, T, GOLD, c, GOLD, c], n, p, rx=PI / 2, cap=DUN if loch else c)
# ---------- Osmanen: Haupthallen
def hall_0_12(k):                                                       # Herrenhaus mit Erker, daneben das Prunkzelt, Brunnenhaus, Teppiche
    bod12(k, 5.8, 5.8, SAND12, 18); haus12(k, (-.75, 0, -1.35), 2.9, 2.0, 1.0, 0, '.F.', 'FF', None, KALK, .3); bogen(k, (-.75, 0, -.35), .62, .88, DUN, None, ZIER, WEIS, .09); haus12(k, (-.75, 1.0, -1.35), 3.15, 2.2, .95, 0, 'F...F', 'FF', None, OCK12, 0, True); erker(k, (-.75, 1.08, -.25), 1.25, .8, .42); dach12(k, (-.75, 1.95, -1.35), 3.15, 2.2, 1.2, .42, tb=(1,), s=.48); bx(k, KALK, (.35, 2.2, -1.75), (.3, 1.05, .3)); lat(k, [(.2, 3.23), (.0, 3.5)], LEAD['c'], 4, (.35, 0, -1.75), PI / 4); k.mark('smoke', (.35, 3.5, -1.75))
    [kachel(k, (-.75 + x, .78, -.35), .95, .14) for x in (-.92, .92)]; zelt(k, (1.75, 0, -.35), .88, .85, .9, 10); cesme(k, (1.85, 0, 1.85), .95, -.35); teppich(k, (-.75, 0, .75), .75, 1.25); [obaum(k, (-.75 + g * .85, 0, .25), 1.0) for g in (1, -1)]; [sancak(k, (-.75 + g * .75, 0, 1.6), 2.1, .46, 1.1, g) for g in (1, -1)]; tulpen(k, (-2.1, 0, 1.75), 1.0, .55, 5); zypr(k, (-2.6, 0, .55), 1.9, .24); zypr(k, (-2.62, 0, -.2), 1.5, .2); sacks12(k, (.55, 0, 1.0), 1.0); teppich(k, (1.35, 0, .85), .6, .8, .5); kanne(k, (1.3, .08, .85), 1.1); tug(k, (.72, 0, .2), 1.5); [bx(k, KALK, (-.75 + g * .95, 0, 2.6), (.26, .85, .26)) for g in (1, -1)]; [mauer12(k, *q, .42) for q in (((-2.75, 2.6), (-1.85, 2.6)), ((.35, 2.6), (1.15, 2.6)))]; [alem(k, (-.75 + g * .95, .84, 2.6), .9) for g in (1, -1)]; k.mark('spots', (-.75, 0, 2.0), PI)
def hall_1_12(k):                                                       # Ratshalle: Mittelkuppel, Bogengang, Seitenkuppeln, Torhaus, Springbrunnen
    bod12(k, 5.85, 5.85, SAND12, 18); z = -1.15; bx(k, KALK2, (0, 0, z + .1), (5.0, .2, 3.0)); bx(k, KALK, (0, .2, z - .3), (4.5, 1.15, 2.0)); arkade(k, (0, .2, z + 1.3), 4.5, 1.0, 5, .6, 0, .22); [bogen(k, (g * 2.25, .42, z - .3 + q), .4, .62, GL, g * PI / 2, WEIS, BLAU, .05, 'g') for g in (1, -1) for q in (-.5, .5)]; [bogen(k, (x, .22, z + .71), .42, .78, DUN if x == 0 else GL, None, ZIER, WEIS, .06, 'v' if x == 0 else 'g') for x in (-1.8, -.9, 0, .9, 1.8)]; platte(k, (0, 1.36, z), 4.66, 2.75); [kuppel(k, (g * 1.65, 1.42, z - .2), .56, .46, 10, (0,), .18, knauf=.8, rows=3) for g in (1, -1)]
    bx(k, KALK, (0, 1.42, z - .3), (2.05, .8, 1.95)); platte(k, (0, 2.2, z - .3), 2.15, 2.05, .07); kachel(k, (0, 1.92, z + .675), 2.0, .2); [bogen(k, (x, 1.48, z + .675), .24, .38, GL, None, WEIS, BLAU, .045, 'g', seg=2) for x in (-.7, -.35, 0, .35, .7)]; kuppel(k, (0, 2.25, z - .3), .95, .85, 12, (0,), .46, 8, knauf=1.25); turm12(k, (-2.15, 0, z - 1.15), .3, 2.85, 1.0, 8, band=2); [(bx(k, KALK, (x, 1.4, z - 1.1), (.26, .75, .26)), bx(k, T, (x, 1.98, z - 1.1), (.28, .1, .28)), lat(k, [(.21, 2.13), (.0, 2.5)], LEAD['c2'], 4, (x, 0, z - 1.1), PI / 4)) for x in (1.45, 1.95)]; [haengt(k, (x, .42, z + 1.335), .26, .62) for x in (-1.35, 1.35)]
    treppe(k, (0, 0, .62), 1.2, 2, .2, .36, 0, WEIS); becken(k, (0, 0, 1.45), .46, .24); [teppich(k, (g * 1.0, 0, 1.2), .6, 1.0) for g in (1, -1)]; [tulpen(k, (g * 2.1, 0, 1.15), .85, .5, 4) for g in (1, -1)]; [zypr(k, (g * 2.6, 0, .35), 1.7, .22) for g in (1, -1)]; [obaum(k, (g * 1.75, 0, 2.0), .95) for g in (1, -1)]; [mauer12(k, (g * 2.75, 2.6), (g * .75, 2.6), .5) if g < 0 else mauer12(k, (.75, 2.6), (2.75, 2.6), .5) for g in (1, -1)]; [turm12(k, (g * .75, 0, 2.6), .2, 1.15, .55, 8, band=1, fen=False, kn=.7) for g in (1, -1)]; [sancak(k, (g * 1.35, 0, 2.35), 2.2, .48, 1.15, g) for g in (1, -1)]; rueck(k, z - 1.3, (-1.6, -.8, 0, .8, 1.6), .5, .44, .66); k.mark('spots', (0, 0, 2.15), PI)
def haengt(k, p, w, h, ry=0):
    """Schmale hängende Bahn mit Spitze"""
    with k.at(p, ry): zwei(k, [(-w / 2, h, 0), (-w / 2, h * .2, .02), (0, 0, .03), (w / 2, h * .2, .02), (w / 2, h, 0)]); k.rod(GOLD, (-w / 2 - .03, h, 0), (w / 2 + .03, h, 0), .016, 4); tulpe(k, (0, h * .58, .035), w * .26)
def hall_2_12(k):                                                       # Palast: große Kuppel mit Halbkuppeln, hoher Aussichtsturm, Doppelturmtor, Gärten
    bod12(k, 5.9, 5.9, SAND12, 18); z = -1.0; bx(k, KALK2, (0, 0, z - .1), (5.4, .3, 3.5)); bx(k, WEIS, (0, .28, z - .1), (5.45, .05, 3.55)); y = .32; bx(k, KALK, (0, y, z - .35), (4.7, 1.25, 2.5)); arkade(k, (0, y, z + 1.5), 4.7, 1.05, 5, .6, 0, .24); [bogen(k, (x, y, z + .91), .46, .85, DUN if x == 0 else GL, None, ZIER, WEIS, .06, 'v' if x == 0 else 'g') for x in (-1.88, -.94, 0, .94, 1.88)]; platte(k, (0, y + 1.27, z - .03), 4.85, 3.15); Y = y + 1.34
    [kuppel(k, (x, Y, z + 1.15), .36, .3, 8, (0,), .06, knauf=.6, rows=3) for x in (-1.88, -.94, .94, 1.88)]; bx(k, KALK, (0, Y, z - .35), (2.6, .62, 2.3)); platte(k, (0, Y + .6, z - .35), 2.7, 2.4, .07); kachel(k, (0, Y + .26, z + .8), 2.5, .24); [kuppel(k, (g * 1.3, Y + .02, z - .35), .78, .62, 10, (0,), .1, knauf=.7, rows=3) for g in (1, -1)]
    kuppel(k, (0, Y + .66, z - .35), 1.15, 1.05, 14, (0, ), .5, 10, knauf=1.6, rows=5); kuppel(k, (0, Y + .0, z + .72), .62, .55, 10, (0,), .1, knauf=.7, rows=3)
    turm12(k, (-2.15, 0, z - 1.35), .42, 4.1, 1.35, 8, band=2, kn=1.3); [bogen(k, (-2.15 + math.sin(a) * .4, 3.35, z - 1.35 + math.cos(a) * .4), .2, .5, GL, a, WEIS, BLAU, .04, 'g') for a in (0, PI / 2, -PI / 2)]; turm12(k, (2.2, 0, z - 1.4), .3, 2.9, 1.0, 8, band=2)
    treppe(k, (0, 0, .95), 1.5, 3, .32, .45, 0, WEIS, KALK); becken(k, (0, 0, 1.5), .44, .24); [teppich(k, (g * .85, 0, 1.35), .5, .9) for g in (1, -1)]; [tulpen(k, (g * 2.05, 0, 1.3), 1.1, .55, 5) for g in (1, -1)]; [zypr(k, (g * 2.6, 0, .75), 1.9, .23) for g in (1, -1)]; [obaum(k, (g * 1.4, 0, 2.0), .95) for g in (1, -1)]
    [turm12(k, (g * .85, 0, 2.5), .33, 1.65, .95, 8, band=1) for g in (1, -1)]; bx(k, KALK, (0, 1.05, 2.5), (1.2, .5, .34)); bogenrand(k, (0, 0, 2.68), .95, 1.16); kachel(k, (0, 1.33, 2.675), .95, .17); zinne(k, (-.6, 2.5), (.6, 2.5), 1.55, 4, .2, .22, .1); [mauer12(k, *q, .6) for q in (((-2.8, 2.6), (-1.15, 2.6)), ((1.15, 2.6), (2.8, 2.6)))]; [sancak(k, (g * 1.75, 0, 2.3), 2.4, .52, 1.3, g) for g in (1, -1)]; rueck(k, z - 1.6, (-1.5, -.75, 0, .75, 1.5), .65, .46, .7); k.mark('spots', (0, 0, 2.2), PI)
def bogenrand(k, p, w, h, t=.09, d=.3, ry=0, r1=ZIER, r2=WEIS):
    """Offener Torbogen: Keilsteine vorn, Laibung, Zwickel bis zum Sturz"""
    with k.at(p, ry):
        I, O = spitzb(w, h, .42, 3), spitzb(w + 2 * t, h + t * 1.25, .42, 3); [k.add([(a[0], a[1], .01), (e[0], e[1], .01), (f[0], f[1], .01), (b[0], b[1], .01)], [(0, 1, 2, 3)], r1 if i % 2 else r2, jit=.02) for i in range(len(I) - 1) for a, b, e, f in ((I[i], I[i + 1], O[i], O[i + 1]),)]
        for (a, b), (e, f) in zip(I, I[1:]): m = -(a + e); ori(k, [(a, b, 0), (e, f, 0), (e, f, -d), (a, b, -d)], KALK2, (m, -.4 if f != b and abs(a) < w / 2 - .01 else 0, 0))
# ---------- Osmanen: Wohnhäuser
def fhome_12_0(k):                                                      # Lehmhaus mit Dachterrasse und Sonnensegel
    bod12(k, 2.8, 2.8, SAND12, 13, 4); haus12(k, (-.25, 0, -.35), 1.75, 1.45, .95, 0, 'FTF', 'F', None, PU12, .16); bx(k, KALK2, (-.25, .93, -.35), (1.85, .07, 1.55)); [bx(k, PU12, (-.25, .98, -.35 + g * .72), (1.85, .2, .09)) for g in (1, -1)]; [bx(k, PU12, (-.25 + g * .88, .98, -.35), (.09, .2, 1.4)) for g in (1, -1)]; haus12(k, (-.62, 1.0, -.62), .95, .85, .62, 0, 'F', None, None, OCK12); dach12(k, (-.62, 1.62, -.62), .95, .85, .42, .2, tb=(0,), n=2)
    [k.rod(HO12, (x, 1.0, .25), (x, 1.62, .25), .025, 4) for x in (-.05, .5)]; [k.rod(HO12, (x, 1.0, -.9), (x, 1.78, -.9), .025, 4) for x in (.5,)]; zwei(k, [(-.1, 1.62, .3), (.56, 1.62, .3), (.56, 1.8, -.95), (-.1, 1.8, -.95)]); zwei(k, [(-.1, 1.62, .3), (.56, 1.62, .3), (.56, 1.5, .32), (.23, 1.44, .33), (-.1, 1.5, .32)], 0xf6eeda); ladder(k, (.95, 0, .05), (.66, 1.12, .05), .26); tulpen(k, (-.85, 0, .95), .8, .42, 4); sacks12(k, (.35, 0, .75), .85); jug(k, (1.05, 0, .65), 1.2, TERRA, BLAU); obaum(k, (1.05, 0, -.55), .85); teppich(k, (-.25, 0, .72), .4, .55)
def fhome_12_1(k):                                                      # Stadthaus mit vorkragendem Fachwerkgeschoss und Erker
    bod12(k, 2.85, 2.85, SAND12, 13, 3); haus12(k, (-.1, 0, -.45), 1.6, 1.3, .85, 0, 'T.F', 'F', None, KALK, .2); haus12(k, (-.1, .85, -.4), 1.95, 1.6, .85, 0, 'F...F', 'F', None, PU12, 0, True); erker(k, (-.1, .95, .38), .85, .66, .3); [k.tube(HO12, [(-.1 + g * .82, .52, .2), (-.1 + g * .82, .75, .26), (-.1 + g * .82, .86, .4)], .035, 4) for g in (1, -1)]; dach12(k, (-.1, 1.7, -.4), 1.95, 1.6, .72, .34, tb=(1,), n=2); bx(k, KALK, (.5, 2.0, -.75), (.22, .5, .22)); obaum(k, (1.12, 0, .55), .9); tulpen(k, (.35, 0, 1.0), .8, .4, 4); zypr(k, (-1.22, 0, .45), 1.4, .18); teppich(k, (-.63, 0, .75), .4, .6)
def fhome_12_2(k):                                                      # Hofhaus: Bogengang, Kuppel, Mauer mit Tor, Springbrunnen
    bod12(k, 2.9, 2.9, SAND12, 13, 3); bx(k, KALK2, (0, 0, -.6), (2.4, .12, 1.5)); haus12(k, (0, .12, -.8), 2.2, 1.0, .95, 0, None, 'B', None, PU12); arkade(k, (0, .12, 0), 2.2, .78, 3, .3, 0, .12, fries=False); dach12(k, (0, 1.07, -.62), 2.2, 1.28, .42, .16, tb=(0,), n=1); kuppel(k, (0, 1.25, -.65), .56, .5, 10, (0,), .2, knauf=.9, rows=3); becken(k, (0, 0, .65), .28, .18, True); [mauer12(k, *q, .4, .12, False) for q in (((-1.3, 1.25), (-.45, 1.25)), ((.45, 1.25), (1.3, 1.25)))]; [bx(k, KALK, (g * .42, 0, 1.25), (.16, .72, .18)) for g in (1, -1)]; [alem(k, (g * .42, .7, 1.25), .7) for g in (1, -1)]; zypr(k, (-1.15, 0, .65), 1.4, .18); obaum(k, (1.05, 0, .65), .85)
# ---------- Osmanen: Volksbau
def uniq_12(k):                                                         # Geschützgießerei: Schmelzofen mit Glut, Gussgrube mit Form, Kran, fertiges Rohr
    bod12(k, 4.45, 4.45, SAND12, 16); z = -1.2
    bx(k, 0xa0553a, (-1.15, 0, z), (1.7, .95, 1.5)); bx(k, KALK2, (-1.15, 0, z), (1.8, .16, 1.6)); bx(k, KALK2, (-1.15, .92, z), (1.8, .09, 1.6)); lat(k, [(.72, .98), (.62, 1.3), (.36, 1.62), (.3, 2.6), (.36, 2.66), (.36, 2.76)], [0xa0553a, 0xb0623f, 0xa0553a, KALK2, KALK2], 10, (-1.15, 0, z), cap=DUN); lat(k, [(.35, 2.1), (.335, 2.3)], T, 10, (-1.15, 0, z), cap=False); k.mark('smoke', (-1.15, 2.8, z)); bogen(k, (-1.15, .14, z + .76), .62, .68, EMBER, None, KALK2, 0xb86a48, .1, 'g'); k.mark('fire', (-1.15, .4, z + .85)); [pl(k, IRON, (-1.15, y, z + .75), (1.7, .05, .02)) for y in (.22, .86)]
    [k.beam(0xffa83a, (-1.15 + a[0], a[1] + .035, z + a[2]), (-1.15 + b[0], b[1] + .035, z + b[2]), .1, .04, 0, 'g') for a, b in (((.2, .2, .85), (.75, .13, 1.3)), ((.75, .13, 1.3), (1.1, .1, 1.45)))]; [k.beam(KALK2, (-1.15 + a[0], a[1] - .03, z + a[2]), (-1.15 + b[0], b[1] - .03, z + b[2]), .22, .06, 0) for a, b in (((.2, .2, .85), (.75, .13, 1.3)), ((.75, .13, 1.3), (1.1, .1, 1.45)))]
    lat(k, [(.44, 0), (.42, .16), (.3, .16), (.3, .03)], [0x8a6a4a, 0x9a7a58, DUN], 10, (.25, 0, .3), cap=0xff9a30); lat(k, [(.22, .02), (.24, .5), (.2, .95), (.22, 1.0)], [0xb08050, 0xb08050, 0xb08050], 9, (.25, 0, .3), cap=0xffb050); [lat(k, [(.25, y), (.25, y + .06)], IRON, 9, (.25, 0, .3), cap=False) for y in (.2, .5, .8)]
    # Halle und Kran
    [bx(k, HO12, (x, 0, zz), (.12, 1.35, .12)) for x in (.35, 1.95) for zz in (z - .55, z + .45)]; bx(k, HO13, (1.15, 0, z - .6), (1.6, 1.25, .06)); dach12(k, (1.15, 1.35, z - .05), 1.7, 1.15, .62, .24, gi=0, tb=(1,), n=3); bx(k, HO13, (1.15, 0, z - .2), (1.2, .12, .5)); with_rohr(k, (.75, .28, z - .2), PI / 2); shot(k, (1.75, 0, z + .35), 3, .085, 0x4a4b50)
    with k.at((1.15, 0, .35)): [k.rod(HO12, a, (0, 2.0, 0), .05, 5) for a in ((-.6, 0, .5), (.6, 0, .5), (0, 0, -.75))]; k.cyl(T, (0, 1.72, 0), .13, .2, 7, m='t'); k.rod(ROPE, (0, 1.8, 0), (0, 1.12, 0), .018, 3); [k.rod(ROPE, (0, 1.14, 0), (x, .88, 0), .014, 3) for x in (-.35, .35)]; rohrx(k, (-.6, .8, 0), 1.25, .14)
    kanone(k, (-.55, 0, 1.75), PI / 2 + .15, .95); shot(k, (.55, 0, 1.75), 4, .085, 0x4a4b50); [bar(k, (1.6 + i * .28, 0, 1.45 + (i % 2) * .2), 1.0, HO13) for i in range(2)]; bx(k, KUPF, (-1.95, 0, .05), (.42, .12, .24)); bx(k, KUPF, (-1.95, .12, .05), (.3, .1, .24)); bx(k, GOLD, (-1.9, 0, .4), (.36, .1, .2)); sancak(k, (2.02, 0, 2.02), 2.3, .5, 1.2, -1); sancak(k, (-2.02, 0, 2.02), 2.3, .5, 1.2, 1); tug(k, (1.35, 0, 2.05), 1.5); [k.ball(0x2a2624, (-1.95 + k.R(-.15, .15), .06, -.25 + k.R(-.15, .12)), .08, 0) for _ in range(6)]; k.mark('spots', (.5, 0, 1.2), PI)
def rohrx(k, p, L, r):
    """Rohr entlang +x"""
    with k.at(p, PI / 2): barr(k, (0, 0, 0), L, r)
def with_rohr(k, p, ry):
    with k.at(p, ry): barr(k, (0, 0, 0), 1.1, .13)
# ---------- Osmanen: Höfe
def kazan(k, p, s=1.):
    """Großer Kupferkessel auf dem Dreifuß, Herz der Kaserne"""
    with k.at(p, 0, s): [bx(k, BARK, (math.sin(a) * .12, 0, math.cos(a) * .12), (.07, .06, .3), (0, a, 0)) for a in (0, 2.1, 4.2)]; bx(k, EMBER, (0, .03, 0), (.2, .06, .2), m='g'); lat(k, [(.12, .14), (.26, .24), (.28, .4), (.24, .46), (.27, .5)], [KUPF, KUPF, GOLD, KUPF], 9, cap=0xe8d8a8); [k.rod(IRON, (math.sin(a) * .34, 0, math.cos(a) * .34), (math.sin(a) * .22, .34, math.cos(a) * .22), .022, 3) for a in (.6, 2.7, 4.8)]; k.mark('fire', (0, .08, 0))
def platz12(k, p, w, d):
    """Exerzierplatz mit heller Einfassung"""
    x, y, z = p; bx(k, 0xd9c290, p, (w, .05, d)); [bx(k, KALK, (x, y, z + g * d / 2), (w + .14, .085, .08)) for g in (1, -1)]; [bx(k, KALK, (x + g * w / 2, y, z), (.08, .085, d)) for g in (1, -1)]
def puppe12(k, p, ry=0, s=1.):
    """Übungspuppe mit rundem Schild und Tuchweste"""
    with k.at(p, ry, s): k.rod(HO12, (0, 0, 0), (0, .62, 0), .032, 4); lat(k, [(.1, .2), (.14, .3), (.12, .5), (.05, .56)], [T, T, GOLD], 7, cap=False); k.rod(HO13, (-.28, .46, 0), (.28, .46, 0), .026, 4); k.ball(0xdcc090, (0, .64, 0), .085, 0); lat(k, [(.1, .66), (.12, .72), (.05, .8)], [0xf4efe2, 0xf4efe2], 7); rschild(k, (-.2, .42, .05), .11, 0, 0)
def n12_barracks_0(k):                                                  # Kaserne: Holzhaus mit Vorhalle, Mannschaftszelte, großer Kupferkessel, Gewehre
    bod12(k); haus12(k, (0, 0, -1.5), 3.5, 1.1, .85, 0, 'FTFTF', 'F', None, PU12, .16, True); dach12(k, (0, .85, -1.35), 3.5, 1.4, .72, .22, tb=(1,), n=3, s=.5); [k.rod(HO12, (x, 0, -.62), (x, .74, -.62), .045, 5) for x in (-1.7, -.6, .6, 1.7)]
    zelt(k, (-1.55, 0, .45), .52, .5, .6, 8, kn=.8); zelt(k, (1.55, 0, .45), .52, .5, .6, 8, kn=.8); platz12(k, (0, 0, 1.05), 1.9, 1.3); puppe12(k, (-.5, .05, .85), .2, 1.15); puppe12(k, (.5, .05, 1.1), -.2, 1.15); kazan(k, (-1.5, 0, 1.6), .95); musk(k, (1.5, 0, 1.55), -.2, 4, .8); [sancak(k, (g * .95, 0, 2.02), 2.0, .46, 1.1, -g) for g in (1, -1)]; tug(k, (0, 0, 2.05), 1.4); k.mark('spots', (0, .05, 1.0), PI)
def n12_barracks_1(k):                                                  # Große Kaserne: Bogengang über zwei Flügel, Kuppel über dem Tor, Exerzierplatz
    bod12(k); z = -1.35; bx(k, KALK2, (0, 0, z), (4.3, .14, 1.6)); bx(k, KALK, (0, .14, z - .2), (4.1, 1.0, 1.1)); arkade(k, (0, .14, z + .72), 4.1, .85, 6, .42, 0, .18); platte(k, (0, 1.14, z + .02), 4.25, 1.55, .08); bx(k, KALK, (0, 1.2, z - .1), (1.25, .5, 1.1)); kachel(k, (0, 1.38, z + .45), 1.15, .18); kuppel(k, (0, 1.68, z - .1), .58, .52, 10, (0,), .16, knauf=1., rows=3); [kuppel(k, (g * 1.35, 1.22, z - .05), .42, .34, 8, (0,), .08, knauf=.7, rows=3) for g in (1, -1)]
    platz12(k, (0, 0, .85), 2.3, 1.5); [puppe12(k, (x, .05, q), r, 1.15) for x, q, r in ((-.7, .6, .2), (0, 1.0, 0), (.7, .6, -.2))]; kazan(k, (-1.75, 0, .35), 1.0); kazan(k, (-1.75, 0, 1.15), .8); musk(k, (1.7, 0, .45), -PI / 2, 5, 1.0); rschild(k, (1.65, .2, 1.3), .19, -.5); rschild(k, (1.45, .2, 1.55), .19, -.3); [mauer12(k, *q, .42) for q in (((-2.15, 2.1), (-.7, 2.1)), ((.7, 2.1), (2.15, 2.1)))]; [sancak(k, (g * .72, 0, 2.02), 2.2, .48, 1.2, g) for g in (1, -1)]; tug(k, (-.95, .14, -.4), 1.45); tug(k, (.95, .14, -.4), 1.45); rueck(k, z - .75, (-1.5, -.75, 0, .75, 1.5)); k.mark('spots', (0, .05, 1.0), PI)
def ziel12(k, p, r=.28, ry=0):
    """Scheibe auf geschnitztem Gestell mit Kachelblau und Spielerfarbe"""
    with k.at(p, ry):
        [k.beam(HO12, (g * r, 0, .06), (g * r * .75, r * 2 + .3, -.14), .05, .05, 0) for g in (1, -1)]; k.beam(HO12, (0, 0, -.4), (0, r * 1.8, -.12), .05, .05, 0)
        with k.at((0, r + .2, 0), 0, 1, -.22): ori(k, [(math.sin(i / 10 * TAU) * r, math.cos(i / 10 * TAU) * r, -.05) for i in range(10)], HO13, (0, 0, -1)); rng(k, HO13, (0, 0, -.07), r, .07, 10); [disc(k, c, (0, 0, .006 + i * .007), r * q, 10) for i, (c, q) in enumerate(((WEIS, .93), (T, .78), (WEIS, .52), (T, .3), (GOLD, .12)))]; arrows(k, [(.11, .09)])
def bogen12(k, p, ry=0, n=3):
    """Ständer mit stark geschwungenen Reflexbögen und Köcher"""
    with k.at(p, ry):
        w = n * .24 + .06; [bx(k, HO12, (g * w / 2, 0, 0), (.05, .6, .14)) for g in (1, -1)]; bx(k, T, (0, .5, 0), (w, .07, .05))
        for i in range(n): x = -w / 2 + .15 + i * .24; k.tube([0x9a3a26, 0x2f4f7a, 0x7a4426][i % 3], [(x, .12, .12), (x, .2, .05), (x, .34, .16), (x, .46, .1), (x, .58, .16), (x, .72, .05), (x, .8, .12)], .02, 3); k.rod(0xf2ede0, (x, .12, .12), (x, .8, .12), .006, 3)
        lat(k, [(.05, 0), (.07, .3)], T, 6, (w / 2 + .14, .02, .05), cap=DUN); [k.rod(CUT, (w / 2 + .14 + u, .28, .05), (w / 2 + .14 + u * 1.8, .5, .04), .01, 3) for u in (-.03, 0, .03)]
def n12_range_0(k):                                                     # Schießplatz: offene Schützenhalle aus Holz, Scheiben, Reichweitensteine
    bod12(k); bx(k, KALK2, (0, 0, -1.5), (3.2, .12, 1.2)); bx(k, HO13, (0, .1, -2.0), (3.0, .85, .06)); [(k.rod(HO12, (x, .1, -1.0), (x, 1.02, -1.0), .05, 5), bx(k, KALK2, (x, .1, -1.0), (.13, .08, .13))) for x in (-1.45, -.5, .5, 1.45)]; bx(k, HO12, (0, .95, -1.0), (3.1, .1, .1)); dach12(k, (0, 1.02, -1.5), 3.1, 1.1, .62, .28, tb=(1,), n=3, s=.5); [haengt(k, (x, .42, -.97), .34, .5) for x in (-.98, 0, .98)]
    [ziel12(k, (x, 0, zz), .29, -x * .08) for x, zz in ((-1.5, -.1), (-.5, -.35), (.5, -.35), (1.5, -.1))]; [(lat(k, [(.11, 0), (.09, .42), (.12, .46), (0, .62)], [WEIS, WEIS, GOLD], 6, (x, 0, zz)), lat(k, [(.104, .2), (.1, .3)], T, 6, (x, 0, zz), cap=False)) for x, zz in ((-1.9, .75), (1.9, .75))]; bogen12(k, (-.8, 0, 1.85), 0, 3); bogen12(k, (.8, 0, 1.85), 0, 3); teppich(k, (0, 0, 1.35), .95, .55); [teppich(k, (g * 1.35, 0, 1.3), .8, .5) for g in (1, -1)]; [sancak(k, (g * 1.95, 0, 1.95), 2.0, .46, 1.1, -g) for g in (1, -1)]; k.mark('spots', (0, 0, 1.5), PI)
def n12_range_1(k):                                                     # Schützenhof: Bogenhalle mit Kuppelkiosk, Scheiben, Musketen, Prunkzelt
    bod12(k); z = -1.45; bx(k, KALK2, (.4, 0, z), (3.5, .12, 1.25)); arkade(k, (.4, .12, z + .5), 3.3, .85, 4, .9, 0, .2, innen=PU12); platte(k, (.4, 1.16, z + .05), 3.45, 1.15, .08); dach12(k, (.4, 1.22, z + .05), 3.1, .8, .45, .1, tb=(0,), n=2, s=.5); turm12(k, (-1.75, 0, -1.45), .4, 1.75, .85, 8, band=1, kn=1.); [ziel12(k, (x, 0, -.3), .29, -x * .08) for x in (-.85, .05, .95, 1.8)]; zelt(k, (-1.55, 0, .55), .52, .55, .62, 8, kn=.8); bogen12(k, (.15, 0, 1.9), 0, 3); musk(k, (1.4, 0, 1.75), -.15, 4, .85); [teppich(k, (x, 0, 1.3), .62, .7) for x in (-.35, .55)]; rschild(k, (2.0, .2, .75), .18, -.9); [sancak(k, (g * 1.98, 0, 1.98), 2.2, .48, 1.2, -g) for g in (1, -1)]; tug(k, (-.95, 0, 1.75), 1.4); bx(k, PU12, (.4, .1, z - .42), (3.3, 1.0, .08)); [bx(k, PU12, (.4 + g * 1.62, .1, z), (.07, .95, .85)) for g in (1, -1)]; rueck(k, z - .46, (-.6, .4, 1.4)); k.mark('spots', (0, 0, 1.5), PI)
def n12_stable_0(k):                                                    # Stall mit breitem Ziegeldach, Koppel, Kamel
    bod12(k); bx(k, PU12, (0, 0, -1.6), (3.7, .95, .85)); boxen(k, (0, 0, -1.16), 4, 3.6, .85, (0x8a5a34, 0xe6dccb, None, 0x4a3426), HO13, HO12); [k.rod(HO12, (-1.8 + .9 * i, 0, -.72), (-1.8 + .9 * i, .96, -.72), .05, 5) for i in range(5)]; bx(k, HO12, (0, .88, -.72), (3.7, .09, .1)); dach12(k, (0, .97, -1.35), 3.7, 1.35, .65, .2, tb=(1,), n=3, s=.5); R = 2.05
    [k.rod(HO12, (x, 0, q), (x, .5, q), .04, 4) for x in (-R, R) for q in (-.4, .4, 1.2, 2.0)]; [k.rod(HO13, (x, y, -.4), (x, y, 2.0), .028, 4) for x in (-R, R) for y in (.22, .42)]; [[k.rod(HO13, (a, y, 2.0), (b, y, 2.0), .028, 4) for a, b in ((-R, -.55), (.55, R))] for y in (.22, .42)]; [k.rod(HO12, (x, 0, 2.0), (x, .5, 2.0), .04, 4) for x in (-1.3, -.55, .55, 1.3)]; nag(k, (-.95, 0, .75), 1.1, 0xa86a3c, 1.12); nag(k, (.95, 0, .95), -2.2, 0xd2a468, 1.15, kind='camel'); trough(k, (-1.65, 0, .5), PI / 2, .95, KALK2); [hayb(k, (1.65, y, z), PI / 2 + r) for y, z, r in ((0, -.05, 0), (0, .3, .1), (.24, .12, -.1))]; [sancak(k, (g * .75, 0, 2.02), 2.0, .46, 1.1, g) for g in (1, -1)]; k.mark('spots', (0, 0, .5), PI)
def n12_stable_1(k):                                                    # Marstall: Bogenstall mit Kuppeltürmchen, Brunnen, gesattelte Pferde
    bod12(k); z = -1.45; bx(k, KALK, (0, 0, z - .1), (4.1, 1.05, 1.0)); boxen(k, (0, .05, z + .4), 5, 4.0, .8, (0xe6dccb, 0x4a3426, 0xa86a3c, None, 0x8a5a34), HO13, HO12); arkade(k, (0, 0, z + .92), 4.1, .95, 5, .5, 0, .2, hinten=False); ori(k, [(-2.05, 1.14, z + .92), (2.05, 1.14, z + .92), (2.05, 1.14, z + .4), (-2.05, 1.14, z + .4)], HO12, (0, -1, 0)); platte(k, (0, 1.13, z + .16), 4.25, 1.65, .08); dach12(k, (0, 1.2, z + .1), 3.7, 1.15, .5, .12, tb=(0,), n=2, s=.5); kuppel(k, (0, 1.5, z + .1), .42, .4, 10, (), .28, 8, knauf=.8, rows=3)
    nag(k, (-.85, 0, .7), 1.1, 0xe6dccb, 1.12); nag(k, (.75, 0, 1.15), -2.1, 0xa86a3c, 1.12); nag(k, (.95, 0, .1), -1.3, 0x3a2c24, 1.1); becken(k, (-1.55, 0, 1.1), .36, .26, False); [hayb(k, (1.75, y, q), PI / 2 + r) for y, q, r in ((0, .9, 0), (0, 1.25, .1), (.24, 1.08, -.1))]; [mauer12(k, *q, .42) for q in (((-2.15, 2.1), (-.65, 2.1)), ((.65, 2.1), (2.15, 2.1)))]; [sancak(k, (g * .68, 0, 2.02), 2.2, .48, 1.2, g) for g in (1, -1)]; rueck(k, z - .6, (-1.5, -.75, 0, .75, 1.5)); k.mark('spots', (0, 0, .5), PI)
def bude12(k, p, ry=0, w=1.15, art=0):
    """Basarstand: gewölbte Stoffbahnen, Zackenborte, Ware"""
    with k.at(p, ry):
        [k.rod(HO12, (g * w / 2, 0, z), (g * w / 2, .92, z), .03, 4) for g in (1, -1) for z in (-.36, .36)]; m = 5; A = [(-.46, .86), (-.2, 1.12), (.2, 1.12), (.48, .86)]
        for i in range(m):
            a, b = -w / 2 - .08 + (w + .16) * i / m, -w / 2 - .08 + (w + .16) * (i + 1) / m; c = T if i % 2 == 0 else 0xf6eeda; [zwei(k, [(a, y0, z0), (b, y0, z0), (b, y1, z1), (a, y1, z1)], c) for (z0, y0), (z1, y1) in zip(A, A[1:])]; zwei(k, [(a, .86, .48), ((a + b) / 2, .72, .5), (b, .86, .48)], c)
        bx(k, HO13, (0, 0, .1), (w - .05, .36, .42)); teppich(k, (0, .3, .1), w * .95, .46) if art == 0 else bx(k, 0xf2e4c0, (0, .36, .1), (w, .02, .48)); qd(k, T, (0, .06, .315), (w * .7, .22))
        if art == 0: [k.cyl(c, (x, .46, -.08), .065, .34, 6, 1, (PI / 2, 0, 0), m=mt(c)) for x, c in ((-.36, BLAU), (-.18, T), (0, 0xe0b040), (.18, TUER), (.36, T))]
        elif art == 1: [lat(k, [(.085, 0), (.085, .05), (0, .16)], [0x9a7a50, c], 7, (-.42 + (i % 5) * .21, .38, .0 + (i // 5) * .19)) for i, c in enumerate((0xc8502c, 0xe8b030, 0x8a5a34, 0x7a9a3c, 0xd8782c, 0xb03a2c, 0xf0d070, 0x5f8a3c, 0xc8502c, 0xe8b030))]
        elif art == 2: [kanne(k, (-.4 + i * .27, .38, .02 + (i % 2) * .12), .8, (KUPF, GOLD)[i % 2]) for i in range(4)]
        else: [lat(k, [(.05, 0), (.1, .03), (.11, .05)], [WEIS, BLAU], 8, (-.36 + i * .24, .38, .2), cap=WEIS) for i in range(4)]; [lat(k, [(.04, 0), (.08, .08), (.035, .18), (.05, .22)], [BLAU, WEIS, TUER], 7, (-.36 + i * .24, .38, -.02), cap=DUN) for i in range(4)]
def n12_market_0(k):                                                    # Basar: Stände unter gestreiften Tüchern, Kamel, Teppichgestell
    bod12(k); haus12(k, (-.3, 0, -1.55), 2.6, 1.0, .9, 0, 'F.F', 'F', None, PU12, .14); bogen(k, (-.3, 0, -1.05), .5, .64, DUN, None, ZIER, WEIS, .08); dach12(k, (-.3, .9, -1.55), 2.6, 1.0, .55, .24, tb=(1,), n=2, s=.5); bude12(k, (-1.4, 0, .1), .3, 1.1, 1); bude12(k, (1.35, 0, .0), -.3, 1.1, 2); bude12(k, (0, 0, 1.45), 0, 1.15, 3)
    with k.at((1.55, 0, 1.45), -.35): [k.rod(HO12, (g * .42, 0, 0), (g * .42, .95, 0), .028, 4) for g in (1, -1)]; k.rod(HO12, (-.5, .95, 0), (.5, .95, 0), .025, 4); zwei(k, [(-.34, .12, .05), (.34, .12, .05), (.34, .97, .02), (-.34, .97, .02)]); [qd(k, c, (0, .2 + i * .06, .056 + i * .006 - i * .003), (.54 - i * .12, .66 - i * .12)) for i, c in enumerate((0xf2e4c0, BLAU, 0xf2e4c0, T))]
    nag(k, (-1.15, 0, 1.3), .9, 0xd2a468, 1.1, kind='camel'); sacks12(k, (1.55, 0, -1.2), 1.05); sacks12(k, (-.62, 0, .55), .9); [sancak(k, (g * 2.0, 0, 2.0), 2.0, .46, 1.1, -g) for g in (1, -1)]; k.mark('spots', (.1, 0, .9), PI)
def n12_market_1(k):                                                    # Gedeckter Basar: Halle mit Kuppelreihe, Tor, Stände, Springbrunnen
    bod12(k); z = -1.35; bx(k, KALK, (0, 0, z - .1), (4.1, 1.15, 1.35)); [bogen(k, (x, 0, z + .575), .5, .8, GL if x else DUN, None, ZIER, WEIS, .07, 'g' if x else 'v') for x in (-1.64, -.82, .82, 1.64)]; bx(k, KALK, (0, 0, z + .1), (.95, 1.42, 1.3)); bogen(k, (0, 0, z + .75), .6, 1.0, DUN, None, ZIER, WEIS, .09); kachel(k, (0, 1.2, z + .75), .9, .16); platte(k, (0, 1.14, z - .1), 4.2, 1.45, .08); [kuppel(k, (x, 1.22, z - .1), .5, .42, 8, (0,), .08, knauf=.7, rows=3) for x in (-1.5, 1.5)]; kuppel(k, (0, 1.42, z - .05), .62, .55, 10, (0,), .14, knauf=1., rows=3); [haengt(k, (x, .4, z + .6), .26, .56) for x in (-1.23, 1.23)]
    bude12(k, (-1.45, 0, .35), .35, 1.05, 0); bude12(k, (1.45, 0, .35), -.35, 1.05, 1); bude12(k, (-1.2, 0, 1.6), .12, 1.05, 3); bude12(k, (1.2, 0, 1.6), -.12, 1.05, 2); becken(k, (0, 0, .7), .36, .22); sacks12(k, (-.35, 0, 1.75), .9); [sancak(k, (g * 2.08, 0, 2.02), 2.2, .48, 1.2, -g) for g in (1, -1)]; rueck(k, z - .775, (-1.5, -.75, 0, .75, 1.5)); k.mark('spots', (.1, 0, 1.4), PI)
def laute(k, p, ry=0, s=1.):
    """Laute auf dem Ständer: Klang gehörte zur Heilung"""
    with k.at(p, ry, s): k.beam(HO12, (-.1, 0, 0), (0, .3, -.08), .03, .03, 0); k.beam(HO12, (.1, 0, 0), (0, .3, -.08), .03, .03, 0); k.add([(.0, .02, .06), (.14, .12, .04), (.13, .28, .01), (.0, .4, -.02), (-.13, .28, .01), (-.14, .12, .04)], [(0, 1, 2, 3, 4, 5)], 0xe0a860); k.blob(0x8a4a2a, (0, .18, -.0), (.13, .17, .05), 0, 0); k.rod(HO12, (0, .36, .0), (0, .66, -.08), .022, 4); k.beam(HO12, (0, .65, -.07), (0, .68, -.17), .03, .03, 0)
def n12_temple_0(k):                                                    # Haus der Heilung: Holzpavillon mit Heilquelle, Kräuter, Lager, Laute
    bod12(k); haus12(k, (0, 0, -1.5), 2.8, 1.05, .9, 0, 'B.B', 'B', None, PU12, .16); bogen(k, (0, 0, -.975), .5, .64, DUN, None, BLAU, WEIS, .08); dach12(k, (0, .9, -1.5), 2.8, 1.05, .62, .26, tb=(1,), n=2, s=.5); kuppel(k, (0, 1.22, -1.5), .42, .38, 10, (), .22, knauf=.8, rows=3)
    bx(k, KALK2, (0, 0, .75), (1.5, .08, 1.3)); lat(k, [(.5, .06), (.48, .28), (.4, .28), (.4, .22)], [BLAU, WEIS, KALK2], 8, (0, 0, .75), PI / 8, cap=0x4fc7a8); lat(k, [(.05, .22), (.04, .42), (.13, .48)], WEIS, 7, (0, 0, .75), cap=0x9fead0); k.mark('smoke', (0, .5, .75)); [lager12(k, (g * 1.75, 0, .05), g * .1) for g in (1, -1)]; kraeuter(k, (-1.5, 0, 1.15), .3, 1.0, c=HO12); [beet(k, (x, 0, 1.8), 1.15, .48, 5, 0, (0xe8e4f4, 0x7fae4a, 0xb06ad0, 0xf6d23c), KALK) for x in (-.95, .95)]; laute(k, (1.3, 0, 1.05), -.5, 1.1); jug(k, (1.7, 0, 1.0), 1.1, WEIS, BLAU); [sancak(k, (g * 1.95, 0, 2.0), 1.95, .44, 1.05, -g) for g in (1, -1)]; k.mark('spots', (0, 0, 1.45), PI)
def lager12(k, p, ry=0):
    """Ruhebett mit Polstern"""
    with k.at(p, ry): bx(k, HO13, (0, 0, 0), (.48, .14, .95)); bx(k, WEIS, (0, .14, 0), (.42, .06, .88)); bx(k, T, (0, .15, .14), (.44, .075, .56)); bx(k, GOLD, (0, .155, -.12), (.445, .075, .04)); k.cyl(BLAU, (-.18, .25, -.33), .07, .36, 6, 1, (0, 0, -PI / 2))
def n12_temple_1(k):                                                    # Großes Heilhaus: achteckiger Kuppelbau mit Bogengängen, Wasserbecken, Kräutergärten
    bod12(k); z = -1.1; bx(k, KALK2, (0, 0, z), (4.0, .16, 1.95)); bx(k, KALK, (0, .14, z - .35), (3.8, .95, 1.1)); arkade(k, (-1.3, .14, z + .7), 1.3, .78, 2, .5, 0, .18); arkade(k, (1.3, .14, z + .7), 1.3, .78, 2, .5, 0, .18); platte(k, (0, 1.08, z + .05), 3.95, 1.75, .08); lat(k, [(.98, .14), (.94, 1.75)], PU12, 8, (0, 0, z + .1), PI / 8, cap=False); lat(k, [(1.04, 1.72), (1.04, 1.82)], WEIS, 8, (0, 0, z + .1), PI / 8, cap=LEAD['c'])
    for i in range(-1, 2):
        a = i * PI / 4; q = .9
        with k.at((0, 0, z + .1), a): bogen(k, (0, .14 if not i else 1.2, q), .55 if not i else .3, .88 if not i else .42, DUN if not i else GL, None, BLAU, WEIS, .08 if not i else .05, 'v' if not i else 'g')
    kachel(k, (0, 1.28, z + 1.02), .62, .2); kuppel(k, (0, 1.82, z + .1), .88, .8, 12, (0,), .12, knauf=1.2); [kuppel(k, (g * 1.45, 1.16, z - .1), .42, .34, 8, (0,), .08, knauf=.7, rows=3) for g in (1, -1)]
    lat(k, [(.62, 0), (.6, .22), (.5, .22), (.5, .16)], [BLAU, WEIS, KALK2], 8, (0, 0, .95), PI / 8, cap=0x4fc7a8); lat(k, [(.06, .16), (.05, .4), (.17, .47)], WEIS, 7, (0, 0, .95), cap=0x9fead0); k.mark('smoke', (0, .5, .95)); [lager12(k, (g * 1.8, 0, .3), g * .1) for g in (1, -1)]; kraeuter(k, (-1.4, 0, 1.2), .3, .9, .9, 3, HO12); laute(k, (1.25, 0, 1.1), -.5, 1.15); [beet(k, (x, 0, 1.85), 1.15, .45, 5, 0, (0xe8e4f4, 0x7fae4a, 0xb06ad0, 0xf6d23c), KALK) for x in (-1.0, 1.0)]; [obaum(k, (g * 1.95, 0, 1.25), .85) for g in (1, -1)]; [sancak(k, (g * 1.98, 0, 2.05), 2.1, .46, 1.15, -g) for g in (1, -1)]; rueck(k, z - .9, (-1.4, -.7, 0, .7, 1.4)); k.mark('spots', (0, 0, 1.6), PI)
# ---------- Osmanen: Werkstätten, Türme, Lager
def korb12(k, p, s=1.):
    """Schanzkorb"""
    with k.at(p, 0, s): lat(k, [(.19, 0), (.2, .25), (.19, .5)], [0xb08a50, 0xc49c5e], 8, cap=0x8a6a42); [lat(k, [(.207, y), (.207, y + .05)], 0x8a6a3a, 8, cap=False) for y in (.1, .34)]
def n12_siege_0(k):                                                     # Belagerungspark: Riesengeschütz auf Schlitten, Schanzkörbe, Mörser, Werkdach
    bod12(k); [k.rod(HO12, (x, 0, q), (x, .98, q), .055, 5) for x in (-1.8, -.4, 1.0) for q in (-1.95, -.95)]; bx(k, HO13, (-.4, 0, -2.0), (2.8, .85, .05)); dach12(k, (-.4, .98, -1.45), 2.9, 1.1, .6, .22, gi=0, tb=(1,), n=3, s=.5); [bar(k, (-1.5 + i * .3, 0, -1.5 + (i % 2) * .22), 1.1, HO13) for i in range(4)]; planks_(k, (.3, 0, -1.4), 4, .5, .95); bx(k, HO13, (-.1, 0, -.95), (.8, .36, .3))
    with k.at((.35, 0, .35), -.12): [k.beam(HO12, (g * .32, .1, -1.2), (g * .32, .1, 1.1), .14, .16, 0) for g in (1, -1)]; [bx(k, HO13, (0, .16, q), (.95, .12, .16)) for q in (-.95, -.3, .4, .95)]; barr(k, (0, .55, -1.1), 2.1, .27, 0xa8763a, 10); [bx(k, T, (0, .28, q), (.62, .16, .13)) for q in (-.6, .5)]
    with k.at((-1.25, 0, .3), .25): bx(k, HO12, (0, .05, 0), (.6, .16, .7)); lat(k, [(.0, -.1), (.2, -.02), (.2, .16), (.24, .2), (.24, .5), (.27, .53), (.27, .6)], [0x8f6a38, 0x8f6a38, GOLD, 0xa8763a, GOLD, 0xa8763a], 9, (0, .24, 0), rx=.5, cap=DUN); [rad(k, (g * .36, .2, 0), .2, t=.07, c=HO12, c2=T) for g in (1, -1)]
    [korb12(k, (x, 0, q), 1.0) for x, q in ((-.65, 1.75), (-.2, 1.85), (1.0, 1.85), (1.42, 1.75))]; shot(k, (1.55, 0, .75), 4, .1, 0xb8b0a0); [sancak(k, (g * 1.98, 0, 1.98), 2.2, .48, 1.2, -g) for g in (1, -1)]; tug(k, (1.85, 0, -.6), 1.5); chip(k, -1.2, -.2, -.6, .2, 6); [k.rod(HO12, (1.75, .0, -1.2 + i * .14), (1.45, 1.1, -1.3 + i * .14), .022, 4) for i in range(3)]; k.mark('spots', (.3, 0, 1.6), PI)
def n12_tower_0(k):                                                     # Wachturm: Steinfuß, Holzplattform mit Gitter, breites Ziegeldach
    bod12(k, 2.85, 2.85, SAND12, 13, 4); h = 1.65; z = -.1; tier(k, (0, 0, z), 1.3, 1.3, 1.0, .08, KALK, KALK2, 3, .42, True); bogen(k, (0, 0, z + .65), .42, .72, DUN, None, ZIER, WEIS, .07); [k.beam(HO12, (a * .48, .95, z + b * .48), (a * .56, h, z + b * .56), .1, .1, 0) for a in (1, -1) for b in (1, -1)]; bx(k, HO13, (0, .98, z), (.8, .62, .8)); bx(k, HO12, (0, h - .08, z), (1.36, .08, 1.36))
    for i in range(4):
        with k.at((0, 0, z), i * PI / 2): bx(k, HO12, (0, h + .27, .63), (1.32, .05, .05)); zwei(k, [(-.62, h, .635), (.62, h, .635), (.62, h + .25, .635), (-.62, h + .25, .635)]); [ori(k, [(x, h + .03, .645), (x + .09, h + .13, .645), (x, h + .23, .645), (x - .09, h + .13, .645)], GOLD, (0, 0, 1)) for x in (-.36, 0, .36)]
    [k.rod(HO12, (a * .6, h, z + b * .6), (a * .6, h + .95, z + b * .6), .045, 5) for a in (1, -1) for b in (1, -1)]; dach12(k, (0, h + .95, z), 1.2, 1.2, .55, .3, tb=(1,), n=2, s=.6); alem(k, (0, h + 1.5, z), 1.); ladder(k, (.95, 0, z), (.66, h + .1, z), .26); sancak(k, (-1.22, 0, 1.15), 1.85, .4, 1.0, 1); korb12(k, (-1.1, 0, .2), .85); feuer12(k, (1.1, 0, 1.0)); k.mark('spots', (0, h, 0), 0)
def feuer12(k, p, s=1.):
    """Feuerschale aus Kupfer auf Steinsockel"""
    with k.at(p, 0, s): bx(k, KALK, (0, 0, 0), (.22, .3, .22)); lat(k, [(.08, .3), (.2, .42)], KUPF, 7, cap=DUN); k.ball(EMBER, (0, .45, 0), .11, 0, .2, m='g'); k.mark('fire', (0, .45, 0))
def n12_tower_1(k):                                                     # Achteckiger Steinturm: Kachelband, Bogenlaterne auf der Plattform, Bleikegel
    bod12(k, 2.85, 2.85, SAND12, 13, 3); h = 2.45; z = -.1; lat(k, [(.95, 0), (.86, .5), (.84, .52), (.72, h - .3)], [KALK2, WEIS, KALK], 8, (0, 0, z), PI / 8, cap=False); ap = math.cos(PI / 8); lat(k, [(.775, 1.5), (.755, 1.78)], T, 8, (0, 0, z), PI / 8, cap=False); [kachel(k, (math.sin(a) * .8 * ap, 1.2, z + math.cos(a) * .8 * ap), .58, .2, a) for a in [i * PI / 4 for i in range(8)]]; lat(k, [(.72, h - .32), (.92, h - .08), (.92, h), ], [KALK2, WEIS], 8, (0, 0, z), PI / 8, cap=KALK2); [bogen(k, (math.sin(a) * .74 * ap, 1.84, z + math.cos(a) * .74 * ap), .2, .3, DUN, a, WEIS, None, .04, seg=2) for a in (0, PI / 2, -PI / 2, PI)]
    with k.at((0, .0, z + .92)): bogen(k, (0, .02, -.1), .5, .86, HO13, None, ZIER, WEIS, .08)
    for i in range(8):
        a = (i + .5) * PI / 4; x, q = math.sin(a) * .84, math.cos(a) * .84; k.rod(WEIS, (x, h, z + q), (x, h + .82, z + q), .04, 5); b = a + PI / 4; k.beam(WEIS, (x, h + .24, z + q), (math.sin(b) * .84, h + .24, z + math.cos(b) * .84), .05, .05, 0); i % 2 and zwei(k, [(x, h + .02, z + q), (math.sin(b) * .84, h + .02, z + math.cos(b) * .84), (math.sin(b) * .84, h + .22, z + math.cos(b) * .84), (x, h + .22, z + q)])
    lat(k, [(.9, h + .8), (1.02, h + .86), (1.02, h + .9)], [HO13, WEIS], 8, (0, 0, z), PI / 8, cap=False); ori(k, [(math.sin(a) * .9, h + .8, z + math.cos(a) * .9) for a in [(i + .5) * PI / 4 for i in range(8)]], HO13, (0, -1, 0)); lat(k, [(1.02, h + .9), (.66, h + 1.18), (.34, h + 1.46), (0, h + 1.75)], [T, LEAD['c2'], LEAD['c']], 8, (0, 0, z), PI / 8); alem(k, (0, h + 1.7, z), .9); [sancak(k, (g * 1.22, 0, 1.15), 1.95, .42, 1.05, -g) for g in (1, -1)]; k.mark('spots', (0, h, 0), 0)
def saebel(k, p, ry=0, n=3, w=.8):
    """Säbel mit geschwungener Klinge am Ständer"""
    with k.at(p, ry):
        [bx(k, HO12, (g * w / 2, 0, 0), (.05, .72, .16)) for g in (1, -1)]; bx(k, T, (0, .62, 0), (w, .08, .06)); bx(k, HO12, (0, .2, 0), (w, .05, .05))
        for i in range(n): x = -w / 2 + w * (i + .5) / n; P = [(x - .02, .52), (x - .05, .36), (x - .02, .2), (x + .05, .06)]; [zwei(k, [(a, b, .06), (a + .05, b, .06), (c + (.05 if j < 2 else .0), d, .06), (c, d, .06)], STEEL) for j, ((a, b), (c, d)) in enumerate(zip(P, P[1:]))]; bx(k, GOLD, (x, .52, .06), (.14, .03, .04)); k.tube(DUN, [(x, .54, .06), (x + .01, .64, .06), (x + .05, .68, .06)], .018, 4)
def n12_arms_0(k):                                                      # Waffenschmiede: überkuppelte Esse, Säbel, Rundschilde, Spitzhelme
    bod12(k, 2.88, 2.88, SAND12, 13, 3); lat(k, [(.62, 0), (.58, .6), (.42, .95), (.2, 1.12), (.18, 1.75), (.24, 1.8)], [KALK, 0xb0623f, 0xa0553a, KALK2, WEIS], 8, (.65, 0, -.75), PI / 8, cap=DUN); bogen(k, (.65, .22, -.2), .42, .5, EMBER, None, ZIER, KALK2, .07, 'g'); k.mark('smoke', (.65, 1.9, -.75)); k.mark('fire', (.65, .35, -.15)); [k.rod(HO12, (x, 0, q), (x, .98, q), .045, 5) for x in (-1.15, -.05) for q in (-1.15, -.25)]; bx(k, HO13, (-.6, 0, -1.2), (1.2, .85, .05)); dach12(k, (-.6, .98, -.7), 1.25, 1.0, .5, .2, tb=(0,), n=2, s=.5)
    bx(k, HO13, (-.6, 0, -.85), (.95, .36, .4)); [helm12(k, (-.85 + i * .28, .36, -.85), 1.0) for i in range(3)]; anvil(k, (.3, 0, .3), .3); saebel(k, (-.75, 0, .5), .15, 3, .85); bx(k, HO12, (1.1, 0, .35), (.3, .24, .7)); qz(k, 0x3f7f95, (1.1, .245, .35), (.22, .6)); [rschild(k, (x, .2, 1.15), .19, r) for x, r in ((-.35, .1), (.1, 0), (.55, -.1))]; bar(k, (1.15, 0, .95), 1., HO13); sancak(k, (-1.25, 0, 1.15), 1.95, .42, 1.1, 1); [k.ball(DUN, (.75 + k.R(-.1, .1), .05, .05 + k.R(-.1, .1)), .06, 0) for _ in range(4)]; k.mark('spots', (.1, 0, .5), .4)
def helm12(k, p, s=1., nase=False, c=0x9aa4ae):
    """Spitzhelm mit Goldband"""
    with k.at(p, 0, s): lat(k, [(.1, 0), (.1, .035), (.095, .06), (.06, .13), (.018, .18), (0, .25)], [GOLD, c, c, c, GOLD], 8)
def armill(k, p, s=1.):
    """Armillarsphäre auf Säule"""
    with k.at(p, 0, s):
        lat(k, [(.3, 0), (.26, .1), (.12, .14), (.09, .4), (.16, .46)], [KALK2, WEIS, KALK, WEIS], 8); [k.rod(GOLD, (math.sin(a) * .13, .44, math.cos(a) * .13), (math.sin(a) * .36, .88, math.cos(a) * .36), .022, 4) for a in (.78, 2.35, 3.93, 5.5)]; C = V3((0, .92, 0)); R = .42
        for nrm, q in (((0, 1, 0), R), ((1, 0, 0), R), ((0, .4, 1), R * .93), ((.45, .85, 0), R * .86)):
            u = V3(nrm).normalized(); a = u.cross(V3((.3, .2, .9))).normalized(); b = u.cross(a); P = [tuple(C + q * (math.cos(t) * a + math.sin(t) * b)) for t in [i / 12 * TAU for i in range(13)]]; k.tube(GOLD if q != R else BRONZE, P, .022, 3)
        k.ball(BLAU, tuple(C), .1, 1); k.rod(GOLD, (0, .5, 0), (0, 1.36, 0), .014, 3)
def n12_know_0(k):                                                      # Haus der Sterne: kleiner Kuppelbau, Armillarsphäre, Quadrant, Bücher
    bod12(k, 2.88, 2.88, SAND12, 13, 3); bx(k, KALK2, (-.35, 0, -.65), (1.75, .12, 1.45)); haus12(k, (-.35, .12, -.7), 1.45, 1.15, .9, 0, None, 'B', None, PU12); bogen(k, (-.35, .12, -.125), .46, .7, DUN, None, BLAU, WEIS, .07); [bogen(k, (-.35 + g * .5, .4, -.125), .2, .38, GL, None, WEIS, BLAU, .045, 'g') for g in (1, -1)]; platte(k, (-.35, 1.02, -.7), 1.6, 1.3, .08); kachel(k, (-.35, .88, -.12), 1.4, .13); kuppel(k, (-.35, 1.1, -.7), .55, .5, 12, (0,), .2, 8, knauf=1.)
    armill(k, (.8, 0, .55), .95)
    with k.at((.95, 0, -.75), -.5): [k.rod(HO12, (0, 0, .25 * g), (0, .5, 0), .03, 4) for g in (1, -1)]; k.add([(-.35, .45, .0)] + [(-.35 + .75 * math.cos(a), .45 + .75 * math.sin(a), 0) for a in (0, .39, .78, 1.17, 1.57)], [(0, 1, 2, 3, 4, 5), (5, 4, 3, 2, 1, 0)], GOLD); [k.add([(-.35, .45, .012)] + [(-.35 + .6 * math.cos(a), .45 + .6 * math.sin(a), .012) for a in (.06, .39, .78, 1.17, 1.5)], [(0, 1, 2, 3, 4, 5)], 0xf2e4c0)]; k.rod(ZIER, (-.35, .45, .03), (.12, 1.02, .03), .018, 4)
    teppich(k, (-.4, 0, .75), .7, .9); bx(k, HO13, (-.4, .07, .75), (.5, .16, .3)); book(k, (-.4, .23, .75), 1.0, 0, .15, BLAU); [bx(k, c, (.12, .0 + i * .07, .85), (.26 - i * .02, .065, .2), (0, i * .2, 0)) for i, c in enumerate((ZIER, T, BLAU, 0x5f8a3c))]; obaum(k, (-1.2, 0, .15), .7); sancak(k, (-1.28, 0, 1.2), 1.9, .4, 1.05, 1); k.mark('spots', (0, 0, .95), PI)
def n12_castle_0(k):                                                    # Festung: runde Ecktürme mit Bleikegeln, Zinnenmauern, hoher Hauptturm, Doppelturmtor
    gnd(k, 5.9, 5.9, SAND12, 18, 3, 2, KALK2); R = 2.4; z = -.75; hs = 1.45
    [(turm12(k, (a * R, 0, b * R), .52, 2.15 if b < 0 else 1.95, .95, 8, band=1, kn=1.), zk(k, (a * R, (2.15 if b < 0 else 1.95), b * R), .6, 8, PI / 8)) for a in (1, -1) for b in (1, -1)]
    def mauer(a, b):
        L = math.dist(a, b)
        with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])): tier(k, (0, 0, 0), L, .42, hs - .25, .04, KALK, KALK2, 3, .6, False, sides=(0, 2)); pl(k, T, (0, hs - .42, 0), (L, .16, .19)); pl(k, T, (0, hs - .42, 0), (L, .16, .19), PI); bx(k, WEIS, (0, hs - .25, 0), (L, .07, .5)); [zinne(k, (-L / 2, g * .19), (L / 2, g * .19), hs - .18, max(2, round(L / .42)), .24, .28, .1) for g in (1, -1)]
    mauer((-R + .42, R), (-1.05, R)); mauer((1.05, R), (R - .42, R)); mauer((R, R - .42), (R, -R + .42)); mauer((-R, -R + .42), (-R, R - .42)); mauer((R - .42, -R), (-R + .42, -R))
    # Hauptturm
    tier(k, (0, 0, z), 2.5, 2.1, 1.5, .1, KALK, KALK2, 3, .62, True); bx(k, WEIS, (0, 1.48, z), (2.42, .08, 2.02)); [zinne(k, a, b, 1.56, n, .22, .26, .1) for a, b, n in (((-1.13, z + .93), (1.13, z + .93), 6), ((1.13, z + .93), (1.13, z - .93), 5), ((-1.13, z - .93), (-1.13, z + .93), 5), ((1.13, z - .93), (-1.13, z - .93), 6))]
    bogen(k, (0, 0, z + 1.06), .62, .95, DUN, None, ZIER, WEIS, .1); [bogen(k, (x, .55, z + 1.03), .26, .48, GL, None, WEIS, BLAU, .05, 'g') for x in (-.75, .75)]; lat(k, [(.86, 1.5), (.8, 3.1), (.95, 3.2), (.95, 3.28)], [KALK, KALK2, WEIS], 8, (0, 0, z), PI / 8, cap=KALK2); ap = math.cos(PI / 8); lat(k, [(.845, 2.0), (.835, 2.24)], T, 8, (0, 0, z), PI / 8, cap=False); [kachel(k, (math.sin(a) * .835 * ap, 2.34, z + math.cos(a) * .835 * ap), .6, .2, a) for a in [i * PI / 4 for i in range(-2, 3)]]; [bogen(k, (math.sin(a) * .815 * ap, 2.62, z + math.cos(a) * .815 * ap), .24, .4, GL, a, WEIS, BLAU, .045, 'g', seg=2) for a in [i * PI / 4 for i in range(-2, 3)]]
    zk(k, (0, 3.28, z), .9, 8, PI / 8); lat(k, [(.62, 3.28), (.6, 3.75), (.8, 3.82)], [KALK, WEIS], 8, (0, 0, z), PI / 8, cap=False); lat(k, [(.8, 3.82), (.54, 4.25), (.27, 4.7), (0, 5.15)], [T, LEAD['c2'], LEAD['c']], 8, (0, 0, z), PI / 8); alem(k, (0, 5.1, z), 1.4)
    [turm12(k, (g * .8, 0, R + .05), .34, 1.75, .85, 8, band=1) for g in (1, -1)]; bx(k, KALK, (0, 1.12, R), (1.1, .42, .4)); bogenrand(k, (0, 0, R + .21), .92, 1.18, .09, .4); kachel(k, (0, 1.36, R + .2), .88, .15); zinne(k, (-.55, R + .1), (.55, R + .1), 1.54, 3, .24, .26, .1); kanone(k, (-1.35, 0, 1.2), -.2, .75); kanone(k, (1.35, 0, 1.2), .2, .75); shot(k, (-1.75, 0, .6), 3, .075, 0x4a4b50); [sancak(k, (g * .72, 0, .85), 2.5, .5, 1.3, g) for g in (1, -1)]; zelt(k, (1.75, 0, .25), .4, .42, .5, 8, leinen=False, kn=.7); k.mark('spots', (0, 0, 2.95), PI)
def zk(k, p, r, n, ph=0.):
    """Zinnenkranz auf rundem Turm"""
    x, y, z = p
    for i in range(n): a, b = ph + (i + .18) * TAU / n, ph + (i + .82) * TAU / n; zinne(k, (x + math.sin(a) * r, z + math.cos(a) * r), (x + math.sin(b) * r, z + math.cos(b) * r), y, 1, 2 * r * math.sin(PI / n) * .62, .26, .09)
def n12_store_0(k):                                                     # Speicher: Gewölbehalle mit drei Toren, Säcke, Krüge, Kamel
    bod12(k, 4.4, 2.88, SAND12, 13, 4); z = -.75; bx(k, KALK, (-.4, 0, z), (3.3, .95, 1.1)); [bogen(k, (x, 0, z + .55), .62, .78, DUN, None, ZIER, WEIS, .08) for x in (-1.5, -.4, .7)]; [(sck(k, (x - .12, .0, z + .72), 1.1), sck(k, (x + .14, 0, z + .75), 1.0)) for x in (-1.5,)]; platte(k, (-.4, .94, z), 3.42, 1.22, .08)
    for i in range(3):                                                  # Tonnendächer
        x = -1.5 + i * 1.1
        with k.at((x, 1.02, z)): A = [i_ / 6 * PI for i_ in range(7)]; [k.add([(-math.cos(a) * .48, math.sin(a) * .4, .56), (-math.cos(b) * .48, math.sin(b) * .4, .56), (-math.cos(b) * .48, math.sin(b) * .4, -.56), (-math.cos(a) * .48, math.sin(a) * .4, -.56)], [(0, 1, 2, 3)], T if j in (2, 3) else LEAD['c'] if j % 2 else LEAD['c2'], 't' if j in (2, 3) else 'v', jit=.03) for j, (a, b) in enumerate(zip(A, A[1:]))]; [ori(k, [(-math.cos(a) * .48, math.sin(a) * .4, g * .56) for a in A], PU12, (0, 0, g)) for g in (1, -1)]; bogen(k, (0, .06, .56), .18, .22, DUN, None, WEIS, None, .035, seg=2)
    [jug(k, (x, 0, q), s_, TERRA, BLAU) for x, q, s_ in ((.25, .0, 1.5), (.55, .12, 1.35), (.1, .28, 1.2))]; [crt(k, p, .34, r, f) for p, r, f in (((1.75, 0, -.95), .1, 0xe8843a), ((1.72, 0, -.5), -.1, 0x7fae4a), ((1.75, .34, -.75), .2, None))]; nag(k, (1.35, 0, .55), -1.9, 0xd2a468, 1.12, kind='camel'); sacks12(k, (-.75, 0, .55), 1.1); sacks12(k, (-1.75, 0, .6), 1.0, (0xf0e0b0, 0xd8a850, 0xf4efe2)); [sancak(k, (g * 2.05, 0, 1.2), 1.95, .42, 1.1, -g) for g in (1, -1)]; rueck(k, z - .55, (-1.5, -.4, .7), .25, .42, .5); k.mark('spots', (.2, 0, .9), PI)
def n12_wood_0(k):                                                      # Zimmerplatz: Sägebock, Stapel, Erkerrahmen im Bau
    bod12(k, 4.4, 2.88, SAND12, 13, 4); [k.rod(HO12, (x, 0, q), (x, .95, q), .05, 5) for x in (-2.0, -.95, .1) for q in (-1.2, -.4)]; dach12(k, (-.95, .95, -.8), 2.15, .9, .55, .16, gi=0, tb=(1,), n=3, s=.5); planks_(k, (-1.45, 0, -.8), 7, .5, .95); planks_(k, (-.4, 0, -.8), 5, .5, .85); logs_(k, (1.25, 0, -.95), 3, 4, 1.4, .115)
    [[k.beam(HO12, (x, 0, .55 + g * .26), (x, .62, .55 - g * .2), .07, .07, 0) for g in (1, -1)] for x in (-.75, .25)]; k.cyl(BARK, (-1.05, .5, .55), .12, 1.6, 8, 1, (0, 0, -PI / 2)); [k.cyl(CUT, (-.25 + g * .803 - .004, .5, .55), .11, .008, 8, 1, (0, 0, -PI / 2)) for g in (1, -1)]; saw2(k, (-.25, .22, .55), 0, .95, .4); chip(k, -1.0, .6, .2, 1.1, 3)
    with k.at((1.35, 0, .55), -.25): [k.beam(CUT, (x, 0, 0), (x, 1.05, 0), .08, .08, 0) for x in (-.5, 0, .5)]; [k.beam(CUT, (-.55, y, 0), (.55, y, 0), .08, .08, 0) for y in (.06, .55, 1.03)]; [k.beam(HO13, (g * .46, .1, .0), (g * .06, .52, .0), .05, .05, 0) for g in (1, -1)]; zwei(k, [(-.46, .62, .05), (-.04, .62, .05), (-.04, .98, .05), (-.46, .98, .05)]); k.beam(HO13, (.5, .8, 0), (.5, 0, -.45), .05, .05, 0)
    stp(k, (-1.75, 0, .65), 3, 3, .5, .08, PI / 2); bx(k, HO13, (.45, 0, 1.15), (.5, .28, .26)); bx(k, T, (.45, .28, 1.15), (.4, .03, .28)); [sancak(k, (x, 0, 1.22), 1.95, .42, 1.1, r) for x, r in ((-2.05, 1), (2.05, -1))]; k.mark('spots', (0, 0, 1.0), PI)
def n12_stone_0(k):                                                     # Steinmetzhof: Spitzbogen auf Lehrgerüst, Kranbock, Quader, Kachelplatten
    bod12(k, 4.4, 2.88, SAND12, 13, 4); [k.rock(mix(KALK, KALK2, k.R()), (x, 0, q), (a, h, b), 9) for x, q, a, h, b in ((-1.75, -.95, .5, 1.1, .4), (-1.2, -1.1, .42, .8, .3), (-2.0, -.45, .26, .55, .3))]
    with k.at((-.15, 0, -.65)):
        I, O = spitzb(1.15, 1.45, .42, 4), spitzb(1.6, 1.75, .42, 4); m = len(I) - 1
        for i in range(m):
            if i in (m // 2 - 1,): continue
            (a, b), (e, f) = (I[i], I[i + 1]), (O[i], O[i + 1]); c = ZIER if i % 2 else KALK; V = [(u, v, q) for q in (.2, -.2) for u, v in (a, e, f, b)]; k.add(V, [(0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2), (4, 0, 3, 7), (3, 2, 6, 7), (0, 4, 5, 1)], c)
        [k.beam(HO13, (g * .5, 0, 0), (g * .5, .9, 0), .08, .3, 0) for g in (1, -1)]; k.beam(HO13, (-.55, .86, 0), (.55, .86, 0), .08, .3, 0); [k.beam(HO13, (0, .86, 0), (g * .3, 1.22, 0), .06, .2, 0) for g in (1, -1)]; k.beam(HO13, (0, .86, 0), (0, 1.4, 0), .06, .2, 0)
    with k.at((1.35, 0, -.45)): [k.rod(HO12, a, (0, 1.85, 0), .05, 5) for a in ((-.55, 0, .45), (.55, 0, .45), (0, 0, -.7))]; k.cyl(T, (0, 1.58, 0), .13, .2, 7, m='t'); k.rod(ROPE, (0, 1.7, 0), (0, .95, 0), .018, 3); bx(k, KALK, (0, .52, 0), (.46, .36, .4)); [bx(k, ROPE, (x, .51, 0), (.03, .38, .42)) for x in (-.12, .12)]
    [bx(k, mix(KALK, KALK2, k.R()), (-1.55 + (i % 2) * .5, (i // 2) * .27, .35), (.46, .26, .4)) for i in range(3)]; [bx(k, KALK, (-.35 + i * .02, .0 + i * .05, .95), (.5, .045, .5), (0, i * .06, 0)) for i in range(3)]; qz(k, BLAU, (-.31, .146, .95), (.42, .42)); ori(k, [(-.31, .15, .77), (-.13, .15, .95), (-.31, .15, 1.13), (-.49, .15, .95)], WEIS); lat(k, [(.16, 0), (.11, .08), (.1, .6), (.17, .7), (.17, .76)], WEIS, 8, (.5, 0, .75)); bx(k, T, (.5, .76, .75), (.3, .02, .3)); [k.rock(KALK2, (k.R(.8, 1.7), 0, k.R(.7, 1.2)), k.R(.05, .09), 5) for _ in range(6)]; [sancak(k, (x, 0, 1.22), 1.95, .42, 1.1, r) for x, r in ((-2.05, 1), (2.05, -1))]; k.mark('spots', (-.4, 0, .5), PI)
def n12_harbor_0(k):                                                    # Werft: Bogenspeicher mit Kuppel, Galeere mit Lateinersegel, Kran, Kaimauer
    k.cull = False; k.ao = .9; k.aos = .62
    with k.at((0, 0, -1.5)): gnd(k, 4.42, 2.95, SAND12, 15, 3, 2, KALK2)
    k.cull = False; quay(k, -2.22, .45, -.6, .62, .22, KALK2, KALK); quay(k, 1.5, 2.22, -.6, .62, .22, KALK2, KALK); jetty(k, -2.2, -1.42, .62, 3.0, 0, poles=2); jetty(k, 1.54, 2.2, .62, 3.0, 0, poles=2); bx(k, KALK, (-1.05, 0, -1.85), (2.1, 1.05, 1.15)); [bogen(k, (x, 0, -1.27), .5, .78, DUN, None, ZIER, WEIS, .07) for x in (-1.72, -1.05, -.38)]; kachel(k, (-1.05, .86, -1.27), 2.0, .13); platte(k, (-1.05, 1.04, -1.85), 2.25, 1.3, .08); [kuppel(k, (x, 1.12, -1.85), .46, .4, 8, (0,), .08, knauf=.7, rows=3) for x in (-1.55, -.55)]
    slipway(k, 1.05, -2.6, .95, .95, True, 0); boat(k, (-.75, -.42, 1.85), .9, .28, .28, PI / 2, HO13, 5, .55)
    with k.at((-.75, -.25, 1.8), .3):                                   # Lateinersegel in Bahnen
        k.rod(HO12, (0, 0, 0), (0, 1.2, 0), .035, 5, .8); A, B, C = (-.62, .4), (.42, 1.6), (.6, .45); k.beam(HO12, (*A, .04), (*B, .04), .035, .035, 0); m = 5; L = lambda P, t: (A[0] + (P[0] - A[0]) * t, A[1] + (P[1] - A[1]) * t)
        for i in range(m): a, b = (i + .15 * (i == 0)) / m, (i + 1) / m; zwei(k, [(*L(B, a), .06), (*L(C, a), .08 + .16 * a * (1 - a)), (*L(C, b), .08 + .16 * b * (1 - b)), (*L(B, b), .06)], T if i % 2 == 0 else 0xf6eeda)
    towercrane(k, (-.35, .2, .0), 1.4, .95, 0, 1, 'crate'); netrack(k, (-1.98, .22, 1.45), PI / 2, .95, .66); fishbox(k, (-1.8, .22, .25), .15, .4); jug(k, (1.85, .22, .0), 1.4, TERRA, BLAU); [(k.rod(HO12, (x, .22, 2.8), (x, 1.0, 2.8), .035, 5), lat(k, [(.05, .98), (.09, 1.06), (.085, 1.18), (0, 1.3)], [GOLD, GL, GOLD], 6, (x, 0, 2.8), m=None)) for x in (-1.62, 1.72)]; [sancak(k, (x, 0, -.8), 2.05, .44, 1.15, r) for x, r in ((-2.08, 1), (2.06, -1))]; k.mark('spots', (-.6, .22, -.2), 0)
# ---------- Osmanen: Mauern und Tor
def n12_walls_c(k): k.ao = .6; tier(k, (0, 0, 0), .64, .64, .74, .05, KALK, KALK2, 2, .34, False); [(pl(k, BLAU, (0, .73, 0), (.54, .16, .27), i * PI / 2), ori(k, [(math.sin(i * PI / 2) * .276 + math.cos(i * PI / 2) * u, .81 + v, math.cos(i * PI / 2) * .276 - math.sin(i * PI / 2) * u) for u, v in ((-.1, 0), (0, -.05), (.1, 0), (0, .05))], WEIS, (math.sin(i * PI / 2), 0, math.cos(i * PI / 2)))) for i in range(4)]; bx(k, WEIS, (0, .88, 0), (.66, .11, .66)); lat(k, [(.35, .99), (.21, 1.14), (0, 1.28)], T, 8, ph=PI / 8); k.ball(GOLD, (0, 1.285, 0), .04, 0)
def mauerw12(k, x0=0., w=.75):
    """Mauerstück ab x0: Quader, Band in Spielerfarbe, Gesims, spitze Zinnen"""
    with k.at((x0 + w / 2, 0, 0)):
        for g in (0, PI):
            with k.at((0, 0, 0), g): courses(k, ((-w / 2, 0, .25), (w / 2, 0, .25), (w / 2, .52, .21), (-w / 2, .52, .21)), 2, .38, KALK, KALK2, .01, .02); qd(k, T, (0, .5, .205), (w, .16)); k.add([(-w / 2, .64, .205), (w / 2, .64, .205), (w / 2, .7, .25), (-w / 2, .7, .25)], [(0, 1, 2, 3)], KALK2); ori(k, [(-w / 2, 0, .24), (-w / 2, .7, .2), (-w / 2, .7, -.2), (-w / 2, 0, -.24)], KALK2, (-1, 0, 0))
        bx(k, WEIS, (0, .7, 0), (w, .06, .5)); n = max(1, round(w / .375)); [zinne(k, (-w / 2, g * .18), (w / 2, g * .18), .76, n, .25, .24, .1) for g in (1, -1)]
def n12_walls_a(k): k.ao = .6; mauerw12(k)
def n12_gates(k):                                                       # Tor: zwei achteckige Türme mit Bleikegeln, Spitzbogen mit Kacheln und Zinnen
    gnd(k, 4.4, 1.4, SAND12, 11, 2, 2, KALK2); k.ao = .9; ap = math.cos(PI / 8)
    for s in (1, -1):
        with k.at((s * 1.955, 0, 0)): mauerw12(k, -.295, .59)
        with k.at((s * 1.25, 0, 0)):
            lat(k, [(.56, 0), (.53, .3), (.5, .32), (.46, 2.05), (.58, 2.15), (.58, 2.22)], [KALK2, WEIS, KALK, KALK2, WEIS], 8, ph=PI / 8, cap=KALK2); lat(k, [(.5, 1.3), (.49, 1.56)], T, 8, ph=PI / 8, cap=False); zk(k, (0, 2.22, 0), .53, 8, PI / 8); lat(k, [(.42, 2.22), (.42, 2.42), (.54, 2.46)], [KALK, WEIS], 8, ph=PI / 8, cap=False); lat(k, [(.54, 2.46), (.36, 2.76), (.18, 3.08), (0, 3.4)], [T, LEAD['c2'], LEAD['c']], 8, ph=PI / 8); alem(k, (0, 3.36, 0), 1.1); [bogen(k, (0, 1.68, g * .485 * ap), .17, .3, DUN, 0 if g > 0 else PI, WEIS, None, .04, seg=2) for g in (1, -1)]; [haengt(k, (0, .4, g * .52), .3, .8, 0 if g > 0 else PI) for g in (1, -1)]
    I = spitzb(1.5, 1.3, .3, 3)
    for z in (1, -1):
        with k.at((0, 0, z * .42), 0 if z > 0 else PI):
            M = len(I) // 2; y0 = I[1][1]; [ori(k, [(g * .84, y0, 0), (g * .84, 2.0, 0), (0, 2.0, 0)] + [(g * a, b, 0) for a, b in I[1:M + 1][::-1]], KALK, (0, 0, 1)) for g in (1, -1)]; O = spitzb(1.7, 1.42, .3, 3); [k.add([(a[0], a[1], .02), (e[0], e[1], .02), (f[0], f[1], .02), (b[0], b[1], .02)], [(0, 1, 2, 3)], ZIER if i % 2 else WEIS, jit=.02) for i in range(1, len(I) - 2) for a, b, e, f in ((I[i], I[i + 1], O[i], O[i + 1]),)]; kachel(k, (0, 1.52, .01), 1.4, .2); [tulpe(k, (g * .42, 1.82, .02), .08, T) for g in (1, 0, -1)]
    [ori(k, [(a, b, .42), (e, f, .42), (e, f, -.42), (a, b, -.42)], KALK2, (-(a + e), -1, 0)) for (a, b), (e, f) in zip(I[1:-1], I[2:-1])]; bx(k, WEIS, (0, 2.0, 0), (1.7, .07, .96)); [zinne(k, (-.72, g * .4), (.72, g * .4), 2.07, 4, .25, .27, .1) for g in (1, -1)]
    with k.part('door', (0, 0, 0)): bx(k, HO13, (0, .04, 0), (1.46, 1.08, .08)); [bx(k, GOLD, (0, y, z * .045), (1.47, .06, .02)) for y in (.14, .98) for z in (1, -1)]; [[pl(k, T, (z * g * .37, .26, z * .04), (.52, .64, .012), 0 if z > 0 else PI), ori(k, [(g * .37 + a, .58 + b, z * .06) for a, b in ((-.16, 0), (0, -.2), (.16, 0), (0, .2))], GOLD, (0, 0, z))] for g in (1, -1) for z in (1, -1)]; bx(k, HO12, (0, .04, 0), (.05, 1.08, .12))
# ====================================================================== Figuren (Höhe .62, Teile leg0, leg1, armR, armL; Drehpunkte wie units.py)
HJ, HO, NACHT, LACK2 = 0xe6b48a, 0xc98f62, 0x2b2a33, 0x3b3a45
def hosen(k, c, fuss, w=1., binde=None):
    """Weite Hosen, an der Wade gebunden"""
    for i, s in enumerate((1, -1)):
        with k.part(f'leg{i}', (s * .052, HIP, 0)): k.rod(c, (0, -.1, 0), (0, .015, 0), .05 * w, 6, .95); k.rod(binde or c, (0, -.17, 0), (0, -.09, 0), .034, 5, 1.2); k.box(fuss, (0, -.19, .016), (.066, .045, .115), b=0)
def katana(k, H, L=.4, ang=.6, g=0x26242a):
    """Schmale, leicht geschwungene Klinge mit umwickeltem Griff"""
    with k.at(H, 0, 1, ang), k.at((0, 0, 0), .45):
        P = [(0, .05, 0), (0, .05 + L * .5, .012), (0, .05 + L, -.03)]; k.add([(x, y, z + e) for _, y, z in P[:2] for x, e in ((-.006, -.016), (.006, -.016), (0, .022))] + [(0, P[2][1], P[2][2])], [(0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0), (3, 6, 4), (4, 6, 5), (5, 6, 3)], 0xe6ebf0, jit=.02); k.cyl(GOLD, (0, .035, 0), .034, .012, 6); k.rod(T, (0, -.085, 0), (0, .035, 0), .014, 5, m='t'); k.ball(g, (0, -.09, 0), .017, 0)
def scheide(k, c=0x2c2a30, z=-.02): k.tube(c, [(-.1, .24, .07 + z), (-.118, .2, -.06 + z), (-.125, .16, -.22 + z)], [.015, .017, .012], 4); k.rod(GOLD, (-.1, .24, .07 + z), (-.099, .245, .085 + z), .019, 4)
def lamell(k, w=1., c=LACK2):
    """Lamellenpanzer: Brust mit Schnürungen und Schoßteilen in Spielerfarbe"""
    [lat(k, [(q * w, y), (q * w, y + .02)], T, 8, cap=False, s=(1, 1, .77), ph=PI / 8) for y, q in ((.285, .102), (.335, .1035), (.378, .1045))]
    for i in range(6):
        with k.at((0, 0, 0), (i + .5) * PI / 3): d = .094 * w if i in (1, 4) else .08 * w; [k.box(q, (0, y, d + e), (.094 * w, .05, .016), (-.28, 0, 0), b=0, m=mt(q)) for y, e, q in ((.168, .012, c), (.12, .027, T))]
def sode(k, s, c=LACK2, w=1.): [k.box(q, (s * x, y, 0), (.02, .05, .125), (0, 0, s * .2), b=0, m=mt(q)) for x, y, q in ((.034, -.018, c), (.045, -.062, T), (.056, -.106, c))]
def nacken(k, y, c, r0=.1, r1=.15, h=.085, m=None):
    """Nackenschirm hinten und seitlich"""
    n = 6; A = [PI * .42 + i * (TAU - PI * .84) / n for i in range(n + 1)]; [zwei(k, [(math.sin(a) * r1, y - h, math.cos(a) * r1), (math.sin(b) * r1, y - h, math.cos(b) * r1), (math.sin(b) * r0, y, math.cos(b) * r0), (math.sin(a) * r0, y, math.cos(a) * r0)], c) for a, b in zip(A, A[1:])]
def hut10(k, y, r, h, c, band=None, n=9):
    """Kegelhut, innen geschlossen"""
    lat(k, [(r, y), (r * .5, y + h * .62), (0, y + h)], c, n, jit=.04); k.add([(math.sin(a) * r, y, math.cos(a) * r) for a in [i / n * TAU for i in range(n)]], [tuple(range(n))[::-1]], tint(c, .7)); band and lat(k, [(r * 1.015, y + .004), (r * .86, y + h * .2)], band, n, cap=False)
def u_worker_f10(k):                                                    # Bauer: kurze Jacke in Spielerfarbe, Strohhut, Wadenbinden
    torso(k, belt=0xf2ead6); [k.box(0xf2ead6, (s * .022, .33, .074), (.018, .15, .012), (0, 0, s * .22), b=0) for s in (1, -1)]; k.cyl(0xf2ead6, (0, .112, 0), .13, .018, 8, .97, sq=.82); wappen(k, (0, .33, -.088), .042, PI); head(k, HJ, 0x1c1715); hut10(k, .545, .172, .1, STRAW2, T); hosen(k, 0x4c5a74, 0x6a4a34, .92, 0xe8dcc0); idle(k, T, 't', HJ)
def u_spear_f10(k):                                                     # Fußsoldat: Lackhut mit Wappen, Lamellenpanzer, langer Speer
    torso(k, chest=LACK2, belt=0xf2ead6); lamell(k); head(k, HJ, 0x1c1715, hairs=False); hut10(k, .54, .165, .085, 0x34323c, T, 8); k.box(GOLD, (0, .565, .115), (.05, .035, .012), (-.75, 0, 0), b=0); scheide(k); hosen(k, 0x3f4658, 0x3a2c22, 1., 0x2e2c34)
    arms(k, lambda k: (spearw(k, arm(k, 1, T, 't', HJ), 1.14, -.24, big=1.15, c=0x7a2f28), sode(k, 1)), lambda k: (arm(k, -1, T, 't', HJ), sode(k, -1)))
def yumi(k, H):
    """Langer Bogen, Griff im unteren Drittel"""
    with k.at(H, 0, 1, 0, .16): P = [(0, -.25, -.09), (0, -.15, -.01), (0, 0, .028), (0, .2, .012), (0, .38, -.04), (0, .5, -.11)]; k.tube(0x2c2420, P, [.011, .017, .02, .019, .016, .01], 4); k.rod(0xf2ede0, P[0], P[5], .005, 3); [k.rod(T, (0, y, z), (0, y + .035, z), .022, 4, m='t') for y, z in ((.16, .015), (-.1, .012))]
def u_archer_f10(k):                                                    # Bogenschütze: Gewand in Spielerfarbe, schwarze Mütze, langer Bogen
    torso(k, belt=0xf2ead6, skirt=0xe9e0cc, sm='v'); [k.box(0xf2ead6, (s * .022, .33, .074), (.018, .15, .012), (0, 0, s * .22), b=0) for s in (1, -1)]; k.box(LEA2, (.05, .36, .07), (.07, .06, .02), b=0); head(k, HJ, 0x1c1715); lat(k, [(.09, .555), (.075, .64), (.03, .7)], NACHT, 7, (0, 0, -.015), cap=True); lat(k, [(.094, .55), (.094, .572)], T, 8, (0, 0, -.006), cap=False); quiver(k, 4); hosen(k, 0xe9e0cc, 0x3a2c22, 1.08); wappen(k, (0, .33, -.088), .04, PI)
    arms(k, lambda k: bowR(k, T, 't', HJ), lambda k: yumi(k, arm(k, -1, T, 't', HJ, E=(-.03, -.05, .08), H=(-.005, -.04, .19))))
def u_sword_f10(k):                                                     # Schwertkämpfer: Stirnband, Haarknoten, Überwurf mit breiten Schultern, Katana
    torso(k, belt=0x2e2c34, w=1.04, skirt=0x3b4054, sm='v'); [k.box(0xf2ead6, (s * .024, .33, .077), (.02, .16, .012), (0, 0, s * .22), b=0) for s in (1, -1)]
    for s in (1, -1): k.add([(s * .03, .425, .05), (s * .185, .405, .03), (s * .185, .405, -.035), (s * .03, .43, -.055), (s * .05, .3, .088), (s * .05, .3, -.088)], [(0, 1, 2, 3), (3, 2, 1, 0), (0, 4, 1), (1, 4, 0), (3, 2, 5), (5, 2, 3)], T, 't', jit=.02)
    wappen(k, (0, .34, -.095), .045, PI); head(k, HJ, 0x1c1715); k.rod(0x1c1715, (0, .6, -.03), (0, .655, -.06), .02, 5, 1.3); lat(k, [(.091, .552), (.087, .576)], T, 8, (0, 0, -.002), cap=False); [zwei(k, [(x, .57, -.086), (x + .022, .56, -.088), (x + s * .05 + .01, .44, -.15), (x + s * .05 - .014, .45, -.15)]) for x, s in ((-.02, -1), (.0, 1))]; scheide(k); k.tube(0x7a2f28, [(-.085, .25, .09), (-.1, .22, .0), (-.105, .2, -.1)], .012, 4); hosen(k, 0x3b4054, 0x3a2c22, 1.15)
    arms(k, lambda k: katana(k, arm(k, 1, T, 't', HJ, w=1.06), .44), lambda k: arm(k, -1, T, 't', HJ, w=1.06), w=1.04)
def sashi10(k):                                                         # Rückenfahne der Samurai: trägt nur vereinzelt einer (k_rf_10)
    k.rod(HOLZ, (0, .2, -.115), (0, 1.06, -.135), .013, 4); k.rod(HOLZ, (-.01, 1.04, -.134), (.23, 1.04, -.134), .01, 4); zwei(k, [(.012, .68, -.134), (.222, .68, -.134), (.222, 1.035, -.134), (.012, 1.035, -.134)]); [ori(k, [(.012, .72, -.134 + e * .004), (.222, .72, -.134 + e * .004), (.222, .755, -.134 + e * .004), (.012, .755, -.134 + e * .004)], 0xfaf3e2, (0, 0, e)) for e in (1, -1)]; [wappen(k, (.117, .905, -.134 + e * .004), .062, 0 if e > 0 else PI) for e in (1, -1)]
def u_f10(k):                                                           # Samurai: Lamellenrüstung, Kabuto mit goldenen Hörnern, Katana
    torso(k, chest=LACK2, belt=GOLD, w=1.08); lamell(k, 1.08); lat(k, [(.102, .4), (.07, .425)], GOLD, 7, cap=False)
    head(k, HJ, 0x1c1715, hairs=False); k.ball(0x8a2f28, (0, .468, .052), (.058, .034, .044), 0, 0); lat(k, [(.1, .545), (.1, .575), (.066, .63), (.02, .65)], LACK2, 8, cap=GOLD); lat(k, [(.104, .545), (.104, .562)], GOLD, 8, cap=False); k.box(LACK2, (0, .552, .105), (.14, .014, .06), (.3, 0, 0), b=0); nacken(k, .555, T, .1, .158, .1); [zwei(k, [(g * .012, .57, .108), (g * .05, .585, .112), (g * .115, .69, .1), (g * .13, .8, .07), (g * .07, .69, .1), (g * .014, .615, .11)], GOLD, jit=0) for g in (1, -1)]; disc(k, GOLD, (0, .59, .112), .027, 5)
    scheide(k, 0x7a2f28)
    hosen(k, 0x3b4054, LACK2, 1.1, LACK2); arms(k, lambda k: (katana(k, arm(k, 1, LACK2, 'v', LACK2, w=1.08), .46), sode(k, 1)), lambda k: (arm(k, -1, LACK2, 'v', LACK2, w=1.08), sode(k, -1)), w=1.08)
def bart(k, voll=True, c=0x2a1b14):
    """Kurzer Bart oder Schnurrbart"""
    k.ball(c, (0, .456, .05), (.052, .04, .036), 0, 0) if voll else None; k.box(c, (0, .484, .082), (.062, .014, .014), b=0)
def turban(k, y, r=.1, c=0xf5f1e6, kappe=T, s=1., n=8):
    """Gewickelter Turban mit Kappe in Spielerfarbe"""
    lat(k, [(r * .95, y), (r * 1.22, y + .028 * s), (r * 1.18, y + .065 * s), (r * .8, y + .09 * s)], c, n, (0, 0, -.004), cap=False, jit=.06); lat(k, [(r * .8, y + .085 * s), (r * .55, y + .135 * s), (0, y + .155 * s)], kappe, n, (0, 0, -.004))
def pluder(k, c, st, w=1.): hosen(k, c, st, 1.14 * w, st)
def u_worker_f12(k):                                                    # Handwerker: helles Hemd, Weste und Schärpe, Turban
    torso(k, c=0xf1e7d0, m='v', skirt=0xf1e7d0, sm='v', belt=T); k.cyl(T, (0, .212, 0), .108, .05, 8, .96, m='t', sq=.8); [k.box(T, (s * .066, .235, .064), (.066, .17, .03), (0, s * .35, 0), b=0, m='t') for s in (1, -1)]; k.box(T, (0, .235, -.07), (.17, .17, .026), b=0, m='t'); [k.ball(T, (s * .1, .4, 0), (.05, .03, .062), 0, 0, m='t') for s in (1, -1)]; head(k, HO, 0x2a1b14, hairs=False); bart(k); turban(k, .55, .094); pluder(k, 0x3f5f8a, 0x7a4426); idle(k, 0xf1e7d0, 'v', HO)
def kalkan(k, p, r=.165, ry=-.35):
    """Runder Schild mit Goldbuckel und Sternring"""
    with k.at(p, ry): lat(k, [(r, 0), (r * .97, .02), (r * .62, .045), (r * .3, .056), (0, .085)], [GOLD, T, 0xf4ead0, GOLD], 10, rx=PI / 2); k.add([(math.sin(a) * r, math.cos(a) * r, 0) for a in [i / 10 * TAU for i in range(10)]], [tuple(range(10))], HO12)
def u_spear_f12(k):                                                     # Speerträger: Filzmütze, gesteppter Rock in Spielerfarbe, Rundschild
    torso(k, belt=0xf1e7d0, trim=GOLD); [k.box(0xf1e7d0, (0, y, .078), (.1, .014, .01), b=0) for y in (.285, .32, .355)]; head(k, HO, 0x2a1b14); bart(k, False); lat(k, [(.1, .552), (.103, .58)], 0xf5f1e6, 8, cap=False); lat(k, [(.093, .575), (.07, .67), (.02, .72)], ZIER, 8, (0, 0, -.006)); k.cyl(GOLD, (0, .715, -.006), .018, .03, 5); saber(k, (-.125, .19, -.03), .95); pluder(k, 0xe9dcbc, 0x7a4426)
    arms(k, lambda k: (lambda H: (spearw(k, H, 1.05, -.24, big=1.15), k.ball(T, (H[0], H[1] + .68, H[2] + .068), (.03, .045, .03), 0, 0, m='t')))(arm(k, 1, T, 't', HO)), lambda k: (lambda H: kalkan(k, (H[0] - .02, H[1], H[2] + .035)))(arm(k, -1, T, 't', HO)))
def u_archer_f12(k):                                                    # Bogenschütze: langer Kaftan, Turban mit Feder, Reflexbogen
    torso(k, robe=True, belt=GOLD); [k.box(0xf1e7d0, (s * .02, .06, .128), (.02, .155, .014), (-.2, 0, 0), b=0) for s in (1, -1)]; [k.box(GOLD, (0, y, .078), (.075, .012, .01), b=0) for y in (.275, .31, .345, .38)]; head(k, HO, 0x2a1b14, hairs=False); bart(k); turban(k, .55, .096, kappe=BLAU); two_f(k, (.03, .625, .08), .13); quiver(k, 4); strap(k, 1, LEA2, .024); pluder(k, 0xe9dcbc, 0xa8452e); arms(k, lambda k: bowR(k, T, 't', HO), lambda k: bowL(k, T, 't', HO, .24, 0x8f3a26, True, GOLD))
def two_f(k, p, l, c=0xfaf6ea): x, y, z = p; zwei(k, [(x, y, z), (x + .022, y + l * .5, z - .01), (x + .006, y + l, z - .03), (x - .016, y + l * .5, z - .012)], c); k.ball(GOLD, p, .018, 0)
def u_sword_f12(k):                                                     # Säbelkämpfer: Spitzhelm mit Nasensteg, Kettenhemd mit Spiegelplatten, Rundschild
    torso(k, chest=0x8d97a1, belt=GOLD, w=1.05, trim=GOLD, pads=0x8d97a1); [disc(k, c, (0, .32, .094 + i * .004), q, 8) for i, (c, q) in enumerate(((GOLD, .05), (STL, .038), (T, .018)))]; head(k, HO, 0x2a1b14, hairs=False); bart(k, False); lat(k, [(.1, .55), (.102, .575), (.094, .61), (.05, .68), (.016, .715), (0, .785)], [GOLD, STL, STL, T, GOLD], 8, (0, 0, -.003)); k.box(GOLD, (0, .497, .096), (.014, .085, .012), b=0); nacken(k, .555, 0x8d97a1, .098, .122, .1); pluder(k, T, 0x7a4426)
    arms(k, lambda k: kilij(k, arm(k, 1, 0x8d97a1, 'v', HO, w=1.05)), lambda k: (lambda H: kalkan(k, (H[0] - .02, H[1], H[2] + .035), .17))(arm(k, -1, 0x8d97a1, 'v', HO, w=1.05)), w=1.05)
def kilij(k, H, L=.4, ang=.6):
    """Säbel: stark geschwungen, zur Spitze hin verbreitert"""
    with k.at(H, 0, 1, ang), k.at((0, 0, 0), .5): k.add([(x, y, z + e) for y, z, w in ((.03, 0, .016), (L * .45, .03, .018), (L * .78, .005, .03)) for x, e in ((-.006, -w), (.006, -w), (0, w))] + [(0, L * 1.08, -.075)], [(q + a, q + 3 + a, q + 3 + b, q + b) for q in (0, 3) for a, b in ((0, 1), (1, 2), (2, 0))] + [(6, 9, 7), (7, 9, 8), (8, 9, 6)], 0xe6ebf0, jit=.02); k.box(GOLD, (0, .02, 0), (.024, .02, .12), b=0); k.tube(NACHT, [(0, .02, 0), (0, -.05, -.005), (0, -.075, .025)], .014, 4)
def u_f12(k):                                                           # Janitschar: hohe weiße Haube mit Nackentuch, langer Rock, Muskete
    torso(k, robe=True, belt=0xf1e7d0, w=1.06, trim=None); k.cyl(GOLD, (0, .052, 0), .163, .02, 8, .985, sq=.82); [k.box(0xf1e7d0, (s * .022, .06, .136), (.022, .165, .014), (-.2, 0, 0), b=0) for s in (1, -1)]; k.cyl(0xf1e7d0, (0, .21, 0), .11, .045, 8, .97, sq=.8); k.box(GOLD, (0, .216, .09), (.04, .034, .012), b=0); [k.box(GOLD, (0, y, .083), (.085, .013, .01), b=0) for y in (.285, .32, .355)]; rev(k, [(.11, .392), (.085, .432)], 0xf1e7d0, 8)
    head(k, HO, 0x2a1b14); bart(k, False); W = 0xfbf9f2; lat(k, [(.097, .552), (.099, .59)], GOLD, 8, (0, 0, -.004), cap=False); lat(k, [(.095, .585), (.1, .68), (.092, .77)], W, 8, (0, 0, -.004), cap=True, jit=.02); zwei(k, [(-.092, .77, -.02), (.092, .77, -.02), (.1, .735, -.125), (-.1, .735, -.125)], W); zwei(k, [(-.1, .735, -.125), (.1, .735, -.125), (.115, .46, -.15), (-.115, .46, -.15)], W); k.box(GOLD, (0, .62, .098), (.03, .085, .016), b=0); k.ball(T, (0, .72, .1), (.022, .04, .02), 0, 0, m='t')
    strap(k, 1, LEA2, .026, f=1.06); saber(k, (-.15, .18, -.03), 1.05, 0x7a2f28); k.box(LEA, (.125, .15, 0), (.045, .075, .09), b=0); pluder(k, 0x3f5f8a, 0xd09a34)
    def cuff(k, E, H): a = V3(E) + (V3(H) - V3(E)) * .4; b = V3(E) + (V3(H) - V3(E)) * .62; k.rod(0xf1e7d0, a, b, .042, 5, 1.08)
    arms(k, lambda k: (gunR(k, lambda k, p: musket(k, p, .6, .018, stock=0x8a4a26), T, 't', HO), cuff(k, (.05, -.07, .025), (-.03, .015, .105))), lambda k: (gunL(k, T, 't', HO), cuff(k, (.01, -.05, .115), (.165, .015, .25))), w=1.04)
ALL = {n: f for n, f in globals().items() if callable(f) and n.split('_')[0] in ('hall', 'fhome', 'uniq', 'n10', 'n12')} | {n: U(f) for n, f in globals().items() if n.startswith('u_') and callable(f)}
