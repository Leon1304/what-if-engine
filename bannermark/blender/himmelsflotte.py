# Volk 51 Himmelsflotte (Zyklus Sage und Technik): helle Putzhallen auf hellem Stein, darüber Tonnendächer aus blaugrauem Kupfer mit Stehfalzen, runde Türme mit Kupferkuppeln, Bullaugen, Außentreppen mit Seilgeländer,
# Wetterfahnen mit Luftschraube, Windsäcke an langen Masten, gespannte Taue, kleine Fesselballone über den Firsten (fest, höchstens 1 m darüber), Winden, Gastanks, Gleiter und Luftschrauben als Beiwerk.
# Spielerfarbe in breiten Dachbahnen, Türen, Markisen, Windsäcken und Ballonen. Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Volksbau Ankerturm, alle Bauten, Mauern, Tor.
from imm import *
from nations import dg, ziel0, lat as lat_
from mathutils import Matrix
from schlank import kiste, schlauch, perle, stange, rohr
from volk_himmelsflotte import zeichen51, windsack, blatt, bullauge, flieger51
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
PU, PU2, PU3 = 0xf3e9d3, 0xdccfb4, 0xe9dcc0                              # Putz hell, Schatten, warm
ST, ST2, ST3 = 0xc9c1b0, 0xaaa292, 0xddd6c6                              # heller Stein
HO, HO2, HO3 = 0xa87a4a, 0x76502f, 0xc99a62                              # Holz
KU, KU2, KU3, MES, EI = 0x7b9cb0, 0x5d8096, 0x96b5c6, 0xd8aa48, 0x6c757e  # Kupferdach blaugrau, Messing, Eisen
GND, SAN = 0x94a06a, 0xd3c08e                                            # Boden, Sand
SEI, LEI, HIM, HIM2, SEIL, LED, GLAS, DU = 0xfaf6ea, 0xe8dcc0, 0x9cc7e0, 0x5f9bc4, 0xdcc491, 0xa8703f, 0xffe39a, 0x3a3430
def lat(k, P, C, *a, **kw): lat_(k, P, (C + C[-1:] * len(P))[:len(P) - 1] if isinstance(C, list) else C, *a, **kw)
def vi(k, c, P, z=0., m=None): k.add([(x, y, z) for x, y in P], [tuple(range(len(P)))], c, m or mt(c), jit=.01)      # Umriss gegen den Uhrzeigersinn, Blick +z
def two_(k, V, c, m=None): n = tuple(range(len(V))); k.add(V, [n, n[::-1]], c, m or mt(c), jit=.02)
def kreis(r, n=10, x=0., y=0.): return [(x - math.sin(i / n * TAU) * r, y + math.cos(i / n * TAU) * r) for i in range(n)]
def rundP(w, h, n=6): r = w / 2; return [(-r, 0), (r, 0)] + [(math.cos(i / n * PI) * r, h - r + math.sin(i / n * PI) * r) for i in range(n + 1)]
def tau_(k, a, b, r=.011): stange(k, SEIL, a, b, r, 3)
# ====================================================================== Dächer
def tonne(k, p, w, d, h, ry=0, over=.12, eo=.12, band=None, m=7, giebel=PU, falz=True, rand=HO2, C=(KU, KU2, KU3), tuch=False):
    """Tonnendach, First entlang x; p = Mitte auf der Mauerkrone. Bahnen quer zum First, jede dritte in Spielerfarbe (band = Liste der Bahnen), Stehfalze dazwischen; giebel = Farbe der Stirnwände (None = offen)"""
    R, W = d / 2 + over, w + 2 * eo; n = max(3, round(W / .4)); n += 1 - n % 2; band = band if band is not None else [j for j in range(n) if j % 3 == (1 if n % 3 != 2 else 2) or n == 3 and j == 1]
    Q = lambda i, f=1., o=0.: (math.sin(i / m * PI) * h * f + o * math.sin(i / m * PI), math.cos(i / m * PI) * (R * f + o)); X = lambda j: -W / 2 + W * j / n
    with k.at(p, ry):
        for j in range(n):
            own = j in band; c = T if own else mix(C[0], C[1 + j % 2], k.R(.2, .8))
            for i in range(m): (y, z), (y1, z1) = Q(i), Q(i + 1); k.add([(X(j), y, z), (X(j + 1), y, z), (X(j + 1), y1, z1), (X(j), y1, z1)], [(0, 1, 2, 3)], c, mt(c), jit=.04 if own else .06)
        if falz:
            for j in range(1, n):
                for i in range(m): (y, z), (y1, z1) = Q(i, 1, .028), Q(i + 1, 1, .028); (u, v), (u1, v1) = Q(i), Q(i + 1); x = X(j); k.add([(x - .018, y, z), (x + .018, y, z), (x + .018, y1, z1), (x - .018, y1, z1), (x - .024, u, v), (x + .024, u, v), (x + .024, u1, v1), (x - .024, u1, v1)], [(0, 1, 2, 3), (1, 5, 6, 2), (4, 0, 3, 7)], C[2], jit=.02)
        for e in (1, -1):
            for i in range(m):
                (y, z), (y1, z1), (u, v), (u1, v1) = Q(i, 1, .02), Q(i + 1, 1, .02), Q(i, .9), Q(i + 1, .9); x = e * W / 2; F = (0, 1, 2, 3)[::e]; k.add([(x, y, z), (x, y1, z1), (x, u1, v1), (x, u, v)], [F[::-1]], rand, mt(rand), jit=.03); k.add([(x, u, v), (x, u1, v1), (e * (w / 2 - .02), u1, v1), (e * (w / 2 - .02), u, v)], [F[::-1]], tint(HO3, .8), jit=.02)
            k.add([(-W / 2, 0, e * R), (W / 2, 0, e * R), (W / 2, -.005, e * (d / 2 - .02)), (-W / 2, -.005, e * (d / 2 - .02))], [(0, 1, 2, 3)[::-e]], HO2, jit=0)
            if giebel is not None: a0 = math.acos(min(1, d / 2 / R)); A = [a0 + (PI - 2 * a0) * i / m for i in range(m + 1)]; P = [(d / 2, -.02)] + [(math.cos(a) * R, math.sin(a) * h - .012) for a in A] + [(-d / 2, -.02)]; k.st.append(k.st[-1] @ Matrix.Translation((e * w / 2, 0, 0)) @ Matrix.Rotation(e * PI / 2, 4, 'Y')); vi(k, giebel, P); k.st.pop()
        stange(k, C[2], (-W / 2 - .03, h + .02, 0), (W / 2 + .03, h + .02, 0), .035, 5, anfang=True, ende=True)
def pult(k, p, w, l, h, ry=0, c=None, n=None, unter=True):
    """Schleppdach: p = Mitte oben an der Wand, fällt nach +z um h auf der Länge l; Bahnen abwechselnd Kupfer und Spielerfarbe"""
    n = n or max(3, round(w / .4)); n += 1 - n % 2
    with k.at(p, ry):
        for j in range(n): a, b = -w / 2 + w * j / n, -w / 2 + w * (j + 1) / n; q = c or (T if j % 2 else mix(KU, KU2, k.R(.1, .8))); k.add([(a, -h, l), (b, -h, l), (b, 0, 0), (a, 0, 0)], [(0, 1, 2, 3)], q, mt(q), jit=.04)
        k.add([(-w / 2, -h, l), (w / 2, -h, l), (w / 2, -h - .05, l), (-w / 2, -h - .05, l)], [(3, 2, 1, 0)], HO2, jit=0); [k.add([(e * w / 2, -h, l), (e * w / 2, -h - .05, l), (e * w / 2, -.05, 0), (e * w / 2, 0, 0)], [(0, 1, 2, 3)[::e]], HO2, jit=0) for e in (1, -1)]; unter and k.add([(-w / 2, -h - .05, l), (w / 2, -h - .05, l), (w / 2, -.05, 0), (-w / 2, -.05, 0)], [(3, 2, 1, 0)], tint(HO3, .8), jit=0)
def kuppel(k, p, r, h, n=10, spitze='fahne', band=2, s=1., voll=.12):
    """Kupferkuppel mit Rippen, breiter Ring in Spielerfarbe, oben Messingknauf und Wetterfahne"""
    P = [(r * 1.0, 0), (r * 1.06, voll * h), (r * .95, h * .42), (r * .7, h * .72), (r * .36, h * .93), (r * .12, h)]
    with k.at(p):
        for j in range(5):
            for i in range(n):
                g = lambda q, a: (math.sin(a / n * TAU) * P[q][0], P[q][1], math.cos(a / n * TAU) * P[q][0]); own = i % 2 == 0 and j in (1, 2, 3) if band == 2 else j == band; c = T if own else mix(KU, KU2 if i % 2 else KU3, k.R(.1, .7)); k.add([g(j, i), g(j, i + 1), g(j + 1, i + 1), g(j + 1, i)], [(0, 1, 2, 3)], c, mt(c), jit=.05)
        k.add([(math.sin(i / n * TAU) * r, 0, math.cos(i / n * TAU) * r) for i in range(n)], [tuple(range(n))[::-1]], HO2, jit=0); lat(k, [(r * .14, h - .01), (r * .16, h + .04), (r * .06, h + .1)], MES, 6, cap=MES)
    x, y, z = p; spitze == 'fahne' and wetterfahne(k, (x, y + h + .06, z), s); spitze == 'ballon' and fessel(k, (x, y + h + .06, z), .24, .14); return y + h
# ====================================================================== Wände, Fenster, Türen
def wand(k, p, w, h, d, ry=0, sock=.12, c=PU, pf=2, gesims=True):
    """Putzwand mit hellem Steinsockel, Eckquadern, Lisenen und Gesims"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d), ohne=(0, 1)); sock and bx(k, ST2, (0, 0, 0), (w + .07, sock, d + .07)); gesims and bx(k, HO3, (0, h - .05, 0), (w + .06, .05, d + .06), ohne=(1,))
        for x in (1, -1):
            for z in (1, -1): bx(k, ST3, (x * (w / 2 - .035), sock, z * (d / 2 - .035)), (.11, h - sock - .04, .11), ohne=(0, 1))
        [bx(k, ST3, (-w / 2 + w * (i + 1) / pf, sock, e * (d / 2 + .004)), (.07, h - sock - .04, .03), ohne=(0, 1)) for e in (1, -1) for i in range(pf - 1)]
def bug_(k, p, r=.12, ry=0, kreuz=True, n=8):
    """Bullauge mit Messingring und Sprossenkreuz"""
    with k.at(p, ry): bullauge(k, (0, 0, 0), 1e-9, r, n, GLAS, MES); kreuz and [qd(k, MES, (0, -r * .8, .021), (r * .13, r * 1.6)), qd(k, MES, (0, -r * .07, .021), (r * 1.6, r * .13))]
def rose(k, p, r=.3, ry=0, n=12):
    """Großes rundes Giebelfenster, die Sprossen bilden eine Luftschraube"""
    with k.at(p, ry): vi(k, HO2, kreis(r * 1.2, n), .012); bullauge(k, (0, 0, .012), 1e-9, r, n, GLAS, MES); zeichen51(k, r * .84, .03, KU2)
def fen(k, p, w=.17, h=.32, ry=0, art='laden'):
    """Hohes Rundbogenfenster; art laden | markise | schlicht"""
    with k.at(p, ry):
        vi(k, ST3, rundP(w + .09, h + .05), .012); vi(k, GLAS, rundP(w, h), .02, 'g'); qd(k, HO2, (0, 0, .026), (.018, h * .96)); qd(k, HO2, (0, h * .45, .026), (w, .018)); pl(k, ST3, (0, -.045, 0), (w + .14, .045, .05))
        if art == 'laden': [pl(k, T, (e * (w * .5 + .085), 0, 0), (.075, h * .86, .025)) for e in (1, -1)]
        elif art == 'markise': two_(k, [(-w * .75, h * .7, .15), (w * .75, h * .7, .15), (w * .75, h + .06, .02), (-w * .75, h + .06, .02)], T)
def tuer(k, p, w=.32, h=.56, ry=0, c=T, stufe=True):
    """Rundbogentür in Spielerfarbe mit Bullauge und Messingband"""
    with k.at(p, ry): vi(k, ST3, rundP(w + .14, h + .08), .015); vi(k, HO2, rundP(w + .03, h + .02), .024); vi(k, c, rundP(w, h), .032); [qd(k, MES, (0, h * y, .037), (w * .92, .025)) for y in (.16, .5)]; bullauge(k, (0, h * .72, .03), 1e-9, w * .17, 6, GLAS, MES); perle(k, MES, (w * .33, h * .38, .05), .017); stufe and bx(k, ST3, (0, 0, .08), (w + .2, .05, .17))
def haus(k, p, w=1.2, d=1.2, h=.7, st=1, ry=0, dach=.55, quer=False, tx=0., f=(), kam=None, art='laden', hinten=True, seiten=True, rosa=True, band=None, sock=.12, over=.12, giebel=PU, pf=None):
    """Putzhaus mit Tonnendach. quer False: Giebel nach vorn; tx = Türlage (None = keine), f = Fenster vorn, kam = (x, z, Höhe) Rohr mit Kappe. Gibt die Höhe der Mauerkrone zurück"""
    with k.at(p, ry):
        for i in range(st):
            y = i * h; wand(k, (0, y, 0), w, h, d, 0, sock if i == 0 else 0, PU if i % 2 == 0 else PU3, pf or max(1, round(w / 1.0))); F = f if i else [x for x in f if tx is None or abs(x - tx) > .3]; oben = i == st - 1
            [fen(k, (x, y + h * .32, d / 2), .16, h * .44, 0, art if oben else 'laden') for x in F]
            if hinten: m = max(1, round(w / .7)); [bug_(k, (-w / 2 + w * (j + .5) / m, y + h * .55, -d / 2), .1, PI) if i % 2 else fen(k, (-w / 2 + w * (j + .5) / m, y + h * .3, -d / 2), .15, h * .42, PI, 'schlicht') for j in range(m)]
            if seiten: m = max(1, round(d / .75)); [bug_(k, (e * w / 2, y + h * .55, -d / 2 + d * (j + .5) / m), .1, e * PI / 2) for e in (1, -1) for j in range(m)]
            if i == 0 and tx is not None: tuer(k, (tx, 0, d / 2 + .012), .3, min(.54, h * .8))
        y = st * h; q = w if quer else d; b = d if quer else w; tonne(k, (0, y, 0), q, b, dach, 0 if quer else PI / 2, over, band=band, giebel=giebel)
        if rosa: r = min(.27, dach * .34, b * .24); [(rose if e > 0 or quer else bug_)(k, ((e * q / 2, y + dach * .42, 0) if quer else (0, y + dach * .42, e * q / 2)), r, e * PI / 2 if quer else (0 if e > 0 else PI)) for e in (1, -1)]
        if kam: x, z, a = kam; rohr_(k, (x, y, z), a)
        return y
def rohr_(k, p, h=.6, c=KU2):
    """Kupfernes Ofenrohr mit Kegelhut"""
    x, y, z = p; lat(k, [(.06, 0), (.06, h)], c, 7, p, cap=False); lat(k, [(.075, h * .55), (.075, h * .62)], MES, 7, p, cap=False); lat(k, [(.11, h + .02), (.0, h + .13)], KU3, 7, p, cap=False); k.add([(x + math.sin(i / 7 * TAU) * .11, y + h + .02, z + math.cos(i / 7 * TAU) * .11) for i in range(7)], [tuple(range(7))[::-1]], EI)
def turm(k, p, r=.45, h=2., hut=.6, st=3, n=10, ry=0, tuer_=False, spitze='fahne', galerie=False, c=PU, sock=.3):
    """Runder Turm mit Bullaugen je Geschoss, Gesimsringen und Kupferkuppel; galerie = Umgang mit Seilgeländer unter der Kuppel"""
    a = r * math.cos(PI / n)
    with k.at(p, ry):
        lat(k, [(r * 1.12, 0), (r * 1.1, sock), (r, sock + .03), (r, h)], [ST, ST3, c], n, ph=PI / n, cap=False); H = (h - sock) / st
        for i in range(st): y = sock + H * (i + 1); lat(k, [(r * 1.0, y - .07), (r * 1.07, y - .04), (r * 1.07, y), (r, y + .01)], HO3 if i == st - 1 else ST3, n, ph=PI / n, cap=False); [bug_(k, (math.sin(b) * a, y - H * .5, math.cos(b) * a), min(.11, r * .22), b, False) for q in range(4 if n % 4 == 0 else 5) for b in [(q + (.5 if i % 2 and n % 4 else 0)) / (4 if n % 4 == 0 else 5) * TAU] if not (tuer_ and i == 0 and q == 0)]
        tuer_ and tuer(k, (0, 0, r * 1.09 * math.cos(PI / n)), .28, .5)
        if galerie:
            R = r * 1.5; lat(k, [(r * 1.02, h - .16), (R, h - .02), (R, h + .04)], [HO2, HO], n, ph=PI / n, cap=HO3); reling(k, [(math.sin((i + .5) / n * TAU) * R * .95, h + .04, math.cos((i + .5) / n * TAU) * R * .95) for i in range(n + 1)], .2); lat(k, [(r * .82, h + .04), (r * .82, h + .42)], PU3, n, ph=PI / n, cap=False); [bug_(k, (math.sin(b) * r * .82 * math.cos(PI / n), h + .25, math.cos(b) * r * .82 * math.cos(PI / n)), .09, b, False) for q in range(5) for b in [q / 5 * TAU]]; return kuppel(k, (0, h + .42, 0), r * .98, hut, n, spitze)
        return kuppel(k, (0, h, 0), r * 1.12, hut, n, spitze)
# ====================================================================== Technik und Beiwerk
def reling(k, P, h=.24, c=HO2, seil=True):
    """Geländer: Pfosten entlang P = [(x, y, z), …], dazwischen zwei Taue"""
    [stange(k, c, q, (q[0], q[1] + h, q[2]), .018, 4, ende=True) for q in P]; [tau_(k, (a[0], a[1] + h * f, a[2]), (b[0], b[1] + h * f, b[2]), .01) for a, b in zip(P, P[1:]) for f in ((.92, .5) if seil else (.92,))]
def treppe(k, p, l=1., h=.8, w=.34, ry=0, n=None, podest=.34):
    """Außentreppe aus Holz: steigt von p entlang +x um h, oben Podest; Seilgeländer auf der freien Seite (+z)"""
    n = n or max(4, round(h / .13))
    with k.at(p, ry):
        [bx(k, HO3 if i % 2 else HO, (l * (i + .5) / n, h * (i + 1) / n - .04, 0), (l / n + .02, .04, w), ohne=()) for i in range(n)]; [k.beam(HO2, (0, .02, s * w / 2), (l, h - .04, s * w / 2), .035, .09, 0) for s in (1, -1)]
        if podest: bx(k, HO, (l + podest / 2, h - .06, 0), (podest, .06, w + .04), ohne=()); [stange(k, HO2, (l + podest - .05, 0, s * (w / 2 - .03)), (l + podest - .05, h - .05, s * (w / 2 - .03)), .028, 4) for s in (1, -1)]
        reling(k, [(0, .06, w / 2), (l * .5, h * .5, w / 2), (l, h, w / 2)] + ([(l + podest - .02, h, w / 2)] if podest else []), .24)
def wetterfahne(k, p, s=1.):
    """Wetterfahne: Pfeil mit Schwanzflosse in Spielerfarbe, vorn eine kleine Luftschraube"""
    with k.at(p, .6, s): stange(k, EI, (0, -.05, 0), (0, .42, 0), .013, 4, ende=True); stange(k, MES, (0, .34, -.2), (0, .34, .2), .012, 4, anfang=True); two_(k, [(0, .34, -.1), (0, .46, -.2), (0, .46, -.32), (0, .34, -.24), (0, .24, -.3), (0, .24, -.18)], T); [k.add([(x, .34 + y, .21) for x, y in Q], [tuple(range(6))[::e] for e in (1, -1)], MES, jit=0) for Q in blatt(.11, .6, 3)]
def wsack(k, p, h=1.6, s=1., ry=0., C=(T, SEI, T, SEI), n=6):
    """Mast mit Windsack in Spielerfarbe, weht nach +x (ry dreht), mit zwei Abspannseilen"""
    x, y, z = p; stange(k, HO2, p, (x, y + h, z), .026, 5, .7); perle(k, MES, (x, y + h + .03, z), .045); lat(k, [(.07, 0), (.05, .1)], ST2, 6, p, cap=False); d = (math.cos(ry), -.14, -math.sin(ry)); windsack(k, (x + d[0] * .05, y + h - .14 * s, z + d[2] * .05), .62 * s, .13 * s, .06 * s, C, n, d, MES)
def fahne(k, p, h=1.6, w=.6, l=.4, ry=0, c=T):
    """Mast mit Flagge und Luftschraubenzeichen, unten heller Streifen"""
    x, y, z = p; ry = PI if not ry and x > .95 else ry; stange(k, HO2, p, (x, y + h, z), .026, 5, .7); perle(k, MES, (x, y + h + .03, z), .045)
    with k.at((x, y + h - l - .05, z), ry):
        X = [(0, 0), (w * .33, .03), (w * .66, -.02), (w, .01)]; [(two_(k, [(a[0], l * .2, a[1]), (b[0], l * .2, b[1]), (b[0], l, b[1]), (a[0], l, a[1])], c), two_(k, [(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], l * .2, b[1]), (a[0], l * .2, a[1])], SEI)) for a, b in zip(X, X[1:])]
        for e in (1, -1):
            with k.at((w * .5, l * .6, .004 + e * .046), 0 if e > 0 else PI): zeichen51(k, l * .34, 0, SEI)
def fessel(k, p, r=.25, l=.2, C=(T, SEI), n=8, korb_=True):
    """Kleiner Fesselballon an der Leine: Korb, vier Seile, gestreifte Hülle; Oberkante bei l + .24 + 2,1 r"""
    x, y, z = p; q = r / .25; b = y + l; tau_(k, p, (x, b + .02, z)); R = [(.3, 0), (.72, .35), (1., .95), (.9, 1.5), (.5, 1.95), (.0, 2.1)]; o = b + .22 * q
    korb_ and lat(k, [(.055 * q, 0), (.07 * q, .1 * q)], HO3, 6, (x, b, z), cap=HO2); [tau_(k, (x + math.sin(a) * .065 * q, b + .09 * q, z + math.cos(a) * .065 * q), (x + math.sin(a) * r * .3, o + .02, z + math.cos(a) * r * .3), .006) for a in (.4, 1.97, 3.54, 5.1)]
    for j in range(5):
        for i in range(n): g = lambda q_, a: (x + math.sin(a / n * TAU) * R[q_][0] * r, o + R[q_][1] * r, z + math.cos(a / n * TAU) * R[q_][0] * r); c = C[i % 2] if j != 2 else C[(i + 1) % 2]; V = [g(j, i), g(j, i + 1), g(j + 1, i + 1), g(j + 1, i)]; k.add(V[:3] if j == 4 else V, [tuple(range(3 if j == 4 else 4))], c, mt(c), jit=.02)
    k.add([(x + math.sin(i / n * TAU) * r * .3, o, z + math.cos(i / n * TAU) * r * .3) for i in range(n)], [tuple(range(n))[::-1]], HO2)
def winde(k, p, ry=0, s=1.):
    """Seilwinde: Holzbock, dicke Trommel mit Tau, Kurbelräder"""
    with k.at(p, ry, s):
        for e in (1, -1): [k.beam(HO2, (e * .24, 0, z), (e * .24, .36, 0), .05, .05, 0) for z in (-.2, .2)]; bx(k, HO, (e * .24, 0, 0), (.08, .05, .5)); lat(k, [(.17, .24), (.17, .28)], MES, 8, (0, .34, 0), rz=-e * PI / 2, cap=HO2); stange(k, HO2, (e * .3, .44, 0), (e * .42, .44, 0), .016, 4, ende=True)
        lat(k, [(.15, -.2), (.15, -.16), (.11, -.16), (.13, 0), (.11, .16), (.15, .16), (.15, .2)], [HO, HO, SEIL, SEIL, HO, HO], 8, (0, .34, 0), rz=PI / 2, cap=False)
def tank(k, p, r=.24, h=.9, s=1., c=KU):
    """Gastank: stehender Kessel mit Kuppel, Ring in Spielerfarbe, Messingbändern, Ventilrad"""
    with k.at(p, 0, s): lat(k, [(r * 1.08, 0), (r * 1.08, .07), (r, .08), (r, h * .42), (r, h * .6), (r, h * .78), (r * .72, h * .94), (r * .1, h)], [ST2, ST2, c, T, c, KU3, KU3], 9, m=None, cap=MES); [lat(k, [(r * 1.04, y - .02), (r * 1.04, y + .02)], MES, 9, cap=False) for y in (h * .41, h * .61)]; schlauch(k, MES, [(0, h * .97, 0), (0, h * 1.12, 0), (r * .7, h * 1.12, 0), (r * 1.25, h * .9, 0), (r * 1.25, .02, 0)], [.025] * 5, 5); lat(k, [(.07, 0), (.07, .02)], T, 6, (0, h * 1.14, 0), cap=T)
def schraube_(k, p, r=.4, ry=0, rx=0., n=2, c=HO):
    """Große Luftschraube als Werkstück oder Schmuck, Mitte p"""
    with k.at(p, ry, 1, rx): [k.add([(x, y, z * .02) for z in (1, -1) for x, y in Q], [tuple(range(6))[::-1], tuple(range(6, 12))] + [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)], c, jit=.03) for Q in blatt(r, .42, n)]; lat(k, [(r * .16, -.04), (r * .16, .04), (r * .06, .09)], MES, 7, rx=PI / 2, cap=MES)
def gleiter(k, p, ry=0, s=1., rx=0., rz=0.):
    """Gleiter: zwei bespannte Flügel mit Rippen, Rumpfstab, Leitwerk. Bug +z"""
    k.st.append(k.st[-1] @ Matrix.Translation(p) @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rx, 4, 'X') @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Diagonal((s, s, s, 1)))
    k.beam(HO2, (0, 0, .35), (0, .02, -.6), .035, .045, 0)
    for e in (1, -1):
        P = [(0, .05, .2), (.4, .11, .22), (.8, .13, .1), (.74, .11, -.12), (.4, .09, -.16), (0, .05, -.14)]; two_(k, [(e * x, y, z) for x, y, z in (P[0], P[1], P[4], P[5])], T); two_(k, [(e * x, y, z) for x, y, z in P[1:5]], SEI); k.beam(HO, (0, .055, .2), (e * .4, .115, .22), .025, .025, 0); k.beam(HO, (e * .4, .115, .22), (e * .8, .135, .1), .022, .022, 0); tau_(k, (0, -.02, .1), (e * .5, .11, .1), .007); two_(k, [(0, .03, -.45), (e * .22, .05, -.5), (e * .2, .05, -.64), (0, .03, -.62)], SEI)
    two_(k, [(0, .03, -.45), (0, .22, -.58), (0, .2, -.66), (0, .03, -.62)], T); k.st.pop()
def saecke(k, p, n=4, s=1., ry=0):
    """Gestapelte Sandsäcke"""
    with k.at(p, ry, s): [k.ball(mix(0xd6bd8a, 0xc4a872, k.R()), (x, y, z), (.12, .07, .08), 0, .06, (0, 0, 0)) for x, y, z in ((-.13, .06, 0), (.13, .06, .01), (0, .17, 0), (.36, .06, -.02), (.25, .17, 0), (.1, .27, 0))[:n]]
def rolle(k, p, r=.13): x, y, z = p; [lat(k, [(r * .55, 0), (r, .02), (r, .06), (r * .55, .08)], c, 8, (x, y + i * .07, z), cap=False) for i, c in enumerate((SEIL, tint(SEIL, .92)))]
def krat(k, p, s=1.): crt(k, p, .26 * s, k.R(0, 1), LEI)
def fass(k, p, s=.9): bar(k, p, s, HO, T)
def mann(k, p, ry=0, s=1., c=T, kappe=LED, traegt=None):
    """Zierfigur: Fliegerin oder Flieger mit Lederhaube, Brille und wehendem Schal"""
    with k.at(p, ry, s):
        lat(k, [(.08, 0), (.07, .16), (.1, .165), (.075, .36)], [LEI, LEI, c], 7, m=None, cap=c); k.ball(0xe9b991, (0, .43, .005), .06, 0); lat(k, [(.072, .43), (.06, .485), (0, .505)], kappe, 6, (0, 0, -.006), cap=False); bx(k, HIM, (0, .425, .055), (.08, .028, .02), ohne=(0, 3)); lat(k, [(.085, .34), (.055, .385)], SEI, 6, cap=False); two_(k, [(.02, .37, -.06), (.04, .34, -.06), (.09, .37, -.2), (.06, .41, -.21)], SEI)
        for e in (1, -1): stange(k, c, (e * .075, .33, 0), (e * .1, .2, .08) if traegt is None else (e * .07, .25, .13), .026, 4, .9, mt(c))
        traegt == 'kiste' and bx(k, HO3, (0, .19, .18), (.18, .12, .12), ohne=()); traegt == 'sack' and k.ball(0xd6bd8a, (0, .25, .17), (.1, .08, .07), 0, 0, (0, 0, 0)); traegt == 'rohr' and stange(k, MES, (.02, .3, .08), (.04, .42, .34), .022, 5, 1.2, ende=True)
def pflaster(k, p, w, d): pfl(k, p, w, d, ST3, ST, .36)
def windrose(k, p, r=.75):
    """Windrose im Hofpflaster"""
    x, y, z = p; k.add([(x + math.sin(i / 16 * TAU) * r * 1.08, y, z + math.cos(i / 16 * TAU) * r * 1.08) for i in range(16)], [tuple(range(16))], PU2, jit=0)
    for i in range(8): a = i / 8 * TAU; q = r if i % 2 == 0 else r * .66; b = TAU / 16; g = lambda a, l, o=.006: (x + math.sin(a) * l, y + o, z + math.cos(a) * l); k.add([(x, y + .008, z), g(a - b, r * .3), g(a, q)], [(0, 1, 2)], T if i % 2 == 0 else HIM2, mt(T) if i % 2 == 0 else 'v', jit=0); k.add([(x, y + .008, z), g(a, q), g(a + b, r * .3)], [(0, 1, 2)], SEI if i % 2 == 0 else KU3, jit=0)
def laterne(k, p, h=.7):
    x, y, z = p; lat(k, [(.08, 0), (.03, .07), (.022, h)], MES, 6, p, cap=False); lat(k, [(.03, h), (.065, h + .05), (.06, h + .13)], GLAS, 6, p, m='g', cap=False); lat(k, [(.085, h + .13), (.0, h + .21)], KU, 6, p, cap=False)
def zaun(k, a, b, h=.34):
    """Seilzaun mit kleinen Wimpeln"""
    A, B = V3((a[0], 0, a[1])), V3((b[0], 0, b[1])); n = max(1, round((B - A).length / .5)); P = [tuple(A.lerp(B, i / n)) for i in range(n + 1)]; reling(k, P, h, HO2)
    for i in range(n * 2): q, w = A.lerp(B, (i + .2) / (2 * n)), A.lerp(B, (i + .8) / (2 * n)); m = q.lerp(w, .5); c = T if i % 2 == 0 else SEI; two_(k, [(q.x, h * .92, q.z), (w.x, h * .92, w.z), (m.x, h * .5, m.z)], c)
def zelt(k, p, w=1., d=1.2, h=.75, ry=0):
    """Fliegerzelt: gestreiftes Tonnenzelt, offen, mit Feldbett"""
    with k.at(p, ry): n = 5; tonne(k, (0, .0, 0), d, w, h, PI / 2, 0, .0, [0, 2, 4], 6, None, False, SEI, (SEI, LEI, SEI)); [k.add([(math.cos(i / 6 * PI) * w / 2 * f, math.sin(i / 6 * PI) * h * f, -d / 2 + .02) for i in range(7)], [tuple(range(7))[::o]], c, mt(c), jit=0) for f, o, c in ((.99, -1, T), (.98, 1, PU2))]; [k.add([(math.cos(i / 6 * PI) * w * .49, math.sin(i / 6 * PI) * h * .98, z) for i in (q, q + 1) for z in (-d / 2, d / 2)], [(0, 2, 3, 1)], PU2, jit=.02) for q in range(6)]; bx(k, HO, (-.12 * w, 0, -.1), (.3 * w, .13, d * .6)); bx(k, T, (-.12 * w, .13, -.2), (.31 * w, .04, d * .38)); tau_(k, (w * .5, .05, d / 2), (w * .8, 0, d / 2 + .15)); tau_(k, (-w * .5, .05, d / 2), (-w * .8, 0, d / 2 + .15))
def huette(k, p, w=1.3, d=1.1, h=.5, dach=.5, ry=0, tx=0., kam=None, quer=False, f=()):
    """Frühe Hütte: Holzständer mit Leinwand und Putz, Tonnendach"""
    with k.at(p, ry):
        bx(k, PU3, (0, 0, 0), (w, h, d), ohne=(0, 1)); [bx(k, HO2, (x * w / 2, 0, z * d / 2), (.08, h, .08), ohne=(0, 1)) for x in (1, -1) for z in (1, -1)]; bx(k, HO, (0, 0, 0), (w + .05, .08, d + .05)); bx(k, HO2, (0, h - .05, 0), (w + .05, .05, d + .05), ohne=(1,)); tx is not None and tuer(k, (tx, 0, d / 2 + .02), .28, h * .92); [fen(k, (x, h * .34, d / 2), .14, h * .42, 0, 'laden') for x in f]; [bug_(k, (x * w, h * .55, -d / 2), .09, PI) for x in ((-.25, .25) if w > 1.1 else (0,))]; [bug_(k, (e * w / 2, h * .55, 0), .09, e * PI / 2) for e in (1, -1)]
        q, b = (w, d) if quer else (d, w); tonne(k, (0, h, 0), q, b, dach, 0 if quer else PI / 2, .1, giebel=PU3); [(bug_)(k, ((e * q / 2, h + dach * .42, 0) if quer else (0, h + dach * .42, e * q / 2)), dach * .24, e * PI / 2 if quer else (0 if e > 0 else PI)) for e in (1, -1)]; kam and rohr_(k, (kam[0], h + dach * .35, kam[1]), kam[2])
def vordach(k, p, w=.7, l=.3, h=.14, ry=0):
    """Kleines Vordach über einer Tür mit zwei Streben"""
    with k.at(p, ry): pult(k, (0, 0, 0), w, l, h, 0, None, 3); [k.beam(HO2, (e * w * .42, -.3, .02), (e * w * .42, -h - .03, l * .8), .03, .03, 0) for e in (1, -1)]
def halle_offen(k, p, w, d, h, dach, ry=0, n=2, band=None):
    """Offener Hangar: Holzstützen, Tonnendach auf Bindern, vorn offen (Öffnung nach +z, First entlang z)"""
    with k.at(p, ry):
        [(bx(k, HO2, (e * w / 2, 0, -d / 2 + d * i / n), (.09, h, .09), ohne=(0, 1)), bx(k, ST2, (e * w / 2, 0, -d / 2 + d * i / n), (.15, .1, .15))) for e in (1, -1) for i in range(n + 1)]; [k.beam(HO, (e * w / 2, h - .04, -d / 2), (e * w / 2, h - .04, d / 2), .08, .08, 0) for e in (1, -1)]; tonne(k, (0, h, 0), d, w, dach, PI / 2, .1, giebel=None, band=band); m = 7
        for i in range(m): a, b = (i / m * PI, (i + 1) / m * PI); f = .97; k.add([(math.cos(q) * (w / 2 + .1) * f, h + math.sin(q) * dach * f, z) for q in (a, b) for z in (-d / 2, d / 2)], [(0, 2, 3, 1)], tint(HO3, .85), jit=.02)
        [k.beam(HO2, (-w / 2, h + .02, z), (w / 2, h + .02, z), .06, .07, 0) for z in (-d / 2, d / 2)]
# ====================================================================== Haupthallen (4 × 4)
def hall_0_51(k):                                                       # Startwiese: große Hütte mit Fesselballon, Fliegerzelte, Aussichtsgerüst, halb gefüllter Ballon im Hof
    bod(k, 5.85, 5.85, GND); huette(k, (-.35, 0, -1.35), 2.3, 1.7, .74, .85, 0, 0., (-.7, -.4, .7), f=(-.75, .75)); fessel(k, (.35, 1.52, -1.35), .3, .12); vordach(k, (0 - .35, .9, -.49), .72, .3)
    zelt(k, (-2.05, 0, .55), 1.05, 1.35, .8, .5); zelt(k, (2.05, 0, .35), 1.05, 1.3, .8, -.5); ausguck(k, (1.95, 0, -1.7), 1.7); aufblasen(k, (.05, 0, 1.0)); winde(k, (-1.35, 0, 1.85), .5, .9); tank(k, (1.45, 0, 1.55), .2, .75); saecke(k, (.95, 0, 2.0), 5, .9, .3); saecke(k, (-.9, 0, .25), 3, .9); rolle(k, (-.85, 0, 2.15)); krat(k, (1.85, 0, 1.75)); schraube_(k, (.95, .42, -.42), .4, 0, -.12)
    mann(k, (-.75, 0, 1.45), 1.2, 1.05); mann(k, (.75, 0, 1.35), -1.4, 1.05, HIM, traegt='sack'); mann(k, (-.1, 0, 2.05), 3.1, 1.05, T, 0xd0a068); mann(k, (1.2, 0, .45), .6, 1.05, traegt='kiste')
    [zaun(k, a, b) for a, b in (((-2.7, 2.6), (-.95, 2.6)), ((.95, 2.6), (2.7, 2.6)))]; [wsack(k, (e * .78, 0, 2.55), 1.75, 1.1, .3 if e > 0 else PI - .3) for e in (1, -1)]; fahne(k, (-2.65, 0, -.75), 1.7); k.mark('spots', (0, 0, 2.5), PI)
def ausguck(k, p, h=1.7):
    """Aussichtsgerüst mit Korb und Windsack"""
    with k.at(p):
        [k.beam(HO2, (x * .4, 0, z * .4), (x * .26, h, z * .26), .07, .07, 0) for x in (1, -1) for z in (1, -1)]; [k.beam(HO, (e * .37, .35, .38 * s), (-e * .29, h * .75, .29 * s), .035, .035, 0) for e in (1, -1) for s in (1, -1)]; [k.beam(HO, (.38 * s, .35, e * .37), (.29 * s, h * .75, -e * .29), .035, .035, 0) for e in (1, -1) for s in (1, -1)]
        bx(k, HO, (0, h, 0), (.78, .06, .78), ohne=()); lat(k, [(.46, .06), (.52, .32)], [T], 4, (0, h, 0), ph=PI / 4, cap=False, m='t'); lat(k, [(.44, .32), (.4, .07)], HO3, 4, (0, h, 0), ph=PI / 4, cap=False); lat(k, [(.54, .32), (.54, .37), (.44, .37)], HO2, 4, (0, h, 0), ph=PI / 4, cap=False); mann(k, (.02, h + .06, .05), .4, 1., traegt='rohr'); [stange(k, HO, (x, 0, .62), (x, h, .36), .02, 4) for x in (-.11, .11)]; [stange(k, HO, (-.11, h * i / 7, .62 - .26 * i / 7), (.11, h * i / 7, .62 - .26 * i / 7), .014, 4) for i in range(1, 7)]; wsack(k, (-.3, h + .06, -.3), 1.05, .8, PI * .85)
def aufblasen(k, p, s=1.):
    """Ballon beim Füllen: Hülle steht halb hoch, Korb liegt daneben, Schlauch vom Tank"""
    with k.at(p, 0, s):
        n = 10; R = [(.5, 0), (.62, .18), (.6, .5), (.42, .82), (.16, .98), (0, 1.0)]
        for j in range(5):
            for i in range(n): g = lambda q, a: (math.sin(a / n * TAU) * R[q][0], R[q][1], math.cos(a / n * TAU) * R[q][0]); c = T if i % 2 else SEI; V = [g(j, i), g(j, i + 1), g(j + 1, i + 1), g(j + 1, i)]; k.add(V[:3] if j == 4 else V, [(0, 1, 2) if j == 4 else (0, 1, 2, 3)], c, mt(c), jit=.03)
        for i in range(5): a = i / 5 * TAU + .3; tau_(k, (math.sin(a) * .58, .55, math.cos(a) * .58), (math.sin(a) * .95, .02, math.cos(a) * .95)); stange(k, HO2, (math.sin(a) * .95, 0, math.cos(a) * .95), (math.sin(a) * 1.0, .12, math.cos(a) * 1.0), .02, 4, ende=True)
        schlauch(k, LED, [(.55, .1, .15), (.85, .05, .3), (1.2, .05, .42)], [.05, .05, .05], 5)
def ballon_gross(k, p, r=.5): fessel(k, p, r, .15)
def hall_1_51(k):                                                       # Fliegerschule: zweigeschossiges Haus mit Rosengiebel, zwei Hangarflügel, Kuppelturm, Hof mit Windrose
    bod(k, 5.85, 5.85, GND); pflaster(k, (0, 0, .85), 2.5, 3.0); windrose(k, (0, .075, .95), .85); haus(k, (0, 0, -1.3), 1.9, 1.85, .84, 2, 0, .95, False, 0., (-.62, .62), (.6, -.55, 1.1), 'markise'); vordach(k, (0, .82, -.37), .85, .36); fessel(k, (0, 2.65, -1.0), .3, .1)
    for e in (1, -1): haus(k, (e * 1.82, 0, -1.25), 1.75, 1.35, .82, 1, 0, .62, True, None, (e * -.42, e * .12, e * .6), None, 'laden'); schleppe(k, (e * 1.95, .74, -.57), 1.6, .42, .16)
    turm(k, (-2.25, 0, .85), .46, 2.3, .62, 3, 8, 0, True, galerie=True); halle_offen(k, (2.1, 0, .95), 1.15, 1.35, .72, .55); gleiter(k, (2.1, .42, .95), -.25, .62, -.1); treppe(k, (1.02, 0, -.35), .0001 + .9, .8, .3, 0) if 0 else None
    [mann(k, p, r, 1.05, c, kp, t) for p, r, c, kp, t in (((-.45, .08, 1.2), 1., T, LED, None), ((.45, .08, .75), -1.2, HIM, LED, 'rohr'), ((.1, .08, 1.9), 2.9, T, 0xd0a068, None), ((1.15, 0, 1.75), -2., T, LED, 'kiste'))]; tank(k, (-1.35, 0, -.25), .2, .8); tank(k, (1.25, 0, -.3), .2, .8); saecke(k, (-1.3, 0, 1.75), 6, .9, .4); winde(k, (1.35, 0, 2.2), .3, .8); [laterne(k, (e * 1.35, 0, .55), .65) for e in (1, -1)]
    [wsack(k, (e * .85, 0, 2.55), 1.9, 1.15, .3 if e > 0 else PI - .3) for e in (1, -1)]; [fahne(k, (e * 2.6, 0, 2.3), 1.7) for e in (1, -1)]; k.mark('spots', (0, 0, 2.8), PI)
def schleppe(k, p, w, l, h, n=3):
    """Laubengang: Schleppdach auf Holzstützen; p = Oberkante an der Wand"""
    pult(k, p, w, l, h); x, y, z = p; [bx(k, HO2, (x - w / 2 + .06 + (w - .12) * i / n, 0, z + l - .05), (.06, y - h - .03, .06), ohne=(0, 1)) for i in range(n + 1)]
def hall_2_51(k):                                                       # Admiralität: Kuppelbau mit Startdeck, zwei Hangarschiffe, vier Türme, Fesselballone, Hof mit Windrose und Luftschraubendenkmal
    bod(k, 5.95, 5.95, GND); pflaster(k, (0, 0, 1.2), 3.0, 2.8); windrose(k, (0, .075, 1.45), .95)
    haus(k, (0, 0, -1.25), 2.1, 1.9, .82, 3, 0, .9, False, 0., (-.46, .46), None, 'markise'); vordach(k, (0, .82, -.28), 1.0, .42, .16)
    with k.at((0, 3.2, -1.35)): lat(k, [(.62, -.35), (.62, .3)], PU3, 12, ph=PI / 12, cap=False); lat(k, [(.7, .26), (.7, .32)], HO3, 12, ph=PI / 12, cap=HO3); [bug_(k, (math.sin(a) * .6, .1, math.cos(a) * .6), .11, a, False) for a in [i / 6 * TAU for i in range(6)]]; kuppel(k, (0, .32, 0), .68, .62, 12, 'fahne', 2, 1.1)
    for e in (1, -1):
        haus(k, (e * 1.95, 0, -1.4), 1.8, 1.6, .85, 2, 0, .75, True, None, (e * -.45, e * .1, e * .62), None, 'laden'); schleppe(k, (e * 1.98, .82, -.59), 1.65, .45, .16); fessel(k, (e * 2.2, 2.45, -1.4), .3, .1)
        turm(k, (e * 2.35, 0, .45), .5, 2.5, .68, 4, 8, 0, True, galerie=True); turm(k, (e * 1.02, 0, -.25), .3, 2.9, .5, 4, 8, spitze=None); fahne(k, (e * 1.02, 3.35, -.25), .75, .42, .28, 0 if e > 0 else PI)
        halle_offen(k, (e * 2.15, 0, 1.85), 1.05, 1.2, .62, .5); wsack(k, (e * 1.3, 0, 2.65), 1.95, 1.15, .3 if e > 0 else PI - .3); laterne(k, (e * 1.2, .05, .75), .7); tank(k, (e * 1.5, 0, .35), .19, .8)
    gleiter(k, (2.15, .36, 1.85), -.2, .55, -.08); winde(k, (-2.15, 0, 1.8), .2, .95)
    lat(k, [(.3, 0), (.3, .1), (.22, .12), (.16, .5), (.2, .54), (.2, .6)], [ST2, ST3, ST, ST3, ST3], 8, (0, .06, .35), ph=PI / 8, cap=ST3); schraube_(k, (0, 1.08, .35), .46, 0, 0, 3, MES)
    [mann(k, p, r, 1.05, c, kp, t) for p, r, c, kp, t in (((-.6, .08, 1.35), 1., T, LED, None), ((.65, .08, 1.0), -1.2, HIM, LED, 'rohr'), ((.15, .08, 2.3), 2.9, T, 0xd0a068, None), ((-.85, .08, 2.1), .4, T, LED, 'kiste'))]; saecke(k, (.95, .05, 2.05), 5, .9, .3); k.mark('spots', (0, 0, 2.85), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def fhome_51_0(k):                                                      # a: Hütte mit Giebel und Fesselballon
    bod(k, 2.85, 2.85, GND); huette(k, (-.2, 0, -.45), 1.35, 1.2, .55, .58, 0, 0., (.38, -.3, .45), f=()); fessel(k, (-.2, 1.1, -.5), .24, .1); zaun(k, (-1.25, 1.2), (.15, 1.2), .28); saecke(k, (.75, 0, .35), 4, .8, .4); rolle(k, (-.95, 0, .55), .11); mann(k, (.05, 0, .75), .4, .95, traegt='sack'); wsack(k, (1.15, 0, .95), 1.35, .9, PI * .8)
def fhome_51_0_b(k):                                                    # b: Fliegerzelt mit Ausguck
    bod(k, 2.85, 2.85, GND); zelt(k, (-.45, 0, -.15), 1.3, 1.5, .95, .15); ausguck(k, (.85, 0, -.65), 1.15); tank(k, (1.05, 0, .55), .17, .62); krat(k, (.65, 0, .75)); winde(k, (-.6, 0, 1.05), .15, .7); mann(k, (.35, 0, 1.05), -.5, .95)
def fhome_51_0_c(k):                                                    # c: Querhütte mit Schleppdach und Gleiter
    bod(k, 2.85, 2.85, GND); huette(k, (.0, 0, -.6), 2.0, 1.0, .55, .5, 0, -.55, (.7, -.2, .42), True, (.1,)); schleppe(k, (.45, .56, -.08), 1.0, .5, .13, 2); gleiter(k, (-.45, .12, .75), .7, .62); [stange(k, HO2, (-.45 + x, 0, .75 + z), (-.45, .12, .75), .02, 4) for x, z in ((.15, .1), (-.15, .1), (0, -.18))]; saecke(k, (.65, 0, .28), 3, .75); mann(k, (.5, 0, .85), -1.4, .95, HIM); wsack(k, (1.2, 0, 1.05), 1.3, .9, PI * .8)
def fhome_51_1(k):                                                      # a: Putzhaus mit Rosengiebel, Vordach
    bod(k, 2.85, 2.85, GND); haus(k, (-.25, 0, -.4), 1.4, 1.35, .74, 1, 0, .68, False, 0., (-.47, .47), (.4, -.35, .95)); vordach(k, (-.25, .74, .28), .62, .28); fessel(k, (-.25, 1.45, -.4), .25, .1); tank(k, (.85, 0, -.45), .18, .72); saecke(k, (.85, 0, .35), 4, .8, .3); laterne(k, (-1.15, 0, .85), .6); mann(k, (.1, 0, .9), .5, .95); wsack(k, (1.18, 0, 1.0), 1.5, .95, PI * .8); zaun(k, (-1.25, 1.25), (-.2, 1.25), .28)
def fhome_51_1_b(k):                                                    # b: Traufhaus mit Außentreppe zum Dachdeck und Rundturm
    bod(k, 2.85, 2.85, GND); haus(k, (-.3, 0, -.6), 1.55, 1.05, .76, 1, 0, .55, True, .35, (-.35,)); turm(k, (.78, 0, -.5), .38, 1.5, .5, 2, 8); podium(k, (-.75, 0, .32), .8, .62, .74); fass(k, (.85, 0, .4), .8); rolle(k, (.45, 0, .85), .11); mann(k, (.15, 0, .55), .2, .95, traegt='kiste'); mann(k, (-.75, .78, .32), .5, .95, HIM, LED, 'rohr'); fahne(k, (1.2, 0, 1.0), 1.4)
def podium(k, p, w, d, h):
    """Holzdeck auf Stützen mit Seilgeländer und Leiter"""
    with k.at(p): [bx(k, HO2, (x * (w / 2 - .05), 0, z * (d / 2 - .05)), (.06, h, .06), ohne=(0, 1)) for x in (1, -1) for z in (1, -1)]; bx(k, HO, (0, h - .02, 0), (w, .06, d), ohne=()); reling(k, [(-w / 2 + .03, h + .04, -d / 2 + .05), (-w / 2 + .03, h + .04, d / 2 - .03), (w / 2 - .03, h + .04, d / 2 - .03), (w / 2 - .03, h + .04, -d / 2 + .05)], .22); [stange(k, HO3, (x, 0, d / 2 + .22), (x, h + .04, d / 2 + .02), .018, 4) for x in (-.1, .1)]; [stange(k, HO3, (-.1, h * i / 5, d / 2 + .22 - .2 * i / 5), (.1, h * i / 5, d / 2 + .22 - .2 * i / 5), .014, 4) for i in range(1, 5)]
def fhome_51_1_c(k):                                                    # c: Rundhaus unter großer Kuppel
    bod(k, 2.85, 2.85, GND); turm(k, (-.15, 0, -.35), .82, .82, .82, 1, 12, 0, True, None, sock=.12); lat(k, [(.3, 1.52), (.3, 1.74)], PU3, 8, (-.15, 0, -.35), cap=False); kuppel(k, (-.15, 1.74, -.35), .34, .3, 8, 'fahne', 2, .9); vordach(k, (-.15, .72, .43), .6, .3); schraube_(k, (.95, .42, .2), .38, -.5, -.15); [bx(k, HO2, (.95 + x, 0, .16), (.05, .3, .05)) for x in (-.14, .14)]; saecke(k, (-1.05, 0, .65), 4, .8, .3); mann(k, (.25, 0, .85), .4, .95); wsack(k, (1.15, 0, 1.05), 1.4, .95, PI * .8)
def fhome_51_2(k):                                                      # a: dreigeschossiges Kapitänshaus mit Fesselballon und Rundturm
    bod(k, 2.85, 2.85, GND); haus(k, (-.3, 0, -.4), 1.25, 1.3, .7, 3, 0, .62, False, 0., (-.38, .38), None, 'markise'); vordach(k, (-.3, .72, .26), .62, .28); fessel(k, (-.3, 2.75, -.35), .27, .1); turm(k, (.72, 0, -.35), .4, 2.1, .52, 3, 8); tank(k, (.98, 0, .45), .16, .65); laterne(k, (-1.12, 0, .95), .62); mann(k, (.15, 0, .85), .3, .95); wsack(k, (1.2, 0, 1.1), 1.6, .95, PI * .8); zaun(k, (-1.25, 1.25), (-.25, 1.25), .28)
def fhome_51_2_b(k):                                                    # b: Haus des Schraubenbauers: Werkstatt unten, Außentreppe, Luftschraube am Giebel
    bod(k, 2.85, 2.85, GND); haus(k, (.05, 0, -.5), 1.8, 1.25, .76, 2, 0, .68, True, -.5, (-.05, .5), (.6, -.25, .95), 'markise'); schraube_(k, (-.5, 1.17, .16), .3, 0, 0, 3, MES); treppe(k, (1.15, 0, .38), .95, .78, .32, PI, None, .42); awn(k, (-.45, .72, .13), .8, .32, .14, 6, T, SEI); schraube_(k, (-1.05, .36, .55), .36, .5, -.2); gleiter(k, (.05, 2.22, -.5), .5, .55, -.12); fass(k, (-.55, 0, .55), .8); mann(k, (-.35, 0, .95), .4, .95, traegt='kiste'); laterne(k, (-1.15, 0, 1.1), .62); fahne(k, (1.22, 0, 1.1), 1.6)
def fhome_51_2_c(k):                                                    # c: Doppelhaus mit Dachsteg und Aussichtskuppel
    bod(k, 2.85, 2.85, GND); haus(k, (-.72, 0, -.45), 1.0, 1.25, .72, 2, 0, .55, False, 0., (), None); turm(k, (.62, 0, -.45), .58, 1.9, .62, 2, 10, 0, False, galerie=True); k.beam(HO, (-.2, .72, -.45), (.12, .72, -.45), .5, .06, 0); vordach(k, (-.72, .72, .18), .58, .28); schleppe(k, (.62, .68, .0), .95, .55, .13, 2); saecke(k, (.6, 0, .28), 5, .8); fessel(k, (-.72, 2.0, -.45), .25, .1); mann(k, (-.2, 0, .9), -.3, .95, HIM, LED, 'rohr'); laterne(k, (-1.2, 0, .8), .6); wsack(k, (1.2, 0, 1.1), 1.55, .95, PI * .8); rolle(k, (.15, 0, 1.05), .11)
# ====================================================================== Volksbau (3 × 3): Ankerturm
def uniq_51(k):                                                         # Ankerturm: schlanker Mast aus Stahl und Holz, 6,4 hoch, runde Plattform, lange Wimpel, Winden und Gastanks am Fuß
    bod(k, 4.4, 4.4, GND, 20); pflaster(k, (0, 0, .3), 3.7, 3.4); windrose(k, (0, .075, 1.35), .62); H = 5.35; n = 4; f = lambda y: .72 - .48 * (y / H) ** .75; E = lambda i, y: (math.sin((i + .5) / n * TAU) * f(y), y, math.cos((i + .5) / n * TAU) * f(y))
    lat(k, [(1.12, 0), (1.12, .2), (1.0, .22), (.98, .34)], [ST2, ST3, ST], 10, (0, .04, -.35), ph=PI / 10, cap=ST3)
    with k.at((0, .36, -.35)):
        Y = [0, .8, 1.55, 2.25, 2.9, 3.5, 4.05, 4.55, 5.0]
        for i in range(n):
            [k.beam(STAHL, E(i, a), E(i, b), .11, .11, 0) for a, b in ((0, 1.55), (1.55, 2.9), (2.9, 4.05), (4.05, 5.0))]; bx(k, ST, E(i, 0), (.26, .16, .26), (0, (i + .5) / n * TAU, 0))
            for j, (a, b) in enumerate(zip(Y, Y[1:])): k.beam(HO, E(i, b), E(i + 1, b), .065, .065, 0); k.beam(STAHL2, E(i + j % 2, a), E(i + 1 - j % 2, b), .04, .04, 0); j % 2 == 0 and k.beam(STAHL2, E(i + 1, a), E(i, b), .04, .04, 0)
        lat(k, [(.15, 0), (.15, 5.0)], HO3, 6, cap=False); [lat(k, [(.165, y), (.165, y + .3)], T, 6, cap=False, m='t') for y in (.3, 1.7, 3.0, 4.15)]                       # Aufzugschacht mit Farbringen
        with k.at((0, 5.0, 0)):                                         # Plattform
            m = 12; lat(k, [(.26, -.35), (.95, -.02), (.98, .08)], [HO2, HO], m, ph=PI / m, cap=HO3); lat(k, [(1.0, -.03), (1.0, .06)], T, m, ph=PI / m, cap=False, m='t'); [k.beam(STAHL2, (math.sin(a) * .22, -.5, math.cos(a) * .22), (math.sin(a) * .85, -.05, math.cos(a) * .85), .045, .045, 0) for a in [i / 6 * TAU for i in range(6)]]; reling(k, [(math.sin((i + .5) / m * TAU) * .92, .08, math.cos((i + .5) / m * TAU) * .92) for i in range(m + 1)], .26)
            lat(k, [(.26, .08), (.24, .36)], PU3, 8, ph=PI / 8, cap=False); [bug_(k, (math.sin(a) * .235, .22, math.cos(a) * .235), .07, a, False) for a in (0, PI / 2, PI, -PI / 2)]; lat(k, [(.33, .36), (.2, .5), (.09, .56), (.075, .74), (.12, .78), (.0, .92)], [KU, KU3, MES, MES, MES], 8, ph=PI / 8, cap=False); lat(k, [(.12, .74), (.2, .69), (.2, .65), (.13, .66)], MES, 8, cap=False)
            for s in (1, -1): k.beam(HO2, (s * .5, .08, .55), (s * .85, .5, .95), .05, .05, 0); perle(k, MES, (s * .86, .52, .96), .06); mann(k, (s * .55, .08, .15), s * 1.2, 1., T if s > 0 else HIM, LED, 'rohr' if s > 0 else None); tau_(k, (s * .85, .5, .95), (s * 1.45, -4.95, 1.75), .013)
            P0 = (.95, -.12, -.1); Q = [(P0[0] + .12 * i + .05, P0[1] - .42 * i, P0[2] + .09 * math.sin(i * 1.7)) for i in range(7)]; stange(k, HO2, (.9, .02, -.1), (1.12, .02, -.1), .02, 4, ende=True)
            for i, (a, b) in enumerate(zip(Q, Q[1:])): w = .19 * (1 - i / 7.5); w1 = .19 * (1 - (i + 1) / 7.5); two_(k, [(a[0], a[1], a[2] - w), (a[0], a[1], a[2] + w), (b[0], b[1], b[2] + w1), (b[0], b[1], b[2] - w1)], T if i % 3 != 2 else SEI)
            windsack(k, (-.98, .1, -.1), .75, .15, .07, (T, SEI, T, SEI), 7, (-1, -.18, -.1), MES); stange(k, HO2, (-.85, .1, -.1), (-1.0, .1, -.1), .018, 4)
    for s in (1, -1): winde(k, (s * 1.45, .05, 1.35), -s * .35, 1.25); [tank(k, (s * x, .04, z), .27, h) for x, z, h in ((1.5, -1.55, 1.25), (1.72, -.85, 1.05))]; saecke(k, (s * .95, .05, 1.85), 5, .9, s * .3); laterne(k, (s * .72, .05, 1.0), .7); fahne(k, (s * 2.02, 0, 2.02), 1.75)
    tuer(k, (0, .36, .06), .34, .62); [bx(k, ST3, (0, .05, .72 + i * .16), (.8, .24 - i * .08, .17)) for i in range(3)]; haus(k, (0, .0, -1.85), 1.5, .62, .62, 1, 0, .36, True, None, (), None, rosa=False); schlauch(k, MES, [(1.5, .3, -1.3), (1.1, .3, -1.0), (.75, .45, -.6)], [.045, .045, .045], 5); schlauch(k, MES, [(-1.5, .3, -1.3), (-1.1, .3, -1.0), (-.75, .45, -.6)], [.045, .045, .045], 5)
    mann(k, (-.85, .06, 1.25), 1.8, 1.05); mann(k, (.35, .08, 1.75), 2.8, 1.05, HIM); mann(k, (1.0, .06, .75), -.6, 1.05, traegt='sack'); k.mark('spots', (0, 0, 2.1), PI)
STAHL, STAHL2 = 0x8d9aa5, 0x707c88
# ====================================================================== Bauten 3 × 3
def ziel(k, p, ry=0, s=1.): ziel0(k, p, ry, s)
def puppe(k, p, ry=0):
    """Übungspuppe mit Fliegerhaube"""
    with k.at(p, ry): stange(k, HO2, (0, 0, 0), (0, .5, 0), .035, 5); lat(k, [(.13, .24), (.12, .5), (.05, .58)], T, 7, m='t'); k.rod(STRAW, (-.27, .48, 0), (.27, .48, 0), .04, 5); k.ball(STRAW2, (0, .67, 0), .095, 0, .05); lat(k, [(.11, .67), (.08, .76), (0, .79)], LED, 7, cap=False); lat(k, [(.12, .54), (.07, .6)], SEI, 7, cap=False)
def staender(k, p, ry=0, w=.8, kind='spear', n=4): stand_(k, p, ry, w, kind, n, HO2)
def spots(k): k.mark('spots', (0, 0, 2.0), PI)
def tore(k, x=1.95, z=1.95, h=1.65): wsack(k, (x, 0, z), h, 1., PI * .85); wsack(k, (-x, 0, z), h, 1., PI * .15)
def n51_barracks_0(k):                                                  # Wache: Hütte, Fliegerzelt, Übungspuppen
    bod(k, 4.4, 4.4, GND, 18); huette(k, (-.55, 0, -1.1), 2.2, 1.45, .68, .72, 0, 0., (-.7, -.3, .6), f=(-.72, .72)); fessel(k, (-.1, 1.38, -1.1), .26, .1); zelt(k, (1.4, 0, -.95), 1.05, 1.35, .85, -.15); sand(k, (0, 0, 1.0), 3.4, 1.7, SAN); [puppe(k, (x, .05, .95), r) for x, r in ((-1.0, .2), (0, -.1), (1.0, -.3))]; staender(k, (-1.75, 0, .35), PI / 2 - .3, .8); saecke(k, (.55, 0, .0), 6, .9); mann(k, (-.5, .05, 1.5), 2.8, 1.05); mann(k, (.55, .05, 1.45), 3.4, 1.05, HIM); tore(k); spots(k)
def n51_barracks_1(k):                                                  # Kaserne: zwei Geschosse, Mittelbau mit Rose, Kuppelturm, Sprungturm mit Fallschirm
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, .95), 3.6, 1.9); haus(k, (-.35, 0, -1.2), 2.7, 1.25, .74, 2, 0, .62, True, None, (-1.05, .95), None, pf=4); haus(k, (-.35, 0, -.65), 1.1, .95, .76, 2, 0, .58, False, 0., (-.34, .34), None, 'markise', hinten=False); vordach(k, (-.35, .74, -.17), .66, .28); schirmturm(k, (1.5, 0, -1.15), 2.6)
    schleppe(k, (-1.32, .66, -.57), .8, .38, .13, 2); staender(k, (-1.3, .05, -.0), 0, .65); staender(k, (1.65, .05, .3), -.4, .7, 'sword'); [puppe(k, (x, .06, 1.05), r) for x, r in ((-1.15, .3), (1.15, -.3))]; mann(k, (-.7, .06, 1.35), -1.5, 1.05); mann(k, (.7, .06, 1.3), 1.6, 1.05, HIM); mann(k, (0, .06, .75), 0, 1.1); fessel(k, (-1.2, 2.08, -1.2), .27, .1); laterne(k, (.4, .05, .15), .6); saecke(k, (.75, .05, -.3), 4, .8); tore(k, 2.0, 1.95, 1.8); spots(k)
def schirmturm(k, p, h):
    """Sprungturm: Fachwerkmast mit Plattform und aufgehängtem Übungsschirm"""
    with k.at(p):
        for e in (1, -1):
            for s in (1, -1): k.beam(HO2, (e * .42, 0, s * .42), (e * .24, h, s * .24), .08, .08, 0)
        g = lambda y: .42 - .18 * y / h
        for a, b in ((.1, .9), (.9, 1.7), (1.7, h - .1)):
            for r in range(4): k.st.append(k.st[-1] @ Matrix.Rotation(r * PI / 2, 4, 'Y')); k.beam(HO, (-g(a), a, g(a)), (g(b), b, g(b)), .04, .04, 0); k.beam(HO, (-g(b), b, g(b)), (g(b), b, g(b)), .05, .05, 0); k.st.pop()
        bx(k, HO, (0, h, 0), (.85, .07, .85), ohne=()); reling(k, [(x * .38, h + .07, z * .38) for x, z in ((1, -1), (-1, -1), (-1, 1), (1, 1), (1, -1))], .22); mann(k, (-.12, h + .07, .1), .3, 1.)
        stange(k, HO2, (.2, h + .07, -.2), (.2, h + .95, -.2), .035, 5); n = 8; R = [(.55, .62), (.46, .8), (.24, .92), (0, .96)]
        for j in range(3):
            for i in range(n): q = lambda a, b, f=1.: (.2 + math.sin(b / n * TAU) * R[a][0] * f, h + .07 + R[a][1] - (1 - f) * .3, -.2 + math.cos(b / n * TAU) * R[a][0] * f); c = T if i % 2 else SEI; V = [q(j, i), q(j, i + 1), q(j + 1, i + 1), q(j + 1, i)]; F = (0, 1, 2) if j == 2 else (0, 1, 2, 3); k.add(V[:len(F)], [F, F[::-1]], c, mt(c), jit=.02)
        [tau_(k, (.2 + math.sin(a) * .53, h + .69, -.2 + math.cos(a) * .53), (.2 + math.sin(a) * .06, h + .12, -.2 + math.cos(a) * .06), .007) for a in [i / 4 * TAU for i in range(4)]]
def n51_range_0(k):                                                     # Schießplatz: Hütte, Scheiben an Ballonen
    bod(k, 4.4, 4.4, GND, 18); huette(k, (-1.3, 0, -1.2), 1.25, 1.15, .58, .55, 0, 0., None); [ziel(k, (x, 0, -1.35), 0, 1.05) for x in (.1, .95)]; zielballon(k, (1.7, 0, -1.3)); zaun(k, (-.45, -2.0), (2.05, -2.0), .42); zaun(k, (2.05, -2.0), (2.05, .3), .42); sand(k, (.3, 0, .55), 3.2, 1.9, SAN); staender(k, (-1.1, 0, .35), .3, .7, 'bow', 3); mann(k, (.15, .05, 1.15), PI, 1.05); mann(k, (1.1, .05, 1.2), PI + .15, 1.05, HIM); saecke(k, (.6, .05, .55), 6, .95); krat(k, (-1.55, 0, 1.4)); fass(k, (-1.2, 0, 1.5)); tore(k); spots(k)
def zielballon(k, p, h=.55):
    """Zielscheibe unter einem kleinen Ballon"""
    x, y, z = p; bx(k, ST2, (x, y, z), (.2, .14, .2)); fessel(k, (x, y + .1, z), .26, h, (T, SEI), 8, False)
    with k.at((x, y + h - .08, z)): [vi(k, c, kreis(r, 10), .03 + i * .004) for i, (r, c) in enumerate(((.19, SEI), (.14, T), (.08, SEI), (.04, MES)))]; vi(k, HO3, [(-a, b) for a, b in kreis(.19, 10)][::-1], .0) if 0 else k.add([(a, b, .028) for a, b in kreis(.19, 10)], [tuple(range(10))[::-1]], HO3)
def n51_range_1(k):                                                     # Schützenschule: Haus mit Galerieturm, überdachte Schießbahn, Zielballone
    bod(k, 4.4, 4.4, GND, 18); haus(k, (-1.2, 0, -1.0), 1.5, 1.45, .76, 2, 0, .66, False, 0., (-.48, .48), None, 'markise'); vordach(k, (-1.2, .74, -.27), .66, .28); turm(k, (.0, 0, -1.6), .4, 2.4, .55, 3, 8, galerie=True); bx(k, ST, (1.25, 0, -1.95), (1.5, .85, .14)); bx(k, ST2, (1.25, 0, -1.95), (1.56, .12, .2)); bx(k, HO2, (1.25, .85, -1.95), (1.58, .06, .24), ohne=()); [bx(k, T if i % 2 else HO3, (.6 + i * .325, .91, -1.95), (.29, .2, .06)) for i in range(5)]; [bug_(k, (x, .5, -2.022), .13, PI) for x in (.75, 1.25, 1.75)]; [ziel(k, (x, 0, -1.55), 0, 1.) for x in (.85,)]; zielballon(k, (1.6, 0, -1.4))
    halle_offen(k, (1.25, 0, .0), 1.55, .95, .85, .42); bx(k, HO, (1.25, .34, .3), (1.4, .05, .22), ohne=()); [bx(k, HO2, (x, 0, .3), (.06, .34, .06)) for x in (.62, 1.88)]; [saecke(k, (x, .39, .3), 1, .8) for x in (.95, 1.6)]; pflaster(k, (0, 0, 1.3), 3.6, 1.2); staender(k, (-1.75, .05, .45), .2, .7, 'bow', 4); mann(k, (.95, .05, .72), PI, 1.05); mann(k, (1.55, .05, .72), PI, 1.05, HIM); mann(k, (-.5, .05, 1.1), .6, 1.05, traegt='rohr'); fessel(k, (-1.2, 2.2, -1.0), .27, .1); saecke(k, (-1.4, .05, 1.65), 5, .9); laterne(k, (-.35, .05, .25), .6); tore(k, 2.0, 2.0, 1.8); spots(k)
PF = (0xd8cbb8, 0xb98654, 0xe6dccb)
def pferd_(k, p, ry=0, c=PF[0], s=1.05): nag(k, p, ry, c, s, True, 0xf0e6d2)
def n51_stable_0(k):                                                    # Pferch mit offenem Tonnendach
    bod(k, 4.4, 4.4, GND, 18); bx(k, PU3, (0, 0, -1.78), (3.4, .95, .1)); [bx(k, HO2, (-1.65 + i * .825, 0, -1.79), (.08, .95, .16)) for i in range(5)]; [bug_(k, (x, .55, -1.832), .11, PI) for x in (-1.24, -.41, .41, 1.24)]; [bx(k, HO2, (x, 0, -.65), (.09, .95, .09)) for x in (-1.6, -.55, .55, 1.6)]; k.beam(HO2, (-1.65, .93, -.65), (1.65, .93, -.65), .08, .08, 0); tonne(k, (0, .97, -1.2), 3.3, 1.2, .55, 0, .14, .12, giebel=PU3); k.add([(-1.65, .96, -1.75), (1.65, .96, -1.75), (1.65, .96, -.62), (-1.65, .96, -.62)], [(0, 1, 2, 3)], HO3); [bug_(k, (e * 1.65, 1.2, -1.2), .14, e * PI / 2) for e in (1, -1)]; [pferd_(k, (x, 0, -1.15), r, c) for x, r, c in ((-1.05, .1, PF[0]), (0, -.1, PF[1]), (1.05, .15, PF[2]))]
    [zaun(k, a, b, .4) for a, b in (((-2.0, -.4), (-2.0, 1.5)), ((-2.0, 1.5), (-.6, 1.5)), ((.6, 1.5), (2.0, 1.5)), ((2.0, 1.5), (2.0, -.4)))]; pferd_(k, (-1.0, 0, .75), 1.2, PF[1]); trough(k, (.9, 0, .5), .1, .9, HO2); hayb(k, (1.5, 0, .95), .4, 1.2); hayb(k, (1.35, 0, .05), .1, 1.2); mann(k, (.1, 0, .6), -1.2, 1.05, traegt='sack'); fessel(k, (.6, 1.5, -1.2), .26, .1); tore(k, 2.0, 1.95, 1.6); spots(k)
def n51_stable_1(k):                                                    # Marstall: lange Halle mit Boxen, Mittelbau mit Tor, Kuppelturm
    bod(k, 4.4, 4.4, GND, 18); haus(k, (0, 0, -1.2), 3.4, 1.35, .98, 1, 0, .7, True, None, (), None, pf=5); [boxen(k, (e * 1.12, .08, -.5), 2, 1.05, .66, (PF[0], PF[1]) if e > 0 else (PF[2], None), HO2, HO, DU) for e in (1, -1)]; haus(k, (0, 0, -.65), 1.05, .9, 1.02, 1, 0, .58, False, None, (), None, hinten=False); vi(k, HO2, rundP(.72, .86), -.19); [vi(k, T, [(e * .17 + x * .46, y * .97) for x, y in rundP(.62, .8)], -.18) for e in (1, -1)]
    turm(k, (1.2, 0, -1.2), .42, 2.35, .58, 3, 8, galerie=False); fessel(k, (-1.0, 1.7, -1.2), .28, .1); sand(k, (0, 0, .95), 3.6, 1.9, SAN); [zaun(k, a, b, .36) for a, b in (((-2.05, .1), (-2.05, 1.9)), ((2.05, .1), (2.05, 1.9)), ((-2.05, 1.95), (-.7, 1.95)), ((.7, 1.95), (2.05, 1.95)))]; pferd_(k, (-1.05, .05, 1.0), 1.0, PF[2]); pferd_(k, (.95, .05, 1.15), -.7, PF[1]); mann(k, (-.45, .05, 1.25), -1.6, 1.05); trough(k, (1.55, .05, .35), .05, .7, HO2); hayb(k, (-1.65, .05, .3), .2, 1.2); [wsack(k, (e * .62, 0, 2.05), 1.75, 1., PI * (.15 if e > 0 else .85)) for e in (1, -1)]; spots(k)
def stand(k, p, ry=0, w=1.1, waren=0):
    """Marktstand unter einer Tragfläche: gewölbtes Tuch auf Rippen. Waren: Tuche und Schals, Instrumente, Obst"""
    with k.at(p, ry):
        [bx(k, HO2, (x * w / 2, 0, z), (.055, .9, .055), ohne=(0, 1)) for x in (1, -1) for z in (-.28, .32)]; bx(k, PU3, (0, 0, .1), (w - .06, .34, .4)); bx(k, HO, (0, .34, .1), (w, .04, .46), ohne=()); n = 6; q = (w + .18) / n; Z = [(-.42, .9), (-.2, 1.06), (.12, 1.12), (.5, .92)]
        for i in range(n): c = T if i % 2 == 0 else SEI; a = -(w + .18) / 2 + q * i; [two_(k, [(a, y0, z0), (a + q, y0, z0), (a + q, y1, z1), (a, y1, z1)], c) for (z0, y0), (z1, y1) in zip(Z, Z[1:])]
        m = 5
        for i in range(m):
            x = -w / 2 + w * (i + .5) / m
            if waren == 0: c = (T, SEI, HIM, 0xc85640, MES)[i]; lat(k, [(.055, 0), (.055, .22)], c, 6, (x, .43, .02), rx=PI / 2, cap=c, m=mt(c))
            elif waren == 1: lat(k, [(.05, 0), (.06, .03), (.025, .05), (.025, .13), (.06, .16)], MES, 7, (x, .38, .12), cap=HIM) if i % 2 else (lat(k, [(.03, 0), (.075, .05), (.075, .12), (.0, .17)], (HIM2, KU3, KU)[i // 2], 7, (x, .38, .12), cap=False))
            else: bx(k, HO3, (x, .38, .12), (w / m * .8, .07, .26)); [k.ball((0xd8503a, 0xf0b040, 0x7fae4a, 0xe07a3a, 0xf0d060)[i], (x + a, .47, .12 + b), .042, 0) for a, b in ((-.04, .06), (.04, .03), (0, -.06))]
def n51_market_0(k):                                                    # Markt unter Tragflächen
    bod(k, 4.4, 4.4, GND, 18); [stand(k, p, r, 1.15, w) for p, r, w in (((-1.25, 0, -1.2), .15, 0), ((.15, 0, -1.4), 0, 1), ((1.5, 0, -1.0), -.35, 2))]; zelt(k, (-1.5, 0, .75), 1.0, 1.15, .8, .7); lastkorb(k, (.75, 0, .75)); [krat(k, (x, 0, z)) for x, z in ((1.5, .5), (1.65, .85))]; fass(k, (.75, 0, -.35)); [mann(k, p, r, 1.05, c, LED, t) for p, r, c, t in (((-.75, 0, -.3), 2.9, T, None), ((.45, 0, -.2), 3.0, HIM, 'sack'), ((-.45, 0, 1.0), .8, T, 'kiste'), ((1.45, 0, 1.45), -1.4, T, None))]; tore(k); spots(k)
def lastkorb(k, p, s=1.):
    """Lastballon: Korb mit Kisten am Boden vertäut, Ballon darüber"""
    with k.at(p, .2, s): lat(k, [(.3, .02), (.34, .3)], HO3, 8, ph=PI / 8, cap=False); lat(k, [(.35, .3), (.35, .34), (.29, .34)], HO2, 8, ph=PI / 8, cap=False); k.add([(math.sin((i + .5) / 8 * TAU) * .3, .2, math.cos((i + .5) / 8 * TAU) * .3) for i in range(8)], [tuple(range(8))], HO2); [bx(k, c, (x, .2, z), (.18, .2, .18), (0, x, 0)) for x, z, c in ((-.1, .05, HO), (.1, -.08, LEI))]; fessel(k, (0, .4, 0), .42, .0, korb_=False); [tau_(k, (math.sin(a) * .33, .33, math.cos(a) * .33), (math.sin(a) * .14, .8, math.cos(a) * .14), .009) for a in (.4, 1.97, 3.54, 5.1)]; [tau_(k, (e * .3, .3, .1), (e * .62, .0, .3)) for e in (1, -1)]
def n51_market_1(k):                                                    # Handelshalle: offene Bogenhalle mit Glasdach-Giebel, Frachtkran mit Lastballon
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, .3), 3.9, 3.6); W, D = 2.6, 1.6
    with k.at((0, .05, -.95)):
        [(bx(k, ST2, (x * W / 2, 0, z * D / 2), (.18, .14, .18)), bx(k, PU, (x * W / 2, .14, z * D / 2), (.13, .74, .13))) for x in (-1, -.34, .34, 1) for z in (-1, 0, 1)]; [k.beam(HO, (x * W / 2, .64, D / 2), (x * W / 2 + e * .26, .87, D / 2), .05, .05, 0) for x in (-1, -.34, .34, 1) for e in (1, -1) if abs(x * W / 2 + e * .26) < W / 2]; bx(k, HO2, (0, .86, 0), (W + .2, .07, D + .2), ohne=()); bx(k, HO2, (0, 0, .1), (1.6, .32, .3)); bx(k, HO, (0, .32, .1), (1.7, .04, .38), ohne=()); [lat(k, [(.05, 0), (.075, .05), (.0, .15)], c, 7, (-.65 + i * .32, .36, .1), cap=False, m=mt(c)) for i, c in enumerate((MES, HIM, T, KU3, MES))]; [krat(k, (x, 0, z), 1.1) for x, z in ((-1.0, -.45), (-.7, -.5), (.95, -.5))]; [fass(k, (x, 0, -.5)) for x in (.4, .1)]
        haus(k, (0, .93, 0), W + .15, D + .1, .74, 1, 0, .8, True, None, (-1.0, -.45, .45, 1.0), None, 'markise', sock=0, pf=1); haus(k, (0, .93, .45), .95, .85, .8, 1, 0, .5, False, None, (), None, hinten=False, seiten=False, sock=0); rose(k, (0, 1.33, .878), .22); fessel(k, (.85, 2.45, 0), .28, .1); turm(k, (-.95, 1.6, 0), .3, .95, .42, 1, 8, sock=.05)
    [stand(k, p, r, 1.05, w) for p, r, w in (((-1.6, .05, .75), .8, 0), ((1.6, .05, .75), -.8, 2))]; [mann(k, p, r, 1.05, c, LED, t) for p, r, c, t in (((-.75, .06, 1.2), -2.4, T, None), ((.3, .06, .45), 3.0, HIM, 'sack'), ((.85, .06, 1.35), 2.2, T, None), ((-.1, .06, 1.75), .3, T, 'kiste'))]; lastkorb(k, (0, .05, 1.05), .7) if 0 else None; krat(k, (1.45, .05, 1.8)); krat(k, (1.75, .05, 1.7)); saecke(k, (-1.5, .05, 1.75), 5, .9); [wsack(k, (e * 2.02, 0, -.2), 1.9, 1., PI * (.85 if e > 0 else .15)) for e in (-1, 1)]; [laterne(k, (e * .6, .05, 2.0), .62) for e in (1, -1)]; spots(k)
def n51_temple_0(k):                                                    # Sanitätsposten: weißes Rundhaus, Zelt, Tragbahre
    bod(k, 4.4, 4.4, GND, 18); turm(k, (0, 0, -.9), .95, .85, .9, 1, 12, 0, True, 'ballon', sock=.12); heil(k, (0, .98, .14), .14); vordach(k, (0, .72, .02), .7, .32); zelt(k, (-1.5, 0, -.9), .95, 1.2, .8, .3); [beete(k, (e * 1.4, 0, .95), 1.1, .6) for e in (1, -1)]; bahre(k, (1.5, 0, -.35), -.4); mann(k, (.5, 0, 1.1), -1.4, 1.05, SEI, SEI); mann(k, (-.55, 0, .75), .5, 1.05, SEI, SEI, 'kiste'); tank(k, (1.6, 0, -1.35), .2, .8); laterne(k, (.65, 0, .45), .6); laterne(k, (-.65, 0, .45), .6); tore(k); spots(k)
def beete(k, p, w, d):
    with k.at(p): bx(k, ST3, (0, 0, 0), (w + .1, .1, d + .1)); bx(k, 0x7a6248, (0, .02, 0), (w, .085, d), ohne=(0, 2, 3, 4, 5)); m = round(w / .2); [(k.cone(0x6f9a4a, (x, .1, z), .07, .11, 5), perle(k, (HIM2, SEI, MES)[(i + j) % 3], (x, .22, z), .042)) for j in range(3) for i in range(m) for x, z in [(-w / 2 + w * (i + .5) / m, -d / 2 + d * (j + .5) / 3)]]
def bahre(k, p, ry=0):
    with k.at(p, ry): [stange(k, HO2, (x, .24, -.5), (x, .24, .5), .02, 4, anfang=True, ende=True) for x in (-.16, .16)]; bx(k, SEI, (0, .235, 0), (.32, .035, .8), ohne=()); bx(k, T, (0, .27, .12), (.33, .05, .5)); bx(k, SEI, (0, .27, -.3), (.24, .06, .14)); [stange(k, HO2, (x, 0, z), (x, .24, z), .022, 4) for x in (-.16, .16) for z in (-.35, .35)]
def n51_temple_1(k):                                                    # Höhenklinik: runder Saal unter großer Kuppel, zwei Flügel, Sonnenterrasse
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, 1.1), 2.2, 1.9); [haus(k, (e * 1.45, 0, -.8), 1.1, 1.5, .8, 1, 0, .56, False, None, (-.28, .28), None, 'markise') for e in (1, -1)]
    with k.at((0, 0, -.85)):
        n = 12; r = 1.05; a = r * math.cos(PI / n); lat(k, [(r * 1.07, 0), (r * 1.07, .18), (r, .2), (r, 1.45)], [ST2, ST3, PU], n, ph=PI / n, cap=False); [lat(k, [(r * 1.0, y - .03), (r * 1.06, y), (r * 1.06, y + .05), (r, y + .06)], HO3, n, ph=PI / n, cap=False) for y in (.82, 1.4)]
        for i in range(n): b = i / n * TAU; bug_(k, (math.sin(b) * a, 1.13, math.cos(b) * a), .12, b, False); i in (4, 5, 6, 7, 8, 1, 11) and fen(k, (math.sin(b) * a, .3, math.cos(b) * a), .17, .38, b, 'schlicht')
        tuer(k, (0, 0, r * 1.07 * math.cos(PI / n)), .42, .7); kuppel(k, (0, 1.46, 0), 1.08, .95, 12, None); lat(k, [(.34, 2.3), (.34, 2.62)], PU3, 8, ph=PI / 8, cap=False); [bug_(k, (math.sin(b) * .315, 2.47, math.cos(b) * .315), .08, b, False) for b in (0, PI / 2, PI, -PI / 2)]; kuppel(k, (0, 2.62, 0), .38, .34, 8, 'fahne', 2, 1.)
    vordach(k, (0, .8, .2), .8, .4, .15); heil(k, (0, 1.12, .32), .16); [(beete(k, (e * 1.5, 0, 1.35), 1.05, .7), laterne(k, (e * .6, .05, 1.95), .62), bahre(k, (e * .85, .05, .85), 0)) for e in (1, -1)]; [fessel(k, (e * 1.45, 1.4, -.8), .26, .1) for e in (1, -1)]; mann(k, (.35, .06, 1.35), -.5, 1.05, SEI, SEI); mann(k, (-.35, .06, 1.2), 1.2, 1.05, T); tore(k, 2.02, 2.02, 1.75); spots(k)
def n51_siege_0(k):                                                     # Luftschiffwerft: großer offener Hangar mit Spantengerippe, Kran, Winden, Luftschrauben
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (.2, 0, .9), 3.6, 2.0); halle_offen(k, (-.55, 0, -.75), 2.3, 2.4, 1.05, 1.15, 0, 3)
    with k.at((-.55, .95, -.6)):                                        # Gerippe eines Luftschiffs, vorn schon bespannt
        n = 8; Z = [(-.95, .22), (-.6, .42), (-.1, .52), (.4, .48), (.8, .28), (.98, .0)]; g = lambda j, i: (math.sin(i / n * TAU) * Z[j][1], math.cos(i / n * TAU) * Z[j][1], Z[j][0])
        for j in range(4): [k.beam(HO, g(j, i), g(j, i + 1), .035, .035, 0) for i in range(n)]
        for j in range(3): [k.beam(HO3, g(j, i), g(j + 1, i), .025, .025, 0) for i in range(n)]
        for j in (3, 4):
            for i in range(n): c = T if i % 2 else SEI; V = [g(j, i), g(j, i + 1), g(j + 1, i + 1), g(j + 1, i)]; V = V[:3] if j == 4 else V; k.add(V, [tuple(range(len(V)))[::-1]], c, mt(c), jit=.02)
        [(k.beam(HO2, (e * .5, -.95, z), (e * .28, -.38, z), .06, .06, 0), k.beam(HO2, (-e * .5, -.95, z), (-e * .28, -.38, z), .06, .06, 0)) for e in (1,) for z in (-.6, .4)]
    haus(k, (1.45, 0, -1.15), 1.15, 1.4, .78, 1, 0, .58, False, -.26, (), (.3, -.4, .6)); schraube_(k, (.95, .48, .35), .44, -.35, -.15); [bx(k, HO2, (.95 + x, 0, .28), (.05, .35, .05)) for x in (-.15, .15)]; schraube_(k, (1.55, .1, .75), .42, .4, PI / 2 - .05, 3); [bx(k, HO, (1.55 + x, .0, .75), (.12, .08, .4)) for x in (-.2, .2)]
    winde(k, (-1.55, .05, 1.2), .4, 1.); tank(k, (1.85, .0, .2), .19, .85); tank(k, (1.95, 0, -.25), .17, .7); saecke(k, (.55, .05, 1.65), 6, .9); krat(k, (-.6, .05, 1.5)); mann(k, (-.45, .06, .95), PI, 1.05); mann(k, (.35, .06, 1.1), 1.4, 1.05, HIM, traegt='kiste'); mann(k, (1.25, .06, 1.4), -2.4, 1.05); fessel(k, (-.55, 2.25, -1.2), .28, .1); tore(k, 2.02, 2.0, 1.8); spots(k)
# ====================================================================== Bauten 2 × 2
def n51_tower_0(k):                                                     # Wachgerüst mit Korb, Kupferhut und Windsack
    bod(k, 2.85, 2.85, GND); h = 1.45; [k.beam(HO2, (x * .58, 0, z * .58), (x * .42, h, z * .42), .1, .1, 0) for x in (1, -1) for z in (1, -1)]
    for r in range(4):
        with k.at((0, 0, 0), r * PI / 2): k.beam(HO, (-.5, .3, .54), (.46, 1.1, .45), .06, .05, 0); k.beam(HO, (.5, .3, .54), (-.46, 1.1, .45), .06, .05, 0)
    lat(k, [(.66, h - .05), (.74, h + .05), (.7, h + .06), (.78, h + .42)], [HO2, HO, T], 8, ph=PI / 8, cap=False, m=None); k.add([(math.sin((i + .5) / 8 * TAU) * .7, h + .07, math.cos((i + .5) / 8 * TAU) * .7) for i in range(8)], [tuple(range(8))], HO3); k.add([(math.sin((i + .5) / 8 * TAU) * .66, h - .05, math.cos((i + .5) / 8 * TAU) * .66) for i in range(8)], [tuple(range(8))[::-1]], HO2); lat(k, [(.8, h + .42), (.8, h + .47), (.7, h + .47), (.7, h + .42)], HO2, 8, ph=PI / 8, cap=False); lat(k, [(.74, h + .42), (.68, h + .07)], HO3, 8, ph=PI / 8, cap=False); [stange(k, HO2, (math.sin(a) * .7, h + .4, math.cos(a) * .7), (math.sin(a) * .66, h + .98, math.cos(a) * .66), .03, 4) for a in [(i + .5) / 4 * TAU for i in range(4)]]
    kuppel(k, (0, h + .96, 0), .84, .5, 10, 'fahne'); mann(k, (.1, h + .07, .25), .3, 1.05, traegt='rohr'); mann(k, (-.2, h + .07, -.2), 3.4, 1.05, HIM); [stange(k, HO, (x, 0, 1.0), (x, h + .06, .72), .022, 4) for x in (-.13, .13)]; [stange(k, HO, (-.13, .15 + i * .17, 1.0 - (.15 + i * .17) * .185), (.13, .15 + i * .17, 1.0 - (.15 + i * .17) * .185), .016, 4) for i in range(8)]
    saecke(k, (.85, 0, .85), 5, .85, .3); mann(k, (-.75, 0, .95), .5, 1.0); wsack(k, (-1.1, 0, -.9), 1.9, 1., PI * .2); zeichen_brett(k, (0, h + .24, .72))
def zeichen_brett(k, p, r=.16, ry=0):
    with k.at(p, ry): vi(k, HIM2, kreis(r * 1.15, 10), .0); vi(k, SEI, kreis(r, 10), .004) if 0 else None; zeichen51(k, r, .008, SEI)
def n51_tower_1(k):                                                     # Signalturm: Steinturm mit Außentreppe, Galerie, Glaslaterne unter der Kuppel
    bod(k, 2.85, 2.85, GND); n = 10; r = .62; a = r * math.cos(PI / n); lat(k, [(.78, 0), (.76, .3), (.66, .34), (r, 2.05)], [ST2, ST3, PU], n, ph=PI / n, cap=False); tuer(k, (0, 0, .75), .34, .6); [bug_(k, (math.sin(b) * a * 1.02, y, math.cos(b) * a * 1.02), .11, b, False) for y in (1.0, 1.55) for b in [(i + (y > 1.2) * .5) / 5 * TAU for i in range(5)] if not (y < 1.2 and abs(b) < .1)]; lat(k, [(.67, .72), (.66, .84)], T, n, ph=PI / n, cap=False, m='t')
    lat(k, [(.62, 1.85), (.95, 2.05), (.98, 2.14)], [HO2, HO], n, ph=PI / n, cap=HO3); reling(k, [(math.sin((i + .5) / n * TAU) * .92, 2.14, math.cos((i + .5) / n * TAU) * .92) for i in range(n + 1)], .24); lat(k, [(.52, 2.14), (.52, 2.32)], PU3, n, ph=PI / n, cap=False); lat(k, [(.48, 2.32), (.48, 2.78)], GLAS, n, ph=PI / n, cap=False, m='g'); [stange(k, MES, (math.sin(b) * .5, 2.3, math.cos(b) * .5), (math.sin(b) * .5, 2.8, math.cos(b) * .5), .022, 4) for b in [(i + .5) / n * TAU for i in range(n)]]; lat(k, [(.51, 2.53), (.51, 2.57)], MES, n, ph=PI / n, cap=False); kuppel(k, (0, 2.78, 0), .66, .6, 10, 'fahne', 2, 1.1)
    m = 11
    for i in range(m): b = .75 + i / m * 3.9; y = .16 + 1.5 * i / m; q = lambda R, d=0.: (math.sin(b + d) * R, math.cos(b + d) * R); (x0, z0), (x1, z1), (x2, z2), (x3, z3) = q(.6), q(.98), q(.98, .37), q(.6, .37); k.add([(x0, y + .05, z0), (x1, y + .05, z1), (x2, y + .05, z2), (x3, y + .05, z3), (x0, y, z0), (x1, y, z1), (x2, y, z2), (x3, y, z3)], [(0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2), (0, 4, 5, 1), (2, 6, 7, 3)], HO if i % 2 else HO3); i % 2 == 0 and stange(k, HO2, (x1, y - .0, z1), (x1, y + .32, z1), .018, 4, ende=True)
    [tau_(k, tuple(A), tuple(B)) for A, B in [((math.sin(.75 + i / m * 3.9) * .98, .46 + 1.5 * i / m, math.cos(.75 + i / m * 3.9) * .98), (math.sin(.75 + (i + 2) / m * 3.9) * .98, .46 + 1.5 * (i + 2) / m, math.cos(.75 + (i + 2) / m * 3.9) * .98)) for i in range(0, 9, 2)]]
    mann(k, (.0, 2.14, .74), .2, 1., traegt='rohr'); mann(k, (-.45, 0, 1.15), .4, 1.05); saecke(k, (.55, 0, 1.15), 4, .8); wsack(k, (-1.15, 0, .85), 1.75, 1., PI * .2); fahne(k, (1.18, 0, -1.0), 1.6)
def n51_arms_0(k):                                                      # Schmiede: Motorenwerkstatt mit Esse, Amboss und Luftschrauben
    bod(k, 2.85, 2.85, GND); haus(k, (-.55, 0, -.5), 1.2, 1.35, .76, 1, 0, .58, False, 0., (), None); halle_offen(k, (.72, 0, -.45), 1.05, 1.2, .72, .42, 0, 1); bx(k, PU3, (.72, 0, -1.08), (1.0, .72, .1)); bx(k, ST2, (.72, 0, -1.08), (1.04, .12, .15)); [bug_(k, (x, .42, -1.132), .12, PI) for x in (.45, .99)]; bx(k, ST2, (.8, 0, -.82), (.6, .42, .4)); bx(k, EMBER, (.8, .42, -.8), (.42, .05, .26), m='g'); lat(k, [(.24, .72), (.13, 1.0), (.12, 1.75), (.16, 1.8)], [EI, KU2, KU3], 7, (.8, 0, -.86), cap=DU); lat(k, [(.135, 1.35), (.135, 1.5)], T, 7, (.8, 0, -.86), cap=False, m='t'); k.mark('smoke', (.8, 1.9, -.86)); k.mark('fire', (.8, .5, -.8)); anvil(k, (.6, 0, .32), .3); lat(k, [(.12, 0), (.14, .22), (.14, .26)], HO, 8, (1.15, 0, .4), cap=0x4a8f9a)
    motor(k, (-.35, 0, .72)); schraube_(k, (-1.22, .42, .05), .4, -PI / 2, -.1, 2, HO); staender(k, (.95, 0, 1.0), -.2, .6, 'sword', 3); mann(k, (.25, 0, .55), 1.6, 1.0); mann(k, (.15, 0, .95), -1.6, 1.0, HIM); fahne(k, (-1.2, 0, 1.15), 1.5)
def motor(k, p, ry=0):
    """Sternmotor auf Bock mit Luftschraube"""
    with k.at(p, ry): [k.beam(HO2, (e * .22, 0, z), (e * .08, .34, 0), .05, .05, 0) for e in (1, -1) for z in (-.14, .14)]; lat(k, [(.12, -.12), (.14, -.05), (.14, .06), (.06, .12)], [EI, KU3, MES], 8, (0, .45, 0), rx=PI / 2, cap=MES); [stange(k, EI, (math.sin(a) * .1, .45 + math.cos(a) * .1, 0), (math.sin(a) * .25, .45 + math.cos(a) * .25, 0), .045, 5, 1, ende=True) for a in [i / 5 * TAU for i in range(5)]]; schraube_(k, (0, .45, .16), .36, 0, 0, 2, HO3)
def n51_know_0(k):                                                      # Sternwarte und Fluglehre: Rundbau mit Fernrohrkuppel, Lehrsaal, Gleiter am Mast
    bod(k, 2.85, 2.85, GND); turm(k, (-.4, 0, -.45), .66, 1.75, .0001 + .7, 2, 10, 0, True, None); schlauch(k, [KU2, MES, MES], [(-.4, 2.0, -.45), (-.25, 2.3, -.15), (-.08, 2.62, .18), (0, 2.78, .34)], [.1, .11, .14, .15], 8, ende=True); lat(k, [(.0, 0), (.13, .0)], GLAS, 8, (0.005, 2.79, .35), rx=PI / 2 - .75, m='g', cap=False)
    haus(k, (.78, 0, -.4), .98, 1.1, .74, 1, 0, .5, False, None, (0,), None, 'markise'); fessel(k, (.78, 1.25, -.4), .24, .1); stange(k, HO2, (.75, 0, .75), (.75, .95, .75), .035, 5); gleiter(k, (.75, .98, .75), -.5, .68, -.12, .1); globus(k, (-1.05, 0, .65)); book(k, (.2, .3, .72), .6, -.4, .2, HIM2); bx(k, HO, (.2, 0, .72), (.3, .3, .26)); mann(k, (-.35, 0, .9), .6, 1.05, traegt='rohr'); mann(k, (.25, 0, 1.1), 2.9, 1., HIM); fahne(k, (1.24, 0, 1.15), 1.55)
def globus(k, p):
    """Himmelsglobus in Messingringen"""
    x, y, z = p; lat(k, [(.13, 0), (.04, .08), (.04, .26)], HO2, 6, p, cap=False); k.ball(HIM2, (x, y + .46, z), .17, 1, 0, (0, 0, 0)); [k.tube(MES, [(x + math.cos(a) * .215 * math.cos(b), y + .46 + math.sin(a) * .215, z + math.cos(a) * .215 * math.sin(b)) for a in [i / 10 * TAU for i in range(11)]], .012, 3) for b in (.3, 1.87)]
# ====================================================================== Burg (4 × 4)
def n51_castle_0(k):                                                    # Himmelsfestung: helle Mauern mit Holzbrüstung, vier Galerietürme, Kuppelbergfried mit Startdeck
    bod(k, 5.95, 5.95, GND, 22); S = 2.22
    for r in range(4):
        with k.at((0, 0, 0), r * PI / 2):
            if r: mauer(k, (0, 0, S), 3.6, 1.0); [bug_(k, (x, .55, S + .165), .1, 0, False) for x in (-1.0, 0, 1.0)]
            else: [mauer(k, (e * 1.35, 0, S), 1.1, 1.0) for e in (1, -1)]
    for x in (1, -1):
        for z in (1, -1): turm(k, (x * S, 0, z * S), .52, 1.95, .6, 2, 8, 0, False, 'fahne', True, PU, .45)
    with k.at((0, 0, S - .08)):                                         # Torhaus mit Tonnendach
        [bx(k, ST, (e * .6, 0, 0), (.42, 1.25, .8)) for e in (1, -1)]; bx(k, ST3, (0, .95, 0), (.8, .3, .8), ohne=()); vi(k, DU, rundP(.76, .95), .16); vi(k, HO2, rundP(.72, .9), .18); [qd(k, MES, (0, y, .19), (.7, .05)) for y in (.2, .55)]; wand(k, (0, 1.25, 0), 1.7, .5, .95, 0, 0); tonne(k, (0, 1.75, 0), .95, 1.7, .68, PI / 2); rose(k, (0, 2.03, .477), .22); bug_(k, (0, 2.03, -.477), .16, PI); [bug_(k, (e * .5, 1.5, s * .477), .1, 0 if s > 0 else PI) for e in (1, -1) for s in (1, -1)]
    haus(k, (0, 0, -.85), 1.9, 1.6, .85, 3, 0, .5, True, 0., (-.62, .62), None, 'markise', rosa=False); vordach(k, (0, .84, -.04), .8, .36); lat(k, [(.72, 2.7), (.72, 3.32)], PU3, 12, (0, 0, -.85), ph=PI / 12, cap=False); [bug_(k, (math.sin(b) * .695, 3.12, -.85 + math.cos(b) * .695), .11, b, False) for b in [i / 6 * TAU for i in range(6)]]; lat(k, [(.72, 3.26), (.92, 3.36), (.95, 3.43)], [HO2, HO], 12, (0, 0, -.85), ph=PI / 12, cap=HO3); reling(k, [(math.sin((i + .5) / 12 * TAU) * .89, 3.43, -.85 + math.cos((i + .5) / 12 * TAU) * .89) for i in range(13)], .22); lat(k, [(.46, 3.43), (.46, 3.7)], PU3, 10, (0, 0, -.85), ph=PI / 10, cap=False); kuppel(k, (0, 3.7, -.85), .55, .5, 10, 'fahne', 2, 1.2)
    turm(k, (-1.15, 0, -1.35), .36, 3.0, .5, 4, 8); winde(k, (-1.1, 0, .85), .4, 1.); [tank(k, (x, 0, .75), .2, .85) for x in (1.05, 1.5)]; saecke(k, (.75, 0, 1.3), 6, .9); mann(k, (-.45, 0, 1.2), .4, 1.05); mann(k, (.4, 0, .75), -.8, 1.05, HIM, traegt='kiste'); [mann(k, (e * 1.3, 1.02, S - .05), 0, 1.) for e in (1, -1)]; [fahne(k, (e * .72, 2.3, S - .08), 1.05, .5, .34) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def mauer(k, p, w, h):
    """Festungsmauer: heller Stein, darauf eine hölzerne Brüstung mit Farbfeldern und Laufgang mit Seilgeländer"""
    with k.at(p):
        bx(k, ST, (0, 0, 0), (w, h, .32)); bx(k, ST2, (0, 0, 0), (w + .02, .16, .4)); [pl(k, mix(ST2, ST3, k.R()), (k.R(-.45, .45) * (w - .2), k.pick((.22, .3, .76, .86)), .16), (k.R(.16, .26), k.R(.08, .13), .02)) for _ in range(int(w * 4))]; [pl(k, mix(ST2, ST3, k.R()), (k.R(-.45, .45) * (w - .2), k.pick((.22, .3, .76, .86)), -.16), (k.R(.16, .26), k.R(.08, .13), .02), PI) for _ in range(int(w * 3))]; bx(k, HO, (0, h, -.02), (w, .05, .46), ohne=()); m = max(2, round(w / .4))
        for i in range(m): x = -w / 2 + w * (i + .5) / m; c = T if i % 2 else HO3; bx(k, c, (x, h + .05, .15), (w / m - .05, .26 if i % 2 else .18, .05))
        bx(k, HO2, (0, h + .2, .12), (w, .05, .03), ohne=()); reling(k, [(-w / 2 + w * i / max(1, round(w / .9)), h + .05, -.2) for i in range(max(1, round(w / .9)) + 1)], .2, seil=False)
# ====================================================================== Lager (3 × 2)
def n51_store_0(k):                                                     # Frachthalle: Speicher mit Kranbalken, offener Hangar, Lastballon
    bod(k, 4.35, 2.85, GND, 18); haus(k, (-1.15, 0, -.35), 1.5, 1.5, .76, 2, 0, .66, False, 0., (), None); fen(k, (-1.15, .98, .4), .3, .42, 0, 'schlicht'); k.beam(HO2, (-1.15, 1.95, .38), (-1.15, 1.95, .85), .06, .07, 0) if 0 else None; halle_offen(k, (.5, 0, -.4), 1.3, 1.45, .8, .5, 0, 2); [sck(k, (x, 0, z), 1.1, c) for x, z, c in ((.2, -.6, 0xd2b98a), (.48, -.65, 0xbfae84), (.3, -.35, 0xd2b98a), (.75, -.6, 0xe0c890))]; [fass(k, (x, 0, z), 1.) for x, z in ((.8, -.1), (.5, -.05))]; lastkorb(k, (1.62, 0, -.3), .95)
    [krat(k, (x, 0, z)) for x, z in ((.85, .75), (1.15, .85), (-1.75, .7))]; saecke(k, (-.25, 0, .85), 6, .9); mann(k, (.35, 0, .95), -.6, 1.05, traegt='sack'); mann(k, (-.75, 0, .95), .8, 1.05, HIM, traegt='kiste'); winde(k, (1.75, 0, .75), .2, .7); fahne(k, (-1.95, 0, 1.15), 1.5); fessel(k, (-1.15, 2.2, -.4), .26, .1)
def n51_wood_0(k):                                                      # Holzlager: Schuppen der Schraubenschnitzer
    bod(k, 4.35, 2.85, GND, 18); haus(k, (-1.15, 0, -.4), 1.35, 1.3, .74, 1, 0, .62, False, 0., (), None); halle_offen(k, (1.0, 0, -.45), 1.95, 1.15, .85, .45, 0, 1); stp(k, (.5, 0, -.55), 4, 4, .85, .085, PI / 2); brt(k, (1.45, 0, -.55), 6, .5, .85, PI / 2, HO, HO2); stp(k, (1.55, 0, .8), 2, 4, .95, .085); lg(k, (.1, .3, .75), 1.1, .09, .2); [k.beam(HO2, (.1 + s * .3 + e * .13, 0, .75), (.1 + s * .3 - e * .1, .42, .75), .05, .05, 0) for s in (1, -1) for e in (1, -1)]
    axe(k, (.62, .0, 1.05), .3, -.2, .5); schraube_(k, (-1.55, .42, .5), .4, .1, -.15, 2, HO3); mann(k, (-.45, 0, .85), 1.4, 1.05); wsack(k, (2.0, 0, .35), 1.5, .95, PI * .85); fessel(k, (-1.15, 1.4, -.4), .25, .1)
def n51_stone_0(k):                                                     # Steinbruch: helle Bänke, Hebeballon mit Quader
    bod(k, 4.35, 2.85, 0xb9b08e, 18); [k.rock(mix(ST, ST3, k.R()), (x, 0, z), (a, b, c), 14) for x, z, a, b, c in ((-1.45, -.75, .62, .85, .5), (-.75, -.95, .55, 1.05, .42), (-.15, -.85, .45, .7, .4), (-1.85, -.2, .35, .5, .4))]; [bx(k, mix(ST, ST3, k.R()), (x, y, z), (.36, .22, .26), (0, k.R(-.1, .1), 0), ohne=()) for x, y, z in ((-.9, 0, .3), (-1.3, 0, .35), (-1.1, .22, .32), (.2, 0, .95))]
    haus(k, (1.36, 0, -.45), 1.2, 1.15, .72, 1, 0, .55, False, 0., (), None); bx(k, ST3, (-.3, .42, .3), (.34, .24, .28), (0, .2, 0), ohne=()); [bx(k, T, (-.3, .418, .3), (.07, .245, .285), (0, .2, 0), ohne=())]; fessel(k, (-.3, .66, .3), .46, .14, korb_=False); [tau_(k, (-.3 + e * .15, .66, .3 + s * .12), (-.3 + e * .1, 1.2, .3 + s * .1), .009) for e in (1, -1) for s in (1, -1)]; tau_(k, (-.3, .43, .3), (.15, 0, .55)); mann(k, (.25, 0, .5), -1.9, 1.05); mann(k, (-.75, 0, .85), 2., 1.05, HIM); mann(k, (1.55, 0, .7), -.4, 1.05, traegt='kiste'); winde(k, (.75, 0, 1.0), .4, .7); fahne(k, (2.0, 0, 1.1), 1.5); fessel(k, (1.36, 1.3, -.45), .24, .1)
# ====================================================================== Hafen (3 × 4)
def n51_harbor_0(k):                                                    # Hafen: Kontor, Leuchtturm mit Galerie, Kai, zwei Stege, Flügelkahn
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, ST, (0, -.45, -.25), (4.35, .64, 1.05)); [pl(k, mix(ST2, ST3, k.R()), (k.R(-1.9, 1.9), k.R(-.3, .02), .275), (.3, .13, .02)) for _ in range(9)]; bx(k, ST3, (0, .13, .24), (4.39, .08, .12), ohne=()); pfl(k, (0, 0, -.25), 4.25, .95, ST3, ST, .4, .205); [steg(k, x, .62, .25, 2.7, (HO, tint(HO, .85)), HO2) for x in (-1.55, 1.55)]
    haus(k, (-.65, 0, -1.7), 2.1, 1.35, .78, 2, 0, .66, True, -.0, (-.65, .65), (.6, -.3, .6), 'markise'); vordach(k, (-.65, .76, -1.02), .7, .3); turm(k, (1.35, 0, -1.65), .5, 2.35, .6, 3, 8, 0, True, galerie=True); fessel(k, (-1.1, 2.22, -1.7), .28, .1)
    with k.at((-.05, -.08, 1.6)):                                       # Kahn mit Segel wie eine Tragfläche
        O = [(-.95, .06), (-.6, .7), (0, 1.), (.55, .8), (.95, .08)]; V = [(e * .36 * b * q, y, z * f) for y, q, f in ((-.14, .7, .92), (.16, 1., 1.)) for z, b in O for e in (-1, 1)]; m = len(O); F = []
        for i in range(m - 1): a = i * 2; b = a + 2 * m; F += [(a + 1, a + 3, b + 3, b + 1), (a + 2, a, b, b + 2)]
        k.add(V, F, HO, jit=.06); k.add([(x * .93, y - .05, z) for x, y, z in V[2 * m:]], [(i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) for i in range(m - 1)], HO3, jit=.05); stange(k, HO2, (0, .05, .1), (0, 1.25, .1), .025, 5, .7); P = [(0, 1.2), (.32, 1.12), (.52, .75), (.42, .42), (0, .35)]
        for e in (1, -1): two_(k, [(e * x, y, .1 - x * .35) for x, y in P], T); [k.beam(HO3, (0, .38, .095), (e * x, y, .095 - x * .35), .018, .018, 0) for x, y in P[1:4]]
        [krat(k, (x, .1, z), .7) for x, z in ((-.08, -.35), (.1, -.1))]; mann(k, (0, .1, .55), 0, .85)
    [fass(k, (x, .2, z)) for x, z in ((.35, -.5), (.62, -.55))]; krat(k, (-1.85, .2, -.45)); krat(k, (-1.6, .2, -.55)); winde(k, (.45, .2, -.05), 0, .7); mann(k, (-.4, .22, -.3), .4, 1.05); mann(k, (1.55, .28, 1.3), .2, 1.05, HIM, traegt='rohr'); [wsack(k, (x, .2, -.05), 1.7, 1., PI * (.15 if x < 0 else .85)) for x in (-2.02, 2.02)]; laterne(k, (-1.55, .28, 2.35), .5); laterne(k, (1.55, .28, 2.35), .5); k.mark('spots', (0, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n51_walls_c(k):                                                     # Pfosten: heller Steinpfeiler mit Farbband, Seilrolle, Kupferkappe
    k.ao = .6; k.aos = .5; stumpf(k, ST2, (0, 0, 0), .64, .64, .54, .54, .24); bx(k, ST, (0, .24, 0), (.48, .72, .48)); [bx(k, ST3, (x * .22, y, z * .22), (.12, .13, .12)) for x, z, y in ((1, 1, .3), (-1, 1, .55), (1, -1, .6), (-1, -1, .35))]; bx(k, T, (0, .8, 0), (.5, .14, .5), ohne=(0, 1)); bx(k, HO2, (0, .96, 0), (.62, .06, .62), ohne=()); lat(k, [(.33, 1.02), (.35, 1.1), (.27, 1.3), (.1, 1.42), (.06, 1.52)], [KU2, KU, KU3, MES], 8, ph=PI / 8, cap=MES); perle(k, MES, (0, 1.55, 0), .055)
    for s in (1, -1): lat(k, [(.1, .24), (.07, .265), (.1, .29)], HO, 8, (0, .62, 0), rx=s * PI / 2, cap=MES); tau_(k, (.09, .62, s * .265), (.09, .1, s * .3)); tau_(k, (-.09, .62, s * .265), (-.09, .1, s * .3))
def n51_walls_a(k):                                                     # Mauerstück: heller Stein, Holzbrüstung mit gespanntem Tau und Rollen
    k.ao = .6; k.aos = .35; bx(k, ST, (.375, 0, 0), (.75, .66, .36), ohne=(0, 1, 4, 5)); bx(k, HO2, (.375, .66, 0), (.75, .05, .42), ohne=(4, 5))
    for e in (1, -1):
        with k.at((.375, 0, 0), 0 if e > 0 else PI): [pl(k, (ST2, ST3)[i % 2], (x, y, .18), (.2, .12, .025)) for i, (x, y) in enumerate(((-.22, .08), (.14, .22), (-.1, .4), (.24, .47)))]; [bx(k, (HO3, HO)[i % 2], (x, .71, .15), (.17, (.34, .28)[i % 2], .035), ohne=(0,)) for i, x in enumerate((-.28, -.093, .093, .28))]; bx(k, HO2, (0, .84, .175), (.75, .05, .02), ohne=(0, 4, 5)); [lat(k, [(.055, .0), (.055, .03)], MES, 6, (x, .56, .18), rx=PI / 2, cap=HO2) for x in (-.187, .187)]
        tau_(k, (0, .605, e * .2), (.75, .605, e * .2), .012)
def n51_gates(k):                                                       # Stadttor: zwei Galerietürme, Torbau mit Tonnendach und Hebewerk
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 2.0, 0, 0)):
            bx(k, ST, (0, 0, 0), (.5, .66, .36)); bx(k, HO2, (0, .66, 0), (.5, .05, .42), ohne=()); [bx(k, (HO3, HO)[i % 2], (x, .71, e * .15), (.17, (.34, .28)[i % 2], .035)) for e in (1, -1) for i, x in enumerate((-.15, .05, .2))]
        turm(k, (s * 1.24, 0, 0), .44, 1.55, .55, 2, 8, 0, False, 'fahne', True, PU, .4); winde(k, (s * 1.24, 0, .0), 0, .01) if 0 else None
    bx(k, ST3, (0, 1.28, 0), (1.72, .2, .66), ohne=()); wand(k, (0, 1.48, 0), 1.5, .42, .7, 0, 0, PU, 1); tonne(k, (0, 1.9, 0), .7, 1.5, .55, PI / 2); rose(k, (0, 2.1, .352), .18); rose(k, (0, 2.1, -.352), .18, PI); [bug_(k, (x, 1.67, e * .35), .1, 0 if e > 0 else PI) for x in (-.45, 0, .45) for e in (1, -1)]; [bx(k, HO, (s * .8, 0, 0), (.12, 1.3, .5)) for s in (1, -1)]
    for s in (1, -1):
        for e in (1, -1): lat(k, [(.09, 0), (.06, .03), (.09, .06)], MES, 7, (s * .5, 1.36, e * .33), rx=e * PI / 2, cap=HO2); tau_(k, (s * .5, 1.36, e * .37), (s * .5, 1.1, e * .06)); two_(k, [(s * .3 - .13, 1.44, e * .362), (s * .3 + .13, 1.44, e * .362), (s * .3 + .13, 1.12, e * .37), (s * .3, 1.02, e * .37), (s * .3 - .13, 1.12, e * .37)], T) if 0 else None
    fessel(k, (0, 2.45, 0), .27, .1)
    with k.part('door', (0, 0, 0)):
        [bx(k, HO if i % 2 else HO3, (-.6 + i * .24, .02, 0), (.23, 1.22, .08), ohne=()) for i in range(6)]; [bx(k, MES, (0, y, e * .045), (1.42, .07, .02), ohne=()) for y in (.25, .9) for e in (1, -1)]
        for e in (1, -1):
            with k.at((0, .62, e * .05), 0 if e > 0 else PI): vi(k, T, kreis(.3, 12), .012); zeichen51(k, .27, .018, SEI)
# ====================================================================== Verzeichnis
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_51|fhome_51_\d(_[bc])?|uniq_51|n51_\w+)$', n)}
