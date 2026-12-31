# Volk 47 Schattenorden (Zyklus Sage und Technik), ein frei erfundener Geheimbund: geböschte Mauern aus schwarzviolettem Stein mit hellen Eckleisten, darüber dunkle Bretter mit silbergrauen Leisten, steile gerade Schieferdächer, Nadeltürme.
# Eigenes Zeichen der Häuser: der Kapuzengiebel. Weit überstehende Ortbretter kreuzen sich wie zwei Klingen, im dunklen Giebel glimmen zwei schräge violette Augen, darunter hängt ein spitzes Tuch in Spielerfarbe wie ein Halstuch.
# Damit das Schwarz aus der Höhe lesbar bleibt: heller aschgrauer Boden, helle Grate, Kanten und Simse, violette Fenster, Traufen, Vorhänge und Bahnen in Spielerfarbe. Felsen, Falltüren, Seile, Raben, Truhen.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Volksbau Verborgene Zitadelle, alle Bauten, Mauern, Tor.
from imm import *
from nations import dg, ziel0, lat as lat_
from mathutils import Matrix
from schlank import kiste, schlauch, perle, stange
from volk_schattenorden import kapuze_zeichen, rabe, dolch, HEIL
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
ST, ST2, ST3, KA = 0x5a5470, 0x443e58, 0x7b7491, 0xb9b1cb               # schwarzvioletter Stein, Sockel, Einzelsteine, helle Kante
SF, SF2, SF3 = 0x3d3557, 0x2f2946, 0x4f4570                             # Schiefer
HO, HO2, BA = 0x5b4a5a, 0x443743, 0x978ca6                              # dunkles Holz, Leisten aus silbergrauem Holz
KI, KI2 = 0x8a6b56, 0x5f4840                                            # Kisten und Möbel (wärmer)
FE, FE2, BU, BU2 = 0x7d778a, 0x9f99aa, 0x5f7a54, 0x7d9463               # Fels, heller Fels, Buschwerk
GND, PF, PF2 = 0x9d9384, 0xb5adb6, 0x9b93a0                             # aschgrauer Boden, helles Pflaster
VG, VG2, NA, SI, EI = 0xb07aff, 0xd9bcff, 0x1f1b2b, 0xdde2ec, 0x6d6a7a  # Glimmen, helles Glimmen, Dunkel, Silber, Eisen
GO, RAUCH, WE = 0xe0b44c, 0x8d62d8, 0xe6def2
def lat(k, P, C, *a, **kw): lat_(k, P, (C + C[-1:] * len(P))[:len(P) - 1] if isinstance(C, list) else C, *a, **kw)
def vi(k, c, P, z=0., m=None): k.add([(x, y, z) for x, y in P], [tuple(range(len(P)))], c, m or mt(c), jit=.01)      # Umriss gegen den Uhrzeigersinn, Blick +z
def two_(k, V, c, m=None): n = tuple(range(len(V))); k.add(V, [n, n[::-1]], c, m or mt(c), jit=.02)
def spitz(w, h, x=0., y=0.): return [(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h * .66), (x, y + h), (x - w / 2, y + h * .66)]
def recht(w, d): return [(-w / 2, d / 2), (w / 2, d / 2), (w / 2, -d / 2), (-w / 2, -d / 2)]
def vieleck(r, n=8): return [(math.sin((i + .5) / n * TAU) * r, math.cos((i + .5) / n * TAU) * r) for i in range(n)]
# ====================================================================== Dächer
def satt(k, p, w, d, h, over=.13, ry=0, eo=.16, reihen=4, band=0, tw=.32, giebel=ST2, klingen=True):
    """Steiles gerades Satteldach, First entlang x; band = Schieferlage in Spielerfarbe, klingen = gekreuzte Ortbretter mit Silberspitzen"""
    D = d / 2 + over; y0 = -h * over / (d / 2); Y = lambda t: y0 + (h - y0) * t; W = w + 2 * eo; R = [i / reihen for i in range(reihen + 1)]
    with k.at(p, ry), k.at((0, .075, 0)):
        for s in (1, -1):
            q = lambda u, t, o=0.: (s * (-W / 2 + W * u), Y(t) + o, s * D * (1 - t))
            for j in range(reihen):
                a, b = R[j], R[j + 1]; own = j == band; n = 1 if own else max(1, round(W / tw)); o = .5 if j % 2 and n > 1 else 0; E = [0.] + [(i + 1 - o) / n for i in range(n - (0 if o else 1))] + [1.]
                for i, (u, v) in enumerate(zip(E, E[1:])): c = T if own else mix(SF, SF2 if (j + i) % 3 else SF3, k.R(.1, .8)); k.add([q(u, a, .05), q(v, a, .05), q(v, b, .012), q(u, b, .012)], [(0, 1, 2, 3)], c, mt(c), jit=.05)
                k.add([q(0, a, 0), q(1, a, 0), q(1, a, .05), q(0, a, .05)], [(0, 1, 2, 3)], BA if j == 0 else (T if own else SF2), 'v' if j == 0 or not own else 't', jit=0)
            k.add([q(0, 0, -.02), q(1, 0, -.02), q(1, 1, -.02), q(0, 1, -.02)], [(3, 2, 1, 0)], HO2, jit=0)
            if klingen:
                for e in ((1, -1) if klingen is True else (-1,)):
                    x = e * (W / 2 + .012 * s); A = V3((x, Y(0) - .015, s * D * 1.0)); B = V3((x, Y(1) + .03, 0)); u = (B - A).normalized(); k.beam(BA, tuple(A), tuple(B), .045, .085, 0); C = B + u * .2; n_ = V3((0, u.z, -u.y)) * .04; two_(k, [tuple(B + n_), tuple(B + u * .07 + n_ * 1.5), tuple(C), tuple(B - n_)], SI)
        k.rod(KA, (-W / 2 - .02, h + .03, 0), (W / 2 + .02, h + .03, 0), .036, 4)
        if giebel is not None:
            for e in (1, -1):
                with k.at((e * w / 2, 0, 0), e * PI / 2): vi(k, giebel, [(-d / 2, -.08), (d / 2, -.08), (d / 2, 0), (0, h - .015), (-d / 2, 0)])
def nadel(k, p, O, h, reihen=3, krempe=.13, dreh=0., spitze=True, grat=.018, tw=.6, kh=None):
    """Nadelhelm über dem Umriss O [(x, z), …]: unten ausgestellte Traufe in Spielerfarbe, darüber Schiefer mit hellen Graten, Silberspitze"""
    n = len(O); kh = kh or min(.2, h * .12); m0 = 1 + krempe / max(.1, math.hypot(*O[0])); f = lambda i, t: (O[i % n][0] * (1 - t), kh + (h - kh) * t, O[i % n][1] * (1 - t)); g = lambda i: (O[i % n][0] * m0, 0, O[i % n][1] * m0)
    with k.at(p, dreh):
        for i in range(n):
            k.add([g(i), g(i + 1), f(i + 1, 0), f(i, 0)], [(0, 1, 2, 3)], T, 't', jit=.03); a = g(i); b = g(i + 1); k.add([(a[0], -.035, a[2]), (b[0], -.035, b[2]), b, a], [(0, 1, 2, 3)], BA, jit=0)
            for j in range(reihen):
                a, b = j / reihen, min(.985, (j + 1) / reihen); A, B, C, D = V3(f(i, a)), V3(f(i + 1, a)), V3(f(i + 1, b)), V3(f(i, b)); m = max(1, round((B - A).length / tw))
                for q in range(m): u, v = q / m, (q + 1) / m; k.add([A.lerp(B, u), A.lerp(B, v), D.lerp(C, v), D.lerp(C, u)], [(0, 1, 2, 3)], mix(SF, SF2 if (j + q + i) % 3 else SF3, k.R(.1, .8)), jit=.05)
            grat and k.rod(BA, f(i, 0), f(i, .97), grat, 3, .5)
        k.add([(g(i)[0], -.034, g(i)[2]) for i in range(n)], [tuple(range(n))[::-1]], HO2, jit=0); spitze and (k.cone(SI, (0, h - .05, 0), .035, .3, 4), perle(k, VG, (0, h - .02, 0), .045, 'g'))
# ====================================================================== Wände, Fenster, Türen
def mauer(k, p, w, h, d, c=ST, n=None, ry=0, b=.05, kante=True, kron=True):
    """Geböschte Mauer: unten um b breiter, vorstehende Steine, helle Eckleisten und heller Sims"""
    with k.at(p, ry):
        stumpf(k, c, (0, 0, 0), w + 2 * b, d + 2 * b, w, d, h); n = n if n is not None else int((w + d) * h * 3.2)
        for i in range(n):
            s = (0, PI / 2, PI, -PI / 2)[i % 4]; L, o = (w, d / 2) if i % 2 == 0 else (d, w / 2); a, q = k.R(.16, .3), min(k.R(.08, .13), h * .6)
            if L < a + .2: continue
            y = k.R(.03, max(.04, h - q - .08))
            with k.at((0, 0, 0), s): pl(k, mix(ST2, ST3, k.R()), (k.R(-.5, .5) * (L - a - .14), y, o + b * (1 - y / h) - .012), (a, q, .03))
        if kante: [k.beam(ST3, (x * (w / 2 + b - .015), 0, z * (d / 2 + b - .015)), (x * (w / 2 - .015), h - .02, z * (d / 2 - .015)), .085, .085, 0) for x in (1, -1) for z in (1, -1)]
        kron and bx(k, KA, (0, h - .035, 0), (w + .07, .055, d + .07), ohne=())
def bretter(k, p, w, h, d, ry=0, tw=.3):
    """Obergeschoss: dunkle Bretterwand, silbergraue Leisten und Balken"""
    with k.at(p, ry):
        bx(k, HO, (0, 0, 0), (w, h, d)); [bx(k, BA, (0, y, 0), (w + .05, .055, d + .05), ohne=(0, 1) if y else ()) for y in (0, h - .055)]; [bx(k, BA, (x * w / 2, .03, z * d / 2), (.06, h - .05, .06)) for x in (1, -1) for z in (1, -1)]
        for r, L, o in ((0, w, d / 2), (PI, w, d / 2), (PI / 2, d, w / 2), (-PI / 2, d, w / 2)):
            m = max(1, round(L / tw))
            with k.at((0, 0, 0), r): [pl(k, HO2 if i % 2 else 0x6e5c70, (-L / 2 + L * i / m, .05, o), (.045, h - .1, .018)) for i in range(1, m)]
def fen(k, p, w=.13, h=.34, ry=0, rahm=KA):
    """Schmales Spitzfenster, violett leuchtend, heller Rahmen"""
    with k.at(p, ry): pl(k, rahm, (0, -.045, 0), (w + .1, .045, .06)); vi(k, rahm, spitz(w + .085, h + .06, 0, -.02), .035); vi(k, VG, spitz(w, h), .042, 'g'); qd(k, NA, (0, 0, .048), (.014, h * .9))
def vorhang(k, p, w, h, seite=1, ry=0, c=T):
    """Schlichter Vorhang, zur Seite gerafft: oben breit, unten schmal"""
    with k.at(p, ry): s = seite; X = [(0, .0), (s * w * .5, .03), (s * w, .0)]; U = [(x * .55 + s * w * .45, z) for x, z in X]; [two_(k, [(a[0], h, a[1]), (b[0], h, b[1]), (u[0], h * .42, u[1] + .015), (v[0], h * .42, v[1] + .015)], c) for a, b, u, v in zip(X, X[1:], U[1:], U)]; [two_(k, [(v[0], h * .42, v[1] + .015), (u[0], h * .42, u[1] + .015), (b[0] * .7 + s * w * .3, .02, b[1] + .01), (a[0] * .7 + s * w * .3, .02, a[1] + .01)], c) for a, b, u, v in zip(X, X[1:], U[1:], U)]
def tuer(k, p, w=.34, h=.6, ry=0, zu=True):
    """Spitzbogentür: heller Rahmen, dunkles Holz mit Silberbändern, links und rechts Vorhänge in Spielerfarbe"""
    with k.at(p, ry): vi(k, KA, spitz(w + .13, h + .09), .03); vi(k, NA, spitz(w + .03, h + .02), .038); zu and vi(k, HO, spitz(w * .5, h * .9), .043); zu and [qd(k, SI, (0, h * y, .047), (w * .46, .025)) for y in (.2, .5)]; [vorhang(k, (-e * w * .02, 0, .075), w * .56, h * .8, e) for e in (1, -1)]; k.rod(KA, (-w * .62, h * .8, .08), (w * .62, h * .8, .08), .016, 4); bx(k, KA, (0, 0, .1), (w + .2, .05, .18))
def augen(k, p, w, ry=0, c=VG, m='g'):
    """Zwei schräge glimmende Augenschlitze, w = Abstand der äußeren Winkel"""
    with k.at(p, ry): [vi(k, c, P if s > 0 else [(-x, y) for x, y in P[::-1]], .0, m) for s in (1, -1) for P in ([(w * .1, -w * .05), (w * .28, -w * .1), (w * .46, w * .02), (w * .5, w * .16)],)]
def kapuzengiebel(k, p, w, h, ry=0, tuch=True, zug=.35):
    """Gesicht des Giebels: dunkles Dreieck, Augen, darunter Tuch in Spielerfarbe; p = Mitte unten auf der Giebelwand"""
    with k.at(p, ry):
        vi(k, NA, [(-w * .4, .03), (w * .4, .03), (0, h * .84)], .012); augen(k, (0, h * .3, .022), w * .52)
        if tuch: t = w * .5; two_(k, [(-t, .05, .03), (-t * .5, .0, .075), (0, -.01, .09), (0, -zug, .085), (-t * .55, -zug * .5, .06)], T); two_(k, [(0, -.01, .09), (t * .5, .0, .075), (t, .05, .03), (t * .55, -zug * .5, .06), (0, -zug, .085)], T); [k.beam(KA, (e * t, .05, .04), (0, .0, .1), .03, .03, 0) for e in (1, -1)]
def rueckgiebel(k, p, w, h, ry=0):
    """Schlichter Giebel: Riegel, Ständer, kleines Spitzfenster"""
    with k.at(p, ry): pl(k, BA, (0, -.01, 0), (w * .96, .05, .03)); pl(k, BA, (0, h * .5, 0), (w * .44, .04, .03)); w > .9 and fen(k, (0, h * .12, 0), .11, h * .26)
def kamin(k, p, h=.6, rauch=False, w=.2):
    """Schlanker Schornstein, oben zwei helle Zacken"""
    x, y, z = p; stumpf(k, ST2, (x, y - .15, z), w * 1.2, w * 1.2, w * .85, w * .85, h + .15); bx(k, KA, (x, y + h - .02, z), (w * 1.1, .05, w * 1.1), ohne=()); [k.cone(ST3, (x + e * w * .32, y + h + .03, z), .05, .14, 4, ph=PI / 4) for e in (1, -1)]; bx(k, NA, (x, y + h + .025, z), (w * .4, .012, w * .7)); rauch and k.mark('smoke', (x, y + h + .15, z))
def haus(k, p, w=1.2, d=1.2, h=.68, st=1, ry=0, dach=1., giebel=True, art='kapuze', tx=0., f=(), kam=None, rauch=False, hinten=True, seiten=True, stein=1, over=.13, reihen=4, jet=.05, b=.06, zug=.3, hf=.5, klingen=None):
    """Ordenshaus: stein Geschosse aus geböschter Mauer, darüber Bretter; giebel = Giebel nach vorn, art kapuze | gieb, tx = Türlage (None = keine), f = Fenster vorn, kam = Schornstein (x, z, Höhe über Traufe)"""
    with k.at(p, ry):
        y = 0; W, D = w, d
        for i in range(st):
            q = b if i == 0 else 0
            if i < stein: mauer(k, (0, y, 0), W, h, D, ST, None, 0, q, True, i == min(st, stein) - 1 and i < st - 1)
            else: W, D = (W + 2 * jet, D + 2 * jet) if i == stein else (W, D); bretter(k, (0, y, 0), W, h, D)
            v = y + h * .28; o = q * .6; F = f if i else [x for x in f if tx is None or abs(x - tx) > .3]; [fen(k, (x, v, D / 2 + o), .12, h * hf) for x in F]
            if hinten: m = max(1, round(W / .75)); [fen(k, (-W / 2 + W * (j + .5) / m, v, -D / 2 - o), .12, h * hf, PI) for j in range(m)]
            if seiten: m = max(1, round(D / .85)); [fen(k, (e * (W / 2 + o), v, -D / 2 + D * (j + .5) / m), .12, h * hf, e * PI / 2) for e in (1, -1) for j in range(m)]
            if i == 0 and tx is not None: tuer(k, (tx, 0, D / 2 + q * .75), .32, min(.62, h * .84))
            y += h
        g = ST2 if st <= stein else HO2
        if giebel:
            satt(k, (0, y, 0), D, W, dach, over, PI / 2, reihen=reihen, giebel=g, klingen=(True if hinten else 1) if klingen is None else klingen)
            with k.at((0, y + .03, D / 2)): (kapuzengiebel(k, (0, .04, .002), W, dach, 0, True, zug) if art == 'kapuze' else rueckgiebel(k, (0, 0, .002), W, dach))
            rueckgiebel(k, (0, y + .03, -D / 2 - .002), W, dach, PI)
        else: satt(k, (0, y, 0), W, D, dach, over, 0, reihen=reihen, giebel=g); [rueckgiebel(k, (e * (W / 2 + .002), y + .03, 0), D, dach, e * PI / 2) for e in (1, -1)]
        if kam: x, z, q = kam; kamin(k, (x, y + .2, z), q, rauch)
        return y
def turm(k, p, w=.7, h=2., hut=1.4, n=4, ry=0, b=.09, fst=(.35, .72), tuch=True, tuer_=False, krone=True, seiten=None):
    """Schlanker Nadelturm: geböschter Schaft mit hellen Kanten, Spitzfenster, Auskragung, Nadelhelm, lange Bahn in Spielerfarbe"""
    with k.at(p, ry):
        r = w / 2 / math.cos(PI / n); R = r + b; ph = PI / n; lat(k, [(R, 0), (R - b * .6, h * .3), (r, h)], [ST2, ST], n, ph=ph, cap=False, jit=.06); A = lambda i: (i + .5) / n * TAU; a = lambda y: (R + (r - R) * y / h) * math.cos(PI / n)
        [k.beam(ST3 if n < 6 else KA, (math.sin(A(i)) * R, 0, math.cos(A(i)) * R), (math.sin(A(i)) * r, h, math.cos(A(i)) * r), .06, .06, 0) for i in range(n)]; lat(k, [(r + .03, h * .5), (r + .03 + b * .5, h * .5 + .04), (r, h * .5 + .05)], KA, n, ph=ph, cap=False)
        S = seiten if seiten is not None else range(n) if n <= 4 else range(0, n, 2)
        for i in S:
            for u in fst:
                if i == 0 and tuer_ and u < .4: continue
                y = h * u; q = i / n * TAU; fen(k, (math.sin(q) * (a(y) - .006), y, math.cos(q) * (a(y) - .006)), min(.13, w * .2), min(.36, h * .17), q)
        if krone: lat(k, [(r, h - .16), (r * 1.2, h - .02), (r * 1.2, h + .1)], [ST3, KA], n, ph=ph, cap=False); h += .1; r *= 1.2
        tuch and bahn(k, (0, h * .66 if not krone else h - .14, (w / 2 + .07 if krone else a(h * .7) + .02)), w * .42, min(.95, h * .36)); tuer_ and tuer(k, (0, 0, a(0) - .01), .3, .54); nadel(k, (0, h, 0), [(math.sin(A(i)) * r * 1.02, math.cos(A(i)) * r * 1.02) for i in range(n)], hut)
        return h + hut
# ====================================================================== Beiwerk
def bahn(k, p, w=.3, h=.7, ry=0, zeichen=True):
    """Lange schmale Bahn in Spielerfarbe mit zwei Spitzen, heller Stange und Kapuzenzeichen"""
    with k.at(p, ry): k.rod(KA, (-w / 2 - .04, 0, .03), (w / 2 + .04, 0, .03), .015, 4); two_(k, [(-w / 2, 0, .03), (-w / 2, -h, .045), (0, -h * .86, .045), (0, 0, .035)], T); two_(k, [(0, 0, .035), (0, -h * .86, .045), (w / 2, -h, .045), (w / 2, 0, .03)], T); zeichen and w > .15 and (k.st.append(k.st[-1] @ Matrix.Translation((0, -h * .36, .05))), kapuze_zeichen(k, w * .8), k.st.pop())
def fahne(k, p, h=1.6, w=.6, l=.42, ry=0):
    """Mast mit Klingenspitze, Fahne in Spielerfarbe mit zwei Spitzen, heller Kante und Kapuzenzeichen"""
    x, y, z = p; ry = PI if not ry and x > .95 else ry; k.rod(HO2, p, (x, y + h, z), .026, 6, .7); k.cone(SI, (x, y + h, z), .04, .16, 4); bx(k, KA, (x, y + h - .02, z), (.12, .025, .04), ohne=())
    with k.at((x, y + h - l - .06, z), ry):
        X = [(0, 0), (w * .35, .035), (w * .7, -.02)]
        for a, b in zip(X, X[1:]): two_(k, [(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], l, b[1]), (a[0], l, a[1])], T)
        two_(k, [(w * .7, 0, -.02), (w * 1.15, .02, .02), (w * .82, l * .5, 0), (w * .7, l * .5, -.02)], T); two_(k, [(w * .7, l * .5, -.02), (w * .82, l * .5, 0), (w * 1.15, l * .98, .02), (w * .7, l, -.02)], T); [two_(k, [(0, y0, .0), (w * .35, y0, .036), (w * .35, y0 + .03, .036), (0, y0 + .03, .0)], KA) for y0 in (-.03, l)]
        for e in (1, -1):
            with k.at((w * .37, l * .46, .01 + e * .042), 0 if e > 0 else PI): kapuze_zeichen(k, w * .56, 0, WE, 0x7b52c4, e)
def laterne(k, p, h=.7, haken=False):
    """Violette Laterne auf dünnem Pfahl; haken = hängt an einem Ausleger"""
    x, y, z = p; lat(k, [(.08, 0), (.03, .06), (.022, h + (.18 if haken else 0))], EI, 5, p, cap=EI); q = x + (.17 if haken else 0); haken and k.rod(EI, (x, y + h + .16, z), (q, y + h + .16, z), .014, 4); u = y + h - (.08 if haken else 0); bx(k, VG, (q, u, z), (.1, .13, .1), m='g', ohne=()); k.cone(SF, (q, u + .13, z), .095, .11, 4, ph=PI / 4); bx(k, SI, (q, u - .015, z), (.12, .02, .12), ohne=())
def ampel(k, p, l=.16):
    """Hängende Laterne, p = Aufhängung"""
    x, y, z = p; k.rod(EI, p, (x, y - l, z), .008, 3); lat(k, [(.02, -.17), (.05, -.13), (.045, -.03), (.0, .03)], [SI, VG, SF], 5, (x, y - l, z), m=None, cap=False); lat(k, [(.05, -.13), (.045, -.03)], VG, 5, (x, y - l, z), cap=False, m='g', s=1.05)
def schale(k, p, s=1., rauch=True):
    """Rauchschale auf drei Klingenbeinen, violetter Rauch"""
    with k.at(p, 0, s): [k.beam(EI, (math.sin(a) * .16, 0, math.cos(a) * .16), (math.sin(a) * .06, .36, math.cos(a) * .06), .035, .014, 0) for a in (0, 2.1, 4.2)]; lat(k, [(.04, .3), (.13, .37), (.16, .45)], [EI, SI], 7, cap=NA); k.ball(VG, (0, .45, 0), (.09, .04, .09), 0, .1, m='g'); [k.ball(c, (x, y, 0), r, 0, .15) for x, y, r, c in ((.02, .55, .055, RAUCH), (-.02, .65, .038, 0xa988e2))]; rauch and k.mark('smoke', (0, .72 * s, 0))
def orden(k, p, ry=0, s=1., c=0x37324a, tuch=T, arm=None):
    """Zierfigur: vermummtes Ordensmitglied mit Halstuch; arm = kiste | dolch"""
    with k.at(p, ry, s):
        lat(k, [(.11, 0), (.08, .2), (.075, .33)], c, 7, m=mt(c)); lat(k, [(.112, .0), (.1, .06)], KA, 7, cap=False, s=1.02); lat(k, [(.112, .25), (.07, .36)], tuch, 7, m=mt(tuch), cap=False); lat(k, [(.075, .33), (.088, .42), (.06, .5), (.012, .55)], c, 7, (0, 0, -.012), m=mt(c)); k.cone(c, (0, .5, -.04), .05, .1, 4, (-1.9, 0, 0)); two_(k, [(.02, .33, -.075), (-.03, .33, -.075), (-.05, .1, -.15), (.01, .08, -.15)], tuch)
        k.add([(-.05, .35, .066), (.05, .35, .066), (.05, .44, .062), (0, .485, .052), (-.05, .44, .062)], [(0, 1, 2, 3, 4)], KA, jit=0); k.add([(-.038, .355, .071), (.038, .355, .071), (.038, .435, .067), (0, .47, .058), (-.038, .435, .067)], [(0, 1, 2, 3, 4)], NA, jit=0); [k.add([(e * .007, .398, .076), (e * .03, .41, .075), (e * .026, .392, .076)], [(0, 1, 2) if e < 0 else (2, 1, 0)], VG2, 'g', jit=0) for e in (1, -1)]
        if arm == 'kiste': bx(k, KI, (0, .16, .15), (.2, .13, .13), ohne=()); bx(k, T, (0, .158, .15), (.04, .136, .136), ohne=()); [k.rod(c, (e * .09, .3, .0), (e * .1, .2, .14), .025, 4) for e in (1, -1)]
        elif arm: [k.rod(c, (e * .09, .3, .0), (e * .12, .2, .1), .025, 4) for e in (1, -1)]; [dolch(k, (e * .12, .2, .12), .26, .7, .045) for e in (1, -1)]
def truhe(k, p, ry=0, s=1., offen=True):
    """Beutetruhe, offen mit Gold und Kelch"""
    with k.at(p, ry, s):
        bx(k, KI, (0, 0, 0), (.36, .17, .22)); [bx(k, SI, (x, 0, 0), (.03, .175, .23)) for x in (-.13, .13)]
        if offen: bx(k, GO, (0, .165, 0), (.31, .03, .18)); [perle(k, GO, (x, .21, z), .035) for x, z in ((-.08, .03), (.04, -.02), (.1, .05))]; bx(k, KI, (0, .17, -.12), (.36, .2, .04), (-.25, 0, 0)); perle(k, VG, (-.01, .215, .06), .03, 'g')
        else: lat(k, [(.11, 0), (.11, .36)], KI, 6, (-.18, .17, 0), PI / 6, rz=-PI / 2, cap=KI2)
def krat(k, p, s=1., fill=None): crt(k, p, .26 * s, k.R(0, 1), fill, KI)
def fass(k, p, s=.9): bar(k, p, s, KI, T)
def falltuer(k, p, ry=0, s=1.):
    """Offene Falltür: Licht aus der Tiefe, Leiterholme, Klappe mit Ring"""
    with k.at(p, ry, s): bx(k, KA, (0, 0, 0), (.62, .05, .56)); bx(k, NA, (0, .045, 0), (.5, .012, .44)); bx(k, VG, (0, .05, -.02), (.34, .012, .28), m='g'); bx(k, HO, (0, .03, -.27), (.5, .44, .045), (-.35, 0, 0)); [bx(k, SI, (x, .1, -.26 - .0), (.05, .3, .06), (-.35, 0, 0)) for x in (-.15, .15)]; [k.rod(BA, (x, .03, .12), (x, .26, .2), .018, 4) for x in (-.09, .09)]; k.rod(BA, (-.09, .19, .175), (.09, .19, .175), .014, 4)
def seil(k, a, b, haken=True):
    """Kletterseil mit Knoten und Wurfhaken oben"""
    A, B = V3(a), V3(b); k.rod(0xdcc48e, a, b, .014, 4); [perle(k, 0xdcc48e, tuple(A.lerp(B, t)), .028) for t in (.25, .5, .75)]; haken and [k.tube(SI, [b, (b[0] + x, b[1] + .05, b[2] + z), (b[0] + x * 1.3, b[1] - .02, b[2] + z * 1.3)], [.014, .012, .004], 3) for x, z in ((.06, .0), (-.06, .0), (0, .06))]
def klingenbrett(k, p, w=.8, ry=0, n=5):
    """Gestell mit Dolchen"""
    with k.at(p, ry): [bx(k, HO2, (e * w / 2, 0, 0), (.05, .72, .05)) for e in (1, -1)]; [bx(k, HO2, (e * w / 2, 0, 0), (.06, .05, .28)) for e in (1, -1)]; bx(k, KI, (0, .24, 0), (w, .42, .04), ohne=()); bx(k, T, (0, .3, .002), (w * .96, .3, .045), ohne=(0, 1)); [dolch(k, (-w / 2 + w * (i + .5) / n, .36, .05), .3, 0, .075, ry=PI / 2) for i in range(n)]
def puppe(k, p, ry=0):
    """Übungspuppe: Strohsack auf Pfahl mit Zielkreis, darin ein Dolch"""
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .72, 0), .035, 5); lat(k, [(.1, .2), (.145, .32), (.12, .54), (.05, .6)], 0xcdb27a, 7); lat(k, [(.147, .34), (.137, .44)], T, 7, cap=False, m='t'); k.rod(0xcdb27a, (-.27, .5, 0), (.27, .5, 0), .038, 5); k.ball(0xd9c08a, (0, .7, 0), .095, 0, .05); stange(k, SI, (.05, .44, .12), (.09, .52, .27), .012, 4); stange(k, 0x7b52c4, (.09, .52, .27), (.105, .55, .32), .02, 4)
def staender(k, p, ry=0, w=.8, kind='spear', n=4): stand_(k, p, ry, w, kind, n, HO2)
def zaun(k, a, b, h=.36):
    """Zaun aus zugespitzten Pfählen, jede dritte Spitze hell"""
    A, B = V3((a[0], 0, a[1])), V3((b[0], 0, b[1])); n = max(2, round((B - A).length / .2)); u = V3((0, 1, 0))
    for i in range(n + 1): q = A.lerp(B, i / n); k.rod(HO if i % 2 else HO2, tuple(q), tuple(q + u * h * .8), .034, 4); k.cone(BA, tuple(q + u * h * .8), .036, h * .28, 4)
    k.rod(BA, tuple(A + u * h * .5), tuple(B + u * h * .5), .018, 4)
def fels(k, p, d, n=11, hell=.4): k.rock(mix(FE, FE2, k.R(0, hell * 2) if hell else 0), p, d, n)
def busch(k, p, s=1.): [k.blob(mix(BU, BU2, k.R()), (p[0] + x * s, p[1] + y * s, p[2] + z * s), (r * s, r * .8 * s, r * s), 0, .12) for x, y, z, r in ((0, .1, 0, .17), (.15, .07, .06, .12), (-.12, .06, .09, .11))]
def baum(k, p, s=1.):
    """Kahler, windschiefer Baum mit wenig dunkelviolettem Laub"""
    with k.at(p, k.R(0, 6), s): k.tube(HO2, [(0, 0, 0), (.07, .34, .02), (.0, .66, .03), (.12, .98, 0)], [.085, .06, .045, .02], 5); [k.rod(HO2, a, b, .035, 4, .4) for a, b in (((.02, .58, .03), (-.28, .9, .06)), ((.05, .4, .02), (.32, .72, -.12)), ((.04, .78, .02), (.02, 1.1, .2)))]; [k.ball(c, q, (r, r * .62, r), 0, .14) for q, r, c in (((.14, 1.04, 0), .2, 0x6b5a94), ((-.29, .95, .06), .17, 0x7f6cab), ((.33, .78, -.13), .16, 0x5d4d84))]
def zelt47(k, p, w=1., d=1., h=.8, ry=0):
    """Schwarzes Zelt: gerade Tuchflächen mit hellem First, breiter Streifen in Spielerfarbe, dunkler Eingang mit Laterne"""
    with k.at(p, ry):
        Z = [-d / 2, -d * .18, d * .18, d / 2]
        for s in (1, -1): [two_(k, [(s * w / 2, 0, a), (s * w / 2, 0, b), (0, h, b), (0, h, a)], T if i == 1 else 0x453d5e) for i, (a, b) in enumerate(zip(Z, Z[1:]))]
        two_(k, [(-w / 2, 0, -d / 2 + .02), (w / 2, 0, -d / 2 + .02), (0, h, -d / 2 + .02)], 0x574d74); vi(k, NA, [(-w * .3, 0), (w * .3, 0), (0, h * .92)], d / 2 - .1)
        for s in (1, -1): two_(k, [(s * w / 2, 0, d / 2), (s * w * .2, 0, d / 2 + .05), (0, h, d / 2)], 0x574d74); [k.rod(BA, (e * w * .56, -.0, s * d / 2), (-e * w * .1, h * 1.2, s * d / 2), .022, 4) for e in (1, -1)]
        k.rod(KA, (0, h + .01, -d / 2 - .05), (0, h + .01, d / 2 + .05), .022, 4); augen(k, (0, h * .5, d / 2 - .09), w * .3)
def karren(k, p, ry=0, s=1., ladung='beute'):
    """Zweirädriger Karren mit Beute, Kisten oder Steinen"""
    with k.at(p, ry, s):
        [k.beam(HO2, (e * .15, .3, -.6), (e * .12, .22, .28), .035, .035, 0) for e in (1, -1)]; stumpf(k, HO, (0, .22, 0), .3, .46, .4, .56, .17, m='v'); [bx(k, BA, (0, .375, z), (.42, .04, .035), ohne=()) for z in (.28, -.28)]; [rad(k, (e * .25, .19, .02), .19, 0, 0, HO2, .05, BA) for e in (1, -1)]; [k.beam(HO2, (e * .13, 0, -.42), (e * .13, .27, -.42), .03, .03, 0) for e in (1, -1)]
        if ladung == 'beute': bx(k, T, (0, .38, .08), (.28, .12, .26)); [lat(k, [(.08, 0), (.1, .07), (.04, .16), (.06, .2)], 0xc9ad7c, 6, (x, .37, z)) for x, z in ((-.07, -.14), (.1, -.13))]; perle(k, GO, (0, .53, .08), .04)
        elif ladung == 'stein': [k.rock(mix(ST, ST3, k.R()), (x, .37, z), (.1, .1, .1), 8) for x, z in ((-.08, -.12), (.09, .0), (-.05, .14))]
        else: krat(k, (0, .38, -.08), .8); krat(k, (0, .38, .16), .7)
def liegend(k, p, L=.24, ry=0.):
    """Flach liegender Dolch"""
    with k.at(p, ry, 1, 0, PI / 2): dolch(k, (0, 0, 0), L, 0, .06)
def tisch(k, p, w=.75, ry=0):
    """Kartentisch: Plan, Kerze, Dolch"""
    with k.at(p, ry): bx(k, KI, (0, .3, 0), (w, .045, .42), ohne=()); [bx(k, KI2, (x * (w / 2 - .06), 0, z * .15), (.05, .3, .05)) for x in (1, -1) for z in (1, -1)]; bx(k, 0xe8d9b4, (-.03, .345, .0), (w * .6, .008, .3)); [bx(k, T, (x, .353, z), (.06, .006, .05)) for x, z in ((-.1, .05), (.06, -.06))]; bx(k, WE, (w * .38, .345, -.1), (.04, .09, .04)); perle(k, VG2, (w * .38, .46, -.1), .025, 'g'); liegend(k, (w * .2, .37, .08), .22, .6)
def zinnen(k, p, w, ry=0, m=None):
    """Wehrgang: spitze Zinnen, abwechselnd heller Stein und Spielerfarbe"""
    with k.at(p, ry):
        bx(k, KA, (0, 0, 0), (w, .05, .4), ohne=()); m = m or max(2, round(w / .36))
        for i in range(m): x = -w / 2 + w * (i + .5) / m; c = T if i % 2 else ST3; bx(k, c, (x, .05, .14), (.2, .17, .09)); k.cone(c, (x, .22, .14), .13, .13, 4, m=mt(c), ph=PI / 4)
def pflaster(k, p, w, d): pfl(k, p, w, d, PF, PF2, .42)
def brunnen(k, p, s=1.):
    """Dunkler Brunnen, violett schimmerndes Wasser, Nadeldach auf vier Pfosten"""
    with k.at(p, 0, s): lat(k, [(.36, 0), (.32, .3), (.23, .32), (.22, .2)], [ST, KA, ST2], 8, cap=0x6f58b8); [bx(k, BA, (x * .25, .28, z * .25), (.045, .5, .045)) for x in (1, -1) for z in (1, -1)]; nadel(k, (0, .8, 0), recht(.62, .62), .55, 1, .08, spitze=False, tw=1.); k.rod(0xdcc48e, (0, .84, 0), (0, .5, 0), .009, 3); lat(k, [(.05, .4), (.065, .5)], KI, 6, cap=0x6f58b8)
def gang(k, p, w, h, n, ry=0, tief=.36):
    """Schattengang: helle Pfosten vor dunkler Wand, Pultdach mit Traufe in Spielerfarbe, Vorhänge"""
    with k.at(p, ry):
        bx(k, KA, (0, 0, tief / 2 + .02), (w + .05, .05, tief + .06)); q = w / n; [bx(k, BA, (-w / 2 + q * i, .05, tief - .03), (.06, h - .05, .06)) for i in range(n + 1)]; bx(k, BA, (0, h - .04, tief - .03), (w + .1, .06, .07), ohne=()); W = w / 2 + .06
        for c, z0, y0, z1, y1 in ((T, tief + .12, h, tief * .55, h + .17), (SF, tief * .55, h + .16, 0, h + .36)): k.add([(-W, y0 + .03, z0), (W, y0 + .03, z0), (W, y1 + .01, z1), (-W, y1 + .01, z1)], [(0, 1, 2, 3)], c, mt(c), jit=.05)
        k.add([(-W, h - .03, tief + .12), (W, h - .03, tief + .12), (W, h + .03, tief + .12), (-W, h + .03, tief + .12)], [(0, 1, 2, 3)], BA, jit=0); [k.add([(e * W, h - .03, tief + .12), (e * W, h + .03, tief + .12), (e * W, h + .37, 0), (e * W, h - .03, 0)], [(0, 1, 2, 3), (3, 2, 1, 0)], HO2, jit=0) for e in (1, -1)]; k.add([(-W, h - .03, tief + .12), (W, h - .03, tief + .12), (W, h - .03, 0), (-W, h - .03, 0)], [(3, 2, 1, 0)], HO2, jit=0)
        for i in range(n): x = -w / 2 + q * (i + .5); ampel(k, (x, h - .03, tief * .6), .1) if i % 2 else None
def versteck(k, p, w=1.2, d=1., h=.55, dach=.9, ry=0, tuer_=True, kam=False):
    """Frühe Hütte: dunkle Bohlen, tief gezogenes Kapuzendach, hinten von Fels gestützt"""
    with k.at(p, ry):
        bx(k, HO, (0, 0, 0), (w, h, d)); [bx(k, HO2 if i % 2 else 0x6e5c70, (x, 0, 0), (.07, h, d + .04), ohne=(0, 1)) for i, x in enumerate([-w * .42, -w * .28, w * .28, w * .42])]; [bx(k, BA, (x * w / 2, 0, z * d / 2), (.09, h, .09)) for x in (1, -1) for z in (1, -1)]
        [fen(k, (x, h * .3, z * d / 2), .1, h * .45, 0 if z > 0 else PI) for z, X in ((1, ()), (-1, (-w * .17, w * .17))) for x in X]; [fen(k, (e * w / 2, h * .3, 0), .1, h * .45, e * PI / 2) for e in (1, -1)]
        satt(k, (0, h, 0), d, w, dach, .2, PI / 2, .24, 3, giebel=HO2, tw=.36); kapuzengiebel(k, (0, h + .03, d / 2 + .002), w, dach, 0, True, .2); rueckgiebel(k, (0, h + .03, -d / 2 - .002), w, dach, PI); tuer_ and tuer(k, (0, 0, d / 2 + .01), min(.34, w * .3), h * .86); kam and kamin(k, (w * .22, h + dach * .5, -d * .22), .5, True)
def felsnest(k, p, r=.9, h=1.1, ry=0):
    """Höhle im Fels: Felsblöcke, davor ein Kapuzenbogen aus hellem Holz mit Augen und Vorhang"""
    with k.at(p, ry):
        fels(k, (0, 0, -.25), (r, h, r * .8), 13); fels(k, (-r * .8, 0, .05), (r * .5, h * .62, r * .55), 9); fels(k, (r * .8, 0, .0), (r * .48, h * .75, r * .52), 9); z = r * .62; O = spitz(.8, .95); I = spitz(.6, .78); n = len(O)
        for a, b in ((1, 2), (2, 3), (3, 4), (4, 0)): k.beam(BA, (O[a][0] * .9, O[a][1], z), (O[b][0] * .9, O[b][1], z + (.1 if b == 3 else 0)), .08, .12, 0)
        vi(k, NA, spitz(.74, .92), z - .01); augen(k, (0, .58, z + .02), .36); [vorhang(k, (0, 0, z + .04), .33, .48, e) for e in (1, -1)]; bx(k, KA, (0, 0, z + .1), (.8, .05, .22)); fels(k, (-.62, 0, z - .02), (.28, .6, .3), 8); fels(k, (.62, 0, z - .04), (.27, .7, .3), 8); busch(k, (-.3, h * .9, -.2), 1.1); busch(k, (r * .7, h * .66, -.05), .9)
# ====================================================================== Haupthallen (4 × 4)
def hall_0_47(k):                                                       # Felsenversteck: Kapuzenhütte zwischen Felsen, Höhle, drei schwarze Zelte, Falltür, Feuer
    bod(k, 5.85, 5.85, GND); versteck(k, (-.1, 0, -1.25), 2.0, 1.7, .78, 1.6, kam=True); fels(k, (-1.55, 0, -2.15), (.7, 1.5, .6)); fels(k, (.9, 0, -2.45), (.75, 1.15, .45)); fels(k, (-.3, 0, -2.5), (.6, .9, .4)); felsnest(k, (1.95, 0, -1.35), .85, 1.2, -.25); busch(k, (-1.5, 1.38, -2.1), 1.3)
    zelt47(k, (-2.05, 0, -.45), .95, 1.1, .9, .35); zelt47(k, (-1.95, 0, 1.15), 1.0, 1.1, .92, .8); zelt47(k, (2.0, 0, .75), 1.0, 1.15, .95, -.6); feuerstelle(k, (0, 0, 1.25), 1.3); falltuer(k, (.95, 0, .2), .2, 1.05); [schale(k, (e * .62, 0, -.05), 1.05, e > 0) for e in (1, -1)]
    klingenbrett(k, (-.95, 0, .55), .8, .5); truhe(k, (1.0, 0, 1.75), -.6, 1.1); krat(k, (1.35, 0, 1.55), 1.1); puppe(k, (2.2, 0, 1.95), -.6); puppe(k, (1.65, 0, 2.3), -.3); [zaun(k, a, b, .5) for a, b in (((-2.7, 2.6), (-.85, 2.6)), ((.85, 2.6), (2.7, 2.6)))]; baum(k, (2.6, 0, -.35), 1.1)
    orden(k, (-.5, 0, 1.45), 1.2, 1.1); orden(k, (.45, 0, 1.0), -1.6, 1.1, 0x5a4f78); orden(k, (1.2, 0, 1.15), .5, 1.1, arm='kiste'); rabe(k, (-1.5, 1.52, -1.9), 1.7, .5); [fahne(k, (e * .72, 0, 2.55), 1.8) for e in (1, -1)]; k.mark('spots', (0, 0, 2.5), PI)
def hall_1_47(k):                                                       # Ordenshaus: hoher Kapuzengiebel, zwei Nadeltürme, Seitenflügel mit Schattengängen, Hof
    bod(k, 5.85, 5.85, GND); pflaster(k, (0, 0, .95), 2.4, 2.9); haus(k, (0, 0, -1.05), 2.1, 2.0, .9, 2, 0, 1.9, True, 'kapuze', 0., (-.68, .68), (.6, -.55, 1.15), True, zug=.5, reihen=5)
    for e in (1, -1): haus(k, (e * 1.95, 0, -1.25), 1.5, 1.35, .82, 1, 0, 1.05, False, 'gieb', None, (), None); gang(k, (e * 2.0, 0, -.5), 1.4, .66, 3, 0, .36); fels(k, (e * 2.5, 0, -2.35), (.42, .75, .36)); schale(k, (e * .62, .05, .3), 1.1, e > 0); laterne(k, (e * 1.0, 0, 2.55), .75, e > 0); fahne(k, (e * 2.6, 0, 1.95), 1.95)
    turm(k, (-1.28, 0, -.1), .62, 2.6, 1.8, 4, tuer_=False); turm(k, (1.45, 0, -2.1), .6, 2.95, 1.9, 6, tuch=False); haus(k, (2.1, 0, .85), 1.05, 1.0, .72, 1, 0, 1.05, True, 'kapuze', 0.); brunnen(k, (-.1, .0, 1.15), 1.0); klingenbrett(k, (-2.1, 0, .5), .9, .3); puppe(k, (-1.75, 0, 1.35), .4); puppe(k, (-2.35, 0, 1.3), .5); falltuer(k, (-1.8, 0, 2.15), .1); truhe(k, (1.1, 0, 1.95), -.4, 1.1); krat(k, (1.45, 0, 2.1), 1.1)
    orden(k, (.6, .06, .95), -2.0, 1.1, 0x5a4f78); orden(k, (-.7, .06, 1.7), 1.0, 1.1); orden(k, (.35, .06, 2.1), .2, 1.1, arm='dolch'); rabe(k, (-.1, 3.82, -.55), 1.6, .6); k.mark('spots', (0, 0, 2.6), PI)
def hall_2_47(k):                                                       # Schwarze Feste: achteckiger Bergfried mit großer Nadel, Kapuzenhalle davor, vier ungleiche Nadeltürme, Mauern
    bod(k, 5.9, 5.9, GND, 22); pflaster(k, (0, 0, 1.45), 2.6, 2.3); mauer(k, (0, 0, -1.3), 3.9, 1.35, 1.9, ST, 34, 0, .1); zinnen(k, (0, 1.35, -.5), 3.9, 0, 11); zinnen(k, (0, 1.35, -2.1), 3.9, PI, 11); [zinnen(k, (e * 1.8, 1.35, -1.3), 1.2, e * PI / 2, 3) for e in (1, -1)]; [fen(k, (x, .45, -2.29), .15, .5, PI) for x in (-1.3, -.45, .45, 1.3)]
    turm(k, (0, 1.2, -1.45), 1.55, 1.75, 2.35, 8, b=.06, fst=(.42,), tuch=False, seiten=range(8)); haus(k, (0, 0, -.15), 1.65, 1.1, .95, 2, 0, 1.6, True, 'kapuze', 0., (-.52, .52), None, hinten=False, zug=.52, stein=2, reihen=5)
    for e in (1, -1):
        turm(k, (e * 2.2, 0, -2.2), .62, 2.5 if e > 0 else 2.95, 1.6, 4); turm(k, (e * 2.05, 0, -.25), .78, 2.35 if e < 0 else 1.95, 1.75, 6, tuer_=True); bahn(k, (e * 1.24, 1.25, -.27), .4, .85); haus(k, (e * 2.02, 0, 1.0), 1.0, 1.15, .75, 1, 0, 1.1, True, 'kapuze', 0., reihen=3); schale(k, (e * .68, .05, .75), 1.2, e > 0); laterne(k, (e * 1.1, 0, 2.7), .8); fahne(k, (e * 1.5, 0, 2.5), 2.0); orden(k, (e * .75, .06, 1.75), -e * 1.2, 1.15, 0x37324a if e > 0 else 0x5a4f78)
    brunnen(k, (0, .05, 1.65), 1.0); truhe(k, (1.25, .05, 1.0), -.7, 1.1); klingenbrett(k, (-1.3, .05, .95), .75, .7, 4); orden(k, (.1, .06, 2.45), .1, 1.15, arm='dolch'); rabe(k, (.45, 1.62, 2.0 - 2.45), 1.4, .5); k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def fhome_47_0(k):                                                      # a: Kapuzenhütte am Fels
    bod(k, 2.85, 2.85, GND); versteck(k, (-.1, 0, -.35), 1.25, 1.15, .56, 1.1, kam=True); fels(k, (-1.0, 0, -.75), (.32, .75, .4), 9); fels(k, (.85, 0, -1.0), (.35, .55, .28), 9); busch(k, (-.98, .68, -.72), .8); krat(k, (.95, 0, .1)); truhe(k, (.75, 0, .65), -.5, .9, False); laterne(k, (-1.0, 0, .75), .55, True); orden(k, (.2, 0, .95), .3, 1.); fahne(k, (1.2, 0, 1.15), 1.25)
def fhome_47_0_b(k):                                                    # b: Höhlenwohnung
    bod(k, 2.85, 2.85, GND); felsnest(k, (.0, 0, -.5), .95, 1.25); feuerstelle(k, (-.65, 0, .8), 1.); klingenbrett(k, (.9, 0, .45), .6, -.5, 3); orden(k, (.05, 0, .85), -1.2, 1.); baum(k, (-1.15, 0, .15), .8); krat(k, (1.05, 0, .95)); rabe(k, (.2, 1.2, -.55), 1.5, .5); fahne(k, (-1.25, 0, 1.12), 1.4)
def fhome_47_0_c(k):                                                    # c: zwei schwarze Zelte mit Falltür
    bod(k, 2.85, 2.85, GND); zelt47(k, (-.5, 0, -.35), 1.25, 1.4, 1.15, .25); zelt47(k, (.8, 0, -.65), .85, .95, .8, -.35); falltuer(k, (.6, 0, .65), -.25, .95); fels(k, (.1, 0, -1.15), (.35, .5, .25), 9); schale(k, (-.35, 0, .95), .85); orden(k, (.05, 0, .55), .8, 1.); krat(k, (.2, 0, 1.15), .9); fahne(k, (-1.22, 0, .85), 1.3)
def fhome_47_1(k):                                                      # a: steiles Kapuzenhaus
    bod(k, 2.85, 2.85, GND); haus(k, (-.15, 0, -.35), 1.3, 1.35, .78, 1, 0, 1.45, True, 'kapuze', 0., (-.45, .45), (.36, -.35, 1.0), True); fels(k, (.95, 0, -.95), (.3, .55, .3), 9); seil(k, (.98, 0, -.1), (.62, 1.05, -.2)); krat(k, (.9, 0, .3)); truhe(k, (.8, 0, .8), -.5, .9); laterne(k, (-1.1, 0, .85), .6, True); orden(k, (.1, 0, .95), .3, 1.); fahne(k, (1.22, 0, 1.15), 1.45)
def fhome_47_1_b(k):                                                    # b: schmales Haus mit Bretterstock und Nadelturm
    bod(k, 2.85, 2.85, GND); haus(k, (-.35, 0, -.35), 1.05, 1.2, .7, 2, 0, 1.25, True, 'kapuze', 0., (-.3, .3), None); turm(k, (.62, 0, -.55), .5, 1.95, 1.2, 4, fst=(.4, .72)); klingenbrett(k, (.75, 0, .35), .7, -.2, 4); schale(k, (-1.1, 0, .6), .85); orden(k, (.2, 0, .85), -.6, 1.); krat(k, (1.05, 0, .85)); fahne(k, (-1.15, 0, 1.15), 1.4)
def fhome_47_1_c(k):                                                    # c: Traufhaus mit Schattengang
    bod(k, 2.85, 2.85, GND); haus(k, (0, 0, -.55), 2.05, 1.1, .8, 1, 0, 1.15, False, 'gieb', -.62, (), (.7, -.2, .95), True); gang(k, (.42, 0, .03), 1.1, .64, 3, 0, .38); tisch(k, (.3, .0, .85), .7, .1); truhe(k, (1.05, 0, .75), -.4, .85); orden(k, (-.25, 0, .85), 1.4, 1.); orden(k, (.75, 0, 1.15), -2.6, 1., 0x5a4f78); rabe(k, (.25, 2.02, -.55), 1.4, .4); laterne(k, (-1.15, 0, .55), .58); fahne(k, (-1.2, 0, 1.15), 1.35)
def fhome_47_2(k):                                                      # a: hohes Haus, drei Geschosse, Nadelturm
    bod(k, 2.85, 2.85, GND); haus(k, (-.25, 0, -.35), 1.2, 1.25, .72, 3, 0, 1.4, True, 'kapuze', 0., (-.36, .36), (.32, -.4, 1.0), True, stein=2, jet=.06); turm(k, (.8, 0, -.4), .5, 2.2, 1.3, 6, fst=(.35, .7)); schale(k, (-1.05, 0, .65), .9, False); truhe(k, (.75, 0, .7), -.4, .95); krat(k, (1.1, 0, .5)); orden(k, (.2, 0, .95), .2, 1.05); laterne(k, (-1.15, 0, 1.15), .62); fahne(k, (1.22, 0, 1.15), 1.6)
def fhome_47_2_b(k):                                                    # b: Haus des Kundschafters: Erkerbrücke, Klingenladen
    bod(k, 2.85, 2.85, GND); haus(k, (-.1, 0, -.45), 1.8, 1.25, .78, 2, 0, 1.35, True, 'kapuze', -.45, (-.55, .55), (.52, -.35, 1.0), True, zug=.38); klingenbrett(k, (.42, 0, .42), .78, 0, 5); awn(k, (.42, .84, .18), .95, .4, .16, 5, T, 0x4d4667); seil(k, (-1.18, 0, -.1), (-1.02, 1.75, -.1)); krat(k, (1.12, 0, .35)); fass(k, (1.1, 0, -.05), .85); orden(k, (.15, 0, .95), 2.8, 1.05); orden(k, (-.55, 0, .85), .5, 1.05, 0x5a4f78); laterne(k, (-1.2, 0, 1.0), .62); fahne(k, (1.22, 0, 1.15), 1.55)
def fhome_47_2_c(k):                                                    # c: Zwillingsgiebel, halb in den Fels gebaut
    bod(k, 2.85, 2.85, GND); [haus(k, (x, 0, z), 1.0, 1.25, .74, s, 0, 1.2, True, 'kapuze', t, (), c, True) for x, z, s, t, c in ((-.6, -.35, 2, 0., (.22, -.35, .85)), (.52, -.5, 1, 0., None))]; fels(k, (1.08, 0, -1.02), (.32, 1.1, .32), 10); fels(k, (.15, 0, -1.25), (.45, 1.2, .2), 10); busch(k, (1.08, 1.0, -1.0), .9); falltuer(k, (.65, 0, .7), .15, .95); schale(k, (-.0, 0, .55), .85, False); orden(k, (-.45, 0, .95), .3, 1.05, arm='kiste'); laterne(k, (-1.18, 0, .95), .62, True); fahne(k, (1.22, 0, 1.15), 1.5)
# ====================================================================== Volksbau (3 × 3): Verborgene Zitadelle
def uniq_47(k):                                                         # Gedrungene Festung, halb im Fels; Dach mit Felsen und Büschen getarnt, ein schlanker Turm
    bod(k, 4.4, 4.4, GND, 20); pflaster(k, (0, 0, 1.25), 2.0, 1.7)
    for x, z, a, b, c in ((-1.7, -1.45, .52, 1.8, .66), (-.85, -1.78, .85, 2.1, .42), (.2, -1.8, .85, 1.7, .4), (1.15, -1.72, .75, 2.0, .46), (1.75, -1.15, .47, 1.6, .7), (-1.88, -.5, .36, 1.2, .55), (1.9, -.3, .34, 1.0, .5), (-1.4, -1.95, .5, .8, .28), (-.35, -2.0, .5, .75, .24), (.7, -2.0, .5, .9, .24), (1.6, -1.95, .5, .7, .28), (-2.0, .1, .22, .5, .3), (2.0, .3, .2, .4, .28)): fels(k, (x, 0, z), (a, b, c), 13)
    mauer(k, (0, 0, -.8), 3.1, 1.1, 1.75, ST, 26, 0, .2); [fen(k, (x, .38, .19), .15, .5) for x in (-1.4, -1.02, 1.02, 1.4)]; zinnen(k, (-1.05, 1.1, -.13), 1.0, 0, 3); zinnen(k, (1.05, 1.1, -.13), 1.0, 0, 3)
    stumpf(k, 0x6f7a5c, (0, 1.1, -1.05), 3.0, 1.2, 2.5, .8, .2); [fels(k, (x, 1.2, z), (a, b, a * .85), 9) for x, z, a, b in ((-1.15, -1.1, .32, .3), (-.55, -1.25, .36, .42), (.55, -1.2, .34, .36), (1.2, -1.0, .3, .28), (.95, -1.4, .3, .4))]; [busch(k, (x, 1.24, z), s) for x, z, s in ((-.85, -.85, 1.2), (.85, -.85, 1.25), (-1.35, -.75, .9), (1.4, -.7, .9), (.1, -1.35, 1.1))]; [busch(k, (x, y, z), 1.2) for x, y, z in ((-1.7, 1.55, -1.45), (1.7, 1.32, -1.2), (.15, 1.55, -1.85))]
    haus(k, (0, 0, -.15), 1.35, 1.1, 1.1, 1, 0, 1.35, True, 'kapuze', None, (), None, hinten=False, seiten=False, zug=.42, reihen=4, klingen=True); tuer(k, (0, 0, .44), .46, .8); [bahn(k, (e * 1.21, 1.02, .175), .2, .72, zeichen=False) for e in (1, -1)]                 # Tor
    turm(k, (-1.1, .9, -.95), .56, 2.0, 1.75, 6, b=.08, fst=(.3, .72)); seil(k, (1.62, 0, .3), (1.42, 1.32, .02)); [(schale(k, (e * .62, .05, .85), 1.1, e > 0), laterne(k, (e * .85, .0, 1.9), .7, False), fahne(k, (e * 1.95, 0, 1.95), 1.8)) for e in (1, -1)]
    falltuer(k, (-1.4, 0, 1.0), .2, 1.05); klingenbrett(k, (1.45, 0, .85), .85, -.35, 5); truhe(k, (1.35, 0, 1.55), -.5, 1.1); krat(k, (-1.75, 0, 1.55)); orden(k, (.38, .06, 1.35), -.9, 1.1, arm='dolch'); orden(k, (-.4, .06, 1.6), .8, 1.1, 0x5a4f78); rabe(k, (.6, 1.5, -1.2), 1.6, .3); k.mark('spots', (0, 0, 2.1), PI)
# ====================================================================== Bauten 3 × 3
def ziel(k, p, ry=0, s=1.): ziel0(k, p, ry, s)
SA = 0xb3a78c
def n47_barracks_0(k):                                                  # Schule der Klingen: Hütte, Zelt, Kreidekreis mit Puppen
    bod(k, 4.4, 4.4, GND, 18); versteck(k, (-.75, 0, -1.1), 1.9, 1.45, .7, 1.35, kam=True); zelt47(k, (1.35, 0, -1.0), 1.1, 1.3, 1.0, -.2); fels(k, (.35, 0, -1.85), (.45, .8, .3)); sand(k, (0, 0, 1.0), 3.4, 1.7, SA); [puppe(k, (x, .05, .8), r) for x, r in ((-1.0, .2), (0, -.1), (1.0, -.3))]; klingenbrett(k, (-1.8, 0, .25), .85, PI / 2 - .5); schale(k, (.35, 0, .05), 1.); orden(k, (-.45, .05, 1.4), 2.8, 1.1, arm='dolch'); orden(k, (.6, .05, 1.4), 3.4, 1.1, 0x5a4f78, arm='dolch'); [fahne(k, (e * 1.95, 0, 1.95), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n47_barracks_1(k):                                                  # Schwarze Kaserne: langer Bau mit Kapuzenmitte, Nadelturm, Übungshof
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, 1.0), 3.6, 1.8); haus(k, (0, 0, -1.2), 3.0, 1.3, .8, 2, 0, 1.1, False, 'gieb', None, (-1.28, -.86, .86, 1.28)); haus(k, (0, 0, -.55), 1.3, 1.0, .84, 2, 0, .9, True, 'kapuze', 0., (-.42, .42), None, hinten=False, seiten=False, zug=.38); turm(k, (-1.75, 0, -.55), .56, 2.35, 1.5, 4); kamin(k, (1.1, 1.95, -1.45), .85, True)
    [(schale(k, (e * .55, .05, .3), .95, False), fahne(k, (e * 2.0, 0, 1.95), 1.8)) for e in (1, -1)]; klingenbrett(k, (1.45, .05, .15), .95, -.2); staender(k, (-1.35, .05, .45), .3, .7, 'spear'); [puppe(k, (x, .06, .95), r) for x, r in ((-1.1, .3), (1.15, -.3))]; orden(k, (-.75, .06, 1.3), -1.5, 1.1, arm='dolch'); orden(k, (.72, .06, 1.25), 1.6, 1.1, 0x5a4f78, arm='dolch'); orden(k, (0, .06, .9), 0, 1.15); k.mark('spots', (0, 0, 2.0), PI)
def n47_range_0(k):                                                     # Schießplatz zwischen Felsen
    bod(k, 4.4, 4.4, GND, 18); versteck(k, (-1.35, 0, -1.1), 1.2, 1.25, .62, 1.1, .1); [ziel(k, (x, 0, -1.3), 0, 1.05) for x in (.1, .95, 1.75)]; [fels(k, (x, 0, -1.92), (a, b, .28), 9) for x, a, b in ((-.2, .4, .7), (.6, .5, .95), (1.45, .5, .75), (2.0, .25, .5))]; sand(k, (.3, 0, .5), 3.2, 1.9, SA); staender(k, (-1.0, .05, .15), .3, .7, 'bow', 3); orden(k, (.15, .05, 1.05), PI, 1.1); orden(k, (1.1, .05, 1.1), PI + .15, 1.1, 0x5a4f78); klingenbrett(k, (1.8, 0, .55), .7, -1.1, 4); laterne(k, (-1.85, 0, .3), .6, True); [fahne(k, (e * 1.95, 0, 1.95), 1.55) for e in (1, -1)]; krat(k, (-1.55, 0, 1.45)); truhe(k, (-1.2, 0, 1.6), .3, 1., False); k.mark('spots', (0, 0, 2.0), PI)
def n47_range_1(k):                                                     # Haus der lautlosen Schützen: Kapuzenhaus, Schützenturm, überdachte Bahn
    bod(k, 4.4, 4.4, GND, 18); haus(k, (-1.2, 0, -.95), 1.5, 1.5, .8, 2, 0, 1.35, True, 'kapuze', 0., (-.48, .48), (.4, -.4, .9), True); turm(k, (-.02, 0, -1.55), .62, 2.6, 1.6, 6); mauer(k, (1.05, 0, -1.9), 1.35, .85, .18, ST, 8, b=.03); [ziel(k, (x, 0, -1.5), 0, 1.) for x in (.75, 1.4)]
    [bx(k, BA, (x, 0, z), (.08, 1.0, .08)) for x in (.5, 2.0) for z in (-.3, .4)]; satt(k, (1.25, 1.0, .05), 1.6, .8, .55, .12, 0, .1, 3); bx(k, KI, (1.25, .34, .4), (1.5, .05, .2), ohne=()); [bx(k, KI2, (x, 0, .4), (.06, .34, .06)) for x in (.6, 1.9)]; [liegend(k, (.85 + i * .28, .4, .4), .22, 1.2) for i in range(4)]
    pflaster(k, (0, 0, 1.35), 3.6, 1.1); staender(k, (-1.75, .05, .55), .2, .75, 'bow', 4); orden(k, (.95, .05, .85), PI, 1.1); orden(k, (1.6, .05, .85), PI, 1.1, 0x5a4f78); orden(k, (-.5, .05, 1.1), .6, 1.1); schale(k, (-.4, 0, .25), .95); truhe(k, (-1.3, .05, 1.5), .2, 1.05); rabe(k, (.75, 1.6, .05), 1.4, .3); [fahne(k, (e * 2.02, 0, 2.0), 1.75) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
PF1, PF3, PF4 = 0x3a3548, 0x5b4e58, 0x6d6579
def pferd_(k, p, ry=0, c=PF1, s=1.05):
    """Dunkles Pferd mit Decke und Kopfhaube"""
    nag(k, p, ry, c, s, True, 0x211d2b)
    with k.at(p, ry, s): [perle(k, VG, (e * .062, .74, .4), .02, 'g') for e in (1, -1)]
def n47_stable_0(k):                                                    # Pferch mit tiefem Dach
    bod(k, 4.4, 4.4, GND, 18); mauer(k, (0, 0, -1.72), 3.3, 1.12, .16, ST, 10, b=.03, kron=False); [fen(k, (x, .45, -1.815), .13, .36, PI) for x in (-1.0, 0, 1.0)]; [bx(k, BA, (x, 0, -.6), (.09, 1.14, .09)) for x in (-1.6, -.55, .55, 1.6)]; satt(k, (0, 1.12, -1.17), 3.3, 1.2, 1.0, .16, 0, giebel=HO2); [rueckgiebel(k, (e * 1.653, 1.15, -1.17), 1.2, 1.0, e * PI / 2) for e in (1, -1)]; [pferd_(k, (x, 0, -1.12), r, c) for x, r, c in ((-1.05, .1, PF1), (0, -.1, PF3), (1.05, .15, PF4))]
    [zaun(k, a, b, .5) for a, b in (((-2.0, -.4), (-2.0, 1.5)), ((-2.0, 1.5), (-.6, 1.5)), ((.6, 1.5), (2.0, 1.5)), ((2.0, 1.5), (2.0, -.4)))]; pferd_(k, (-1.0, 0, .75), 1.2, PF4); trough(k, (.9, 0, .5), .1, .9, KI2); hayb(k, (1.5, 0, .95), .4, 1.2); hayb(k, (1.35, 0, .05), .1, 1.2); orden(k, (.1, 0, .6), -1.2, 1.1); [fahne(k, (e * 2.0, 0, 1.95), 1.5) for e in (1, -1)]; laterne(k, (.0, 0, 1.5), .6, True); k.mark('spots', (0, 0, 2.0), PI)
def n47_stable_1(k):                                                    # Marstall der Nachtreiter: lange Halle mit Boxen, Kapuzentor, Nadelturm
    bod(k, 4.4, 4.4, GND, 18); haus(k, (0, 0, -1.15), 3.2, 1.4, .98, 1, 0, 1.2, False, 'gieb', None, (), None, b=.03); [boxen(k, (e * 1.07, .08, -.4), 2, 1.05, .66, (PF1, PF3) if e > 0 else (PF4, None), HO2, BA, NA) for e in (1, -1)]; haus(k, (0, 0, -.55), 1.1, .9, 1.02, 1, 0, 1.02, True, 'kapuze', None, (), None, hinten=False, seiten=False, zug=.26); vi(k, KA, spitz(.76, .84), -.035); vi(k, NA, spitz(.66, .77), -.03); [vorhang(k, (-e * .01, 0, .0), .36, .62, e) for e in (1, -1)]
    turm(k, (1.45, 0, -1.75), .56, 2.5, 1.5, 4); sand(k, (0, 0, .98), 3.6, 1.8, SA); [zaun(k, a, b, .42) for a, b in (((-2.05, .1), (-2.05, 1.9)), ((2.05, .1), (2.05, 1.9)), ((-2.05, 1.95), (-.8, 1.95)), ((.8, 1.95), (2.05, 1.95)))]; pferd_(k, (-1.05, .05, 1.0), 1.0, PF4); pferd_(k, (.95, .05, 1.15), -.7, PF3); orden(k, (-.45, .05, 1.25), -1.6, 1.1); trough(k, (1.55, .05, .4), .05, .7, KI2); hayb(k, (-1.65, .05, .35), .2, 1.2); [fahne(k, (e * .62, 0, 2.05), 1.65) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def stand(k, p, ry=0, w=1.1, waren=0):
    """Schwarzmarktstand: dunkles Tuch mit Streifen in Spielerfarbe; Ware: Schmuck, Klingen, Fläschchen und Laternen"""
    with k.at(p, ry):
        [bx(k, BA, (x * w / 2, 0, z), (.06, .92 if z > 0 else 1.12, .06)) for x in (1, -1) for z in (-.3, .34)]; bx(k, KI2, (0, 0, .1), (w - .06, .34, .4)); bx(k, T, (0, .34, .1), (w, .035, .46), ohne=()); n = 5; q = (w + .16) / n
        for i in range(n): c = T if i % 2 == 0 else 0x4d4667; a = -(w + .16) / 2 + q * i; two_(k, [(a, .88, .52), (a + q, .88, .52), (a + q, 1.16, -.38), (a, 1.16, -.38)], c); two_(k, [(a, .88, .52), (a + q / 2, .75, .53), (a + q, .88, .52)], c)
        k.rod(KA, (-w / 2 - .08, .885, .525), (w / 2 + .08, .885, .525), .014, 4); m = 5
        for i in range(m):
            x = -w / 2 + w * (i + .5) / m
            if waren == 0: (lat(k, [(.05, .375), (.02, .42), (.02, .46), (.06, .5), (.065, .56)], GO, 6, (x, 0, .12)) if i % 2 == 0 else (bx(k, WE, (x, .375, .14), (.12, .03, .12)), perle(k, (VG, 0x4f9ac8)[i // 2], (x, .44, .14), .04, 'g' if i == 1 else 'v')))
            elif waren == 1: liegend(k, (x, .39, .02), .28, 1.57)
            else: lat(k, [(.045, 0), (.065, .06), (.02, .13), (.024, .18)], [(VG, 0x6fc7b0, 0xe07a5a, VG, 0xe0b44c)[i]] * 3, 6, (x, .375, .12), cap=KI2)
        ampel(k, (0, .98, .15), .1)
def n47_market_0(k):                                                    # Nachtmarkt unter dunklen Tüchern
    bod(k, 4.4, 4.4, GND, 18); [stand(k, p, r, 1.15, w) for p, r, w in (((-1.25, 0, -1.2), .15, 0), ((.15, 0, -1.4), 0, 1), ((1.5, 0, -1.0), -.35, 2))]; zelt47(k, (-1.45, 0, .85), 1.05, 1.15, .95, .7); feuerstelle(k, (.1, 0, .45), 1.1); truhe(k, (1.3, 0, .35), -.5, 1.1); karren(k, (1.3, 0, 1.35), -.9); fass(k, (.8, 0, -.4)); krat(k, (-.45, 0, -.55)); [orden(k, p, r, 1.1, c, arm=a) for p, r, c, a in (((-.85, 0, -.25), 2.9, 0x37324a, None), ((.4, 0, -.35), 3.0, 0x5a4f78, None), ((-.35, 0, 1.1), .8, 0x37324a, None), ((.6, 0, 1.35), -1.2, 0x5a4f78, 'kiste'))]; [fahne(k, (e * 1.95, 0, 1.95), 1.55) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n47_market_1(k):                                                    # Schattenbörse: offene Halle auf Pfeilern, darüber Kapuzenspeicher, Stände
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, .3), 3.8, 3.4); W, D = 2.5, 1.6
    with k.at((0, .05, -.95)):
        [(stumpf(k, ST, (x * W / 2, 0, z * D / 2), .26, .26, .15, .15, .84), bx(k, KA, (x * W / 2, .78, z * D / 2), (.22, .06, .22), ohne=())) for x in (-1, -.34, .34, 1) for z in (-1, 0, 1)]; bx(k, KA, (0, .84, 0), (W + .2, .07, D + .2), ohne=()); bx(k, KI2, (0, 0, .1), (1.5, .32, .3)); bx(k, T, (0, .32, .1), (1.6, .035, .38), ohne=()); [truhe(k, (x, .355, .1), 0, .7) for x in (-.45, .05)]; lat(k, [(.05, .36), (.02, .41), (.06, .5), (.065, .56)], GO, 6, (.5, 0, .1)); [krat(k, (x, 0, -.5), 1.1) for x in (-.85, -.5, .55, .9)]
        haus(k, (0, .9, 0), W + .15, D + .15, .74, 1, 0, 1.55, True, 'kapuze', None, (-1.0, -.6, .6, 1.0), (.7, -.4, 1.05), stein=0, rauch=True, zug=.45, jet=0)
    turm(k, (1.75, 0, -.35), .46, 2.2, 1.3, 4, tuch=True); stand(k, (-1.55, .05, .85), .8, 1.05, 0); stand(k, (1.45, .05, 1.0), -.8, 1.05, 1); [orden(k, p, r, 1.1, c, arm=a) for p, r, c, a in (((-.75, .06, 1.2), -2.4, 0x37324a, None), ((.3, .06, .45), 3.0, 0x5a4f78, None), ((.65, .06, 1.35), 2.2, 0x37324a, None), ((-.1, .06, 1.75), .3, 0x5a4f78, 'kiste'))]; karren(k, (-1.2, .05, 1.75), 1.3, .95); [fahne(k, (e * 2.02, 0, 1.98), 1.8) for e in (1, -1)]; [laterne(k, (e * .6, .05, 2.0), .62) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def heiltropfen(k, p, s=.16, ry=0):
    """Zeichen der Heiler: heller Tropfen auf dunkler Scheibe"""
    with k.at(p, ry): n = 8; vi(k, KA, [(-math.sin(i / n * TAU) * s * 1.2, math.cos(i / n * TAU) * s * 1.2) for i in range(n)], .0); vi(k, SF2, [(-math.sin(i / n * TAU) * s * 1.02, math.cos(i / n * TAU) * s * 1.02) for i in range(n)], .008); vi(k, HEIL, [(0, -s * .7), (s * .42, -s * .4), (s * .4, 0), (0, s * .8), (-s * .4, 0), (-s * .42, -s * .4)], .016, 'g')
def kraut(k, p, w=1.0, d=.55, C=(0x9a7ad0, 0x6fc7b0)):
    """Beet mit Nachtblumen"""
    with k.at(p): bx(k, KA, (0, 0, 0), (w + .1, .1, d + .1)); bx(k, 0x5a4a44, (0, .02, 0), (w, .09, d)); m = max(2, round(w / .24)); [(k.cone(BU, (x, .11, z), .075, .13, 5), perle(k, C[j], (x, .27, z), .045, 'g')) for j, z in enumerate((-d * .24, d * .24)) for x in (-w / 2 + w * (i + .5) / m for i in range(m))]
def n47_temple_0(k):                                                    # Stilles Lager der Heiler: Rundbau mit Nadeldach, Nachtblumenbeete
    bod(k, 4.4, 4.4, GND, 18); n = 8; r = .95; a = r * math.cos(PI / n)
    with k.at((0, 0, -.85)): lat(k, [(r * 1.05, 0), (r * 1.05, .12), (r, .12), (r, .8)], [ST2, KA, HO], n, ph=PI / n, cap=False); [bx(k, BA, (math.sin((i + .5) / n * TAU) * r, 0, math.cos((i + .5) / n * TAU) * r), (.08, .8, .08), (0, (i + .5) / n * TAU, 0)) for i in range(n)]; [fen(k, (math.sin(i / n * TAU) * a, .26, math.cos(i / n * TAU) * a), .13, .4, i / n * TAU) for i in range(1, n)]; tuer(k, (0, 0, a + .035), .36, .66); nadel(k, (0, .8, 0), vieleck(r * 1.12, n), 1.95, 3, .22)
    heiltropfen(k, (0, 1.02, .3), .16); [kraut(k, (e * 1.45, 0, .95), 1.1, .65) for e in (1, -1)]; zelt47(k, (-1.55, 0, -.95), .95, 1.1, .9, .3); zelt47(k, (1.55, 0, -.95), .95, 1.1, .9, -.3); [schale(k, (e * .62, 0, .45), .95, e > 0) for e in (1, -1)]; orden(k, (.4, 0, 1.2), -1.9, 1.1, 0x6f668c); orden(k, (-.4, 0, 1.35), 1.2, 1.1); [fahne(k, (e * 1.95, 0, 1.95), 1.55) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n47_temple_1(k):                                                    # Haus der stillen Heilung: achteckiger Saal mit hoher Nadel, zwei Kapuzenflügel
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, 1.1), 2.2, 1.9); [haus(k, (e * 1.45, 0, -.8), 1.0, 1.5, .8, 1, 0, 1.15, True, 'kapuze', None, (), None) for e in (1, -1)]; [fen(k, (e * 1.45, .2, -.01), .16, .38) for e in (1, -1)]; n = 8; r = 1.05; a = r * math.cos(PI / n)
    with k.at((0, 0, -.85)):
        lat(k, [(r * 1.12, 0), (r * 1.04, .5), (r, 1.5)], [ST2, ST], n, ph=PI / n, cap=False); [k.beam(KA, (math.sin((i + .5) / n * TAU) * r * 1.12, 0, math.cos((i + .5) / n * TAU) * r * 1.12), (math.sin((i + .5) / n * TAU) * r, 1.5, math.cos((i + .5) / n * TAU) * r), .08, .08, 0) for i in range(n)]; lat(k, [(r, 1.4), (r * 1.1, 1.5), (r * 1.1, 1.58)], [KA, KA], n, ph=PI / n, cap=False)
        [fen(k, (math.sin(i / n * TAU) * (a * 1.01), .82, math.cos(i / n * TAU) * (a * 1.01)), .16, .48, i / n * TAU) for i in range(n) if i]; nadel(k, (0, 1.58, 0), vieleck(r * 1.12, n), 2.5, 4, .16, tw=.7)
    haus(k, (0, 0, -.05), .85, .75, .95, 1, 0, 1.0, True, 'kapuze', 0., (), None, hinten=False, seiten=False, zug=.2, reihen=3)
    [(schale(k, (e * .6, .05, .7), 1.05, e > 0), kraut(k, (e * 1.5, 0, 1.2), 1.05, .7), laterne(k, (e * .6, .05, 1.95), .62), fahne(k, (e * 2.02, 0, 2.02), 1.75)) for e in (1, -1)]
    with k.at((1.0, 0, .55)): k.rod(BA, (0, 0, 0), (0, .62, 0), .025, 5); heiltropfen(k, (0, .74, .03), .16); heiltropfen(k, (0, .74, -.03), .16, PI)
    orden(k, (.35, .06, 1.3), -.5, 1.1, 0x6f668c); orden(k, (-.4, .06, 1.45), 1.2, 1.1); k.mark('spots', (0, 0, 2.0), PI)
def n47_siege_0(k):                                                     # Werkstatt der Nachtgeschütze: Haus, offener Schuppen, Schleuder mit Rauchkugeln
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (.2, 0, .9), 3.4, 2.0); haus(k, (-.98, 0, -1.1), 1.8, 1.5, .84, 2, 0, 1.35, True, 'kapuze', 0., (-.58, .58), (.55, -.4, 1.0), True); [bx(k, BA, (x, 0, z), (.11, 1.25, .11)) for x in (.45, 1.75) for z in (-1.6, -.35)]; satt(k, (1.1, 1.25, -.98), 1.45, 1.25, 1.05, .14, 0, giebel=HO2); [rueckgiebel(k, (e * .728 + 1.1, 1.28, -.98), 1.25, 1.05, e * PI / 2) for e in (1, -1)]; brt(k, (1.1, 0, -1.25), 5, .45, .95, 0, KI, KI2); lg(k, (1.1, 0, -.7), 1.0, .08, 0, HO2)
    with k.at((.55, .05, .95), -.35):                                   # Schleuder
        [k.beam(HO2, (e * .3, .13, -.75), (e * .3, .13, .75), .1, .12, 0) for e in (1, -1)]; [bx(k, KI, (0, .08, z), (.7, .1, .1), ohne=()) for z in (-.6, .1, .6)]; [rad(k, (e * .4, .19, z), .19, 0, 0, HO2, .07, BA) for e in (1, -1) for z in (-.48, .48)]; [(k.beam(BA, (e * .3, .18, .25), (e * .22, .85, .02), .08, .08, 0), k.beam(BA, (e * .3, .18, -.35), (e * .22, .85, .0), .07, .07, 0)) for e in (1, -1)]; k.rod(SI, (-.3, .84, .01), (.3, .84, .01), .035, 6); k.beam(KI, (0, .45, .5), (0, 1.35, -.62), .08, .09, 0); bx(k, ST3, (0, .22, .5), (.32, .3, .26), ohne=()); bx(k, T, (0, .34, .5), (.33, .08, .27), ohne=()); lat(k, [(.05, -.05), (.13, .0), (.14, .05)], HO2, 7, (0, 1.38, -.66), cap=NA); k.ball(0x4d4667, (0, 1.47, -.66), .11, 1); [perle(k, VG, (x, 1.5, -.66 + z), .035, 'g') for x, z in ((.09, .04), (-.07, .07), (0, -.1))]
    for x, y, z in ((1.5, .05, .5), (1.75, .05, .6), (1.6, .05, .78), (1.62, .22, .62)): k.ball(0x4d4667, (x, y + .11, z), .11, 1); perle(k, VG, (x + .03, y + .2, z + .04), .035, 'g')
    krat(k, (-1.75, .05, .3)); orden(k, (-.45, .06, .85), 1.4, 1.1); orden(k, (1.35, .06, 1.35), -2.4, 1.1, 0x5a4f78); schale(k, (-.2, 0, .0), .9, False); tisch(k, (-1.5, .05, 1.2), .8, .3); [fahne(k, (e * 2.02, 0, 2.0), 1.75) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
# ====================================================================== Bauten 2 × 2
def n47_tower_0(k):                                                     # Rabennest: Pfahlturm mit Kapuzenstube
    bod(k, 2.85, 2.85, GND); [k.beam(HO, (x * .6, 0, z * .6), (x * .42, 1.4, z * .42), .11, .11, 0) for x in (1, -1) for z in (1, -1)]
    for r in range(4):
        with k.at((0, 0, 0), r * PI / 2): k.beam(BA, (-.52, .3, .55), (.46, 1.05, .46), .06, .05, 0); k.beam(BA, (.52, .3, .55), (-.46, 1.05, .46), .06, .05, 0); r and fen(k, (0, 1.62, .475), .16, .36)
    bx(k, KA, (0, 1.36, 0), (1.15, .08, 1.15), ohne=()); bretter(k, (0, 1.44, 0), .95, .66, .95); augen(k, (0, 1.72, .5), .62); two_(k, [(-.48, 1.62, .5), (0, 1.56, .56), (.48, 1.62, .5), (0, 1.2, .54)], T); nadel(k, (0, 2.1, 0), recht(1.08, 1.08), 1.75, 3, .16, tw=.45); [k.rod(BA, (x, 0, -.98), (x, 1.4, -.56), .022, 4) for x in (-.13, .13)]; [k.rod(BA, (-.13, .15 + i * .17, -.934 + i * .0525), (.13, .15 + i * .17, -.934 + i * .0525), .016, 4) for i in range(7)]
    schale(k, (.95, 0, .8), .9); orden(k, (-.75, 0, .95), .5, 1.05); fahne(k, (-1.15, 0, -.85), 1.6); [bahn(k, (e * .55, 1.36, 0), .3, .62, e * PI / 2) for e in (1, -1)]; fels(k, (.95, 0, -.85), (.32, .5, .3), 9); rabe(k, (.95, .47, -.82), 1.4, .6); seil(k, (1.0, 0, .1), (.6, 1.4, .1))
def n47_tower_1(k):                                                     # Schattennadel: hoher Wachturm mit Augenkranz
    bod(k, 2.85, 2.85, GND); mauer(k, (0, 0, 0), 1.2, .4, 1.2, ST2, 8, b=.08); n = 8; r = .56; R = .66; a = r * math.cos(PI / n); A = [(i + .5) / n * TAU for i in range(n)]; lat(k, [(R, .4), (r, 2.15), (r * 1.4, 2.4), (r * 1.4, 2.95)], [ST, KA, ST2], n, ph=PI / n, cap=False); [(k.beam(KA, (math.sin(q) * R, .4, math.cos(q) * R), (math.sin(q) * r, 2.15, math.cos(q) * r), .06, .06, 0), k.rod(BA, (math.sin(q) * r * 1.4, 2.4, math.cos(q) * r * 1.4), (math.sin(q) * r * 1.4, 2.95, math.cos(q) * r * 1.4), .035, 4)) for q in A]
    [augen(k, (math.sin(i / 4 * TAU) * (a * 1.4 + .012), 2.68, math.cos(i / 4 * TAU) * (a * 1.4 + .012)), .42, i / 4 * TAU) for i in range(4)]; [vi_(k, i / 8 * TAU, a * 1.4) for i in (1, 3, 5, 7)]; nadel(k, (0, 2.95, 0), vieleck(r * 1.46, n), 2.1, 4, .14, tw=.6); tuer(k, (0, 0, .7), .36, .64)
    for i in range(4): q = i / 4 * TAU; fen(k, (math.sin(q) * (a + .035), 1.45, math.cos(q) * (a + .035)), .14, .42, q); i and bahn(k, (math.sin(q) * (a + .075), 1.22, math.cos(q) * (a + .075)), .26, .7, q)
    [schale(k, (e * .85, 0, .85), .95, e > 0) for e in (1, -1)]; [fahne(k, (e * 1.15, 0, -.95), 1.7) for e in (1, -1)]; orden(k, (-.25, 0, 1.15), .4, 1.1, arm='dolch'); rabe(k, (.5, .4, .48), 1.3, .6)
def vi_(k, q, a): fen(k, (math.sin(q) * (a - .005), 2.5, math.cos(q) * (a - .005)), .14, .34, q)
def n47_arms_0(k):                                                      # Klingenschmiede: Haus, offene Esse, Amboss, Klingenbrett
    bod(k, 2.85, 2.85, GND); haus(k, (-.5, 0, -.5), 1.2, 1.35, .82, 1, 0, 1.25, True, 'kapuze', 0.); [bx(k, BA, (x, 0, .15), (.08, .8, .08)) for x in (.28, 1.28)]; mauer(k, (.78, 0, -.74), 1.0, .8, .14, ST, 6, b=.02, kron=False); satt(k, (.78, .8, -.3), 1.1, .98, .6, .08, 0, .1, 3, giebel=HO2); mauer(k, (.85, 0, -.45), .55, .42, .36, ST2, 6, b=.04); bx(k, EMBER, (.85, .42, -.42), (.42, .05, .28), m='g'); kamin(k, (.85, 1.0, -.52), 1.0, True, .26); k.mark('fire', (.85, .5, -.42)); anvil(k, (.65, 0, .35), .3); lat(k, [(.12, 0), (.14, .22), (.14, .26)], KI, 8, (1.15, 0, .5), cap=0x6f58b8); klingenbrett(k, (-.22, 0, .9), .95, .05, 5); staender(k, (.95, 0, 1.0), -.2, .6, 'sword', 3); orden(k, (.38, 0, .45), 1.6, 1.05, 0x5a4f78); fahne(k, (-1.2, 0, 1.15), 1.5)
def n47_know_0(k):                                                      # Archiv der Geheimnisse: Bücherturm, Lesehalle, Sternkugel
    bod(k, 2.85, 2.85, GND); turm(k, (-.4, 0, -.45), 1.1, 2.3, 1.85, 6, b=.1, tuer_=True, fst=(.34, .72), seiten=range(6)); haus(k, (.8, 0, -.25), .9, 1.0, .78, 1, 0, 1.05, True, 'kapuze', None, (), None); fen(k, (.8, .2, .3), .2, .4)
    with k.at((.75, 0, .75)): lat(k, [(.2, 0), (.12, .1), (.07, .34), (.13, .4)], [ST2, ST, KA], 6, cap=KA); k.ball(0x4a2f8c, (0, .57, 0), .15, 1, .0); [lat(k, [(.2, -.012), (.225, 0), (.2, .012)], SI, 10, (0, .57, 0), cap=False, rx=x, rz=z) for x, z in ((.4, 0), (1.3, .5))]; [perle(k, VG2, (math.sin(b) * .13, .57 + h_, math.cos(b) * .13), .025, 'g') for b, h_ in ((.3, .05), (2.2, -.03), (4.0, .08), (5.2, -.05))]
    with k.at((-1.0, 0, .7), .5): [bx(k, KI2, (e * .3, 0, 0), (.05, .72, .22)) for e in (1, -1)]; bx(k, NA, (0, 0, -.09), (.6, .72, .03)); [bx(k, KI, (0, y, 0), (.6, .035, .22), ohne=()) for y in (.02, .35, .7)]; [bx(k, (T, 0x7b52c4, 0x9a5a4a, WE)[(i + j) % 4], (-.23 + i * .09, y, .0), (.07, .2 + .05 * ((i * 3 + j) % 3) / 2, .15)) for j, y in enumerate((.055, .385)) for i in range(6)]
    orden(k, (.2, 0, .85), .9, 1.1, 0x6f668c); book(k, (1.1, .02, 1.12), .7, -.4, .15, 0x5d3f8a); fahne(k, (1.25, 0, .35), 1.6); laterne(k, (-.35, 0, 1.15), .55); rabe(k, (.8, 1.93, -.3), 1.4, .4)
# ====================================================================== Burg (4 × 4)
def n47_castle_0(k):                                                    # Schattenfestung: geböschte Mauern, vier Nadeltürme verschiedener Höhe, Kapuzentor, hoher Bergfried auf Fels
    bod(k, 5.95, 5.95, GND, 22); S = 2.22
    for r in range(4):
        with k.at((0, 0, 0), r * PI / 2):
            if r: mauer(k, (0, 0, S), 3.6, 1.1, .32, ST, 14, 0, .1, False, False); [fen(k, (x, .4, S + .21), .13, .42) for x in (-1.0, 0, 1.0)]; zinnen(k, (0, 1.1, S), 3.6, 0, 9); r != 2 and [bahn(k, (x, 1.08, S + .165), .24, .62, zeichen=False) for x in (-.5, .5)]
            else: [(mauer(k, (e * 1.32, 0, S), 1.1, 1.1, .32, ST, 6, 0, .1, False, False), zinnen(k, (e * 1.32, 1.1, S), 1.1, 0, 3)) for e in (1, -1)]
    for x, z, h, n in ((1, 1, 1.75, 6), (-1, 1, 1.75, 6), (1, -1, 2.35, 6), (-1, -1, 2.0, 6)): turm(k, (x * S, 0, z * S), .92, h, 1.6, n, 0 if z > 0 else PI, .12, (.62,), seiten=(1, 5))
    with k.at((0, 0, S - .08)):                                         # Torhaus
        haus(k, (0, 0, 0), 1.7, .95, 1.35, 1, 0, 1.55, True, 'kapuze', None, (), None, hinten=False, seiten=False, zug=.3, klingen=True); vi(k, KA, spitz(.98, 1.16), .55); vi(k, NA, spitz(.84, 1.06), .556); [bx(k, HO, (x, 0, .56), (.13, h, .03)) for x, h in ((-.33, .72), (-.18, .84), (0, .96), (.18, .84), (.33, .72))]; [bx(k, SI, (0, y, .575), (.8, .04, .03)) for y in (.22, .56)]; bx(k, KA, (0, 0, .66), (1.1, .05, .22))
    fels(k, (-.7, 0, -1.45), (.65, .75, .5)); fels(k, (.75, 0, -1.5), (.6, .6, .45)); haus(k, (0, .0, -.8), 1.9, 1.6, .9, 3, 0, 1.75, True, 'kapuze', 0., (-.6, .6), (.6, -.45, 1.15), True, stein=2, zug=.5, reihen=5); turm(k, (-1.05, 0, -1.15), .62, 3.5, 1.7, 4, fst=(.4, .75)); schale(k, (.55, 0, .45), 1., False); schale(k, (-.55, 0, .45), 1., False); brunnen(k, (1.2, 0, .75), .85); klingenbrett(k, (-1.25, 0, .6), .85, .5); puppe(k, (-1.2, 0, 1.35), .4); orden(k, (-.4, 0, 1.2), .4, 1.1, arm='dolch'); [orden(k, (e * 1.32, 1.15, S - .06), 0, 1.05) for e in (1, -1)]; [fahne(k, (e * .98, 0, 2.86), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
# ====================================================================== Lager (3 × 2)
def n47_store_0(k):                                                     # Beutelager: Doppelspeicher, offener Schuppen, Truhen und Säcke
    bod(k, 4.35, 2.85, GND, 18); [haus(k, (x, 0, -.4), 1.25, 1.45, .78, s, 0, 1.2, True, 'kapuze', 0.) for x, s in ((-1.2, 1), (.2, 2))]; [bx(k, BA, (x, 0, z), (.08, .85, .08)) for x in (1.12, 2.02) for z in (-.95, .25)]; satt(k, (1.57, .85, -.35), .95, 1.25, .65, .1, 0, .1, 3); [sck(k, (x, 0, z), 1.1, c) for x, z, c in ((1.35, -.6, 0xd2b98a), (1.6, -.55, 0xbfae84), (1.8, -.45, 0xd2b98a))]; [fass(k, (x, 0, z), 1.) for x, z in ((1.78, .1), (1.42, .05))]; truhe(k, (1.0, 0, .85), -.3, 1.2); truhe(k, (1.45, 0, .95), -.2, 1.1, False); krat(k, (-.5, 0, .55), 1.2); krat(k, (-.5, .25, .55), 1.0); karren(k, (-.75, 0, 1.0), 1.9); falltuer(k, (-1.75, 0, .95), .1, .9); orden(k, (.4, 0, .9), -.6, 1.1, arm='kiste'); laterne(k, (.92, 0, .35), .62, False); fahne(k, (-2.0, 0, .5), 1.5); fahne(k, (2.02, 0, 1.15), 1.5)
def n47_wood_0(k):                                                      # Holzlager: Schuppen, Bretter, Sägebock, Baum
    bod(k, 4.35, 2.85, GND, 18); haus(k, (-1.1, 0, -.45), 1.3, 1.3, .78, 1, 0, 1.2, True, 'kapuze', 0., (), (.36, -.35, .95), True); [bx(k, BA, (x, 0, z), (.09, .9, .09)) for x in (.1, 1.95) for z in (-1.0, .05)]; satt(k, (1.02, .9, -.48), 2.0, 1.15, .7, .13, 0, .1, 3); stp(k, (.55, 0, -.55), 4, 4, .85, .085, PI / 2, 0x6a5650, KI); brt(k, (1.5, 0, -.55), 6, .5, .85, PI / 2, KI, KI2); stp(k, (1.55, 0, .85), 2, 4, .95, .085, 0, 0x6a5650, KI); lg(k, (.1, .3, .75), 1.1, .09, .2, 0x6a5650); [k.beam(HO2, (.1 + s * .3 + e * .13, 0, .75), (.1 + s * .3 - e * .1, .42, .75), .05, .05, 0) for s in (1, -1) for e in (1, -1)]
    axe(k, (.62, .0, 1.05), .3, -.2, .5); orden(k, (-.45, 0, .85), 1.4, 1.1); baum(k, (-1.8, 0, .9), .85); laterne(k, (-.25, 0, -.1), .6); fahne(k, (2.0, 0, .35), 1.5)
def n47_stone_0(k):                                                     # Steinbruch: dunkle Bänke, Kran, Karren, Hütte
    bod(k, 4.35, 2.85, 0xa59c90, 18); [k.rock(mix(ST, ST3, k.R()), (x, 0, z), (a, b, c), 14) for x, z, a, b, c in ((-1.45, -.75, .62, .85, .5), (-.75, -.95, .55, 1.05, .42), (-.15, -.85, .45, .7, .4), (-1.85, -.2, .35, .5, .4))]; [bx(k, mix(ST3, KA, k.R(0, .6)), (x, y, z), (.36, .22, .26), (0, k.R(-.1, .1), 0), ohne=()) for x, y, z in ((-.9, 0, .3), (-.5, 0, .35), (-.7, .22, .32), (-1.35, 0, .45), (.2, 0, .95))]
    haus(k, (1.38, 0, -.45), 1.2, 1.2, .76, 1, 0, 1.1, True, 'kapuze', 0.); k.beam(HO, (.25, 0, -.2), (.25, 1.35, -.2), .1, .1, 0); k.beam(BA, (.55, 1.25, -.35), (-.6, 1.6, .2), .08, .08, 0); k.beam(HO, (.25, .75, -.2), (-.1, 1.42, -.03), .06, .06, 0); k.rod(ROPE, (-.55, 1.57, .18), (-.55, .82, .18), .012, 3); bx(k, KA, (-.55, .6, .18), (.3, .22, .24), ohne=()); bx(k, T, (-.55, .598, .18), (.06, .226, .245), ohne=()); karren(k, (.75, 0, .9), 1.2, 1., 'stein'); orden(k, (-.2, 0, .8), -1.5, 1.1); orden(k, (1.5, 0, .75), -.4, 1.1, 0x5a4f78); fahne(k, (2.0, 0, 1.1), 1.5); laterne(k, (.62, 0, .25), .6)
# ====================================================================== Hafen (3 × 4)
def n47_harbor_0(k):                                                    # Schmugglerhafen: Kapuzenhaus, Leuchtnadel, Kai mit Felsen, zwei Stege, schwarzes Boot
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, ST2, (0, -.45, -.25), (4.35, .64, 1.05)); [pl(k, mix(ST, ST3, k.R()), (-1.95 + i * .43, -.1 + .1 * (i % 2), .275), (.32, .12, .02)) for i in range(10)]; bx(k, KA, (0, .13, .24), (4.39, .08, .12), ohne=()); pfl(k, (0, 0, -.25), 4.25, .95, PF, PF2, .45, .205); [steg(k, x, .62, .25, 2.7, (HO, 0x6e5c70), HO2) for x in (-1.55, 1.55)]
    haus(k, (-.6, 0, -1.75), 1.65, 1.5, .84, 2, 0, 1.35, True, 'kapuze', 0., (-.52, .52), (.5, -.4, 1.0), True); turm(k, (1.15, 0, -1.8), .74, 2.5, 1.7, 8, tuer_=True); fels(k, (1.9, 0, -2.45), (.4, .8, .4)); fels(k, (2.0, 0, -1.6), (.25, .5, .35), 9)
    with k.at((-.05, -.08, 1.6)):                                       # schwarzes Boot mit gerefftem Dreieckssegel
        O = [(-1.0, .1), (-.6, .7), (0, 1.), (.55, .8), (1.05, .06)]; V = [(e * .34 * b_ * q, y, z * f) for y, q, f in ((-.14, .7, .92), (.14, 1., 1.)) for z, b_ in O for e in (-1, 1)]; m = len(O); F = []
        for i in range(m - 1): a = i * 2; b = a + 2 * m; F += [(a + 1, a + 3, b + 3, b + 1), (a + 2, a, b, b + 2)]
        k.add(V, F, 0x4a4163, jit=.06); W = V[2 * m:]; k.add([(x * .93, y - .05, z) for x, y, z in W], [(i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) for i in range(m - 1)], KI, jit=.05); [k.rod(T, W[i * 2 + e], W[i * 2 + 2 + e], .026, 4, m='t') for i in range(m - 1) for e in (0, 1)]; k.rod(HO2, (0, 0, .15), (0, 1.25, .1), .028, 5, .7); two_(k, [(0, 1.2, .1), (.03, .3, -.75), (.0, .3, .1)], 0x453d5e); two_(k, [(.0, .82, .1), (.017, .72, -.32), (.024, .54, -.52), (0, .62, .1)], T); krat(k, (0, .1, .45), .75); orden(k, (0, .1, -.42), 0, .9)
    [schale(k, (x, .2, -.02), .9, x > 0) for x in (-1.15, .2)]; [krat(k, (x, .2, z), 1.1) for x, z in ((.42, -.5), (.72, -.45))]; truhe(k, (.55, .2, .0), -.2, 1.); fass(k, (-1.85, .2, -.5)); krat(k, (-1.55, .2, -.5)); orden(k, (-.4, .22, -.3), .4, 1.1); orden(k, (1.55, .28, 1.3), .2, 1.1, arm='kiste'); [fahne(k, (x, .2, -.05), 1.6) for x in (-2.02, 2.02)]; [laterne(k, (e * 1.75, .23, 2.5), .5) for e in (1, -1)]; k.mark('spots', (0, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n47_walls_c(k):                                                     # Pfosten: geböschter dunkler Pfeiler, heller Sims, Farbband, Nadelhelm
    k.ao = .6; k.aos = .5; stumpf(k, ST2, (0, 0, 0), .66, .66, .54, .54, .24); stumpf(k, ST, (0, .24, 0), .52, .52, .44, .44, .72); [k.beam(KA, (x * .25, .24, z * .25), (x * .212, .96, z * .212), .055, .055, 0) for x in (1, -1) for z in (1, -1)]; bx(k, KA, (0, .95, 0), (.58, .07, .58), ohne=()); nadel(k, (0, 1.05, 0), recht(.46, .46), .72, 1, .09, tw=1., grat=.014, spitze=False, kh=.15); k.cone(SI, (0, 1.7, 0), .03, .17, 4)
def n47_walls_a(k):                                                     # Mauerstück: geböschter Stein, heller Sims, spitze Zinnen
    k.ao = .6; k.aos = .35; V = [(x, y, z) for y, q in ((0, .2), (.74, .14)) for x, z in ((0, q), (.75, q), (.75, -q), (0, -q))]; k.add(V, [(0, 1, 5, 4), (2, 3, 7, 6), (4, 5, 6, 7)], ST, jit=.04)
    for e in (1, -1):
        with k.at((.375, 0, 0), 0 if e > 0 else PI): [pl(k, (ST2, ST3)[i % 2], (x, y, .195 - y * .081), (.2, .11, .02)) for i, (x, y) in enumerate(((-.2, .06), (.16, .22), (-.1, .4)))]; vi(k, NA, spitz(.07, .26, .22, .4), .172)
    k.add([(x, y, z) for y in (.74, .81) for x, z in ((0, .175), (.75, .175), (.75, -.175), (0, -.175))], [(0, 1, 5, 4), (2, 3, 7, 6), (4, 5, 6, 7), (3, 2, 1, 0)], KA, jit=.02)
    for x in (.14, .375, .61): bx(k, ST3, (x, .81, 0), (.15, .13, .14)); k.cone(ST3, (x, .94, 0), .105, .15, 4, ph=PI / 4)
def n47_gates(k):                                                       # Stadttor: zwei Nadeltürme, dazwischen ein Torbau als große Kapuze
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 2.0, 0, 0)): stumpf(k, ST, (0, 0, 0), .5, .4, .5, .28, .74); bx(k, KA, (0, .74, 0), (.5, .07, .35), ohne=()); [(bx(k, ST3, (x, .81, 0), (.15, .13, .14)), k.cone(ST3, (x, .94, 0), .105, .15, 4, ph=PI / 4)) for x in (-.12, .12)]
        with k.at((s * 1.24, 0, 0)):
            mauer(k, (0, 0, 0), .8, 1.6, .8, ST, 10, b=.08); [(fen(k, (0, 1.12, z * .42), .13, .34, 0 if z > 0 else PI), bahn(k, (0, 1.02, z * .425), .3, .7, 0 if z > 0 else PI)) for z in (1, -1)]; fen(k, (s * .42, 1.12, 0), .13, .34, s * PI / 2); nadel(k, (0, 1.6, 0), recht(.9, .9), 1.3, 3, .13, tw=.5)
    P = [(-.73, 0), (-.73, .72), (-.44, 1.02), (0, 1.24), (.44, 1.02), (.73, .72), (.73, 0)]; H = 1.5
    for e in (1, -1): V = [(x, y, e * .33) for x, y in P] + [(-.86, 0, e * .33), (-.86, H, e * .33), (.86, H, e * .33), (.86, 0, e * .33)]; F = [(7, 8, 1, 0), (8, 2, 1), (8, 3, 2), (8, 9, 3), (9, 4, 3), (9, 5, 4), (9, 10, 6, 5)]; k.add(V, [f if e < 0 else f[::-1] for f in F], ST, jit=.02); [k.beam(KA, (*a, e * .345), (*b, e * .345), .06, .05, 0) for a, b in zip(P[1:], P[2:-1])]
    k.add([(x, y, .33) for x, y in P] + [(x, y, -.33) for x, y in P], [(i, i + 1, len(P) + i + 1, len(P) + i)[::-1] for i in range(len(P) - 1)], ST2, jit=.03); satt(k, (0, H, 0), .66, 1.6, 1.15, .02, PI / 2, .16, 3, None); bx(k, KA, (0, H - .03, 0), (1.66, .06, .72), ohne=())
    for e in (1, -1):
        with k.at((0, H + .03, e * .332), 0 if e > 0 else PI): vi(k, NA, [(-.62, .03), (.62, .03), (0, .94)], .012); augen(k, (0, .32, .022), .8); [two_(k, [(0, .02, .05), (s * .4, .02, .05), (s * .78, .02, .04), (s * .42, -.2, .06), (0, -.27, .06)], T) for s in (1, -1)]
    with k.part('door', (0, 0, 0)): Y = lambda x: (1.24 - abs(x) * .5 if abs(x) < .44 else 1.02 - (abs(x) - .44) * 1.03) - .1; [bx(k, mix(HO, KI2, k.R()), (-.63 + i * .18, .04, 0), (.165, Y(-.63 + i * .18) - .02, .08), ohne=()) for i in range(8)]; [bx(k, SI, (0, y, 0), (1.38, .06, .11), ohne=()) for y in (.22, .66)]; [bx(k, T, (x, .34, 0), (.36, .25, .12), ohne=()) for x in (-.36, .36)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_47|fhome_47_\d(_[bc])?|uniq_47|n47_\w+)$', n)}
