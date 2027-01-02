"""Zusatzteile für die Völker der Mitte (Deutscher Orden 33, Preußen 31, Österreicher 61, Polen-Litauen 22, Niederländer 42, Wehrmacht 20). Setzt auf stilbaukit.py auf, ändert dort nichts.
Umrisse (rechte Hälfte, unten nach oben)   u_treppe u_glocke u_hals u_schweif u_attika u_dreieck → schauwand(k, p, U, …) freie Schauwand mit Dicke
Häuser     giebelhaus (Schaugiebel vorn und hinten, Satteldach dazwischen) · mansarde (Mansarddach mit oder ohne Walm) · gaube · haube (welsche Haube, Zwiebel, mit Laterne) · rundhelm
Öffnungen  blende rauten schieber (Sprossenfenster) portal ladeluke
Zeichen    z_kreuz z_adler z_doppeladler z_loewe z_mond z_hammer z_pfeile (k, r)
Anlagen    muehle fluegel42 kanal graben_ kanone_ kugeln exerzieren schuetzen koppel werkhof_ holzhof_ kai_hof bruch_ marktplatz_ · tor_ (Stadttor aus Turm und Mitte)
Beton      beton wellblech sandsaecke draht netz_tarn antenne scheinwerfer"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilbaukit import *
WEISS, CREME, TINTE, KALK, KUPFER_G, LAUB = 0xf6efdd, 0xf1e6cc, 0x2a2428, 0xf2ecdd, 0x62a78c, 0x5f8f3a
# ====================================================================== Flächen und Schauwände
def dreiecke(P):
    """Vieleck mit Einbuchtungen (gegen den Uhrzeigersinn) in Dreiecke zerlegt"""
    I = list(range(len(P))); F = []; kr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    while len(I) > 3:
        for j in range(len(I)):
            u, v, w = I[j - 1], I[j], I[(j + 1) % len(I)]
            if kr(P[u], P[v], P[w]) > 1e-9 and not any(kr(P[u], P[v], P[q]) >= 0 and kr(P[v], P[w], P[q]) >= 0 and kr(P[w], P[u], P[q]) >= 0 for q in I if q not in (u, v, w)): F.append((u, v, w)); I.pop(j); break
        else:
            j = next((j for j in range(len(I)) if abs(kr(P[I[j - 1]], P[I[j]], P[I[(j + 1) % len(I)]])) <= 1e-9), None)
            if j is None: break
            I.pop(j)
    F.append(tuple(I)); return F
def teile(k, P, r=1., c=GOLD, z=.03, m='v'):
    P = [(x * r, y * r) for x, y in P]; a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])); P = P if a > 0 else P[::-1]; F = dreiecke(P); faces(k, [(x, y, z) for x, y in P], F, [rgb(c)] * len(F), m)
def spiegel(H): return list(H) + [(-x, y) for x, y in reversed(H) if abs(x) > 1e-6]
def u_treppe(w, h, n=4, unten=0.):
    """Treppengiebel: n Stufen je Seite, h = Höhe der obersten Stufe"""
    X = [w / 2 * (1 - i / (n + .55)) for i in range(n + 1)]; Y = [h * (i + 1) / (n + 1) for i in range(n + 1)]; H = [(X[0], -unten)]
    for i in range(n + 1): H.append((X[i], Y[i])); i < n and H.append((X[i + 1], Y[i]))
    return H
def u_dreieck(w, h, unten=0., u=.04): return [(w / 2 + u, -unten), (w / 2 + u, .06), (.0, h + .12)]
def u_glocke(w, h, unten=0.): return [(w / 2, -unten)] + [(w / 2 * a, h * b) for a, b in ((1, .1), (.8, .16), (.64, .27), (.56, .42), (.53, .6), (.44, .76), (.24, .9), (0, .95))]
def u_hals(w, h, unten=0.): return [(w / 2, -unten)] + [(w / 2 * a, h * b) for a, b in ((1, .08), (.9, .12), (.78, .2), (.62, .24), (.5, .32), (.5, .78), (.56, .8), (0, 1.0))]
def u_schweif(w, h, unten=0.): return [(w / 2, -unten)] + [(w / 2 * a, h * b) for a, b in ((1, .16), (.86, .18), (.78, .3), (.62, .42), (.58, .58), (.64, .62), (.44, .72), (.34, .84), (.2, .96), (0, 1.0))]
def u_attika(w, h, n=3, unten=0., spitz=.45):
    """Polnische Attika: gerade Brüstung, darüber eine Reihe geschweifter Zacken. Nicht gespiegelt: gibt den ganzen Umriss zurück"""
    P = [(w / 2, -unten)]; s = w / n
    for i in range(n):
        x = w / 2 - s * (i + .5); P += [(x + s * a, h * (1 - spitz) + h * spitz * b) for a, b in ((.5, .12), (.34, .18), (.26, .48), (.14, .6), (0, 1), (-.14, .6), (-.26, .48), (-.34, .18), (-.5, .12))][0 if i == 0 else 1:]
    return P + [(-w / 2, -unten)]
def schauwand(k, p, U, c=PUTZ, t=.16, ry=0, deckel=None, ganz=False, hinten=True, rand=None, rw=.08, m='v'):
    """Freistehende Wand mit Umriss U (rechte Hälfte oder ganz=True), Vorderseite bei z = p.z. deckel = Farbe der Oberkanten, rand = aufgesetzte Leisten längs des Umrisses"""
    P = U if ganz else spiegel(U); n = len(P); F = dreiecke(P); d = deckel if deckel is not None else tint(c, 1.1)
    with k.at(p, ry):
        V = [(x, y, 0) for x, y in P] + [(x, y, -t) for x, y in P]; G = list(F); C = [rgb(c)] * len(F)
        if hinten: G += [tuple(n + i for i in reversed(f)) for f in F]; C += [tint(c, .94)] * len(F)
        for i in range(n - 1): G.append((i, n + i, n + i + 1, i + 1)); C.append(tint(d, 1. if P[i][0] * 1 and abs(P[i][1] - P[i + 1][1]) < .02 else .92))
        faces(k, V, G, C, m); rand is not None and [leiste(k, rand, (a[0], a[1] - rw * .35, 0), (b[0], b[1] - rw * .35, 0), rw, .045) for a, b in zip(P, P[1:]) if math.dist(a, b) > .03 and max(a[1], b[1]) > .04]
def blende(k, p, w=.16, h=.5, ry=0, c=KALK, rahmen=None, schlitz=None, art='spitz', z=.026):
    """Flache Blendnische; schlitz = Farbe eines schmalen Fensters darin (GLUT leuchtet)"""
    O = bogenlinie(w, h, art, 4 if art == 'spitz' else 6)
    with k.at(p, ry):
        if rahmen is not None: Q = bogenlinie(w + .07, h + .05, art, 4 if art == 'spitz' else 6); faces(k, [(w / 2 + .035, -.0, z - .006)] + [(x, max(0, y), z - .006) for x, y in reversed(Q)] + [(-w / 2 - .035, -.0, z - .006)], [tuple(range(len(Q) + 2))], [rgb(rahmen)])
        faces(k, [(w / 2, 0, z)] + [(x, max(0.01, y), z) for x, y in reversed(O)] + [(-w / 2, 0, z)], [tuple(range(len(O) + 2))], [rgb(c)]); schlitz is not None and flach(k, schlitz, (0, h * .18, z + .006), w * .36, h * .44, m='g' if schlitz == GLUT else 'v')
def rauten(k, p, w, h, ry=0, c=TINTE, c2=0x96422f, n=None):
    """Band aus schwarz glasierten Rauten; p = Mitte unten"""
    n = n or max(1, round(w / h)); s = w / n
    with k.at(p, ry):
        for i in range(n): x = (i - (n - 1) / 2) * s; [faces(k, [(x + a * s * .48 * q, h / 2 + b * h / 2 * q, .012 + .005 * j) for a, b in ((1, 0), (0, 1), (-1, 0), (0, -1))], [(0, 1, 2, 3)], [rgb(f)]) for j, (q, f) in enumerate(((1, c), (.5, c2)))]
def schieber(k, p, w=.26, h=.46, ry=0, c=WEISS, licht=GLUT, laden=None, sturz=None, bank=True, n=2):
    """Hohes Sprossenfenster mit weißem Rahmen; laden = Farbe offener Läden, sturz = Farbe des Steins darüber"""
    with k.at(p, ry):
        flach(k, licht, (0, 0, .016), w, h, m='g'); [rel(k, c, (e * (w / 2 + .01), -.01, 0), .055, h + .03, .04, b=.008) for e in (1, -1)]; rel(k, c, (0, h - .02, 0), w + .07, .055, .045, b=.008); flach(k, c, (0, 0, .024), .022, h); [flach(k, c, (0, h * (i + 1) / (n + 1) - .01, .025), w, .022) for i in range(n)]
        bank and rel(k, sturz if sturz is not None else c, (0, -.07, 0), w + .14, .07, .08, b=.012); sturz is not None and rel(k, sturz, (0, h + .03, 0), w + .12, .09, .05, b=.012)
        if laden is not None: [rel(k, laden, (e * (w / 2 + .03 + w * .25), -.01, 0), w * .46, h + .03, .03, b=.008, m='t' if laden == T else 'v') for e in (1, -1)]
def portal(k, p, w=.5, h=.95, ry=0, c=T, rahmen=MARMOR2, giebel=True, licht=True, stufen=2, band=None):
    """Zweiflüglige Kassettentür mit Steinrahmen, Oberlicht und kleinem Giebel; c = T in Spielerfarbe"""
    m = 't' if c == T else 'v'; cc = tint(ZIEGEL, .6) if c == T else c
    with k.at(p, ry):
        hh = h * (.8 if licht else 1); flach(k, 0x2a1d18, (0, 0, .012), w, h); [rel(k, cc, (e * w * .25, .01, .01), w * .46, hh - .02, .03, b=.008, m=m) for e in (1, -1)]; [flach(k, tint(cc, .72), (e * w * .25, hh * y, .044), w * .28, hh * q, m=m) for e in (1, -1) for y, q in ((.1, .3), (.5, .38))]; licht and flach(k, GLUT, (0, hh + .03, .02), w * .88, h * .15, m='g')
        [rel(k, rahmen, (e * (w / 2 + .06), 0, 0), .14, h + .02, .09, b=.015) for e in (1, -1)]; rel(k, rahmen, (0, h, 0), w + .3, .11, .12, b=.015); knauf(k, GOLD, (.05, hh * .45, .06), .025)
        if giebel: schauwand(k, (0, h + .1, .13), [(w / 2 + .2, 0), (0, w * .32 + .06)], rahmen, .13, hinten=False)
        stufen and treppe(k, (0, -.02, 0), w + .34, stufen, c=rahmen, tief=.14, h=.07)
def ladeluke(k, p, w=.3, h=.4, ry=0, c=0x9a6a3c, rahmen=None, kran_=False, seil=.9):
    with k.at(p, ry):
        flach(k, 0x2a1d18, (0, 0, .012), w, h); [rel(k, c, (e * w * .76, .0, 0), w * .46, h, .03, b=.008) for e in (1, -1)]; rahmen is not None and rel(k, rahmen, (0, h, 0), w + .16, .08, .05, b=.01)
        if kran_: k.beam(EICHE2, (0, h + .2, -.1), (0, h + .2, .42), .08, .08, 0); k.beam(ROPE, (0, h + .18, .36), (0, h + .18 - seil, .36), .022, .022, 0); kiste(k, (0, h - .04 - seil, .36), .22, .3)
# ====================================================================== Zeichen (k, r)
def z_kreuz(k, r, c=TINTE, grund=WEISS, fuss=1.0):
    """Schlichtes Kreuz mit langem Fuß auf weißem Feld (Ordenszeichen)"""
    if grund is not None: flach(k, grund, (0, -r * 1.25, .026), r * 1.7, r * 2.3)
    flach(k, c, (0, -r * 1.1 * fuss, .034), r * .42, r * 1.95); flach(k, c, (0, r * .1, .036), r * 1.3, r * .42)
ADLER = [(.1, .62), (.24, .52), (.34, .74), (.62, .98), (.72, .72), (.92, .74), (.88, .46), (1.0, .36), (.84, .14), (.9, -.06), (.66, -.06), (.62, -.3), (.42, -.18), (.24, -.3), (.2, -.48), (.46, -.62), (.34, -.74), (.16, -.66), (.24, -.98), (0, -.86)]
def z_adler(k, r, c=TINTE, grund=None, krone_=False):
    """Heraldischer Adler als Umriss, Kopf nach links"""
    if grund is not None: flach(k, grund, (0, -r * 1.2, .022), r * 2.1, r * 2.35)
    teile(k, [(-.1, .62), (.1, .62)] + ADLER[1:] + [(-x, y) for x, y in reversed(ADLER[1:-1])], r, c, .032); teile(k, [(.1, .6), (.13, .84), (0, .98), (-.14, .92), (-.34, .82), (-.13, .76), (-.1, .6)], r, c, .033); krone_ and teile(k, [(.12, .98), (.16, 1.2), (.05, 1.08), (0, 1.24), (-.06, 1.08), (-.16, 1.2), (-.13, .96)], r, GOLD, .034)
def z_doppeladler(k, r, c=TINTE, grund=None):
    """Zwei Köpfe, ein Leib: nur als Umriss"""
    if grund is not None: flach(k, grund, (0, -r * 1.2, .022), r * 2.1, r * 2.35)
    teile(k, [(-.1, .6), (.1, .6)] + ADLER[1:] + [(-x, y) for x, y in reversed(ADLER[1:-1])], r, c, .032); [teile(k, [(e * .0, .52), (e * .22, .54), (e * .2, .8), (e * .28, .8), (e * .48, .88), (e * .28, 1.0), (e * .1, .96), (e * .04, .8)], r, c, .033) for e in (1, -1)]
LOEWE = [(-.55, -.9), (-.3, -.9), (-.14, -.42), (.1, -.5), (.14, -.9), (.4, -.9), (.42, -.3), (.3, .05), (.62, .02), (.9, .18), (.84, .36), (.5, .3), (.42, .42), (.8, .5), (.84, .68), (.44, .66), (.3, .94), (-.02, .98), (-.24, .74), (-.2, .4), (-.44, -.06), (-.66, .3), (-.5, .62), (-.66, .84), (-.9, .44), (-.84, -.05), (-.6, -.34)]
def z_loewe(k, r, c=GOLD): teile(k, LOEWE, r, c, .03)
def z_pfeile(k, r, c=GOLD): [(flach(k, c, (math.sin(a) * r * .1, -r * .8, .03 + .002 * i), r * .1, r * 1.5, rz=-a), teile(k, [(math.sin(a) * .7 - .16, math.cos(a) * .7 - .1), (math.sin(a) * .7 + .16, math.cos(a) * .7 - .1), (math.sin(a) * 1.0, math.cos(a) * 1.02)], r, c, .034 + .002 * i)) for i, a in enumerate((-.42, 0, .42))]
# ====================================================================== Dächer und Häuser
def giebelhaus(k, p, w, d, h, dh, U, wand=None, c=BACK, ry=0, deck=D_TON, t=.17, over=.1, hinten=True, deckel=None, rand=None, zier=None, kurve=1., giebelh=1.14, rw=.08, first='ziegel', sag=0.):
    """Haus mit Schaugiebel nach +z: w = Breite der Front, d = Tiefe, h = Traufe, dh = Dachhöhe. U(w, h) = Umriss, zier(k) schmückt den Giebel (Ursprung = Mitte auf Traufhöhe, Wandfläche). Gibt (Traufe, First) zurück"""
    with k.at(p, ry):
        (wand or wand_ziegel)(k, (0, 0, 0), w, h, d); dach(k, (0, h - .02, 0), d - .12, w, dh, PI / 2, over, .0, deck=deck, kurve=kurve, sag=sag, giebel=None, fach=False, rand=None, first=first)
        for e in (1, -1) if hinten else (1,):
            with k.at((0, h - .02, e * (d / 2)), 0 if e > 0 else PI): schauwand(k, (0, 0, .012), U(w + .03, dh * giebelh), c, t, deckel=deckel, rand=rand, rw=rw); zier and (k.at((0, 0, .012)).__enter__(), zier(k), k.st.pop())
    return p[1] + h, p[1] + h + dh
def mansarde(k, p, w, d, h, ry=0, over=.14, deck=DT, deck2=None, walm=True, yk=.62, fk=.36, wandc=PUTZ, grat=None, seite=.08, gesims=MARMOR2):
    """Mansarddach: unten steil, oben flach. fk = Anteil der Tiefe, den der steile Teil einnimmt; walm=False: gerade Giebel. deck2 = Deckung oben. Gibt die Firsthöhe zurück"""
    Z, X = d / 2 + over, w / 2 + (over if walm else seite); hk = h * yk; zk = Z * (1 - fk); dk = Z - zk; xk = X - dk if walm else X; r0 = max(.05, xk - zk * .9) if walm else X; deck2 = deck2 or deck; g = grat if grat is not None else (deck.c[0] if deck.m == 'v' else 0x6a6f78)
    with k.at(p, ry):
        gesims is not None and k.box(gesims, (0, -.1, 0), (w + 2 * (over if walm else seite) - .06, .09, d + 2 * over - .06), b=.02)
        for s in (0, PI):
            with k.at((0, 0, 0), s):
                decken(k, lambda x, f: (x, hk * (1 - f) ** 1.1, zk + dk * f), lambda f: xk + (X - xk) * f, deck); decken(k, lambda x, f: (x, hk + (h - hk) * (1 - f), zk * f + .03 * f), lambda f: r0 + (xk + .02 - r0) * f, deck2)
            if walm:
                with k.at((0, 0, 0), s + PI / 2): decken(k, lambda x, f: (x, hk * (1 - f) ** 1.1, xk + dk * f), lambda f: zk + dk * f, deck); decken(k, lambda x, f: (x, hk + (h - hk) * (1 - f), r0 + (xk - r0) * f + .03 * f), lambda f: max(.004, zk * f), deck2)
        [k.beam(g, (-xk, hk + .03, e * zk), (xk, hk + .03, e * zk), .09, .07, 0) for e in (1, -1)]; k.beam(g, (-r0 - .05, h + .03, 0), (r0 + .05, h + .03, 0), .12, .12, .02)
        for a in (1, -1):
            if walm: k.beam(g, (a * xk, hk + .03, -zk), (a * xk, hk + .03, zk), .09, .07, 0)
            for c in (1, -1):
                if walm: k.beam(g, (a * X, .02, c * Z), (a * xk, hk + .03, c * zk), .08, .08, 0); k.beam(g, (a * xk, hk + .03, c * zk), (a * r0, h + .02, 0), .08, .08, 0)
            if not walm: P = [(d / 2, -.02), (zk, hk), (0, h)]; Q = P + [(-z, y) for z, y in reversed(P[:-1])]; x = a * w / 2; I = tuple(range(len(Q))); faces(k, [(x, y, z) for z, y in Q], [I if a < 0 else tuple(reversed(I))], [rgb(wandc)]); [leiste(k, gesims or g, (a * (X - .0), y0, c * z0), (a * (X - .0), y1, c * z1), .12, .06, (a, 0, 0)) for c in (1, -1) for (z0, y0), (z1, y1) in (((Z, 0), (zk, hk)), ((zk, hk), (0, h)))]
    return p[1] + h
def gaube(k, p, w=.34, h=.4, ry=0, c=WEISS, deck=D_SCHIEFER, tief=.5, art='giebel', dh=None, licht=GLUT, rc=MARMOR2):
    """Dachgaube: p = Mitte unten der Stirn (muss vor der Dachfläche liegen), reicht tief nach hinten. art: giebel · rund · flach"""
    with k.at(p, ry):
        k.box(c, (0, 0, -tief / 2), (w, h, tief), b=0); flach(k, licht, (0, h * .2, .008), w * .6, h * .62, m='g'); flach(k, rc, (0, h * .2, .014), .02, h * .62); flach(k, rc, (0, h * .48, .015), w * .6, .02); dh = dh or w * .5
        if art == 'giebel': schauwand(k, (0, h, .03), [(w / 2 + .04, 0), (0, dh)], rc, .08, hinten=False); dach(k, (0, h, -tief / 2), tief, w, dh, PI / 2, .05, .0, deck=deck.neu(br=.24, la=.2), kurve=1, sag=0, giebel=None, fach=False, rand=None, first=None)
        elif art == 'rund': O = [(math.cos(a) * (w / 2 + .05), h + math.sin(a) * dh) for a in [i / 5 * PI / 2 for i in range(6)]]; schauwand(k, (0, 0, .03), O, rc, tief, deckel=deck.c[0] if deck.m == 'v' else 0x6a6f78, hinten=False, m='v')
        else: k.box(deck.c[0] if deck.m == 'v' else 0x6a6f78, (0, h, -tief / 2 + .03), (w + .1, .06, tief + .08), b=0)
WELSCH = ((1.16, 0), (1.1, .05), (1.02, .16), (.8, .28), (.5, .36), (.4, .4))
ZWIEBEL = ((.92, 0), (.9, .03), (1.08, .1), (1.18, .2), (1.1, .32), (.8, .44), (.46, .54), (.3, .62), (.24, .66))
def haube(k, p, r, h, c=KUPFER_G, art='welsch', n=8, laterne=True, wand=CREME, rippen=True, ph=0., zier='kugel', gesims=MARMOR2):
    """Turmhaube in Kupfer: welsch (Glocke) oder zwiebel, darüber Laterne mit Fenstern und kleiner Zwiebel. r = halbe Turmbreite, h = ganze Höhe. Gibt die Spitze zurück"""
    P = [(a * r, b * h * (1 if laterne else 1.5)) for a, b in (WELSCH if art == 'welsch' else ZWIEBEL)]; y = P[-1][1]; rl = P[-1][0]; dr = lambda Q, f: [dreh(k, [tint(c, f * q) for q in ((1.0, .94, 1.04, .97, 1.06, 1.)[i % 6] for i in range(len(Q)))], Q, n, r=(0, ph, 0))]
    with k.at(p):
        gesims is not None and dreh(k, [gesims, tint(gesims, 1.08)], [(r * 1.02, -.12), (r * 1.2, -.06), (r * 1.22, .02), (r * 1.0, .03)], n, r=(0, ph, 0)); dr(P, 1.)
        if rippen: [k.beam(tint(c, 1.18), (math.sin(a) * u[0] * 1.0, u[1], math.cos(a) * u[0]), (math.sin(a) * v[0], v[1], math.cos(a) * v[0]), .035, .035, 0) for a in [ph + i / n * TAU for i in range(n)] for u, v in zip(P, P[1:])]
        if laterne:
            hl = h * .2; dreh(k, [gesims or wand, wand, wand, gesims or wand], [(rl * 1.25, y - .02), (rl * 1.25, y + .05), (rl * .95, y + .05), (rl * .95, y + hl), (rl * 1.3, y + hl + .03)], n, r=(0, ph, 0)); [flach(k, GLUT, (math.sin(a) * rl * .97, y + .09, math.cos(a) * rl * .97), rl * .42, hl * .62, a, 'g') for a in [ph + (i + .5) / n * TAU for i in range(0, n, 2)]]; y += hl + .02; q = h - y; dr([(rl * 1.3, y), (rl * 1.1, y + q * .1), (rl * 1.3, y + q * .28), (rl * .9, y + q * .5), (rl * .3, y + q * .72), (.02, h)], 1.05)
        else: dr([(rl, y), (rl * .5, y + (h - y) * .5), (.02, h)], 1.)
        k.rod(GOLD, (0, h - .05, 0), (0, h + .28, 0), .018, 5); knauf(k, GOLD, (0, h + .06, 0), .06); zier == 'kreuz' and k.beam(GOLD, (-.09, h + .2, 0), (.09, h + .2, 0), .03, .03, 0); zier == 'hahn' and teile_wetter(k, h + .3)
    return p[1] + h + .25
def versetzt(f, p):
    def g(k):
        with k.at(p): f(k)
    return g
def teile_wetter(k, y): k.box(GOLD, (.04, y - .04, 0), (.2, .09, .015), b=0)
def eckig(k, p, w, h, c, d=None): k.box(c, p, (w, h, d or w), b=.02)
def pfeilerhelm(k, c, p, w=.1, h=.18): k.box(c, p, (w, h, w), b=0); k.cone(tint(c, 1.15), (p[0], p[1] + h, p[2]), w * .78, w * 1.3, 4, ph=PI / 4)
def schornstein(k, p, h=.7, w=.28, c=BACK, band=MARMOR2, rauch=True, toepfe=1):
    """Gemauerter Schornstein mit hellem Band, 90 Dreiecke; Rauch an der Mündung"""
    with k.at(p):
        k.box(c, (0, 0, 0), (w, h, w), b=0); k.box(band, (0, h * .72, 0), (w + .05, .05, w + .05), b=0); k.box(tint(c, .9), (0, h, 0), (w + .09, .08, w + .09), b=0); [k.cyl(TON, ((i - (toepfe - 1) / 2) * w * .5, h + .08, 0), w * .24, .14, 6, .85) for i in range(toepfe)]; flach_oben(k, 0x1c1512, (-(toepfe - 1) / 2 * w * .5, h + .225, 0), w * .17); rauch and k.mark('smoke', (-(toepfe - 1) / 2 * w * .5, h + .24, 0))
# ====================================================================== Wasser, Mühle
def kanal(k, p, w, d, ry=0, rand=BACK, c=WASSER, y=.05, seiten=(1, 1, 1, 1), rb=.14):
    """Wasserbecken mit gemauertem Rand (Gracht, Teich). seiten = vorn, rechts, hinten, links"""
    with k.at(p, ry):
        flach_oben_r(k, c, y, w, d); [flach_oben_r(k, tint(c, 1.25), y + .006, .3, .03, (k.R(-.4, .4) * w, k.R(-.3, .3) * d)) for _ in range(3)]
        for i, (L, q) in enumerate(((w, d), (d, w), (w, d), (d, w))):
            if seiten[i]:
                with k.at((0, 0, 0), i * PI / 2): k.box(tint(rand, k.R(.96, 1.05)), (0, 0, q / 2 + rb / 2), (L + 2 * rb, .12, rb), b=.015)
def sprossenfluegel(k, c=EICHE2, tuch=T, l=1.1, n=4, tief=.05):
    """Vier Windmühlenflügel um den Ursprung, drehen um z"""
    k.cyl(EICHE, (0, 0, -.12), .1, .26, 8, 1, (PI / 2, 0, 0)); knauf(k, GOLD, (0, 0, .16), .07)
    for i in range(n):
        a = i * TAU / n + .4
        with k.at((0, 0, tief)):
            k.st.append(k.st[-1] @ Matrix.Rotation(a, 4, 'Z')); k.beam(c, (0, 0, 0), (0, l, 0), .065, .05, 0); [k.beam(c, (-.02, l * y, .0), (.27, l * y, .0), .028, .028, 0) for y in (.3, .47, .64, .81, .98)]; k.beam(c, (.26, l * .28, 0), (.26, l * .99, 0), .032, .032, 0); O = [(.03, l * .3, .012), (.24, l * .3, .012), (.24, l * .95, .012), (.03, l * .95, .012)]; n_ = tuch == T
            for q in range(3): u, v = q / 3, (q + 1) / 3; y0, y1 = l * (.3 + .65 * u), l * (.3 + .65 * v); cc = WEISS if q == 1 else tuch; faces(k, [(.03, y0, .014), (.24, y0, .014), (.24, y1, .014), (.03, y1, .014), (.03, y0, -.014), (.24, y0, -.014), (.24, y1, -.014), (.03, y1, -.014)], [(0, 1, 2, 3), (7, 6, 5, 4)], [tint(ZIEGEL if cc == T else cc, .7 if cc == T else 1.)] * 2, 't' if cc == T else 'v')
            k.st.pop()
def muehle(k, p, r=.75, h=1.9, kopf=.55, c=0x9a6a3c, deck=D_SCHILF, fuss=.7, galerie=True, drehpunkt=None, l=1.1, band=MARMOR2):
    """Achtkantmühle: Backsteinfuß, Galerie, Achtkant mit Reet, drehbare Haube. drehpunkt = Ort der Flügelnabe (Teil sails) in Weltkoordinaten"""
    with k.at(p):
        dreh(k, [tint(BACK, .9), BACK, band, BACK], [(r * 1.06, 0), (r * 1.0, fuss * .7), (r * 1.02, fuss * .72), (r * .99, fuss * .86), (r * .98, fuss)], 8, r=(0, PI / 8, 0))
        if galerie: dreh(k, [EICHE, 0xa97a48, 0xa97a48], [(r * .9, fuss - .12), (r * 1.34, fuss - .03), (r * 1.36, fuss + .03), (r * .9, fuss + .03)], 8, r=(0, PI / 8, 0)); [(k.beam(EICHE2, (math.sin(a) * r * 1.3, fuss, math.cos(a) * r * 1.3), (math.sin(a) * r * 1.3, fuss + .24, math.cos(a) * r * 1.3), .04, .04, 0), k.beam(EICHE2, (math.sin(a) * r * 1.3, fuss + .24, math.cos(a) * r * 1.3), (math.sin(a + PI / 4) * r * 1.3, fuss + .24, math.cos(a + PI / 4) * r * 1.3), .035, .035, 0), k.beam(EICHE, (math.sin(a) * r * 1.0, fuss * .4, math.cos(a) * r * 1.0), (math.sin(a) * r * 1.25, fuss - .04, math.cos(a) * r * 1.25), .05, .05, 0)) for a in [(i + .5) / 8 * TAU for i in range(8)]]
        spitzdach(k, (0, fuss, 0), r, h - fuss, n=8, deck=deck, spitze=False, R=lambda f: r * (.6 + .36 * f), Y=lambda f: (h - fuss) * (1 - f)); q = r * .66; dreh(k, [EICHE2, WEISS], [(q, h - .08), (q * 1.08, h - .04), (q * 1.08, h + .04), (q * .9, h + .05)], 8, r=(0, PI / 8, 0))
        with k.at((0, h + .02, 0)): rohr(k, 0x6a4a30, [(0, .18, -q * 1.15, q * .5, .12), (0, .22, -q * .6, q * .86, kopf * .5), (0, .25, q * .3, q * .84, kopf * .56), (0, .25, q * 1.12, q * .6, kopf * .44)], 8, 1, up=(0, 1, 0)); k.beam(EICHE2, (0, .2, -q), (0, -h * .55, -q * 1.9), .06, .06, 0); [k.beam(EICHE2, (e * q * .7, .1, -q * .6), (0, -h * .5, -q * 1.85), .04, .04, 0) for e in (1, -1)]
    if drehpunkt:
        k.beam(EICHE, (p[0], p[1] + h + .22, p[2] + .1), (drehpunkt[0], drehpunkt[1], drehpunkt[2] - .04), .13, .13, 0)
        with k.part('sails', drehpunkt): sprossenfluegel(k, l=l)
# ====================================================================== Geräte und Höfe
def kanone_(k, p, ry=0, s=1., c=0xb0803a, holz=EICHE2, rad=0x9a6a3c):
    """Feldgeschütz auf Räderlafette als Zier"""
    with k.at(p, ry, s): [rad_(k, (e * .2, .2, 0), .2, 0, rad, 8, .045) for e in (1, -1)]; k.beam(holz, (0, .24, .08), (0, .05, -.55), .13, .1, 0); k.rod(holz, (-.22, .2, 0), (.22, .2, 0), .03, 5); dreh(k, [c, tint(c, 1.15), c, tint(c, 1.2), c, 0x1c1814], [(.0, -.3), (.09, -.26), (.085, -.1), (.07, .15), (.06, .45), (.075, .48), (.03, .48)], 8, p=(0, .32, 0), r=(PI / 2 - .1, 0, 0))
def kugeln(k, p, r=.055, c=0x3c4048):
    [knauf(k, c, (p[0] + x * r * 2, p[1] + r + y * r * 1.5, p[2] + z * r * 2), r * 1.15) for x, y, z in ((-1, 0, -.5), (0, 0, -.5), (1, 0, -.5), (-.5, 0, .5), (.5, 0, .5), (-.5, 1, 0), (.5, 1, 0), (0, 2, 0))]
def gewehrpyramide(k, p, r=.2, h=.62):
    with k.at(p): [(k.beam(EICHE2, (math.sin(a) * r, 0, math.cos(a) * r), (math.sin(a) * r * .25, h * .6, math.cos(a) * r * .25), .035, .04, 0), k.beam(0x6d737c, (math.sin(a) * r * .3, h * .55, math.cos(a) * r * .3), (-math.sin(a) * r * .2, h * 1.15, -math.cos(a) * r * .2), .022, .022, 0)) for a in (0, 2.1, 4.2)]
def zaun_latten(k, a, b, h=.36, c=WEISS, pf=None):
    """Lattenzaun, 2 Riegel, flache Latten"""
    L = math.dist(a, b); n = max(2, round(L / .15)); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry): [k.box(tint(c, .9), (0, h * y, -.015), (L, .035, .025), b=0) for y in (.25, .68)]; [k.box(tint(c, k.R(.94, 1.04)), (-L / 2 + L * (i + .5) / n, 0, .01), (.06, h * (1 if i % 2 else 1.08), .02), b=0) for i in range(n)]
def mauerchen(k, a, b, h=.3, c=BACK, deckel=MARMOR2, t=.14):
    L = math.dist(a, b); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry): k.box(c, (0, 0, 0), (L, h, t), b=0); deckel is not None and k.box(deckel, (0, h, 0), (L + .04, .05, t + .06), b=0); [rel(k, tint(c, k.R(.85, 1.2)), (k.R(-.42, .42) * L, k.R(.03, h - .12), t / 2), .18, .07, .015, b=.005) for _ in range(max(1, round(L * 2)))]
def holzhaufen(k, p, ry=0, s=1.): 
    with k.at(p, ry, s): [k.cyl(k.pick([0x8a5f38, 0x7a5230, 0x9a6e42]), (-.5, .1 + .17 * j, (i - (3 - j) / 2) * .2), .1, 1., 7, 1, (0, 0, -PI / 2)) for j in range(3) for i in range(4 - j)]
def faesser(k, P, c=EICHE2): [fass(k, p, s, c) for *p, s in P]
def laden_(k, p, ry=0, w=1.15, deck=D_TUCH, ware=((0xd0342c, 0xe6a52e), (0x7fae4a, 0xf2ead2)), holz=EICHE2): marktstand(k, p, w, ry, deck, ware, holz)
def kai_stein(k, c=BACK, c2=None, belag=None): kai(k, c, c2 or (tint(c, .85), tint(c, 1.15), tint(c, .95)), belag=belag)
def frachtschiff(k, p, ry=0, l=1.5, c=0x7a4f2c, band=T, mast=1.5, tuch=True):
    """Kleines Frachtschiff mit geschlossenem Deck, gerefftem Segel und Wimpel; p = Wasserlinie"""
    with k.at(p, ry):
        N = 7; X = [(-1 + 2 * i / (N - 1)) for i in range(N)]; B = lambda q: .3 * l * (1 - abs(q) ** 3) ** .5 if abs(q) < 1 else .02; Y = lambda q: .22 + .16 * abs(q) ** 2; V, F, C = [], [], []
        for q in X: z = q * l / 2; b = max(.03, B(q)); V += [(0, -.2, z * .8), (b * .8, -.02, z * .95), (b, Y(q), z), (-b, Y(q), z), (-b * .8, -.02, z * .95)]
        for i in range(N - 1):
            o, u = i * 5, i * 5 + 5; F += [(o, o + 1, u + 1, u), (o + 1, o + 2, u + 2, u + 1), (o + 2, o + 3, u + 3, u + 2), (o + 3, o + 4, u + 4, u + 3), (o + 4, o, u, u + 4)]; C += [tint(c, .7), c, 0xb88a54, c, tint(c, .7)]
        faces(k, V, F, [rgb(x) for x in C]); G = [(s * max(.03, B(q)) * 1.01, Y(q) + .0, q * l / 2) for s in (1,) for q in X]; [[k.beam(tint(ZIEGEL, .6) if band == T else band, (s * a[0], a[1], a[2]), (s * b[0], b[1], b[2]), .05, .08, 0, m='t' if band == T else 'v') for a, b in zip(G, G[1:])] for s in (1, -1)]
        k.rod(EICHE, (0, .2, .05), (0, mast, .05), .035, 6, .7); k.beam(EICHE2, (-.4 * l, mast * .78, .07), (.4 * l, mast * .78, .07), .04, .04, 0); tuch and rohr(k, 0xeee2c8, [(-.36 * l, mast * .74, .07, .04, .05), (0, mast * .72, .07, .05, .08), (.36 * l, mast * .74, .07, .04, .05)], 7, 1, up=(0, 1, 0)); wimpel(k, (0, mast - .08, .05), .34, .16); kiste(k, (0, .22, -.3 * l + .1), .22, .2); [k.beam(ROPE, (0, mast * .95, .05), (s * .2 * l, .3, z), .014, .014, 0) for s in (1, -1) for z in (-.25 * l, .3 * l)]
def tor_(k, arm, turm_, mitte, bh=1.28, c=EICHE2, band=EISEN, blatt=None):
    """Stadttor ±2,25 × ±0,82: Mauerstümpfe aus arm(k), turm_(k, e) je Seite (Ursprung x = ±1,25), mitte(k) über dem Durchgang, bewegliches Teil door"""
    for e in (0, PI):
        with k.at((0, 0, 0), e):
            with k.at((1.5, 0, 0)): arm(k)
    k.ao, k.aos = .9, .74
    for e in (1, -1):
        with k.at((e * 1.25, 0, 0)): turm_(k, e)
    mitte(k)
    with k.part('door', (0, 0, 0)):
        if blatt: blatt(k)
        else: k.box(EICHE3, (0, 0, 0), (1.5, 1.17, .05), b=0); [[rel(k, c, (-.75 + 1.5 * (i + .5) / 8, 0, q * .025), .18, 1.18, .03, 0 if q > 0 else PI) for i in range(8)] for q in (1, -1)]; [[rel(k, band, (0, y, q * .05), 1.48, .08, .02, 0 if q > 0 else PI) for y in (.22, .85)] for q in (1, -1)]; [knauf(k, GOLD, (e * .14, .55, .06), .04) for e in (1, -1)]
def beidseitig(k, f):
    """f(k) für Vorder- und Rückseite (z > 0 gedacht)"""
    for e in (0, PI):
        with k.at((0, 0, 0), e): f(k)
def rampe(k, x0, x1, z0, z1, y0, c=0xa97a48, n=5):
    """Schräge Bohlenrampe von (z0, y0) hinunter nach (z1, 0)"""
    faces(k, [(x0, y0, z0), (x1, y0, z0), (x1, .02, z1), (x0, .02, z1), (x0, 0, z0), (x1, 0, z0)], [(0, 3, 2, 1), (1, 2, 5), (0, 4, 3)], [rgb(c), tint(c, .7), tint(c, .7)]); [k.box(EICHE, ((x0 + x1) / 2, y0 + (0 - y0) * (i + .5) / n - .01, z0 + (z1 - z0) * (i + .5) / n), (abs(x1 - x0), .035, .05), b=0) for i in range(n)]
# ====================================================================== Militär des 20. Jahrhunderts
def beton(k, p, w, h, d, c=0x9c9d98, zu=.0, fugen=True, flecken=5):
    """Betonkörper mit Schalungsfugen und dunklen Flecken"""
    with k.at(p):
        kern(k, c, w, h, d, zu=zu)
        for L, t, ry in ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2)):
            with k.at((0, 0, 0), ry): m = max(1, round(h / .3)); fugen and [flach(k, tint(c, .82), (0, h * i / m, t / 2 - zu * h * i / m + .008), L - 2 * zu * h * i / m, .018) for i in range(1, m)]; [flach(k, tint(c, k.R(.74, .9)), (k.R(-.4, .4) * L, k.R(.05, .7) * h, t / 2 - zu * h * .0 + .006 if not zu else t / 2 - .0), k.R(.1, .24), k.R(.06, .16)) for _ in range(flecken if not zu else 0)]
def wellblech(k, p, r, l, ry=0, c=0x8b9087, h=None, stirn=0x6d7368, tor=True, n=8, rost=True):
    """Tonnenhalle aus Wellblech, Achse entlang z (Tor nach +z); l = Länge, h = Scheitelhöhe"""
    h = h or r; m = max(4, round(l / .15)); O = [(math.cos(a) * r, math.sin(a) * h) for a in [i / n * PI for i in range(n + 1)]]; V, F, C = [], [], []
    with k.at(p, ry):
        for j in range(m):
            z0, z1 = l / 2 - l * j / m, l / 2 - l * (j + 1) / m; q = 1. if j % 2 else 1.03; o = len(V); V += [(x * q, y * q, z) for z in (z0, z1) for x, y in O]; cc = tint(c if not rost or k.R() > .12 else 0x8a5f44, k.R(.94, 1.05) * (1.06 if j % 2 == 0 else .88)); F += [(o + i, o + n + 1 + i, o + n + 2 + i, o + i + 1) for i in range(n)]; C += [cc] * n
        faces(k, V, F, C)
        for e in (1, -1): I = tuple(range(n + 1)); faces(k, [(x * .97, y * .97, e * (l / 2 - .05)) for x, y in O], [I if e > 0 else tuple(reversed(I))], [rgb(stirn)])
        if tor: z = l / 2 - .05; flach(k, 0x24272a, (0, 0, z + .01), r * .96, h * .72); [rel(k, 0x5d6359, (e * r * .5, 0, z), r * .44, h * .72, .05, b=.01) for e in (1, -1)]; rel(k, 0x4a4d54, (0, h * .72, z), r * 1.5, .07, .07, b=.01)
def sandsaecke(k, a, b, reihen=3, c=(0xa69a78, 0x978b6a, 0xb3a683), t=.16):
    """Mauer aus Sandsäcken von a nach b (x, z)"""
    L = math.dist(a, b); ry = math.atan2(-(b[1] - a[1]), b[0] - a[0]); n = max(1, round(L / .26))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry): [k.box(tint(k.pick(c), k.R(.92, 1.06)), (-L / 2 + L * (i + (.5 if j % 2 == 0 else .25 + .5 * (i % 2 == 0) * 0 + .25)) / n + (0 if j % 2 == 0 else -.04), .105 * j, 0), (L / n * .97, .12, t), (k.R(-.06, .06), k.R(-.08, .08), 0), b=.03) for j in range(reihen) for i in range(n)]
def draht(k, a, b, h=.5, n=None):
    """Stacheldraht auf Holzpfosten"""
    L = math.dist(a, b); n = n or max(1, round(L / .7)); q = lambda t, y: (a[0] + (b[0] - a[0]) * t, y, a[1] + (b[1] - a[1]) * t); [k.beam(0x6a5a44, q(i / n, 0), q(i / n, h), .05, .05, 0) for i in range(n + 1)]; [k.beam(0x6d737c, q(i / n, h * u), q((i + 1) / n, h * v), .014, .014, 0) for i in range(n) for u, v in ((.35, .35), (.65, .65), (.92, .92), (.2, .92), (.92, .2))]
def antenne(k, p, h=2., r=.1, n=5):
    """Stahlgittermast"""
    with k.at(p): [k.beam(0x5d6359, (x * r, 0, z * r), (x * r * .3, h, z * r * .3), .028, .028, 0) for x in (1, -1) for z in (1, -1)]; [(k.beam(0x6d7368, (-r * (1 - .7 * i / n), h * i / n, r * (1 - .7 * i / n)), (r * (1 - .7 * (i + 1) / n), h * (i + 1) / n, r * (1 - .7 * (i + 1) / n)), .018, .018, 0), k.beam(0x6d7368, (r * (1 - .7 * i / n), h * i / n, r * (1 - .7 * i / n)), (r * (1 - .7 * (i + 1) / n), h * (i + 1) / n, -r * (1 - .7 * (i + 1) / n)), .018, .018, 0)) for i in range(n)]
def scheinwerfer(k, p, ry=0, s=1., rx=-.5):
    with k.at(p, ry, s): k.cyl(0x4a4d54, (0, 0, 0), .12, .1, 7); [k.beam(0x4a4d54, (e * .16, .08, 0), (e * .17, .32, 0), .03, .03, 0) for e in (1, -1)]; dreh(k, [0x565c52, 0x6d7368, 0x565c52], [(.0, -.12), (.12, -.08), (.16, .06), (.14, .07)], 9, p=(0, .32, 0), r=(PI / 2 + rx, 0, 0)); dreh(k, GLUT, [(.13, .066), (0, .075)], 9, 'g', p=(0, .32, 0), r=(PI / 2 + rx, 0, 0))
def tarnnetz(k, p, w, d, h=.9, ry=0, farben=(0x66704a, 0x565f3e, 0x7a7c54)):
    """Tarnnetz auf vier Stangen"""
    with k.at(p, ry): n = 5; V = [((i / n - .5) * w, h - .16 * math.sin(i / n * PI) * math.sin(j / n * PI) + k.R(-.03, .03), (j / n - .5) * d) for j in range(n + 1) for i in range(n + 1)]; F = [(j * (n + 1) + i, (j + 1) * (n + 1) + i, (j + 1) * (n + 1) + i + 1, j * (n + 1) + i + 1) for j in range(n) for i in range(n)]; faces(k, V, F, [tint(k.pick(farben), k.R(.9, 1.1)) for _ in F]); faces(k, [(x, y - .012, z) for x, y, z in V], [tuple(reversed(f)) for f in F], [tint(farben[1], .6)] * len(F)); [k.rod(EICHE2, (x * w / 2, 0, z * d / 2), (x * w / 2, h + .03, z * d / 2), .025, 5) for x in (1, -1) for z in (1, -1)]
def kanister(k, p, ry=0, c=0x5d6650):
    with k.at(p, ry): k.box(c, (0, 0, 0), (.1, .2, .16), b=.015); k.box(tint(c, .8), (0, .2, 0), (.03, .03, .09), b=0)
def munition(k, p, ry=0, s=.34, c=0x666c50):
    with k.at(p, ry): k.box(c, (0, 0, 0), (s * 1.4, s * .5, s * .7), b=.01); [flach(k, tint(c, .7), (x * s, 0, s * .352), .03, s * .5) for x in (-.45, .45)]; flach(k, tint(c, 1.5), (0, s * .18, s * .353), s * .5, s * .12)
# ====================================================================== Barock: Putzbauten, Risalit, Parade (Preußen, Österreich)
def putzbau(k, p, w, d, h, c=CREME, n=3, etagen=((.22, .5),), lis=None, sock=0xa9a295, ges=MARMOR2, skip=(), seiten=1, fw=.24, laden=None, sturz=None, hinten=False, ry=0, band=None, quader=False, so=.16, rc=WEISS):
    """Verputzter Baukörper in strenger Ordnung: Sockel, n Fensterachsen je Etage (Höhe, Fensterhöhe), Lisenen lis zwischen den Achsen, Gesims oben. skip = Achsen ohne Fenster im Erdgeschoss (Tür)"""
    with k.at(p, ry):
        k.box(sock, (0, -.02, 0), (w + .1, so + .02, d + .1), b=.02); kern(k, c, w, h, d); ges is not None and k.box(ges, (0, h - .1, 0), (w + .14, .1, d + .14), b=.02); band is not None and [k.box(band, (0, y, 0), (w + .05, .06, d + .05), b=0) for y in [(a[0] + a[1] + b[0]) / 2 - .02 for a, b in zip(etagen, etagen[1:])]]
        for L, t, a, m in ((w, d, 0, n), (d, w, PI / 2, seiten), (d, w, -PI / 2, seiten), (w, d, PI, n if hinten else 0)):
            with k.at((0, 0, 0), a):
                for i in range(m):
                    x = -L / 2 + L * (i + .5) / m
                    for j, (y, fh) in enumerate(etagen): (a == 0 and j == 0 and i in skip) or schieber(k, (x, y, t / 2), fw, fh, 0, rc, laden=laden, sturz=sturz if a == 0 else None, bank=a == 0, n=2 if fh > .42 else 1)
                if lis is not None and a != PI: [rel(k, lis, (q * (L / 2 - .07), so, t / 2), .14, h - so - .08, .04, b=.01) for q in (1, -1)]; a == 0 and [rel(k, lis, (-L / 2 + L * i / m, so, t / 2), .09, h - so - .08, .03, b=.008) for i in range(1, m)]
def risalit(k, p, w, h, dh=.4, d=.2, c=CREME, rahmen=MARMOR2, zeichen=None, saeulen=0, feld=None, feldm='v', deck=None, tief=.9, sr=.075, hs=None, ry=0):
    """Mittelvorbau mit Dreiecksgiebel; p = Mitte vorn unten (Vorderfläche). saeulen > 0: freie Säulen statt Wand"""
    with k.at(p, ry):
        if saeulen: [saeule(k, (-w / 2 + .1 + (w - .2) * i / (saeulen - 1), 0, -.1), h - .14, sr, 'dorisch', rahmen) for i in range(saeulen)]; k.box(rahmen, (0, h - .14, -d / 2), (w + .04, .14, d), b=0)
        else: kern_at(k, c, (0, 0, -d / 2), w, h, d); [rel(k, rahmen, (e * (w / 2 - .07), .1, 0), .13, h - .15, .04, b=.01) for e in (1, -1)]
        k.box(rahmen, (0, h, -d / 2), (w + .16, .07, d + .14), b=0); schauwand(k, (0, h + .07, .0), [(w / 2 + .04, 0), (0, dh)], feld if feld is not None and feldm == 'v' else c, d, hinten=False); feldm == 't' and faces(k, [(-w / 2 + .1, h + .09, .012), (w / 2 - .1, h + .09, .012), (0, h + .07 + dh * .84, .012)], [(0, 1, 2)], [tint(ZIEGEL, .7)], 't')
        [leiste(k, rahmen, (e * (w / 2 + .1), h + .06, .0), (0, h + dh + .1, .0), .1, .1) for e in (1, -1)]
        dach(k, (0, h + .06, -tief / 2 - .02), tief, w, dh, PI / 2, .1, .0, deck=(deck or D_SCHIEFER).neu(br=.28, la=.26), kurve=1, sag=0, giebel=None, fach=False, rand=None, first=None)
        if zeichen: k.at((0, h + .07 + dh * .36, .01)).__enter__(); zeichen(k); k.st.pop()
def kern_at(k, c, p, w, h, d): k.at(p).__enter__(); kern(k, c, w, h, d); k.st.pop()
def formbaum(k, p, s=1., art='kugel', c=0x4f7a35, topf=None):
    """Geschnittener Zierbaum: kugel (auf Stamm) | kegel | zwei (Kugeln übereinander); topf = Farbe eines Kübels"""
    with k.at(p, 0, s):
        y = 0
        if topf is not None: k.box(topf, (0, 0, 0), (.26, .22, .26), b=0); k.box(WEISS, (0, .2, 0), (.3, .04, .3), b=0); y = .22
        if art == 'kegel': dreh(k, [c, tint(c, 1.12), tint(c, .95), tint(c, 1.2)], [(.17, y), (.2, y + .08), (.1, y + .5), (0, y + .78)], 8)
        else: k.rod(EICHE2, (0, y, 0), (0, y + .36, 0), .03, 5); kugel(k, c, (0, y + .5, 0), (.2, .2, .2), 8); art == 'zwei' and kugel(k, tint(c, 1.1), (0, y + .8, 0), (.13, .13, .13), 7)
def schilderhaus(k, p, ry=0, c=(WEISS, TINTE), h=.95, s=1.):
    """Schilderhaus mit Sparrenstreifen; eine der Farben darf T sein"""
    with k.at(p, ry, s):
        w, d = .42, .38; k.box(EICHE2, (0, 0, 0), (w + .08, .06, d + .08), b=0); n = 5
        for a, L, t in ((PI / 2, d, w), (-PI / 2, d, w), (PI, w, d)):
            with k.at((0, .06, 0), a):
                for i in range(n): y0, y1 = h * i / n, h * (i + 1) / n; q = .13 if a != PI else 0; cc = c[i % 2]; m = 't' if cc == T else 'v'; faces(k, [(-L / 2, y0, t / 2), (L / 2, y0 + (q if i else 0), t / 2), (L / 2, min(h, y1 + q), t / 2), (-L / 2, y1, t / 2)], [(0, 1, 2, 3)], [tint(ZIEGEL, .7) if cc == T else rgb(cc)], m)
        [k.box(c[0] if c[0] != T else WEISS, (e * (w / 2 - .03), .06, d / 2 - .03), (.07, h, .07), b=0) for e in (1, -1)]; flach(k, 0x241a18, (0, .06, -d / 2 + .02), w - .04, h); k.box(c[0] if c[0] != T else WEISS, (0, h - .06, d / 2 - .03), (w, .12, .07), b=0); spitzdach(k, (0, h + .05, 0), .36, .3, n=4, deck=Deck('blech', [TINTE], br=.4), spitze=True)
def soldat(k, p, ry=0, c=T, hose=WEISS, hut='mitra', z=GOLD, s=1.):
    """Angetretener Soldat als kleine Figur (rund 90 Dreiecke), Gewehr geschultert. hut: mitra | dreispitz | fell | helm"""
    m = 't' if c == T else 'v'; cc = tint(ZIEGEL, .62) if c == T else c
    with k.at(p, ry, s):
        [k.box(hose, (e * .055, 0, 0), (.08, .27, .1), b=0) for e in (1, -1)]; k.box(cc, (0, .24, 0), (.24, .28, .16), b=0, m=m); [k.box(cc, (e * .15, .28, .01), (.07, .24, .1), b=0, m=m) for e in (1, -1)]; flach(k, hose, (0, .27, .084), .07, .24); k.box(0xe6b894, (0, .52, 0), (.13, .14, .13), b=0)
        if hut == 'mitra': dreh(k, [z, tint(z, 1.15)], [(.1, .64), (.075, .78), (0, .95)], 5)
        elif hut == 'fell': dreh(k, [0x2e2624, 0x3a302c, 0x2e2624], [(.085, .62), (.105, .74), (.09, .88), (0, .92)], 6)
        elif hut == 'stahl': dreh(k, [tint(z, .75), z, tint(z, 1.1), tint(z, 1.2)], [(.115, .6), (.118, .64), (.1, .72), (.06, .78), (0, .795)], 8)
        elif hut == 'helm': dreh(k, [z, tint(z, 1.1)], [(.13, .62), (.09, .66), (.07, .74), (0, .78)], 7)
        else: dreh(k, [TINTE, TINTE, TINTE], [(.16, .64), (.07, .67), (.07, .73), (0, .74)], 3)
        k.beam(EICHE2, (.14, .3, .1), (.14, .62, .02), .035, .035, 0); k.beam(0x8a929c, (.14, .6, .02), (.14, 1.0, -.08), .02, .02, 0)
def reiterstandbild(k, p, ry=0, s=1., c=0x6f9a84, sock=MARMOR2):
    with k.at(p, ry, s): k.box(sock, (0, 0, 0), (.62, .12, 1.0), b=.02); k.box(tint(sock, .95), (0, .12, 0), (.44, .5, .8), b=.02); k.box(sock, (0, .6, 0), (.54, .08, .9), b=.02); k.at((0, .68, 0)).__enter__(); pferd(k, (0, 0, 0), 0, c, tint(c, .8), False); k.box(c, (0, .5, -.05), (.18, .26, .14), b=0); kugel(k, c, (0, .84, -.04), (.07, .08, .07), 6); dreh(k, tint(c, .9), [(.14, .88), (.06, .91), (.05, .95), (0, .96)], 3, p=(0, 0, -.04)); k.beam(c, (.1, .7, 0), (.22, .78, .25), .05, .05, 0); k.st.pop()
