# Volk 45 Pestärzte (Zyklus Sage und Technik): schmales Fachwerk mit hellgrauem Putz und fast schwarzen Balken, steile, unten ausschwingende Schieferdächer in Dunkelgrün, geknickte Hexenhut-Türme.
# Eigenes Zeichen der Häuser: der Maskengiebel, zwei runde grün leuchtende Fenster als Augen und darunter ein lederbrauner Schnabel als Vordach. Räucherschalen an den Türen, Kräuterbündel unter der Traufe,
# Kräuterbeete, Destillierkolben, Flaschenregale, gelbe Seuchenflaggen. Geheimnisvoll und etwas skurril, nie eklig. Spielerfarbe in einer Schieferlage, Türen, Behängen und Fahnen.
# Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Volksbau Siechenhaus, alle Bauten, Mauern, Tor.
from imm import *
from nations import dg, ziel0, lat as lat_
from mathutils import Matrix
from schlank import kiste, schlauch, perle, stange
from volk_pestaerzte import maske_zeichen, ratte
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
PU, PU2 = 0xd3d6cb, 0xb4b9ad                                            # Putz hellgrau, Schatten
BA, BA2 = 0x3d333a, 0x57494c                                            # Balken
SF, SF2, SF3 = 0x3f5f4d, 0x304a3d, 0x54775f                             # Schiefer dunkelgrün
ST, ST2, ST3 = 0x969a92, 0x7a7e78, 0xb3b6aa                             # Bruchstein
HO, HO2 = 0x84664a, 0x5f4835                                            # Holz
LE, LE2 = 0x9a6540, 0x77492e                                            # Schnabelleder (gebeizte Schindeln)
KU, EI = 0xbd7c48, 0x53585e                                             # Kupfer, Eisen
GND, GAR = 0x858c60, 0x6a5c44                                           # Boden, Beeterde
GELB, VIO, MOOS, KRA, SALB, WE = 0xe6c23c, 0x8a68b0, 0x6f8f4a, 0x587a40, 0x9fb38a, 0xf2eddc
SUD, SUD2, DU = 0x7fdc58, 0xc8f08a, 0x241f24
def lat(k, P, C, *a, **kw): lat_(k, P, (C + C[-1:] * len(P))[:len(P) - 1] if isinstance(C, list) else C, *a, **kw)
def vi(k, c, P, z=0., m=None): k.add([(x, y, z) for x, y in P], [tuple(range(len(P)))], c, m or mt(c), jit=.01)      # Umriss gegen den Uhrzeigersinn, Blick +z
def two_(k, V, c, m=None): n = tuple(range(len(V))); k.add(V, [n, n[::-1]], c, m or mt(c), jit=.02)
def kreis(r, n=10, x=0., y=0.): return [(x - math.sin(i / n * TAU) * r, y + math.cos(i / n * TAU) * r) for i in range(n)]
def rundP(w, h, n=6): r = w / 2; return [(-r, 0), (r, 0)] + [(math.cos(i / n * PI) * r, h - r + math.sin(i / n * PI) * r) for i in range(n + 1)]
# ====================================================================== Dächer
G_ = lambda t: .68 * t + .32 * t * t                                    # Schwung: an der Traufe flach, oben steil
def satt(k, p, w, d, h, over=.17, ry=0, eo=.12, reihen=4, band=1, tw=.25, giebel=PU, bretter=True):
    """Satteldach mit Schwung, First entlang x; p = Mitte auf Mauerkrone, band = Schieferlage in Spielerfarbe (None = keine)"""
    D = d / 2 + over; g0 = G_(over / D); Y = lambda t: h * (G_(t) - g0) / (1 - g0); W = w + 2 * eo; R = [i / reihen for i in range(reihen + 1)]
    with k.at(p, ry), k.at((0, .03, 0)):
        for s in (1, -1):
            q = lambda u, t, o=0.: (s * (-W / 2 + W * u), Y(t) + o, s * D * (1 - t))
            for j in range(reihen):
                a, b = R[j], R[j + 1]; own = j == band; n = max(1, round(W / tw)); o = .5 if j % 2 else 0; E = [0.] + [(i + 1 - o) / n for i in range(n - (0 if o else 1))] + [1.]
                for u, v in zip(E, E[1:]): c = T if own else mix(SF, SF2 if (j + round(u * 7)) % 3 else SF3, k.R(.1, .75)); k.add([q(u, a, .045), q(v, a, .045), q(v, b, .012), q(u, b, .012)], [(0, 1, 2, 3)], c, mt(c), jit=.05)
                k.add([q(0, a, .0), q(1, a, .0), q(1, a, .045), q(0, a, .045)], [(0, 1, 2, 3)], T if own else SF2, 't' if own else 'v', jit=0); k.add([q(0, a, -.02), q(1, a, -.02), q(1, b, -.02), q(0, b, -.02)], [(3, 2, 1, 0)], mix(BA, HO2, .4), jit=0)
            if bretter:
                for e in (1, -1): [k.beam(BA, (e * W / 2, Y(a) - .01, s * D * (1 - a)), (e * W / 2, Y(b) + .0, s * D * (1 - b)), .05, .09, 0) for a, b in ((0, .5), (.5, 1))]
        k.rod(SF2, (-W / 2 - .03, h + .04, 0), (W / 2 + .03, h + .04, 0), .05, 5)
        if giebel:
            tw_ = over / D; P = [(d / 2, -.03)] + [(D * (1 - t), Y(t) - .015) for t in (tw_ + (1 - tw_) * i / 3 for i in range(1, 3))] + [(0, h - .015)]; P = P + [(-x, y) for x, y in P[-2::-1]]
            for e in (1, -1):
                with k.at((e * w / 2, 0, 0), e * PI / 2): vi(k, giebel, P)
def zelt(k, p, O, h, reihen=4, band=1, knick=(0, 0), tw=.3, spitze=KU, dreh=0.):
    """Geschwungenes Zeltdach über dem Umriss O [(x, z), …] (gegen den Uhrzeigersinn von oben), Spitze um knick versetzt: krumm wie ein alter Hut"""
    n = len(O); f = lambda i, t, o=0.: (O[i % n][0] * (1 - t) + knick[0] * t ** 3, h * G_(t) + o, O[i % n][1] * (1 - t) + knick[1] * t ** 3); R = [i / reihen for i in range(reihen + 1)]; R[-1] = .985
    with k.at(p, dreh):
        for i in range(n):
            L = math.dist(O[i], O[(i + 1) % n])
            for j in range(reihen):
                a, b = R[j], R[j + 1]; own = j == band; m = max(1, round(L * (1 - a) / tw)); A, B, C, D_ = (V3(f(i, a, .03)), V3(f(i + 1, a, .03)), V3(f(i + 1, b)), V3(f(i, b)))
                for q in range(m): u, v = q / m, (q + 1) / m; c = T if own else mix(SF, SF2 if (j + q + i) % 3 else SF3, k.R(.1, .75)); k.add([A.lerp(B, u), A.lerp(B, v), D_.lerp(C, v), D_.lerp(C, u)], [(0, 1, 2, 3)], c, mt(c), jit=.05)
                k.add([f(i, a, -.005), f(i + 1, a, -.005), B, A], [(0, 1, 2, 3)], T if own else SF2, 't' if own else 'v', jit=0)
        k.add([f(i, 0, -.01) for i in range(n)], [tuple(range(n))[::-1]], mix(BA, HO2, .4), jit=0); x, y, z = f(0, 1.)
        if spitze: k.rod(EI, (x, y - .05, z), (x, y + .2, z), .014, 4); perle(k, spitze, (x, y + .08, z), .05); return x, y, z
def recht(w, d): return [(-w / 2, d / 2), (w / 2, d / 2), (w / 2, -d / 2), (-w / 2, -d / 2)]
def vieleck(r, n=8): return [(math.sin((i + .5) / n * TAU) * r, math.cos((i + .5) / n * TAU) * r) for i in range(n)]
# ====================================================================== Wände, Fenster, Türen
def bruch(k, p, w, h, d, c=ST, n=None, ry=0):
    """Bruchsteinmauer: Block mit einzelnen vorstehenden Steinen an allen Seiten"""
    with k.at(p, ry):
        bx(k, c, (0, 0, 0), (w, h, d), ohne=(0,)); n = n if n is not None else int((w + d) * h * 5)
        for i in range(n):
            s = (0, PI / 2, PI, -PI / 2)[i % 4]; L, o = (w, d / 2) if i % 2 == 0 else (d, w / 2); a, b = k.R(.14, .26), k.R(.08, .14); b = min(b, h * .7)
            if L < a + .06: continue
            with k.at((0, 0, 0), s): pl(k, mix(ST2, ST3, k.R()), (k.R(-.5, .5) * (L - a), k.R(.01, max(.02, h - b - .01)), o), (a, b, .025))
def fach(k, p, w, h, d, n=3, ry=0, sock=.14, c=PU, kreuz=True):
    """Fachwerkwand: Sockel, Putz, schmale dunkle Balken auf allen vier Seiten"""
    with k.at(p, ry):
        sock and bruch(k, (0, 0, 0), w + .07, sock, d + .07, ST2, int((w + d) * 2.5)); bx(k, c, (0, sock, 0), (w, h - sock, d)); H = h - sock
        for r, L, o in ((0, w, d / 2), (PI, w, d / 2), (PI / 2, d, w / 2), (-PI / 2, d, w / 2)):
            m = n if L == w else max(1, round(n * d / w))
            with k.at((0, sock, 0), r), k.at((0, 0, o)):
                [pl(k, BA, (0, y, 0), (L + .05, .06, .03)) for y in (0, H - .06)]; [pl(k, BA, (-L / 2 + L * i / m, 0, 0), (.06, H, .03)) for i in range(m + 1)]; q = L / m
                if kreuz: [dg(k, BA2, (e * (L / 2 - .02), .05), (e * (L / 2 - q + .04), H - .06), .045, .022) for e in ((1, -1) if m > 1 else (1,))]
def auge(k, p, r=.13, ry=0, c=SUD2, rahm=BA):
    """Rundes, grün schimmerndes Fenster mit Sprossen"""
    with k.at(p, ry): vi(k, rahm, kreis(r * 1.3, 10), .02); vi(k, KU, kreis(r * 1.12, 10), .03); vi(k, c, kreis(r, 10), .038, 'g'); qd(k, rahm, (0, -r, .044), (r * .16, r * 2)); qd(k, rahm, (0, -r * .08, .044), (r * 2, r * .16))
def fen(k, p, w=.17, h=.27, ry=0, laden=True, kiste_=False):
    """Schmales Fenster mit Schieferdächlein und Läden in Spielerfarbe"""
    with k.at(p, ry):
        pl(k, BA, (0, -.035, 0), (w + .07, h + .07, .03)); qd(k, GLOW, (0, 0, .034), (w, h), 'g'); qd(k, BA, (0, 0, .038), (.016, h)); qd(k, BA, (0, h * .5, .038), (w, .016)); laden and [pl(k, T, (e * (w * .5 + .085), -.02, 0), (.075, h + .04, .028)) for e in (1, -1)]
        if kiste_: pl(k, HO2, (0, -.12, .02), (w + .14, .075, .09)); [k.cone(c, (x, -.05, .075), .035, .09, 5) for x, c in ((-.08, KRA), (0, VIO), (.08, MOOS))]
def tuer(k, p, w=.32, h=.56, ry=0, c=T):
    """Rundbogentür in Spielerfarbe mit Durchreiche und Messingklinke"""
    with k.at(p, ry): vi(k, ST3, rundP(w + .13, h + .07), .02); vi(k, BA, rundP(w + .03, h + .02), .028); vi(k, c, rundP(w, h), .036); [qd(k, BA2, (x * w, 0, .04), (.012, h * .82)) for x in (-.2, .2)]; qd(k, DU, (0, h * .56, .042), (w * .36, .07)); perle(k, KU, (w * .32, h * .42, .05), .018); bx(k, ST3, (0, 0, .08), (w + .18, .05, .17))
def schnabel(k, p, w=.34, h=.34, l=.55, ry=0, senk=.24):
    """Lederbrauner Schnabel über der Tür: Vordach und Nase des Maskengiebels; p = Mitte unten am Ansatz"""
    with k.at(p, ry):
        A = [(-w / 2, 0, 0), (w / 2, 0, 0), (w * .36, h * .62, 0), (0, h, 0), (-w * .36, h * .62, 0)]; B = [(x * .62, y * .62 - senk * .12, l * .5) for x, y, _ in A]; C = [(x * .3, y * .3 - senk * .45, l * .8) for x, y, _ in A]; n = 5
        for P, Q, c in ((A, B, LE), (B, C, tint(LE, .92))): k.add(P + Q, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c, jit=.06)
        k.add(C + [(0, -senk, l)], [(i, (i + 1) % n, n) for i in range(n)], LE2, jit=.03); [k.rod(KU, (e * w * .4, h * .62, .015), (0, h * 1.02, .015), .018, 4) for e in (1, -1)]
def maske(k, p, w, h, ry=0, gross=1.):
    """Maskengiebel: Augenfenster und Schnabel; p = Mitte unten im Giebel, w × h = Giebelmaß"""
    r = min(.17, w * .105) * gross
    with k.at(p, ry): [auge(k, (e * w * .165, h * .3, 0), r) for e in (1, -1)]; schnabel(k, (0, h * .0 - .06, .02), w * .26 * gross, h * .3 + .08, min(.62, w * .38) * gross, 0, .22 * gross); pl(k, BA, (0, h * .52, 0), (w * .4, .05, .03)); pl(k, BA, (0, h * .52, 0), (.05, h * .36, .03))
def giebelfach(k, p, w, h, ry=0):
    """Schlichter Giebel: Riegel, Ständer, kleines Rundfenster"""
    with k.at(p, ry): pl(k, BA, (0, -.02, 0), (w * .98, .055, .03)); auge(k, (0, h * .3, 0), min(.1, w * .08), 0, GLOW); pl(k, BA, (0, h * .52, 0), (w * .38, .045, .03)); pl(k, BA, (0, h * .52, 0), (.045, h * .34, .03)); [dg(k, BA2, (e * w * .4, .04), (e * w * .2, h * .44), .045, .022) for e in (1, -1)]
def kamin(k, p, h=.6, c=ST2, rauch=False, w=.19):
    """Krummer Schornstein mit zwei tönernen Röhren"""
    x, y, z = p; k.beam(c, (x, y - .15, z), (x + .02, y + h * .62, z), w, w, 0); k.beam(tint(c, .92), (x + .02, y + h * .6, z), (x - .03, y + h, z), w * .92, w * .92, 0); bx(k, ST3, (x - .03, y + h - .01, z), (w * 1.2, .05, w * 1.2), ohne=()); [lat(k, [(.035, 0), (.045, .1)], 0xa0654a, 6, (x - .03 + e * .045, y + h + .04, z), cap=DU) for e in (1, -1)]; rauch and k.mark('smoke', (x - .03, y + h + .2, z))
def haus(k, p, w=1.2, d=1.2, h=.68, st=1, ry=0, dach=.85, giebel=True, art='maske', tx=0., f=(), kam=None, jet=.07, n=3, rauch=False, hinten=True, seiten=True, laden=True, band=1, sock=.14, kiste_=False, over=.17):
    """Fachwerkhaus: st Geschosse, jedes um jet weiter vorkragend; giebel = Giebel nach vorn, art maske | fach (Giebelschmuck), tx = Türlage (None = keine), f = Fenster vorn je Geschoss, kam = Schornstein (x, z, Höhe über Traufe)"""
    with k.at(p, ry):
        y = 0; W, D = w, d
        for i in range(st):
            fach(k, (0, y, 0), W, h, D, n, 0, sock if i == 0 else 0); F = f if i else [x for x in f if tx is None or abs(x - tx) > .3]; q = y + (h * .4 if i == 0 else h * .27)
            [fen(k, (x, q, D / 2), .16, h * .38, 0, laden and i == st - 1, kiste_ and i == st - 1) for x in F]
            if hinten: m = max(1, round(W / .62)); [fen(k, (-W / 2 + W * (j + .5) / m, q, -D / 2), .16, h * .38, PI, False) for j in range(m)]
            if seiten: m = max(1, round(D / .75)); [fen(k, (e * W / 2, q, -D / 2 + D * (j + .5) / m), .16, h * .38, e * PI / 2, False) for e in (1, -1) for j in range(m)]
            if i == 0 and tx is not None: tuer(k, (tx, 0, D / 2 + .035), .3, min(.54, h * .8))
            y += h
            if i < st - 1: W += 2 * jet; D += 2 * jet; bx(k, BA, (0, y - .05, 0), (W + .02, .06, D + .02), ohne=()); [k.beam(BA2, (e * (W / 2 - jet - .06), y - .2, D / 2 - jet), (e * (W / 2 - jet - .06), y - .04, D / 2), .05, .05, 0) for e in (1, -1)]
        if giebel:
            satt(k, (0, y, 0), D, W, dach, over, PI / 2, band=band)
            with k.at((0, y + .03, D / 2)): (maske if art == 'maske' else giebelfach)(k, (0, 0, .002), W, dach)
            with k.at((0, y + .03, -D / 2), PI): giebelfach(k, (0, 0, .002), W, dach)
        else:
            satt(k, (0, y, 0), W, D, dach, over, 0, band=band); [giebelfach(k, (e * (W / 2 + .002), y + .03, 0), D, dach, e * PI / 2) for e in (1, -1)]
        if kam: x, z, q = kam; kamin(k, (x, y + .2, z), q, ST2, rauch)
        return y
def turm(k, p, w=.8, h=1.9, hut=1.2, ry=0, knick=(.12, .05), augen=True, st=2, tuer_=False, stein=.7, uhr=False, over=.17):
    """Schmaler Turm: unten Bruchstein, oben Fachwerk mit Augenfenstern, darauf der geknickte Hut"""
    with k.at(p, ry):
        bruch(k, (0, 0, 0), w * .92, stein, w * .92, ST, int(w * 22)); H = (h - stein) / st
        for i in range(st): W = w + .05 * i * 2; bx(k, BA, (0, stein + H * i - .04, 0), (W + .05, .06, W + .05), ohne=()); fach(k, (0, stein + H * i, 0), W, H, W, 2 if w > .6 else 1, 0, 0, PU, i == 0)
        for r in range(4):
            with k.at((0, 0, 0), r * PI / 2):
                if augen: [auge(k, (e * W * .23, h - H * .48, W / 2), W * .125) for e in (1, -1)]; r == 0 and schnabel(k, (0, h - H * .82, W / 2 + .02), W * .26, H * .42, W * .5, 0, .14)
                if st > 1: qd(k, GLOW, (0, stein + H * .3, w / 2 + .032), (w * .14, H * .42), 'g'); pl(k, BA, (0, stein + H * .25, w / 2), (w * .22, H * .52, .03)); qd(k, GLOW, (0, stein + H * .31, w / 2 + .034), (w * .13, H * .4), 'g')
        tuer_ and tuer(k, (0, 0, w * .46 + .02), .28, .5); return zelt(k, (0, h, 0), recht(W + 2 * over, W + 2 * over), hut, 5, 1, knick)
# ====================================================================== Beiwerk
def raeucher(k, p, s=1., rauch=True):
    """Räucherschale auf Dreibein, darin glimmende Kräuter"""
    with k.at(p, 0, s): [k.rod(EI, (math.sin(a) * .15, 0, math.cos(a) * .15), (math.sin(a) * .07, .36, math.cos(a) * .07), .014, 4) for a in (0, 2.1, 4.2)]; lat(k, [(.05, .3), (.13, .36), (.15, .43)], [EI, KU], 8, cap=0x3a2c26); k.ball(EMBER, (0, .43, 0), (.08, .035, .08), 0, .1, m='g'); [k.cone(c, (math.sin(a) * .06, .43, math.cos(a) * .06), .03, .08, 4) for a, c in ((1, KRA), (3.4, VIO))]; rauch and k.mark('smoke', (0, .62 * s, 0))
def ampel(k, p, s=1.):
    """Hängendes Räuchergefäß, p = Aufhängung"""
    x, y, z = p; k.rod(EI, p, (x, y - .16 * s, z), .007, 3); lat(k, [(.02, -.32), (.06, -.27), (.055, -.22), (.02, -.16)], [KU, EMBER, KU], 6, p, s=s, m=None, cap=False)
def traufkraut(k, a, b, n=5, l=.17):
    """Leine mit Kräuterbündeln zwischen a und b"""
    A, B = V3(a), V3(b); k.rod(ROPE, a, b, .008, 3); C = (KRA, VIO, SALB, MOOS, GELB)
    for i in range(n): q = A.lerp(B, (i + .5) / n); c = C[i % 5]; k.cone(c, (q.x, q.y + .01, q.z), .045, -l * (.85 + .15 * (i % 2)), 5); perle(k, tint(c, 1.2) if i % 2 else (VIO, GELB, WE)[i % 3], (q.x, q.y - l * .85, q.z), .035)
def beet_(k, p, w, d, ry=0, C=(VIO, KRA, GELB), reihen=3, rand=ST3):
    """Kräuterbeet mit Steineinfassung, je Reihe eine Pflanze: Lavendel, Salbei, Ringelblume"""
    with k.at(p, ry):
        bx(k, rand, (0, 0, 0), (w + .1, .1, d + .1)); bx(k, GAR, (0, .02, 0), (w, .085, d), ohne=(0, 2, 3, 4, 5)); m = max(2, round(w / .2))
        for j in range(reihen):
            c = C[j % len(C)]; z = -d / 2 + d * (j + .5) / reihen
            for i in range(m): x = -w / 2 + w * (i + .5) / m; k.cone(KRA if c != KRA else MOOS, (x, .1, z), min(.075, d / reihen * .4), .1 + .03 * (i % 2), 5); c != KRA and perle(k, c, (x, .22 + .03 * (i % 2), z), .04)
def garten(k, p, w, d, ry=0): beet_(k, p, w, d, ry)
def flasche(k, p, s=1., c=SUD, art=0): lat(k, [(.05, 0), (.075, .06), (.06, .12), (.02, .16), (.022, .22)] if art == 0 else [(.045, 0), (.045, .14), (.02, .18), (.024, .24)], [c, tint(c, 1.15), c, c], 6, p, s=s, cap=HO2, m=None)
def glas_(k, p, s=1., c=SUD): lat(k, [(.05, 0), (.08, .07), (.06, .13), (.022, .17), (.022, .24)], [c, SUD2 if c == SUD else tint(c, 1.15), c, c], 7, p, s=s, cap=False, m='g'); x, y, z = p; bx(k, HO2, (x, y + .235 * s, z), (.035 * s, .03 * s, .035 * s), ohne=())
def regal(k, p, w=.8, h=.7, ry=0, reihen=2):
    """Offenes Regal voller Arzneiflaschen"""
    with k.at(p, ry):
        [bx(k, HO2, (e * w / 2, 0, 0), (.05, h, .2)) for e in (1, -1)]; bx(k, tint(HO2, .75), (0, 0, -.09), (w, h, .02)); C = (SUD, VIO, GELB, 0x4f9aa8, WE, 0xc0604a)
        for j in range(reihen + 1): bx(k, HO, (0, h * j / reihen * .97, 0), (w, .03, .2), ohne=()); m = max(3, round(w / .15)); j < reihen and [flasche(k, (-w / 2 + w * (i + .5) / m, h * j / reihen * .97 + .03, .01), min(1., h / reihen / .3), C[(i * 2 + j) % 6], (i + j) % 2) for i in range(m)]
def destille(k, p, s=1., ry=0):
    """Destillierkolben: Kupferkessel auf Glut, geschwungener Helm, Rohr zur grünen Flasche"""
    with k.at(p, ry, s): [bx(k, ST2, (math.sin(a) * .15, 0, math.cos(a) * .15), (.1, .12, .1), (0, a, 0)) for a in (0, 1.57, 3.14, 4.71)]; bx(k, EMBER, (0, .02, 0), (.18, .05, .18), m='g'); lat(k, [(.13, .12), (.2, .2), (.19, .36), (.07, .46), (.07, .52), (.11, .6), (.05, .69)], [KU, KU, tint(KU, 1.15), KU, KU, tint(KU, 1.15)], 9, cap=KU); schlauch(k, KU, [(.02, .66, 0), (.2, .7, 0), (.36, .5, 0), (.42, .3, 0)], [.045, .03, .02, .014], 5); glas_(k, (.42, .06, 0), 1.05); bx(k, HO2, (.42, 0, 0), (.2, .06, .2))
def kessel_(k, p, s=1.):
    with k.at(p, 0, s): [bx(k, BARK, (math.sin(a) * .13, 0, math.cos(a) * .13), (.07, .06, .24), (0, a, 0)) for a in (0, 2.1, 4.2)]; bx(k, EMBER, (0, .03, 0), (.16, .05, .16), m='g'); lat(k, [(.1, .12), (.22, .22), (.2, .36), (.23, .4)], EI, 9, cap=False); k.add([(math.sin(i / 9 * TAU) * .2, .37, math.cos(i / 9 * TAU) * .2) for i in range(9)], [tuple(range(9))], SUD, 'g', jit=0); [perle(k, SUD2, (x, .385, z), r, 'g') for x, z, r in ((.06, .05, .035), (-.07, -.02, .045), (.02, -.09, .025))]; k.mark('smoke', (0, .55, 0))
def fahne(k, p, h=1.6, w=.6, l=.42, ry=0, c=T):
    """Mast mit Fahne in Spielerfarbe und Maskenzeichen, gelber Zackensaum"""
    x, y, z = p; ry = PI if not ry and x > .95 else ry; k.rod(HO2, p, (x, y + h, z), .026, 6, .7); perle(k, KU, (x, y + h + .03, z), .045)
    with k.at((x, y + h - l - .05, z), ry):
        X = [(0, 0), (w * .3, .03), (w * .65, -.02), (w, .01)]
        for a, b in zip(X, X[1:]): two_(k, [(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], l, b[1]), (a[0], l, a[1])], c)
        for i in range(3): two_(k, [(w, l * i / 3, .01), (w * 1.16, l * (i + .5) / 3, .02), (w, l * (i + 1) / 3, .01)], GELB if c == T else c)
        if c == T:
            for e in (1, -1):
                with k.at((w * .5, l * .5, .004 + e * .046), 0 if e > 0 else PI): maske_zeichen(k, w * .62, 0, WE, SUD, e)
def gelbflagge(k, p, h=1.0): fahne(k, p, h, .4, .28, 0, GELB)
def behang(k, p, w=.3, h=.7, ry=0):
    """Hängende Bahn mit Maskenzeichen"""
    with k.at(p, ry): k.rod(KU, (-w / 2 - .04, 0, .03), (w / 2 + .04, 0, .03), .015, 4); two_(k, [(-w / 2, 0, .03), (-w / 2, -h, .04), (0, -h * 1.14, .042), (w / 2, -h, .04), (w / 2, 0, .03)], T); k.st.append(k.st[-1] @ Matrix.Translation((-.01, -h * .45, .046))); maske_zeichen(k, w * .8); k.st.pop()
def schild_(k, p, ry=0, s=1., c=T):
    """Ausleger mit rundem Schild (Maskenzeichen), ragt nach +z aus der Wand"""
    with k.at(p, ry, s):
        k.rod(EI, (0, 0, 0), (0, .02, .42), .014, 4); k.rod(EI, (0, -.16, 0), (0, .0, .2), .01, 3)
        for e in (1, -1):
            with k.at((e * .015, -.2, .26), e * PI / 2): vi(k, KU, kreis(.165, 10), 0); vi(k, c, kreis(.145, 10), .006); maske_zeichen(k, .24, .01)
def doktor(k, p, ry=0, s=1., c=SF2, hut=None, pel=T, korb_=False):
    """Zierfigur: Pestarzt mit Hut und Schnabel"""
    SW = 0x37343d; c = SW if c == SF2 else c
    with k.at(p, ry, s): lat(k, [(.105, 0), (.075, .2), (.06, .33)], c, 7, m=mt(c)); lat(k, [(.115, .25), (.05, .36)], pel, 7, m=mt(pel), cap=False); k.ball(SW, (0, .41, 0), .055, 0); k.cone(LE, (0, .415, .035), .034, .16, 5, (PI / 2 + .4, 0, 0)); lat(k, [(.125, .445), (.062, .455), (.06, .475), (.052, .53)], [hut or SW, T, hut or SW], 9, cap=hut or SW, m=None); [perle(k, SUD, (e * .025, .425, .05), .013, 'g') for e in (1, -1)]; korb_ and korb(k, (.11, .1, .08), .5, VIO)
def krat(k, p, s=1.): crt(k, p, .26 * s, k.R(0, 1), KRA)
def fass(k, p, s=.9): bar(k, p, s, HO, T)
def tisch(k, p, w=.7, ry=0):
    """Arbeitstisch mit Flaschen und Buch"""
    with k.at(p, ry): bx(k, HO, (0, .28, 0), (w, .04, .34), ohne=()); [bx(k, HO2, (x * (w / 2 - .05), 0, z * .12), (.05, .28, .05)) for x in (1, -1) for z in (1, -1)]; glas_(k, (-w * .3, .32, .02), .8); flasche(k, (-w * .08, .32, -.05), .8, VIO, 1); book(k, (w * .24, .32, .02), .5, .2, .1, 0x5d3f6a)
def trocken(k, p, w=.9, ry=0, h=.62):
    """Trockengestell mit Kräuterbündeln"""
    with k.at(p, ry): [bx(k, HO2, (e * w / 2, 0, 0), (.05, h, .05)) for e in (1, -1)]; [bx(k, HO2, (e * w / 2, 0, 0), (.05, .05, .3)) for e in (1, -1)]; bx(k, HO, (0, h - .03, 0), (w + .12, .04, .05), ohne=()); traufkraut(k, (-w / 2 + .04, h - .06, 0), (w / 2 - .04, h - .06, 0), max(3, round(w / .16)), .2)
def zaun(k, a, b, h=.34):
    """Krummer dunkler Lattenzaun"""
    A, B = V3((a[0], 0, a[1])), V3((b[0], 0, b[1])); L = (B - A).length; n = max(2, round(L / .16)); u = V3((0, 1, 0)); [k.beam(BA2 if i % 3 else BA, tuple(A.lerp(B, i / n)), tuple(A.lerp(B, i / n) + u * h * (.85 + .15 * ((i * 7) % 5) / 4) + V3((k.R(-.02, .02), 0, k.R(-.02, .02)))), .05, .03, 0) for i in range(n + 1)]; [k.rod(BA2, tuple(A + u * h * y), tuple(B + u * h * y), .014, 4) for y in (.35, .7)]
def zeltbau(k, p, w=1., d=1., h=.8, ry=0, C=(T, WE)):
    """Krankenzelt: gestreifte Leinwand, offener Eingang, Laterne"""
    with k.at(p, ry):
        n = 4
        for s in (1, -1):
            for i in range(n): c = C[i % 2]; z0, z1 = -d / 2 + d * i / n, -d / 2 + d * (i + 1) / n; two_(k, [(s * w / 2, .0, z0), (s * w / 2, .0, z1), (s * w * .4, h * .42, z1), (s * w * .4, h * .42, z0)], c); two_(k, [(s * w * .43, h * .4, z0), (s * w * .43, h * .4, z1), (0, h, z1), (0, h, z0)], c)
        two_(k, [(-w / 2, 0, -d / 2 + .01), (w / 2, 0, -d / 2 + .01), (w * .4, h * .42, -d / 2 + .01), (0, h, -d / 2 + .01), (-w * .4, h * .42, -d / 2 + .01)], C[1])
        for s in (1, -1): two_(k, [(s * w / 2, 0, d / 2 - .01), (s * w * .2, 0, d / 2 + .02), (0, h * .96, d / 2), (s * w * .4, h * .42, d / 2 - .01)], C[1]); k.rod(HO2, (0, 0, s * (d / 2 + .01) if s < 0 else d / 2 - .02), (0, h + .12, s * d / 2), .02, 5)
        vi(k, DU, [(-w * .22, .0), (w * .22, .0), (0, h * .9)], d / 2 - .03); bx(k, WE, (.0, .05, .0), (w * .55, .12, d * .6)); bx(k, T, (0, .1, -.05), (w * .57, .08, d * .4)); perle(k, GELB, (0, h + .14, d / 2), .035)
def laterne(k, p, h=.7):
    x, y, z = p; lat(k, [(.08, 0), (.03, .07), (.02, h)], EI, 6, p, cap=False); bx(k, SUD2, (x, y + h, z), (.09, .12, .09), m='g', ohne=()); k.cone(EI, (x, y + h + .12, z), .09, .1, 4, ph=PI / 4); bx(k, EI, (x, y + h - .015, z), (.11, .02, .11), ohne=())
def ziehbrunnen(k, p, s=1.):
    """Brunnen mit Schieferhut, Kurbel und Eimer"""
    with k.at(p, 0, s): lat(k, [(.32, 0), (.3, .32), (.21, .32), (.21, .2)], [ST, ST3, ST2], 9, cap=0x4a8f8a); [bx(k, BA, (e * .27, .28, 0), (.055, .5, .055)) for e in (1, -1)]; k.rod(HO, (-.3, .68, 0), (.36, .68, 0), .03, 5); k.rod(ROPE, (.02, .68, 0), (.02, .45, 0), .008, 3); lat(k, [(.05, .36), (.065, .46)], HO, 6, (.02, 0, 0), cap=0x4a8f8a); zelt(k, (0, .76, 0), recht(.82, .66), .5, 3, 1, (.06, 0), .24)
def karren_(k, p, ry=0, s=1., ladung='kraut'):
    """Schubkarren mit Kräutern oder Kisten"""
    with k.at(p, ry, s):
        [k.beam(HO2, (e * .15, .3, -.55), (e * .1, .2, .3), .035, .035, 0) for e in (1, -1)]; stumpf(k, HO, (0, .22, 0), .26, .42, .38, .56, .17, m='v'); bx(k, T, (0, .37, .28), (.4, .05, .03), ohne=()); bx(k, T, (0, .37, -.28), (.4, .05, .03), ohne=()); rad(k, (0, .13, .36), .13, 0, 0, BA, .05, HO); [k.beam(HO2, (e * .13, 0, -.2), (e * .13, .25, -.16), .03, .03, 0) for e in (1, -1)]
        if ladung == 'kraut': [k.cone(c, (x, .38, z), .08, .16, 5) for x, z, c in ((-.08, -.12, KRA), (.09, -.05, VIO), (-.05, .12, SALB), (.09, .15, MOOS))]
        elif ladung == 'stein': [k.rock(mix(ST, ST3, k.R()), (x, .38, z), (.1, .09, .1), 8) for x, z in ((-.07, -.1), (.08, .0), (-.04, .13))]
        else: bx(k, WE, (0, .38, -.05), (.24, .14, .3)); bx(k, T, (0, .379, -.05), (.06, .145, .31), ohne=())
def laub(k, p, s=1.):
    """Knorriger kleiner Baum mit silbrigem Laub"""
    with k.at(p, k.R(0, 6), s): k.tube(BA2, [(0, 0, 0), (.06, .3, .02), (-.02, .55, .03), (.05, .8, 0)], [.075, .055, .045, .03], 5); k.rod(BA2, (-.01, .5, .03), (-.22, .74, .05), .03, 4, .6); [k.ball(mix(0x5d7a4e, 0x86a068, k.R()), q, (r, r * .75, r), 0, .12) for q, r in (((.08, .98, 0), .27), ((-.24, .84, .05), .2), ((.24, .8, -.08), .18))]
def arkade(k, p, w, h, n, ry=0, tief=.34):
    """Laubengang: dunkle Holzstützen mit Kopfbändern vor Schattenwand, Pultdach aus Schiefer"""
    with k.at(p, ry):
        qd(k, mix(PU2, DU, .45), (0, .05, .004), (w, h - .05)); bx(k, ST3, (0, 0, tief / 2 + .02), (w + .05, .06, tief + .06)); q = w / n
        for i in range(n + 1): x = -w / 2 + q * i; bx(k, BA, (x, .06, tief - .03), (.07, h - .06, .07)); bx(k, ST2, (x, .05, tief - .03), (.11, .07, .11)); [k.beam(BA2, (x, h - .22, tief - .03), (x + e * q * .32, h - .02, tief - .03), .045, .045, 0) for e in (1, -1) if -w / 2 - .01 <= x + e * .1 <= w / 2 + .01]
        bx(k, BA, (0, h - .04, tief - .03), (w + .1, .07, .09), ohne=()); m = max(3, round(w / .26))
        for j, (z0, y0, z1, y1) in enumerate(((tief + .14, h - .03, tief * .45, h + .15), (tief * .5, h + .13, 0, h + .3))):
            for i in range(m): a, b = -w / 2 - .06 + (w + .12) * i / m, -w / 2 - .06 + (w + .12) * (i + 1) / m; c = T if j == 0 else mix(SF, SF2 if i % 2 else SF3, k.R(.1, .7)); k.add([(a, y0 + .03, z0), (b, y0 + .03, z0), (b, y1 + .01, z1), (a, y1 + .01, z1)], [(0, 1, 2, 3)], c, mt(c), jit=.05)
        k.add([(-w / 2 - .06, h - .03, tief + .14), (w / 2 + .06, h - .03, tief + .14), (w / 2 + .06, h, tief + .14), (-w / 2 - .06, h, tief + .14)], [(0, 1, 2, 3)], T, 't', jit=0); [k.add([(e * (w / 2 + .06), h - .04, tief + .14), (e * (w / 2 + .06), h - .04, 0), (e * (w / 2 + .06), h + .3, 0)], [(0, 1, 2), (2, 1, 0)], BA2, jit=0) for e in (1, -1)]; k.add([(-w / 2 - .06, h - .035, tief + .14), (w / 2 + .06, h - .035, tief + .14), (w / 2 + .06, h + .25, .01), (-w / 2 - .06, h + .25, .01)], [(3, 2, 1, 0)], BA2, jit=0)
def pflaster(k, p, w, d): pfl(k, p, w, d, ST3, ST, .36)
def laterne_first(k, p, s=1.):
    """Achteckige Laterne auf dem First: grün leuchtende Fenster, Balken, Hut"""
    with k.at(p, 0, s): lat(k, [(.34, -.25), (.3, .0), (.34, .02), (.34, .07)], [SF2, BA, BA], 8, ph=PI / 8, cap=BA); lat(k, [(.25, .07), (.25, .45)], SUD2, 8, ph=PI / 8, cap=False, m='g'); [bx(k, BA, (math.sin((i + .5) / 8 * TAU) * .255, .07, math.cos((i + .5) / 8 * TAU) * .255), (.05, .4, .05), (0, (i + .5) / 8 * TAU, 0)) for i in range(8)]; lat(k, [(.27, .24), (.27, .28)], BA, 8, ph=PI / 8, cap=False); zelt(k, (0, .46, 0), vieleck(.42, 8), .8, 4, 1, (.1, .02), .4)
def lehmhuette(k, p, w=1.2, d=1., h=.45, dach=.75, ry=0, tx=0., art='maske', kam=False):
    """Niedrige frühe Hütte: Flechtwand mit grauem Lehm, tief gezogenes Dach"""
    with k.at(p, ry):
        bx(k, PU2, (0, 0, 0), (w, h, d)); bx(k, ST2, (0, 0, 0), (w + .06, .09, d + .06)); [bx(k, BA, (x * w / 2, 0, z * d / 2), (.075, h, .075)) for x in (1, -1) for z in (1, -1)]; [pl(k, BA, (0, h - .07, s * d / 2), (w, .06, .03), 0 if s > 0 else PI) for s in (1, -1)]; tuer(k, (tx, 0, d / 2 + .02), .28, h * .92); fen(k, (-w * .2, h * .42, -d / 2), .15, .17, PI, False); [fen(k, (e * w / 2, h * .42, 0), .15, .17, e * PI / 2, False) for e in (1, -1)]; w > 1.5 and [fen(k, (e * w * .33, h * .42, d / 2), .15, .17, 0, False) for e in (1, -1)]
        satt(k, (0, h, 0), d, w, dach, .2, PI / 2, reihen=3)
        with k.at((0, h + .03, d / 2 + .002)): (maske if art == 'maske' else giebelfach)(k, (0, 0, 0), w, dach)
        with k.at((0, h + .03, -d / 2 - .002), PI): giebelfach(k, (0, 0, 0), w, dach)
        if kam: kamin(k, (w * .22, h + dach * .55, -d * .2), .4, ST2, True, .16)
def rundhuette(k, p, r=.62, h=.55, hut=1.1, ry=0, knick=(.16, .04), n=8):
    """Runde Hütte unter einem riesigen geknickten Hut"""
    with k.at(p, ry):
        lat(k, [(r * 1.05, 0), (r * 1.05, .1), (r, .1), (r, h)], [ST2, ST2, PU], n, ph=PI / n, cap=False); [bx(k, BA, (math.sin((i + .5) / n * TAU) * r, 0, math.cos((i + .5) / n * TAU) * r), (.07, h, .07), (0, (i + .5) / n * TAU, 0)) for i in range(n)]; a = r * math.cos(PI / n)
        tuer(k, (0, 0, a + .015), .28, h * .88); [auge(k, (math.sin(b) * a, h * .55, math.cos(b) * a), r * .16, b) for b in (PI / 4, -PI / 4, PI / 2, -PI / 2, PI)]; q = zelt(k, (0, h, 0), vieleck(r * 1.38, n), hut, 4, 1, knick); schnabel(k, (0, h + .02, a + .16), .2, .18, .3, 0, .1); return q
# ====================================================================== Haupthallen (4 × 4)
def hall_0_45(k):                                                       # Seuchenlager: große Maskenhütte, Rundhütte, zwei Krankenzelte, Kräutergarten, Kessel, Räucherschalen
    bod(k, 5.85, 5.85, GND); lehmhuette(k, (-.25, 0, -1.3), 2.3, 1.75, .72, 1.45, kam=True); traufkraut(k, (-1.32, .66, -.28), (-.62, .66, -.28), 4); traufkraut(k, (.12, .66, -.28), (.82, .66, -.28), 4)
    rundhuette(k, (2.0, 0, -1.55), .58, .52, 1.15); zeltbau(k, (-2.05, 0, .55), 1.05, 1.15, .85, .5); zeltbau(k, (2.05, 0, .5), 1.0, 1.1, .8, -.5); kessel_(k, (-.75, 0, 1.1), 1.15); [raeucher(k, (x, 0, .02), 1.05) for x in (-.78, .3)]
    beet_(k, (1.75, 0, 1.95), 1.3, .62); beet_(k, (-1.8, 0, 2.05), 1.2, .55, 0, (KRA, VIO)); trocken(k, (.75, 0, .75), .8, .25); karren_(k, (.95, 0, 1.35), 2.4); tisch(k, (-1.0, 0, .45), .6, .4); [zaun(k, a, b) for a, b in (((-2.7, 2.6), (-.85, 2.6)), ((.85, 2.6), (2.7, 2.6)))]
    doktor(k, (-.35, 0, 1.35), -1.4, 1.05); doktor(k, (.35, 0, .55), .6, 1., korb_=True); doktor(k, (1.35, 0, 1.45), .8, 1., SF2, 0xcdb478); ratte(k, (.1, .045, 1.9), .8, 1.); ratte(k, (.3, .045, 2.15), .6, .9)
    [fahne(k, (e * .72, 0, 2.55), 1.8) for e in (1, -1)]; gelbflagge(k, (-2.6, 0, -.6), 1.3); laub(k, (-2.3, 0, -2.2), 1.25); k.mark('spots', (0, 0, 2.5), PI)
def hall_1_45(k):                                                       # Collegium: zweigeschossiges Maskenhaus, zwei Seitenflügel, Hutturm, Hof mit Brunnen und Beeten
    bod(k, 5.85, 5.85, GND); pflaster(k, (0, 0, .75), 2.2, 2.9); haus(k, (0, 0, -1.25), 1.95, 1.9, .82, 2, 0, 1.55, True, 'maske', 0., (-.62, .62), (.55, -.5, 1.0), .08, 4, True)
    for e in (1, -1): haus(k, (e * 1.95, 0, -1.2), 1.7, 1.25, .74, 1, 0, .95, False, 'fach', None, (-.45, .2), (e * .3, -.2, .75), n=4); arkade(k, (e * 2.0, 0, -.55), 1.5, .62, 4, 0, .3)
    turm(k, (-2.2, 0, .75), .8, 2.0, 1.35, 0, (.16, .08), stein=.65, tuer_=True); haus(k, (2.15, 0, .85), 1.1, 1.05, .72, 1, -.0, .95, True, 'maske', 0.); ziehbrunnen(k, (0, 0, .75), 1.05)
    [raeucher(k, (e * .5, 0, .05), 1.05) for e in (1, -1)]; [beet_(k, (e * 1.95, 0, 2.15), 1.35, .62, 0, C) for e, C in ((1, (VIO, KRA, GELB)), (-1, (GELB, VIO, KRA)))]; destille(k, (1.05, 0, .2), .95, .3); tisch(k, (-1.15, 0, .15), .65)
    doktor(k, (.55, .06, .95), -2.2, 1.05); doktor(k, (-.55, .06, 1.35), 1.1, 1., korb_=True); doktor(k, (-.2, .06, 2.1), .3, 1.05); karren_(k, (.85, .05, 1.85), 2.7, 1., 'ballen')
    [laterne(k, (e * .95, 0, 2.6), .7) for e in (1, -1)]; [fahne(k, (e * 2.6, 0, 1.6), 1.9) for e in (1, -1)]; ratte(k, (.35, .07, 1.5), 1.6, 1.); k.mark('spots', (0, 0, 2.6), PI)
def hall_2_45(k):                                                       # Große Fakultät: mächtiger Hutturm über drei Maskengiebeln, Laubengänge, vier Türmchen, Gewächshaus, Hof mit Beeten
    bod(k, 5.9, 5.9, GND, 22); pflaster(k, (0, 0, 1.15), 2.6, 2.5); haus(k, (0, 0, -1.35), 4.2, 1.7, .85, 2, 0, 1.2, False, 'fach', None, (-1.75, -1.25, 1.25, 1.75), None, .06, 7)
    haus(k, (0, 0, -.55), 1.55, 1.5, .88, 2, 0, 1.5, True, 'maske', 0., (-.5, .5), None, .07, 3); turm(k, (0, 0, -1.55), 1.25, 3.55, 1.75, 0, (.26, .1), st=2, stein=2.4)
    for e in (1, -1):
        arkade(k, (e * 1.5, 0, -.5), 1.2, .66, 3, 0, .34); haus(k, (e * 2.15, 0, .55), 1.15, 1.7, .78, 2, 0, 1.05, True, 'maske', 0., (), (-e * .3, -.45, .75), .06, 3, e > 0); turm(k, (e * 2.45, 0, -2.45), .68, 2.35, 1.2, 0, (e * .14, .04), stein=.8); kamin(k, (e * 1.25, 2.5, -1.6), .65)
        raeucher(k, (e * .5, 0, .55), 1.15); beet_(k, (e * 1.75, 0, 2.2), 1.55, .75, 0, (VIO, KRA, GELB) if e > 0 else (GELB, KRA, VIO), 3); laterne(k, (e * .8, 0, 2.7), .75); fahne(k, (e * 2.72, 0, 1.65), 2.1)
    ziehbrunnen(k, (0, 0, 1.45), 1.05); destille(k, (1.15, .05, .95), 1., -.4); regal(k, (-1.42, .05, .5), .7, .62, PI / 2); doktor(k, (.6, .06, 1.75), -2.4, 1.1); doktor(k, (-.65, .06, 1.6), 2.1, 1.05, korb_=True); doktor(k, (.05, .06, 2.4), .2, 1.1); doktor(k, (-.85, .06, 1.0), 1.4, 1., SF2, 0xcdb478); karren_(k, (.95, .05, 2.35), 2.9); traufkraut(k, (-1.6, 1.62, .0 - .42), (-.85, 1.62, -.42), 4); traufkraut(k, (.85, 1.62, -.42), (1.6, 1.62, -.42), 4); k.mark('spots', (0, 0, 2.8), PI)
# ====================================================================== Wohnhäuser (2 × 2)
def fhome_45_0(k):                                                      # a: Maskenhütte mit Beet
    bod(k, 2.85, 2.85, GND); lehmhuette(k, (-.2, 0, -.45), 1.35, 1.15, .52, .95, kam=True); beet_(k, (.35, 0, .95), 1.0, .42, 0, (VIO, KRA), 2); raeucher(k, (-.75, 0, .4), .8, False); trocken(k, (.95, 0, .15), .55, PI / 2 - .2, .52); doktor(k, (-.55, 0, .85), .4, .95, korb_=True); fahne(k, (1.2, 0, 1.15), 1.2)
def fhome_45_0_b(k):                                                    # b: Rundhütte unter dem großen Hut
    bod(k, 2.85, 2.85, GND); rundhuette(k, (.1, 0, -.35), .72, .55, 1.35, .0, (.22, .05)); kessel_(k, (-.8, 0, .75), .85); beet_(k, (.85, 0, .85), .62, .5, 0, (GELB, KRA), 2); zaun(k, (-1.3, 1.25), (.1, 1.25), .28); laub(k, (-1.0, 0, -.85), .85); doktor(k, (-.3, 0, .75), -1.3, .95); fahne(k, (1.25, 0, -.35), 1.25)
def fhome_45_0_c(k):                                                    # c: Krankenzelt mit Vorratshütte
    bod(k, 2.85, 2.85, GND); zeltbau(k, (-.5, 0, -.25), 1.25, 1.35, 1.0, .12); lehmhuette(k, (.8, 0, -.65), .8, .75, .45, .7, 0, 0., 'fach'); tisch(k, (.75, 0, .4), .62, -.15); raeucher(k, (.15, 0, .75), .85); karren_(k, (-.75, 0, .95), 1.9, .85); doktor(k, (.55, 0, .85), 2.8, .95); gelbflagge(k, (-1.25, 0, -.95), 1.15); krat(k, (1.15, 0, .85))
def fhome_45_1(k):                                                      # a: Maskenhaus mit steilem Dach
    bod(k, 2.85, 2.85, GND); haus(k, (-.2, 0, -.4), 1.35, 1.35, .72, 1, 0, 1.2, True, 'maske', 0., (-.45, .45), (.35, -.35, .85), rauch=True); traufkraut(k, (.62, .6, -.95), (.62, .6, .1), 4); beet_(k, (.55, 0, .98), 1.1, .42, 0, (VIO, GELB), 2); raeucher(k, (-.85, 0, .5), .85, False); laterne(k, (-1.15, 0, 1.1), .6); doktor(k, (-.4, 0, .85), .5, .95); fahne(k, (1.2, 0, .45), 1.4)
def fhome_45_1_b(k):                                                    # b: schmales Haus, zwei Geschosse, vorkragend, mit Anbau
    bod(k, 2.85, 2.85, GND); haus(k, (-.4, 0, -.35), 1.0, 1.15, .66, 2, 0, 1.05, True, 'maske', 0., (-.32, .32), (.25, -.35, .75), .06, 2, True); haus(k, (.72, 0, -.5), .85, .85, .58, 1, 0, .62, False, 'fach', None, (.05,), None, n=2); regal(k, (.72, 0, .12), .65, .5); trocken(k, (.75, 0, .85), .75, .1, .5); raeucher(k, (-1.15, 0, .55), .85, False); doktor(k, (.0, 0, .85), -.4, .95, korb_=True); fahne(k, (-1.15, 0, 1.1), 1.4)
def fhome_45_1_c(k):                                                    # c: Traufhaus des Destillierers mit Kolben unter dem Vordach
    bod(k, 2.85, 2.85, GND); haus(k, (0, 0, -.6), 2.0, 1.05, .74, 1, 0, .95, False, 'fach', -.6, (-.05, .1), (.65, -.15, .8), n=4, rauch=True); arkade(k, (.45, 0, -.04), 1.05, .62, 2, 0, .42); destille(k, (.2, .06, .62), .85, 0); glas_(k, (1.05, .0, .75), 1.2, VIO); beet_(k, (-.75, 0, .9), .95, .5, 0, (KRA, VIO), 2); doktor(k, (.05, 0, 1.05), 2.6, .95); fahne(k, (1.2, 0, 1.15), 1.35); schild_(k, (-.95, .72, -.06), 0, .8)
def fhome_45_2(k):                                                      # a: hohes Doktorhaus, drei Geschosse, Erkerturm mit Hut
    bod(k, 2.85, 2.85, GND); haus(k, (-.15, 0, -.35), 1.2, 1.2, .66, 3, 0, 1.15, True, 'maske', 0., (-.38, .38), (.3, -.4, .85), .05, 3, True); turm(k, (.88, 0, -.25), .55, 1.55, .95, 0, (.1, .04), augen=False, stein=.5); raeucher(k, (-.75, 0, .6), .9, False); beet_(k, (.65, 0, 1.0), 1.0, .42, 0, (VIO, KRA), 2); laterne(k, (-1.15, 0, 1.15), .62); doktor(k, (-.3, 0, .9), .3, .95); fahne(k, (1.22, 0, .5), 1.6)
def fhome_45_2_b(k):                                                    # b: Apotheke mit Flaschenfenster und Ausleger
    bod(k, 2.85, 2.85, GND); haus(k, (-.1, 0, -.45), 1.75, 1.25, .74, 2, 0, 1.2, True, 'maske', -.45, (-.55, .55), (.5, -.35, .9), .06, 4, True, kiste_=False)
    with k.at((.4, .0, .19)): bx(k, HO2, (0, .0, .05), (.82, .24, .16)); regal(k, (0, .22, .06), .78, .42)
    schild_(k, (-.86, .72, .24), 0, 1.); awn(k, (.4, .74, .2), .95, .34, .16, 6, T, WE); fass(k, (.95, 0, .55), .8); krat(k, (.7, 0, .75)); raeucher(k, (-.95, 0, .55), .9, False); doktor(k, (.25, 0, .85), 2.7, .95); doktor(k, (-.4, 0, .85), 1.2, .95, T, None, 0x37343d); laterne(k, (-1.2, 0, 1.15), .62); fahne(k, (1.22, 0, 1.05), 1.55)
def fhome_45_2_c(k):                                                    # c: Zwillingsgiebel mit Glashaus für Heilpflanzen
    bod(k, 2.85, 2.85, GND); [haus(k, (x, 0, -.5), .98, 1.25, .7, 2, 0, 1.0, True, a, t, (), c, .02, 2, c is not None) for x, a, t, c in ((-.72, 'maske', 0., (-.2, -.3, .85)), (.38, 'fach', None, None))]; glashaus(k, (.55, 0, .55), 1.15, .7, .55); beet_(k, (-.8, 0, .95), .85, .42, 0, (GELB, VIO), 2); raeucher(k, (-1.2, 0, .4), .85, False); doktor(k, (-.25, 0, 1.0), -.6, .95, korb_=True); fahne(k, (1.24, 0, 1.15), 1.5)
def glashaus(k, p, w=1.2, d=.8, h=.6, ry=0):
    """Glashaus: Kupferrahmen, helles grünes Glas, Pflanzen drinnen zu ahnen"""
    with k.at(p, ry):
        bx(k, ST, (0, 0, 0), (w + .06, .14, d + .06)); G1, G2 = 0xb7d9c0, 0x9cc9a8; bx(k, G1, (0, .14, 0), (w, h - .14, d), ohne=(0, 1)); [k.add([(-w / 2, h, s * d / 2), (w / 2, h, s * d / 2), (w / 2, h + .32, 0), (-w / 2, h + .32, 0)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], G2, jit=.03) for s in (1, -1)]; [k.add([(e * w / 2, h, d / 2), (e * w / 2, h, -d / 2), (e * w / 2, h + .32, 0)], [(0, 1, 2) if e > 0 else (2, 1, 0)], G1) for e in (1, -1)]; n = max(3, round(w / .3))
        for i in range(n + 1): x = -w / 2 + w * i / n; [(bx(k, BA, (x, .14, s * d / 2), (.035, h - .14, .035)), k.beam(BA, (x, h, s * (d / 2 + .01)), (x, h + .34, 0), .03, .03, 0)) for s in (1, -1)]
        [bx(k, BA, (0, y, s * d / 2), (w + .04, .035, .04), ohne=()) for y in (h * .58, h - .02) for s in (1, -1)]; [bx(k, BA, (e * w / 2, y, 0), (.04, .035, d), ohne=()) for y in (h * .58, h - .02) for e in (1, -1)]; k.rod(T, (-w / 2 - .04, h + .35, 0), (w / 2 + .04, h + .35, 0), .035, 5, m='t')
        for s in (1, -1): [vi(k, (KRA, VIO, MOOS)[i % 3], [((-.5 + (i + .5) / n) * w * s - .08, .16), ((-.5 + (i + .5) / n) * w * s + .08, .16), ((-.5 + (i + .5) / n) * w * s, .16 + h * .42)], d / 2 + .004) if s > 0 else None for i in range(n)]
# ====================================================================== Volksbau (3 × 3): Siechenhaus
def bettfenster(k, p, ry=0): fen(k, p, .2, .34, ry)
def uniq_45(k):                                                         # Siechenhaus: langes Hospital, Laterne auf dem First, Laubengang, Maskengiebel als Eingang, vier Kräuterbeete um den Brunnen
    bod(k, 4.4, 4.4, GND, 20); pflaster(k, (0, 0, .95), 4.0, 2.2); haus(k, (0, 0, -1.25), 3.9, 1.35, .98, 1, 0, 1.2, False, 'fach', None, (), None, n=8, sock=.18); [kamin(k, (e * 1.55, 1.35, -1.5), .85, ST2, e > 0) for e in (1, -1)]
    [arkade(k, (e * 1.27, 0, -.56), 1.32, .74, 4, 0, .4) for e in (1, -1)]; haus(k, (0, 0, -.65), 1.0, .95, 1.02, 1, 0, 1.1, True, 'maske', 0., (), None, n=2); laterne_first(k, (0, 2.24, -1.25), 1.12)
    for e in (1, -1): behang(k, (e * .38, .93, -.155), .19, .5); raeucher(k, (e * .62, .05, .2), 1.05); [beet_(k, (e * 1.2, .05, z), 1.25, .62, 0, C) for z, C in ((.62, (VIO, KRA, GELB)), (1.62, (GELB, SALB, VIO)))]; traufkraut(k, (e * .66, .66, -.1), (e * 1.88, .66, -.1), 6); fahne(k, (e * 2.02, 0, 2.05), 1.75); laterne(k, (e * .42, .05, 2.05), .62)
    ziehbrunnen(k, (0, .05, 1.1), .95); doktor(k, (.35, .06, .55), 2.4, 1.05, korb_=True); doktor(k, (-.4, .06, 1.6), .7, 1.05); doktor(k, (1.95, .05, 1.12), -1.4, 1.); bx(k, HO, (-1.2, .05, .16), (.6, .05, .2)); doktor(k, (-1.95, .05, 1.12), 1.4, 1., SF2, 0xcdb478); k.mark('spots', (0, 0, 2.1), PI)
# ====================================================================== Bauten 3 × 3
def ziel(k, p, ry=0, s=1.):
    """Strohscheibe mit Maskenzeichen-Farben"""
    ziel0(k, p, ry, s)
def puppe(k, p, ry=0):
    """Übungspuppe aus Stroh mit Hut"""
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .5, 0), .035, 5); lat(k, [(.14, .24), (.11, .54), (.05, .58)], T, 7, m='t'); k.rod(STRAW, (-.27, .48, 0), (.27, .48, 0), .04, 5); k.ball(STRAW2, (0, .67, 0), .1, 0, .05); lat(k, [(.2, .72), (.1, .74), (.09, .84)], 0x37343d, 9)
def staender(k, p, ry=0, w=.8, kind='spear', n=4): stand_(k, p, ry, w, kind, n, HO2)
def n45_barracks_0(k):                                                  # Seuchenwache: Maskenhütte, Zelt, Übungspuppen
    bod(k, 4.4, 4.4, GND, 18); lehmhuette(k, (-.55, 0, -1.05), 2.3, 1.5, .66, 1.25, kam=True); zeltbau(k, (1.45, 0, -.95), 1.05, 1.25, .9, -.15); sand(k, (0, 0, 1.0), 3.4, 1.7, 0xa09a74); [puppe(k, (x, .05, .95), r) for x, r in ((-1.0, .2), (0, -.1), (1.0, -.3))]; staender(k, (-1.75, 0, .35), PI / 2 - .3, .8); raeucher(k, (.35, 0, .1), 1.); doktor(k, (-.5, .05, 1.5), 2.8, 1.05); doktor(k, (.55, .05, 1.45), 3.4, 1.05); [fahne(k, (e * 1.95, 0, 1.95), 1.6) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n45_barracks_1(k):                                                  # Kaserne der Seuchenwache: zwei Geschosse, Maskengiebel in der Mitte, Laubengang, Exerzierplatz
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, .95), 3.6, 1.9); haus(k, (0, 0, -1.2), 3.15, 1.3, .74, 2, 0, 1.0, False, 'fach', None, (-1.33, -.9, .9, 1.33), None, .05, 6); haus(k, (0, 0, -.6), 1.25, .9, .78, 2, 0, .92, True, 'maske', 0., (-.4, .4), None, .05, 3); [(arkade(k, (e * 1.1, 0, -.54), .92, .62, 3, 0, .32), e > 0 and kamin(k, (1.2, 1.95, -1.4), .8, ST2, True), behang(k, (e * .33, 1.42, -.08), .22, .5), raeucher(k, (e * .5, .05, .25), .95), fahne(k, (e * 2.0, 0, 1.95), 1.8), staender(k, (e * 1.65, .05, .35), -e * .3, .7, 'sword' if e > 0 else 'spear')) for e in (1, -1)]
    [puppe(k, (x, .06, 1.05), r) for x, r in ((-1.15, .3), (1.15, -.3))]; doktor(k, (-.75, .06, 1.35), -1.5, 1.05); doktor(k, (.75, .06, 1.3), 1.6, 1.05); doktor(k, (0, .06, .85), 0, 1.1); k.mark('spots', (0, 0, 2.0), PI)
def n45_range_0(k):                                                     # Schießplatz: Unterstand mit Hutdach, Scheiben, Kräuterzaun
    bod(k, 4.4, 4.4, GND, 18); rundhuette(k, (-1.35, 0, -1.2), .62, .55, 1.2); [ziel(k, (x, 0, -1.35), 0, 1.05) for x in (.1, .95, 1.75)]; [zaun(k, a, b, .42) for a, b in (((-.4, -2.0), (2.1, -2.0)), ((2.1, -2.0), (2.1, .2)))]; sand(k, (.3, 0, .55), 3.2, 1.9, 0xa09a74); trocken(k, (-1.75, 0, .4), .8, PI / 2); staender(k, (-1.1, 0, .35), .3, .7, 'bow', 3); doktor(k, (.15, .05, 1.15), PI, 1.05); doktor(k, (1.1, .05, 1.2), PI + .15, 1.05, SF2, MOOS); regal(k, (1.7, .05, .7), .6, .5, -.7); [fahne(k, (e * 1.95, 0, 1.95), 1.55) for e in (1, -1)]; krat(k, (-1.55, 0, 1.55)); fass(k, (-1.2, 0, 1.6)); k.mark('spots', (0, 0, 2.0), PI)
def n45_range_1(k):                                                     # Schützenhaus: Maskenhaus mit Hutturm, überdachte Schießbahn, Flaschen als Ziel
    bod(k, 4.4, 4.4, GND, 18); haus(k, (-1.15, 0, -.95), 1.55, 1.5, .76, 2, 0, 1.15, True, 'maske', 0., (-.5, .5), (.4, -.4, .8), .05, 3, True); turm(k, (-.05, 0, -1.55), .7, 2.2, 1.2, 0, (.14, .05)); bruch(k, (.98, 0, -1.9), 1.3, .85, .16, ST, 12); [ziel(k, (x, 0, -1.5), 0, 1.) for x in (.7, 1.35)]
    [bx(k, BA, (x, 0, z), (.08, 1.0, .08)) for x in (.45, 2.0) for z in (-.3, .4)]; satt(k, (1.22, .98, .05), 1.65, .8, .5, .12, 0, reihen=3, giebel=PU); bx(k, HO, (1.22, .34, .4), (1.5, .05, .2), ohne=()); [glas_(k, (.7 + i * .3, .39, .4), .75, (SUD, VIO, GELB, SUD)[i]) for i in range(4)]; [bx(k, HO2, (x, 0, .4), (.06, .34, .06)) for x in (.55, 1.9)]
    pflaster(k, (0, 0, 1.3), 3.6, 1.2); staender(k, (-1.7, .05, .55), .2, .75, 'bow', 4); doktor(k, (.9, .05, .85), PI, 1.05); doktor(k, (1.55, .05, .85), PI, 1.05, SF2, MOOS); doktor(k, (-.5, .05, 1.1), .6, 1.05); raeucher(k, (-.45, 0, .1), .95); beet_(k, (-1.3, .05, 1.65), 1.2, .45, 0, (VIO, KRA), 2); [fahne(k, (e * 2.02, 0, 2.0), 1.75) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
PF1, PF2_ = 0x4a434a, 0x5c4a42
def pferd_(k, p, ry=0, c=PF1, s=1.05):
    """Dunkles Pferd mit Decke und Schnabelhaube"""
    nag(k, p, ry, c, s, True, 0x1f1b20)
    with k.at(p, ry, s): k.cone(LE, (0, .68, .47), .058, .2, 5, (PI / 2 + .5, 0, 0)); [perle(k, SUD, (e * .05, .72, .42), .02, 'g') for e in (1, -1)]
def n45_stable_0(k):                                                    # Pferch mit tiefem Dach
    bod(k, 4.4, 4.4, GND, 18); bx(k, PU2, (0, 0, -1.72), (3.3, 1.12, .12)); [pl(k, BA, (-1.65 + i * .66, 0, -1.78), (.07, 1.12, .03), PI) for i in range(6)]; [fen(k, (x, .52, -1.78), .16, .26, PI, False) for x in (-1.0, 0, 1.0)]; [bx(k, BA, (x, 0, -.6), (.09, 1.12, .09)) for x in (-1.6, -.55, .55, 1.6)]; satt(k, (0, 1.12, -1.17), 3.3, 1.15, .85, .18, 0, giebel=PU); [giebelfach(k, (e * 1.653, 1.15, -1.17), 1.15, .85, e * PI / 2) for e in (1, -1)]; [pferd_(k, (x, 0, -1.12), r, c) for x, r, c in ((-1.05, .1, PF1), (0, -.1, PF2_), (1.05, .15, 0x3a363e))]
    [zaun(k, a, b, .4) for a, b in (((-2.0, -.4), (-2.0, 1.5)), ((-2.0, 1.5), (-.6, 1.5)), ((.6, 1.5), (2.0, 1.5)), ((2.0, 1.5), (2.0, -.4)))]; pferd_(k, (-1.0, 0, .75), 1.2, 0x6a5a50); trough(k, (.9, 0, .5), .1, .9, HO2); hayb(k, (1.5, 0, .95), .4, 1.2); hayb(k, (1.35, 0, .05), .1, 1.2); doktor(k, (.1, 0, .6), -1.2, 1.05, korb_=True); [fahne(k, (e * 2.0, 0, 1.95), 1.5) for e in (1, -1)]; raeucher(k, (.1, 0, 1.6), .9, False); k.mark('spots', (0, 0, 2.0), PI)
def n45_stable_1(k):                                                    # Marstall: lange Halle mit Boxen, Maskengiebel, Hutturm mit Wetterfahne
    bod(k, 4.4, 4.4, GND, 18); haus(k, (0, 0, -1.15), 3.3, 1.4, .95, 1, 0, 1.15, False, 'fach', None, (), None, n=8, sock=.1); [boxen(k, (e * 1.07, .08, -.44), 2, 1.05, .66, (PF1, PF2_) if e > 0 else (0x3a363e, None), HO2, BA, DU) for e in (1, -1)]; haus(k, (0, 0, -.6), 1.05, .85, 1.0, 1, 0, 1.05, True, 'maske', None, (), None, n=2); vi(k, BA, [(x, y) for x, y in rundP(.7, .82)], -.13); [vi(k, T, [(e * .165 + x * .45, y * .97) for x, y in rundP(.62, .78)], -.12) for e in (1, -1)]
    turm(k, (1.2, 0, -1.2), .7, 2.75, 1.1, 0, (.14, .04), stein=1.65); kamin(k, (.55, 1.55, -1.4), .75); sand(k, (0, 0, .95), 3.6, 1.9, 0xa09a74); [zaun(k, a, b, .36) for a, b in (((-2.05, .1), (-2.05, 1.9)), ((2.05, .1), (2.05, 1.9)), ((-2.05, 1.95), (-.7, 1.95)), ((.7, 1.95), (2.05, 1.95)))]; pferd_(k, (-1.05, .05, 1.0), 1.0, 0x3a363e); pferd_(k, (.95, .05, 1.15), -.7, PF2_); doktor(k, (-.45, .05, 1.25), -1.6, 1.05); trough(k, (1.55, .05, .35), .05, .7, HO2); hayb(k, (-1.65, .05, .3), .2, 1.2); [traufkraut(k, (e * .6, .86, -.32), (e * 1.55, .86, -.32), 5) for e in (1, -1)]; [fahne(k, (e * .62, 0, 2.05), 1.65) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def stand(k, p, ry=0, w=1.1, waren=0):
    """Marktstand unter gestreiftem Tuch: Kräuter, Flaschen oder Masken"""
    with k.at(p, ry):
        [bx(k, BA, (x * w / 2, 0, z), (.06, .92 if z > 0 else 1.12, .06)) for x in (1, -1) for z in (-.3, .34)]; bx(k, HO2, (0, 0, .1), (w - .06, .34, .4)); bx(k, HO, (0, .34, .1), (w, .04, .46), ohne=()); n = 6; q = (w + .16) / n
        for i in range(n): c = T if i % 2 == 0 else WE; a = -(w + .16) / 2 + q * i; two_(k, [(a, .88, .52), (a + q, .88, .52), (a + q, 1.16, -.38), (a, 1.16, -.38)], c); two_(k, [(a, .88, .52), (a + q / 2, .77, .53), (a + q, .88, .52)], c)
        m = 5
        for i in range(m):
            x = -w / 2 + w * (i + .5) / m
            if waren == 0: k.cone((KRA, VIO, GELB, SALB, MOOS)[i], (x, .38, .16), .085, .16, 5); perle(k, (VIO, GELB, WE, VIO, GELB)[i], (x, .55, .16), .04)
            elif waren == 1: glas_(k, (x, .38, .18), .8, (SUD, VIO, GELB, 0x4f9ac8, SUD)[i]); flasche(k, (x, .38, .0), .8, (0xc0604a, WE, KU, VIO, WE)[i], 1)
            else: k.ball((LE, WE, 0x37343d, LE, WE)[i], (x, .47, .1), (.075, .085, .06), 0, 0, (0, 0, 0)); k.cone((LE2, 0xd9cda8, EI, LE2, 0xd9cda8)[i], (x, .47, .14), .045, .2, 5, (PI / 2 + .5, 0, 0)); [perle(k, SUD, (x + e * .03, .5, .155), .017, 'g') for e in (1, -1)]
        traufkraut(k, (-w / 2, .84, .36), (w / 2, .84, .36), 4, .14)
def n45_market_0(k):                                                    # Kräutermarkt unter Zelttüchern
    bod(k, 4.4, 4.4, GND, 18); [stand(k, p, r, 1.15, w) for p, r, w in (((-1.25, 0, -1.2), .15, 0), ((.15, 0, -1.4), 0, 1), ((1.5, 0, -1.0), -.35, 2))]; zeltbau(k, (-1.5, 0, .75), 1.0, 1.1, .85, .7); kessel_(k, (.1, 0, .35), 1.); [krat(k, (x, 0, z)) for x, z in ((1.2, .3), (1.5, .5))]; karren_(k, (1.25, 0, 1.3), -.9); fass(k, (.75, 0, -.35)); [doktor(k, p, r, 1.05, SF2, h, T, q) for p, r, h, q in (((-.75, 0, -.3), 2.9, None, True), ((.55, 0, .0), 3.0, 0xcdb478, True), ((-.35, 0, 1.0), .8, None, False), ((.75, 0, 1.45), 1.4, None, False))]; [fahne(k, (e * 1.95, 0, 1.95), 1.55) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n45_market_1(k):                                                    # Apothekerhalle: offene Halle im Erdgeschoss, darüber Fachwerk mit Maskengiebel, Stände, Uhrtürmchen
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, .3), 3.9, 3.6); W, D = 2.5, 1.6
    with k.at((0, .05, -.95)):
        [(bx(k, ST2, (x * W / 2, 0, z * D / 2), (.17, .14, .17)), bx(k, BA, (x * W / 2, .14, z * D / 2), (.11, .72, .11))) for x in (-1, -.34, .34, 1) for z in (-1, 0, 1)]; [k.beam(BA2, (x * W / 2, .62, D / 2), (x * W / 2 + e * .26, .85, D / 2), .05, .05, 0) for x in (-1, -.34, .34, 1) for e in (1, -1) if abs(x * W / 2 + e * .26) < W / 2]; bx(k, HO2, (0, .84, 0), (W + .2, .07, D + .2), ohne=()); regal(k, (-.55, 0, -.45), 1.0, .72); regal(k, (.62, 0, -.45), 1.0, .72); bx(k, HO2, (0, 0, .1), (1.6, .32, .3)); bx(k, HO, (0, .32, .1), (1.7, .04, .38), ohne=()); [glas_(k, (-.65 + i * .32, .36, .1), .85, (SUD, VIO, GELB, SUD, VIO)[i]) for i in range(5)]
        haus(k, (0, .9, 0), W + .15, D + .15, .74, 1, 0, 1.35, True, 'maske', None, (-.95, -.4, .4, .95), (.7, -.4, .95), n=5, sock=0, rauch=True); [behang(k, (e * .68, .88, D / 2 + .1), .22, .4) for e in (1, -1)]
    [stand(k, p, r, 1.05, w) for p, r, w in (((-1.6, .05, .75), .8, 0), ((1.6, .05, .75), -.8, 2))]; [doktor(k, p, r, 1.05, SF2, h, T, q) for p, r, h, q in (((-.75, .06, 1.2), -2.4, None, True), ((.3, .06, .55), 3.0, 0xcdb478, False), ((.85, .06, 1.35), 2.2, None, True), ((-.1, .06, 1.75), .3, None, False))]; karren_(k, (-1.3, .05, 1.75), 1.3, .95); fass(k, (1.75, .05, 1.65)); krat(k, (1.45, .05, 1.8)); [fahne(k, (e * 2.02, 0, -.2), 1.8) for e in (1, -1)]; [laterne(k, (e * .6, .05, 2.0), .62) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n45_temple_0(k):                                                    # Kräuterküche: Rundhütte, Kessel, Beete
    bod(k, 4.4, 4.4, GND, 18); rundhuette(k, (0, 0, -.85), 1.0, .7, 1.85, 0, (.3, .06), 10); heil(k, (0, 1.32, .33), .15); [beet_(k, (e * 1.45, 0, .9), 1.1, .7) for e in (1, -1)]; zeltbau(k, (-1.55, 0, -1.0), .9, 1.05, .8, .3); trocken(k, (1.6, 0, -.9), .9, -.2); kessel_(k, (.0, 0, 1.0), 1.1); raeucher(k, (.65, 0, .25), .95, False); raeucher(k, (-.65, 0, .25), .95, False); doktor(k, (.45, 0, 1.2), -1.9, 1.05); doktor(k, (-1.4, 0, .25), .3, 1.05, WE, WE, T, True); [fahne(k, (e * 1.95, 0, 1.95), 1.55) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n45_temple_1(k):                                                    # Haus der Heilung: achteckiger Saal unter riesigem Hut, zwei Maskenflügel, Räucherschalen
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (0, 0, 1.1), 2.2, 1.9); [haus(k, (e * 1.45, 0, -.75), 1.05, 1.5, .76, 1, 0, .95, True, 'maske', None, (), None, n=2) for e in (1, -1)]
    with k.at((0, 0, -.8)):
        n = 8; r = 1.05; a = r * math.cos(PI / n); lat(k, [(r * 1.06, 0), (r * 1.06, .18), (r, .18), (r, 1.45)], [ST2, ST3, PU], n, ph=PI / n, cap=False); [bx(k, BA, (math.sin((i + .5) / n * TAU) * r, .18, math.cos((i + .5) / n * TAU) * r), (.1, 1.27, .1), (0, (i + .5) / n * TAU, 0)) for i in range(n)]; [lat(k, [(r * 1.02, y), (r * 1.02, y + .06)], BA, n, ph=PI / n, cap=False) for y in (.78, 1.4)]
        for i in range(n):
            with k.at((0, 0, 0), i / n * TAU): auge(k, (0, 1.1, a), .19); i and i not in (2, 6) and fen(k, (0, .34, a), .22, .34, 0)
        tuer(k, (0, 0, a + .04), .42, .72); schnabel(k, (0, .78, a + .02), .36, .3, .5, 0, .2); zelt(k, (0, 1.45, 0), vieleck(1.42, n), 2.0, 6, 1, (.34, .1), .36)
    heil(k, (0, 1.5, .5), .17); [(raeucher(k, (e * .48, .05, .62), 1.1), beet_(k, (e * 1.5, 0, 1.35), 1.05, .8), laterne(k, (e * .55, .05, 1.95), .62), fahne(k, (e * 2.02, 0, 2.02), 1.75), behang(k, (e * 1.45, .7, .02), .24, .48)) for e in (1, -1)]; doktor(k, (.4, .06, 1.15), -.5, 1.05, WE, WE, T, True); doktor(k, (-.4, .06, 1.35), 1.2, 1.05); k.mark('spots', (0, 0, 2.0), PI)
def n45_siege_0(k):                                                     # Werkstatt der Wurfmaschinen: hohe offene Halle, Schleuder mit Räuchertöpfen, Kisten
    bod(k, 4.4, 4.4, GND, 18); pflaster(k, (.2, 0, .9), 3.4, 2.0); haus(k, (-.95, 0, -1.1), 1.9, 1.6, .8, 2, 0, 1.2, True, 'maske', 0., (-.6, .6), (.55, -.4, .9), .05, 4, True); [bx(k, BA, (x, 0, z), (.11, 1.25, .11)) for x in (.45, 1.65) for z in (-1.6, -.35)]; satt(k, (1.05, 1.25, -.98), 1.35, 1.25, .95, .16, 0, giebel=PU); [giebelfach(k, (e * .678 + 1.05, 1.28, -.98), 1.25, .95, e * PI / 2) for e in (1, -1)]; brt(k, (1.05, 0, -1.25), 5, .45, .95, 0, HO, HO2); lg(k, (1.05, 0, -.7), 1.0, .08)
    with k.at((.55, .05, .95), -.35):                                   # Schleuder
        [k.beam(HO2, (e * .3, .13, -.75), (e * .3, .13, .75), .1, .12, 0) for e in (1, -1)]; [bx(k, HO, (0, .08, z), (.7, .1, .1), ohne=()) for z in (-.6, .1, .6)]; [rad(k, (e * .4, .19, z), .19, 0, 0, BA, .07, HO) for e in (1, -1) for z in (-.48, .48)]; [(k.beam(BA, (e * .3, .18, .25), (e * .22, .85, .02), .08, .08, 0), k.beam(BA, (e * .3, .18, -.35), (e * .22, .85, .0), .07, .07, 0)) for e in (1, -1)]; k.rod(EI, (-.3, .84, .01), (.3, .84, .01), .035, 6); k.beam(HO, (0, .45, .5), (0, 1.35, -.62), .08, .09, 0); bx(k, ST2, (0, .22, .5), (.32, .3, .26), ohne=()); bx(k, T, (0, .34, .5), (.33, .08, .27), ohne=()); lat(k, [(.05, -.05), (.12, .0), (.13, .05)], HO2, 7, (0, 1.38, -.66), cap=0x3a2c26); glas_(k, (0, 1.4, -.66), 1.1)
    [glas_(k, (x, .05, z), 1.25, c) for x, z, c in ((1.5, .55, SUD), (1.72, .72, VIO), (1.5, .85, SUD))]; krat(k, (-1.6, .05, .4)); doktor(k, (-.45, .06, .85), 1.4, 1.05); doktor(k, (1.35, .06, 1.35), -2.4, 1.05); raeucher(k, (-.35, 0, -.1), .9, False); tisch(k, (-1.55, .05, 1.25), .75, .3); [fahne(k, (e * 2.02, 0, 2.0), 1.75) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
# ====================================================================== Bauten 2 × 2
def n45_tower_0(k):                                                     # Krähennest: Pfahlturm mit Augenstube und großem Hut
    bod(k, 2.85, 2.85, GND); [k.beam(BA, (x * .58, 0, z * .58), (x * .42, 1.35, z * .42), .1, .1, 0) for x in (1, -1) for z in (1, -1)]
    for r in range(4):
        with k.at((0, 0, 0), r * PI / 2): k.beam(BA2, (-.5, .3, .54), (.46, 1.05, .45), .06, .05, 0); k.beam(BA2, (.5, .3, .54), (-.46, 1.05, .45), .06, .05, 0); [auge(k, (e * .24, 1.75, .5), .13) for e in (1, -1)]; r == 0 and schnabel(k, (0, 1.5, .52), .27, .28, .5, 0, .16)
    bx(k, HO2, (0, 1.32, 0), (1.15, .08, 1.15), ohne=()); fach(k, (0, 1.4, 0), 1.0, .66, 1.0, 2, 0, 0, PU, False); zelt(k, (0, 2.06, 0), recht(1.42, 1.42), 1.35, 5, 1, (.22, .06)); [k.rod(HO, (x, 0, .98), (x, 1.36, .56), .022, 4) for x in (-.13, .13)]; [k.rod(HO, (-.13, .15 + i * .17, .934 - i * .0525), (.13, .15 + i * .17, .934 - i * .0525), .016, 4) for i in range(7)]
    raeucher(k, (.95, 0, .75), .9); doktor(k, (-.75, 0, .95), .5, 1.0); fahne(k, (-1.15, 0, -.85), 1.6); behang(k, (.503, 1.42, 0), .3, .5, PI / 2); behang(k, (-.503, 1.42, 0), .3, .5, -PI / 2); beet_(k, (.2, 0, 1.2), .8, .22, 0, (KRA,), 1)
def n45_tower_1(k):                                                     # Doktorturm: hoher Bruchsteinschaft, vorkragende Augenstube, hoher geknickter Hut
    bod(k, 2.85, 2.85, GND); bruch(k, (0, 0, 0), 1.25, .3, 1.25, ST2, 16); bruch(k, (0, .3, 0), 1.05, 1.5, 1.05, ST, 34); tuer(k, (0, 0, .64), .34, .6); [slitf(k, r) for r in range(4)]; bx(k, BA, (0, 1.76, 0), (1.42, .09, 1.42), ohne=())
    for r in range(4):
        with k.at((0, 0, 0), r * PI / 2): [k.beam(BA, (x, 1.45, .52), (x, 1.78, .68), .08, .08, 0) for x in (-.4, .4)]; [auge(k, (e * .3, 2.24, .65), .16) for e in (1, -1)]; schnabel(k, (0, 1.95, .67), .3, .34, .55, 0, .18) if r in (0, 2) else behang(k, (0, 2.5, .66), .26, .58)
    fach(k, (0, 1.84, 0), 1.3, .76, 1.3, 2, 0, 0, PU, False); zelt(k, (0, 2.6, 0), recht(1.78, 1.78), 1.75, 6, 1, (.3, .1)); [raeucher(k, (e * .75, 0, .85), .95, e > 0) for e in (1, -1)]; [fahne(k, (e * 1.15, 0, -.95), 1.7) for e in (1, -1)]; doktor(k, (-.2, 0, 1.15), .4, 1.05); beet_(k, (1.05, 0, -.1), .4, .8, 0, (VIO, KRA), 2)
def slitf(k, r):
    with k.at((0, 0, 0), r * PI / 2): [(pl(k, ST3, (0, y - .05, .52), (.22, .42, .025)), qd(k, GLOW, (0, y, .55), (.1, .32), 'g')) for y in ((1.0,) if r == 0 else (.55, 1.12))]
def n45_arms_0(k):                                                      # Schmiede der Masken und Klingen: offene Esse, Amboss, Maskenbrett
    bod(k, 2.85, 2.85, GND); haus(k, (-.5, 0, -.5), 1.25, 1.35, .78, 1, 0, 1.05, True, 'maske', 0., (), None, n=3); [bx(k, BA, (x, 0, z), (.08, .8, .08)) for x in (.25, 1.25) for z in (.15,)]; bx(k, ST2, (.75, 0, -1.05), (1.05, .8, .12)); satt(k, (.75, .8, -.45), 1.1, 1.2, .55, .12, 0, reihen=3, giebel=PU); bruch(k, (.85, 0, -.75), .6, .42, .45, ST2, 10); bx(k, EMBER, (.85, .42, -.7), (.42, .05, .3), m='g'); kamin(k, (.85, 1.0, -.85), 1.05, ST2, True, .3); k.mark('fire', (.85, .5, -.7)); anvil(k, (.65, 0, .3), .3); lat(k, [(.12, 0), (.14, .22), (.14, .26)], HO, 8, (1.15, 0, .5), cap=0x4a8f8a)
    with k.at((-.45, 0, .75)): [bx(k, HO2, (e * .5, 0, 0), (.05, .72, .05)) for e in (1, -1)]; bx(k, HO, (0, .28, 0), (1.05, .42, .04), ohne=()); [(k.ball(c, (x, .5, .05), (.08, .1, .05), 0, 0, (0, 0, 0)), k.cone(d, (x, .49, .08), .045, .24, 5, (PI / 2 + .5, 0, 0)), [perle(k, SUD, (x + e * .032, .53, .1), .018, 'g') for e in (1, -1)]) for x, c, d in ((-.33, LE, LE2), (0, STEEL, EI), (.33, 0x37343d, LE))]
    staender(k, (.9, 0, 1.0), -.2, .6, 'sword', 3); doktor(k, (.3, 0, .55), 1.6, 1.0, T, None, 0x37343d); fahne(k, (-1.2, 0, 1.15), 1.5); schild_(k, (.12, .85, .18), 0, .7)
def n45_know_0(k):                                                      # Kolleg: Bücherturm mit Sternrohr, Destille und Flaschenregal
    bod(k, 2.85, 2.85, GND); turm(k, (-.35, 0, -.45), 1.2, 2.25, 1.5, 0, (.28, .08), st=2, stein=.72, tuer_=True); haus(k, (.82, 0, -.27), .95, 1.1, .74, 1, 0, .85, True, 'fach', None, (0,), (.2, -.3, .7), n=2, rauch=True)
    with k.at((.8, 0, .55)): k.rod(HO2, (0, 0, 0), (0, .5, 0), .03, 5); [k.rod(HO2, (math.sin(a) * .2, 0, math.cos(a) * .2), (0, .42, 0), .018, 4) for a in (0, 2.1, 4.2)]; schlauch(k, [KU, T, KU], [(0, .42, -.3), (0, .55, -.05), (0, .68, .2), (0, .8, .42)], [.05, .055, .07, .08], 7); k.ball(SUD2, (0, .8, .42), .055, 0, m='g')
    regal(k, (-1.05, 0, .55), .62, .62, .55); destille(k, (-.6, 0, .95), .7, .2); doktor(k, (.25, 0, .85), .9, 1.05); book(k, (1.1, .02, 1.05), .7, -.4, .15, 0x5d3f6a); fahne(k, (1.22, 0, .2), 1.55); raeucher(k, (.25, 0, .3), .8, False)
# ====================================================================== Burg (4 × 4)
def n45_castle_0(k):                                                    # Quarantänefestung: Bruchsteinmauern, vier Huttürme, mächtiger Maskenbergfried, Tor als Schnabelmaske
    bod(k, 5.95, 5.95, GND, 22); S = 2.22
    for r in range(4):
        with k.at((0, 0, 0), r * PI / 2):
            if r: bruch(k, (0, 0, S), 3.6, 1.05, .3, ST, 26); [qd(k, GLOW, (x, .5, S + .155), (.09, .3), 'g') for x in (-1.0, 0, 1.0)]; wehr(k, (0, 1.05, S), 3.6)
            else: [(bruch(k, (e * 1.35, 0, S), 1.1, 1.05, .3, ST, 9), wehr(k, (e * 1.35, 1.05, S), 1.1)) for e in (1, -1)]
    for x in (1, -1):
        for z in (1, -1):
            with k.at((x * S, 0, z * S)): lat(k, [(.62, 0), (.55, .25), (.52, 1.35), (.62, 1.42), (.62, 1.5)], [ST2, ST, ST3, BA], 8, ph=PI / 8, cap=BA); lat(k, [(.58, 1.5), (.58, 1.98)], PU, 8, ph=PI / 8, cap=False); [bx(k, BA, (math.sin((i + .5) / 8 * TAU) * .58, 1.5, math.cos((i + .5) / 8 * TAU) * .58), (.07, .48, .07), (0, (i + .5) / 8 * TAU, 0)) for i in range(8)]; [auge(k, (math.sin(i / 4 * PI) * .536, 1.74, math.cos(i / 4 * PI) * .536), .12, i / 4 * PI) for i in range(8)]; zelt(k, (0, 1.98, 0), vieleck(.82, 8), 1.2, 4, 1, (x * .16, .04), .4); behang(k, (0, 1.3, .5), .28, .6) if z > 0 else behang(k, (0, 1.3, -.5), .28, .6, PI)
    with k.at((0, 0, S - .08)):                                         # Torhaus
        [bruch(k, (e * .58, 0, 0), .42, 1.3, .8, ST, 9) for e in (1, -1)]; bx(k, ST3, (0, .95, 0), (.8, .35, .8), ohne=()); vi(k, DU, rundP(.74, .93), .16); vi(k, HO2, rundP(.72, .9), .18); [qd(k, EI, (0, y, .19), (.7, .05)) for y in (.2, .55)]; fach(k, (0, 1.3, 0), 1.7, .6, .95, 4, 0, 0, PU); satt(k, (0, 1.9, 0), .95, 1.7, 1.15, .17, PI / 2); maske(k, (0, 1.93, .477), 1.7, 1.15, 0, .95); giebelfach(k, (0, 1.93, -.477), 1.7, 1.15, PI)
    haus(k, (0, .0, -.75), 2.1, 1.7, .85, 3, 0, 1.45, True, 'maske', 0., (-.65, .65), (.7, -.45, 1.0), .06, 4, True); turm(k, (-1.0, 0, -1.25), .75, 3.2, 1.25, 0, (-.16, .05), stein=1.8); beet_(k, (-1.15, 0, .85), 1.0, .6); beet_(k, (1.15, 0, .85), 1.0, .6, 0, (GELB, VIO, KRA)); ziehbrunnen(k, (.62, 0, 1.45), .75); [raeucher(k, (e * .5, 0, .4), 1.) for e in (1, -1)]; doktor(k, (-.45, 0, 1.3), .4, 1.05); [doktor(k, (e * 1.3, 1.05, S - .05), 0, 1.) for e in (1, -1)]; [fahne(k, (e * .68, 0, 2.86), 1.5) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def wehr(k, p, w):
    """Hölzerner Wehrgang: Zinnen mit Schieferkappen, dazwischen Spielerfarbe"""
    with k.at(p):
        bx(k, BA, (0, 0, 0), (w, .05, .42), ohne=()); m = max(2, round(w / .42))
        for i in range(m): x = -w / 2 + w * (i + .5) / m; c = T if i % 2 else PU; bx(k, c, (x, .05, .15), (.26, .24, .07)); lat(k, [(.19, 0), (0, .1)], SF, 4, (x, .29, .15), PI / 4, cap=False)
        k.rod(BA2, (-w / 2, .2, -.17), (w / 2, .2, -.17), .02, 4); [bx(k, BA2, (-w / 2 + w * i / m, .05, -.17), (.04, .16, .04)) for i in range(m + 1)]
# ====================================================================== Lager (3 × 2)
def n45_store_0(k):                                                     # Vorratsspeicher: zwei Maskengiebel, Säcke, Fässer, Kräuterböden
    bod(k, 4.35, 2.85, GND, 18); [haus(k, (x, 0, -.35), 1.35, 1.5, .74, s, 0, 1.0, True, a, 0., (), None, .05, 3) for x, s, a in ((-1.2, 1, 'fach'), (.25, 2, 'maske'))]; [bx(k, BA, (x, 0, z), (.08, .8, .08)) for x in (1.15, 2.0) for z in (-.95, .25)]; satt(k, (1.55, .8, -.35), .95, 1.25, .6, .12, 0, reihen=3, giebel=PU); [sck(k, (x, 0, z), 1.1, c) for x, z, c in ((1.35, -.6, 0xd2b98a), (1.6, -.55, 0xbfae84), (1.45, -.3, 0xd2b98a), (1.8, -.5, SALB))]; [fass(k, (x, 0, z), 1.) for x, z in ((1.75, .1), (1.45, .15))]; traufkraut(k, (-1.85, .66, .5), (-1.45, .66, .5), 3); traufkraut(k, (-.95, .66, .5), (-.55, .66, .5), 3)
    karren_(k, (-.5, 0, .95), 1.9, 1., 'ballen'); [krat(k, (x, 0, z)) for x, z in ((.85, .75), (1.1, .9))]; doktor(k, (.35, 0, .95), -.6, 1.05); raeucher(k, (-1.95, 0, .85), .85, False); fahne(k, (-1.95, 0, 1.2), 1.5); fahne(k, (2.02, 0, 1.15), 1.5)
def n45_wood_0(k):                                                      # Holzlager: Schuppen, Kräuterholz, Sägebock, Räucherspäne
    bod(k, 4.35, 2.85, GND, 18); haus(k, (-1.1, 0, -.4), 1.4, 1.35, .74, 1, 0, 1.05, True, 'maske', 0., (), (.4, -.4, .8), n=3, rauch=True); [bx(k, BA, (x, 0, z), (.09, .9, .09)) for x in (.1, 1.95) for z in (-1.0, .05)]; satt(k, (1.02, .9, -.48), 2.0, 1.15, .6, .15, 0, reihen=3, giebel=PU); stp(k, (.55, 0, -.55), 4, 4, .85, .085, PI / 2); brt(k, (1.5, 0, -.55), 6, .5, .85, PI / 2, HO, HO2); stp(k, (1.55, 0, .85), 2, 4, .95, .085); lg(k, (.1, .3, .75), 1.1, .09, .2); [k.beam(HO2, (.1 + s * .3 + e * .13, 0, .75), (.1 + s * .3 - e * .1, .42, .75), .05, .05, 0) for s in (1, -1) for e in (1, -1)]
    axe(k, (.62, .0, 1.05), .3, -.2, .5); doktor(k, (-.45, 0, .85), 1.4, 1.05); beet_(k, (-1.55, 0, .95), .75, .4, 0, (KRA, VIO), 2); fahne(k, (2.0, 0, .35), 1.5); laub(k, (-1.86, 0, -1.12), .75)
def n45_stone_0(k):                                                     # Steinbruch: helle Kalkbänke, Kran, Karren, Hütte
    bod(k, 4.35, 2.85, 0x9a977c, 18); [k.rock(mix(ST, ST3, k.R()), (x, 0, z), (a, b, c), 14) for x, z, a, b, c in ((-1.45, -.75, .62, .85, .5), (-.75, -.95, .55, 1.05, .42), (-.15, -.85, .45, .7, .4), (-1.85, -.2, .35, .5, .4))]; [bx(k, mix(ST, ST3, k.R()), (x, y, z), (.36, .22, .26), (0, k.R(-.1, .1), 0), ohne=()) for x, y, z in ((-.9, 0, .3), (-.5, 0, .35), (-.7, .22, .32), (-1.35, 0, .45), (.2, 0, .95))]
    haus(k, (1.36, 0, -.45), 1.25, 1.2, .72, 1, 0, .95, True, 'maske', 0., (), (.35, -.35, .7), n=3); k.beam(BA, (.25, 0, -.2), (.25, 1.35, -.2), .1, .1, 0); k.beam(BA, (.55, 1.25, -.35), (-.6, 1.6, .2), .08, .08, 0); k.beam(BA2, (.25, .75, -.2), (-.1, 1.42, -.03), .06, .06, 0); k.rod(ROPE, (-.55, 1.57, .18), (-.55, .82, .18), .012, 3); bx(k, ST3, (-.55, .6, .18), (.3, .22, .24), ohne=()); bx(k, T, (-.55, .598, .18), (.06, .226, .245), ohne=()); karren_(k, (.75, 0, .9), 1.2, 1., 'stein'); doktor(k, (-.2, 0, .85), -1.5, 1.05); doktor(k, (1.55, 0, .75), -.4, 1.05); fahne(k, (2.0, 0, 1.1), 1.5); raeucher(k, (1.95, 0, .45), .8, False)
# ====================================================================== Hafen (3 × 4)
def n45_harbor_0(k):                                                    # Quarantänehafen: Zollhaus mit Maskengiebel, Hutturm mit gelber Flagge, Kai, zwei Stege, Lazarettkahn
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bruch(k, (0, -.45, -.25), 4.35, .64, 1.05, ST2, 10); bx(k, ST3, (0, .13, .24), (4.39, .08, .12), ohne=()); pfl(k, (0, 0, -.25), 4.25, .95, ST3, ST, .4, .205); [steg(k, x, .62, .25, 2.7, (HO, tint(HO, .85)), HO2) for x in (-1.55, 1.55)]
    haus(k, (-.6, 0, -1.75), 1.7, 1.5, .8, 2, 0, 1.15, True, 'maske', 0., (-.55, .55), (.5, -.4, .9), .05, 4, True); turm(k, (1.25, 0, -1.75), .95, 2.3, 1.3, 0, (.2, .06), stein=.85, tuer_=True); gelbflagge(k, (.62, .2, .1), 1.7)
    with k.at((-.05, -.08, 1.6)):                                       # Kahn mit Zeltdach
        O = [(-.95, .06), (-.6, .7), (0, 1.), (.55, .8), (.95, .08)]; V = [(e * .36 * b * q, y, z * f) for y, q, f in ((-.14, .7, .92), (.16, 1., 1.)) for z, b in O for e in (-1, 1)]; m = len(O); F = []
        for i in range(m - 1): a = i * 2; b = a + 2 * m; F += [(a + 1, a + 3, b + 3, b + 1), (a + 2, a, b, b + 2)]
        k.add(V, F, HO2, jit=.06); k.add([(x * .93, y - .05, z) for x, y, z in V[2 * m:]], [(i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) for i in range(m - 1)], HO, jit=.05); [two_(k, [(e * .33, .5, z0), (e * .33, .5, z1), (0, .72, z1), (0, .72, z0)], c) for e in (1, -1) for z0, z1, c in ((-.45, -.15, T), (-.15, .15, WE), (.15, .45, T))]; [k.rod(BA, (e * .31, .1, z), (e * .31, .5, z), .016, 4) for e in (1, -1) for z in (-.42, .42)]; [krat(k, (x, .1, z), .7) for x, z in ((-.08, -.25), (.1, .15))]; doktor(k, (0, .1, .6), 0, .85)
    [raeucher(k, (x, .2, -.02), .9, x > 0) for x in (-1.15, .2)]; [fass(k, (x, .2, z)) for x, z in ((.35, -.5), (.62, -.55))]; krat(k, (-1.85, .2, -.45)); krat(k, (-1.6, .2, -.55)); doktor(k, (-.4, .22, -.3), .4, 1.05); doktor(k, (1.55, .28, 1.3), .2, 1.05); [fahne(k, (x, .2, -.05), 1.6) for x in (-2.02, 2.02)]; laterne(k, (-1.55, .28, 2.35), .5); laterne(k, (1.55, .28, 2.35), .5); k.mark('spots', (0, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n45_walls_c(k):                                                     # Pfosten: Bruchsteinpfeiler mit Farbband und Schieferhut
    k.ao = .6; k.aos = .5; stumpf(k, ST2, (0, 0, 0), .64, .64, .54, .54, .24); bx(k, ST, (0, .24, 0), (.48, .8, .48)); [bx(k, ST3, (x * .22, y, z * .22), (.12, .13, .12)) for x, z, y in ((1, 1, .3), (-1, 1, .55), (1, -1, .6), (-1, -1, .35))]; bx(k, T, (0, .88, 0), (.5, .13, .5), ohne=(0, 1)); bx(k, BA, (0, 1.03, 0), (.6, .06, .6), ohne=()); lat(k, [(.45, 1.09), (.2, 1.28), (.02, 1.62)], [SF, SF3], 4, ph=PI / 4, cap=False); perle(k, KU, (0, 1.64, 0), .05)
def n45_walls_a(k):                                                     # Mauerstück: Bruchsteinsockel, Fachwerkbrüstung mit Augenscharten, kleines Schieferdach
    k.ao = .6; k.aos = .35; bx(k, ST, (.375, 0, 0), (.75, .62, .36), ohne=(0, 1, 4, 5))
    for e in (1, -1):
        with k.at((.375, 0, 0), 0 if e > 0 else PI): [pl(k, (ST2, ST3)[i % 2], (x, y, .18), (.2, .12, .025)) for i, (x, y) in enumerate(((-.22, .08), (.14, .22), (-.1, .4), (.26, .44)))]; pl(k, BA, (0, .6, .13), (.75, .055, .05)); [pl(k, BA, (x, .64, .13), (.06, .32, .02)) for x in (-.34, .0)]; vi(k, BA, kreis(.085, 6, .19, .8), .135); vi(k, DU, kreis(.058, 6, .19, .8), .14)
    bx(k, PU, (.375, .62, 0), (.75, .34, .26), ohne=(0, 1, 4, 5)); [k.add([(0, .93, e * .26), (.75, .93, e * .26), (.75, 1.14, 0), (0, 1.14, 0)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], (SF, SF2)[e < 0], jit=.04) for e in (1, -1)]; [k.add([(0, .93, e * .26), (.75, .93, e * .26), (.75, .95, 0), (0, .95, 0)], [(3, 2, 1, 0) if e > 0 else (0, 1, 2, 3)], BA, jit=0) for e in (1, -1)]
def n45_gates(k):                                                       # Stadttor: zwei Huttürme, dazwischen ein Torbau als große Schnabelmaske
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 2.0, 0, 0)): bx(k, ST, (0, 0, 0), (.5, .62, .36)); bx(k, PU, (0, .62, 0), (.5, .34, .26)); [pl(k, BA, (0, .6, 0 + .13), (.5, .055, .04), 0)]; [k.add([(-.25, .93, e * .26), (.25, .93, e * .26), (.25, 1.14, 0), (-.25, 1.14, 0)], [(0, 1, 2, 3) if e > 0 else (3, 2, 1, 0)], SF, jit=.04) for e in (1, -1)]
        with k.at((s * 1.24, 0, 0)):
            stumpf(k, ST2, (0, 0, 0), .98, .98, .84, .84, .28); bruch(k, (0, .28, 0), .78, 1.2, .78, ST, 14); bx(k, BA, (0, 1.46, 0), (.96, .07, .96), ohne=()); fach(k, (0, 1.53, 0), .86, .44, .86, 2, 0, 0, PU, False)
            for r in range(4):
                with k.at((0, 0, 0), r * PI / 2): [auge(k, (e * .2, 1.76, .43), .1) for e in (1, -1)] if r % 2 == 0 else auge(k, (0, 1.76, .43), .11); r % 2 == 0 and behang(k, (0, 1.38, .4), .3, .66)
            zelt(k, (0, 1.97, 0), recht(1.16, 1.16), .95, 4, 1, (s * .14, .04), .3)
    bx(k, ST, (0, 1.28, 0), (1.72, .2, .66), ohne=())
    with k.at((0, 0, 0)):
        n = 8; P = [(-.73, 0)] + [(-math.cos(i / n * PI) * .73, .72 + math.sin(i / n * PI) * .5) for i in range(n + 1)] + [(.73, 0)]
        for e in (1, -1): Q = [(x, y, e * .31) for x, y in P]; q = [(-.86, 0, e * .31), (-.86, 1.3, e * .31), (.86, 1.3, e * .31), (.86, 0, e * .31)]; m = len(P); V = Q + q; h_ = m // 2; F = [tuple([m, m + 1] + list(range(h_, -1, -1))), tuple([m + 1, m + 2, h_]), tuple([m + 2, m + 3] + list(range(m - 1, h_ - 1, -1)))]; k.add(V, [f if e < 0 else f[::-1] for f in F], ST, jit=.03)
        k.add([(x, y, .31) for x, y in P] + [(x, y, -.31) for x, y in P], [(i, i + 1, len(P) + i + 1, len(P) + i)[::-1] for i in range(len(P) - 1)], ST2, jit=.03)
    fach(k, (0, 1.48, 0), 1.6, .3, .6, 4, 0, 0, PU, False); satt(k, (0, 1.78, 0), .6, 1.6, .85, .1, PI / 2, eo=.1, reihen=3); [maske(k, (0, 1.8, e * .303), 1.6, .85, 0 if e > 0 else PI, 1.1) for e in (1, -1)]
    with k.part('door', (0, 0, 0)): [bx(k, mix(HO, HO2, k.R()), (-.63 + i * .18, .04, 0), (.165, .74 + .38 * math.sin((i + .5) / 8 * PI), .08), ohne=()) for i in range(8)]; [bx(k, EI, (0, y, 0), (1.38, .06, .11), ohne=()) for y in (.22, .66)]; [bx(k, T, (x, .36, 0), (.3, .22, .12), ohne=()) for x in (-.35, .35)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_45|fhome_45_\d(_[bc])?|uniq_45|n45_\w+)$', n)}
