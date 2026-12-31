# Volk 32 Russen (Kiewer Rus, Nowgorod, Moskauer Zarenreich, 10.–17. Jahrhundert), frei nach der Geschichte: Blockhäuser aus runden, goldgelben Stämmen mit geschnitzten Fensterrahmen, Giebelbrettern und
# Pferdekopf am First, Dächer aus silbergrauen Espenschindeln, Tonnengiebel (Kielbogen), achteckige Zeltdachtürme; später weißer Stein und roter Ziegel mit Kokoschnik-Bögen, malachitgrünen Dächern und bunten
# Zwiebelkuppeln, Mauern mit Schwalbenschwanzzinnen. Birken, Fichten, Badehaus, Schlitten, Pelze, Honig, Glocken. Alle Zeichen sind erfunden (achtstrahliger Stern).
# Spielerfarbe in Giebelbrettern, Dachstreifen, Läden, Kokoschniki, Fahnen. Haupthallen, Wohnhäuser (je Stufe drei Varianten), Volksbau Kreml, alle Bauten, Mauern, Tor.
from polen import *
STA, STA2, STA3, STAD, HIRN = 0xb9803f, 0x96622e, 0xd19a55, 0x5a3a1e, 0xe6c48a      # runde Stämme, Fugen, Hirnholz
WST, WST2, RZ, RZ2, RZ3 = 0xf2ecdf, 0xd8cfbc, 0xb2422f, 0x8d3022, 0xc8604a            # weißer Stein, roter Ziegel
TUE, BLA32, GRN32, OCK32, KAR32 = 0x2f8f8c, 0x2c5aa6, 0x3d8258, 0xe0a93a, 0xb5302a
GRAS32, ERD32, HOF32 = 0x7f9550, 0x8b7d55, 0xa39b88
PELZ, PELZ2 = 0x6a4a32, 0x94704e
LEM = (0xa3a097, 0x88857c, 0xbdb9ac, .3, .045, .07)                     # silbergraue Espenschindeln
GRD = (0x3f8a62, 0x33744f, 0x58a27a, .3, .045, .02)                     # malachitgrüne Dachziegel
RAND = lambda u, i: u < .09 or u > .91                                  # Ortgang in Spielerfarbe
BAND = lambda u, i: .1 < u < .22 or .78 < u < .9
KIEL = ((1, 0), (1.07, .2), (.98, .4), (.74, .58), (.4, .72), (.15, .86)); KIEL0 = ((1, 0), (1.03, .36), (.55, .7))
# ====================================================================== Grundformen
def kiel(w, h, fein=True, y=0.): P = [(x * w / 2, y + q * h) for x, q in (KIEL if fein else KIEL0)]; return P + [(0, y + h)] + [(-x, q) for x, q in reversed(P)]
def prisma(k, c, O, z0, z1, cs=None, hinten=False, boden=False):
    """Umriss O (gegen den Uhrzeigersinn, Blick +z) von z0 nach z1; cs = Farbe der Kanten"""
    n = len(O); k.add([(x, y, z1) for x, y in O], [tuple(range(n))], c, mt(c), jit=.02); hinten and k.add([(x, y, z0) for x, y in O], [tuple(range(n))[::-1]], c, mt(c), jit=.02); q = cs or c
    k.add([(x, y, z) for z in (z0, z1) for x, y in O], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n if boden else n - 1)], q, mt(q), jit=.03)
def koko(k, p, w, h, ry=0, c=WST, f=T, t=.06, fein=True, stern=False, hinten=False):
    """Kokoschnik: Kielbogen als Blendgiebel mit farbigem Feld"""
    with k.at(p, ry): prisma(k, c, kiel(w, h, fein), 0, t, None, hinten); q = kiel(w * .72, h * .74, fein, h * .02); k.add([(x, y, t + .004) for x, y in q], [tuple(range(len(q)))], f, mt(f), jit=.02); stern and stern32(k, (0, h * .3, t + .01), min(w, h) * .16)
def stern32(k, p, r, c=GOLD):
    """Erfundenes Zeichen: achtstrahliger Stern aus zwei Vierecken"""
    x, y, z = p; [k.add([(x + math.sin(a + i * PI / 2) * r, y + math.cos(a + i * PI / 2) * r, z + .003 * j) for i in range(4)], [(3, 2, 1, 0)], c, jit=0) for j, a in enumerate((0, PI / 4))]
def schild32(k, p, r=.13, ry=0):
    with k.at(p, ry): rng(k, GOLD, (0, 0, 0), r * 1.2, .025, 10); disc(k, T, (0, 0, .03), r, 10); stern32(k, (0, 0, .035), r * .62)
def stamm(k, c, L, r, y, z, x=0., quer=False, hirn=HIRN, n=5):
    """Runder Stamm mit hellem Hirnholz, liegt entlang x (quer: entlang z)"""
    with k.at((x, y, z), PI / 2 if quer else 0): k.add([(e * L / 2, math.cos((i + .5) / n * TAU) * r, math.sin((i + .5) / n * TAU) * r) for e in (-1, 1) for i in range(n)], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c, jit=.06); k.add([(e * (L / 2 + .001), math.cos((i + .5) / n * TAU) * r, math.sin((i + .5) / n * TAU) * r) for e in (-1, 1) for i in range(n)], [tuple(range(n))[::-1], tuple(range(n, 2 * n))], hirn, jit=.04)
def halbstamm(k, c, L, r, y, z, hirn=HIRN):
    """Vordere Hälfte eines Stamms vor einer geschlossenen Wand (Rückseite unsichtbar)"""
    n = 4; P = [(math.cos(i / 3 * PI) * r, math.sin(i / 3 * PI) * r) for i in range(n)]
    with k.at((0, y, z)): k.add([(e * L / 2, a, b) for e in (-1, 1) for a, b in P], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], c, jit=.06); k.add([(e * L / 2, a, b) for e in (-1, 1) for a, b in P], [tuple(range(n))[::-1], tuple(range(n, 2 * n))], hirn, jit=.04)
def srub(k, p, w, h, d, ry=0, c=STA, r=.07, sockel=True, seiten='vhlr'):
    """Blockwand aus runden Stämmen mit gekreuzten Eckköpfen; Wandfläche vorn bei d/2 + r"""
    with k.at(p, ry):
        s0 = .08 if sockel else 0; sockel and [bx(k, mix(FELD, FELD2, k.R()), (x * (w / 2 - .02), 0, z * (d / 2 - .02)), (.24, .1, .24)) for x in (1, -1) for z in (1, -1)]
        bx(k, mix(c, STAD, .8), (0, .02, 0), (w, h - .02, d)); n = max(2, round((h - s0) / (r * 1.8))); q = (h - s0) / n
        for i in range(n):
            y = s0 + (i + .5) * q
            for s, a, b in ((1, 'v', 'r'), (-1, 'h', 'l')):
                if a in seiten: stamm(k, mix(c, STA2 if i % 2 else STA3, k.R(0, .55)), w + (.3 if i % 2 else .18), q * .56, y, s * d / 2)
                if b in seiten: stamm(k, mix(c, STA2 if i % 2 else STA3, k.R(0, .55)), d + (.18 if i % 2 else .3), q * .56, y + (q * .12 if i < n - 1 else 0), 0, s * w / 2, True)
def fen32(k, p, w=.17, h=.25, ry=0, rahm=WST, laeden=True, licht=True, krone=True, c=T):
    """Fenster mit geschnitztem Rahmen: Kielbogen-Krone, gezackte Schürze, schmale Läden in Spielerfarbe"""
    with k.at(p, ry):
        pl(k, rahm, (0, -.03, 0), (w + .07, h + .06, .03)); qd(k, GLOW if licht else 0x4b5a60, (0, 0, .032), (w, h), 'g' if licht else 'v'); qd(k, rahm, (0, 0, .036), (.018, h)); qd(k, rahm, (0, h * .55, .037), (w, .018))
        if laeden: [pl(k, c, (s * (w / 2 + .08), -.02, 0), (.075, h + .03, .035)) for s in (1, -1)]; [k.add([(s * (w / 2 + .08) - .022, h * .45, .038), (s * (w / 2 + .08), h * .3, .038), (s * (w / 2 + .08) + .022, h * .45, .038), (s * (w / 2 + .08), h * .6, .038)], [(0, 1, 2, 3)], rahm, jit=0) for s in (1, -1)]
        b = w + (.2 if laeden else .1)
        if krone: koko(k, (0, h + .025, 0), b, .15, 0, rahm, KAR32 if c == T else c, .045, False)
        k.add([(-b / 2, -.035, .04), (b / 2, -.035, .04), (b / 4, -.1, .04), (0, -.05, .04), (-b / 4, -.1, .04)], [(0, 3, 1), (0, 4, 3), (3, 2, 1)], rahm, jit=0)
def bogfen(k, p, w=.15, h=.34, ry=0, rahm=WST, licht=True):
    """Schmales Rundbogenfenster im Stein"""
    with k.at(p, ry): f = 'g' if licht else 'v'; c = GLOW if licht else 0x33383c; pl(k, rahm, (0, -.03, 0), (w + .08, h * .74 + .03, .025)); disc_half(k, rahm, (0, h * .74, .025), w / 2 + .04, 6); qd(k, c, (0, 0, .028), (w, h * .74), f); k.add([(math.cos(i / 6 * PI) * w / 2, h * .74 + math.sin(i / 6 * PI) * w / 2, .028) for i in range(7)], [tuple(range(7))], c, f, jit=0); qd(k, rahm, (0, 0, .032), (.016, h))
def tor32(k, p, w=.34, h=.5, ry=0, rahm=WST, c=STA2, koko_=True):
    """Bohlentür mit Kielbogen und Eisenbändern"""
    with k.at(p, ry):
        pl(k, rahm, (0, 0, 0), (w + .13, h, .04)); qd(k, STAD, (0, 0, .042), (w, h)); [pl(k, mix(c, STA3, k.R(0, .5)), (-w / 2 + w * (i + .5) / 3, 0, .042), (w / 3 * .9, h * .98, .015)) for i in range(3)]; [qd(k, IRON, (0, h * y, .06), (w * .9, .03)) for y in (.22, .72)]; k.ball(GOLD, (w * .3, h * .46, .065), .018, 0)
        if koko_: koko(k, (0, h, 0), w + .18, w * .62, 0, rahm, T, .045, False)
        bx(k, FELD, (0, 0, .1), (w + .14, .045, .18))
def konjok(k, L, y, r=.035, c=STA3):
    """Firststamm (entlang x) mit geschnitztem Pferdekopf an beiden Enden"""
    k.rod(c, (-L / 2, y, 0), (L / 2, y, 0), r, 5)
    for s in (1, -1): x = s * L / 2; k.rod(c, (x - s * .02, y, 0), (x + s * .08, y + .15, 0), r * 1.1, 4, .8); k.rod(c, (x + s * .07, y + .15, 0), (x + s * .17, y + .1, 0), r * .9, 4, .65); k.cone(T, (x + s * .055, y + .15, 0), .02, .07, 3, m='t')
def dach32(k, L, B, h, rh, ry=0, S=LEM, over=.2, eo=.22, rows=4, tw=.28, band=RAND, pferd_=True, zier=True):
    """Steiles Satteldach, First entlang x, Giebelbretter in Spielerfarbe mit weißen Zacken, Sonnenscheibe am First"""
    with k.at((0, 0, 0), ry):
        rf(k, S, (0, h, 0), L, B, rh, over, 0, rows, tw, band, T, eo, STA2); pferd_ and konjok(k, L + 2 * eo, h + rh + .09)
        if zier:
            m = rh / (B / 2); X = B / 2 + over
            for s in (1, -1):
                with k.at((s * (L / 2 + eo + .035), h + .045, 0), s * PI / 2):
                    for e in (1, -1):
                        for i in range(3): u, v = X * (.94 - i * .3), X * (.94 - i * .3 - .24); k.add([(e * u, rh - m * u - .02, 0), (e * v, rh - m * v - .02, 0), (e * (u + v) / 2, rh - m * (u + v) / 2 - .13, 0)], [(0, 1, 2) if e > 0 else (2, 1, 0)], WST, jit=0)
                    k.add([(-.045, rh + .02, .012), (.045, rh + .02, .012), (.035, rh - .24, .012), (0, rh - .3, .012), (-.035, rh - .24, .012)], [(4, 3, 2, 1, 0)], WST, jit=0); disc(k, GOLD, (0, rh - .12, .02), .06, 8)
def isba(k, p, w, h, d, rh, ry=0, quer=False, S=LEM, c=STA, nf=3, y=.36, band=RAND, over=.2, eo=.24, rows=4, tw=.28, tuer=None, sfen=1, gf=True, fw=.17, fh=.25, r=.07, zier=True):
    """Blockhaus: Giebel nach vorn oder (quer) Traufe nach vorn, geschnitzte Fenster. tuer = x der Tür in der Front"""
    with k.at(p, ry):
        srub(k, (0, 0, 0), w, h, d, 0, c, r); a = 0 if quer else PI / 2; L, B = (w, d) if quer else (d, w); dach32(k, L, B, h, rh, a, S, over, eo, rows, tw, band, True, zier); z = d / 2 + r
        with k.at((0, 0, 0), a):
            gab(k, (0, h, 0), L + .06, B, rh * .97, mix(c, STAD, .35)); n = max(2, round(rh / .16))
            for s in (1, -1):
                with k.at((s * (L / 2 + .03), h, 0), s * PI / 2): [pl(k, mix(c, STA3 if i % 2 else STA2, k.R(0, .5)), (0, i * rh / n + .01, 0), (max(.08, B * (1 - (i + .75) / n)), rh / n * .84, .03)) for i in range(n)]
                if gf and rh > .4: fen32(k, (s * (L / 2 + .06), h + rh * .2, 0), .14, min(.2, rh * .26), s * PI / 2, WST, B > 1.2)
        X = [(i - (nf - 1) / 2) * w / nf * .94 for i in range(nf)]; [fen32(k, (x, y, z), fw, fh) for x in X if tuer is None or abs(x - tuer) > .3]; tuer is not None and tor32(k, (tuer, .04, z - .02), .3, min(.5, h - .25), 0, WST, STA2)
        [fen32(k, (s * (w / 2 + r), y, q), fw * .9, fh * .9, s * PI / 2) for s in (1, -1) for q in ((0,) if sfen == 1 else (-d * .24, d * .24) if sfen else ())]
def pfosten(k, p, h, r=.045, c=STA3, c2=T):
    """Gedrechselter Bauchpfosten"""
    lat(k, [(r * 1.3, 0), (r * .8, h * .16), (r * 1.6, h * .42), (r * .85, h * .66), (r * 1.35, h * .72), (r * 1.1, h)], [c, c, c2, WST, c], 6, p, cap=False)
def tonne(k, p, w, L, h, ry=0, S=LEM, cols=3, front=True, feld=T, band=True, hinten=True, wand=WST, stern=True):
    """Tonnengiebel (Botschka): Dach im Querschnitt des Kielbogens, First entlang z, Giebelfeld vorn; p = Mitte auf Traufhöhe"""
    with k.at(p, ry):
        O = kiel(w, h)
        for i in range(len(O) - 1):
            for j in range(cols):
                a, b = -L / 2 + L * j / cols, -L / 2 + L * (j + 1) / cols; u = (j + .5) / cols; c = T if band and (j == cols - 1) else mix(S[0], S[1 + j % 2], k.R(.05, .6)); (x0, y0), (x1, y1) = O[i], O[i + 1]; f = 1.02; k.add([(x0 * f, y0, a), (x1 * f, y1, a), (x1, y1, b), (x0, y0, b)], [(0, 1, 2, 3)], c, mt(c), jit=.05)
        k.rod(GOLD, (0, h + .01, -L / 2), (0, h + .01, L / 2 + .02), .022, 4)
        for e in ((1, -1) if hinten else (1,)) if front else ():
            with k.at((0, 0, 0), 0 if e > 0 else PI): koko(k, (0, 0, L / 2 - .05), w * 1.02, h * 1.01, 0, wand, feld, .07, True, stern and e > 0)
def zwiebel32(k, p, r, h, c=GOLD, art='glatt', c2=None, n=10, hals=.0, hc=WST, kr=True, s=1., fz=None):
    """Zwiebelkuppel auf Tambour (Höhe hals): glatt | streif | spirale | stern | schuppe; p = Mitte unten"""
    with k.at(p):
        if hals: lat(k, [(r * .74, 0), (r * .7, hals - .05), (r * .86, hals - .02), (r * .8, hals + .02)], [hc, KAR32 if hc == WST else WST, hc], n, cap=False); [qd32(k, fz or HOLZD, i / 6 * TAU, r * .73, hals * .22, r * .22, hals * .5, 'g' if fz else None) for i in range(6)]
        P = ((.72, 0), (1.0, .13), (1.13, .29), (1.05, .45), (.74, .61), (.37, .75), (.15, .88), (.05, 1.)); q = c2 or tint(c, 1.2); g = lambda i, j: (math.sin(i / n * TAU) * r * P[j][0], hals + P[j][1] * h, math.cos(i / n * TAU) * r * P[j][0])
        if art == 'glatt': lat(k, [(r * a, hals + b * h) for a, b in P], [tint(c, .85), c, tint(c, 1.08), tint(c, 1.1), c, c, tint(c, .9)] if c != T else T, n, cap=False)
        else:
            for j in range(7):
                for i in range(n): f = c if art == 'stern' or (i % 2 if art == 'streif' else (i + j) % 2 if art == 'schuppe' else (i + j) % 4 > 1) else q; k.add([g(i, j), g(i + 1, j), g(i + 1, j + 1), g(i, j + 1)], [(0, 1, 2, 3)], f, mt(f), jit=.03)
            if art == 'stern':
                for i in range(0, n, 2):
                    a = (i + .5) / n * TAU; v = lambda R_, y, dx: (math.sin(a) * r * R_ + math.cos(a) * dx * r, hals + y * h, math.cos(a) * r * R_ - math.sin(a) * dx * r); k.add([v(1.02, .18, 0), v(1.12, .29, .15), v(1.03, .43, 0), v(1.12, .29, -.15)], [(0, 1, 2, 3)], q, jit=0)
        if kr: kreuz32(k, (0, hals + h - .02, 0), s)
def kreuz32(k, p, s=1.): x, y, z = p; k.ball(GOLD, (x, y + .02 * s, z), .035 * s, 0); bx(k, GOLD, (x, y, z), (.025 * s, .3 * s, .025 * s)); bx(k, GOLD, (x, y + .2 * s, z), (.15 * s, .025 * s, .025 * s)); k.beam(GOLD, (x - .05 * s, y + .13 * s, z), (x + .05 * s, y + .09 * s, z), .022 * s, .022 * s, 0)
def zelt(k, p, r, h, n=8, S=LEM, rows=5, band=lambda i, j: j == 0, spitze='zwiebel', c=GOLD, art='glatt', ph=None, cols=1, z=1.):
    """Zeltdach mit ausschwingender Traufe; p = Mitte auf Traufhöhe; spitze zwiebel | fahne | knauf"""
    ph = PI / n if ph is None else ph; x, y, z_ = p; cf(k, S, (x, y - .02, z_), r * 1.22, h * .3, n, 1, band, ph, None, cols); cf(k, S, (x, y + h * .06, z_), r * .98, h * .94, n, rows, lambda i, j: band and j == rows - 1 and False, ph, None, cols)
    if spitze == 'zwiebel': lat(k, [(.1 * z, h * .86), (.085 * z, h * 1.0), (.11 * z, h * 1.02)], [WST, KAR32], 8, p, cap=False); zwiebel32(k, (x, y + h * 1.0, z_), .14 * z, .34 * z, c, art, n=8, s=.8 * z)
    elif spitze == 'fahne': k.ball(GOLD, (x, y + h, z_), .045, 0); k.rod(IRON, (x, y + h, z_), (x, y + h + .34, z_), .012, 4); two_(k, [(x, y + h + .33, z_), (x + .26, y + h + .29, z_), (x + .16, y + h + .24, z_), (x + .26, y + h + .19, z_), (x, y + h + .17, z_)])
    else: k.ball(GOLD, (x, y + h + .02, z_), .05, 0)
def two_(k, V, c=T): n = len(V); k.add(V, [tuple(range(n)), tuple(range(n))[::-1]], c, mt(c), jit=0)
def oktsrub(k, p, r, h, c=STA, lag=None, ph=PI / 8):
    """Achteckiger Blockturm (Wosmerik) aus runden Stämmen"""
    with k.at(p):
        n = lag or max(3, round(h / .13)); q = h / n; ap = r * math.cos(PI / 8); s = 2 * r * math.sin(PI / 8); lat(k, [(r * .98, 0), (r * .98, h)], mix(c, STAD, .8), 8, ph=ph, cap=mix(c, STAD, .4))
        for j in range(n):
            for i in range(8):
                with k.at((0, 0, 0), i * TAU / 8 + ph - PI / 8): halbstamm(k, mix(c, STA3 if (i + j) % 2 else STA2, k.R(0, .5)), s + (.1 if (i + j) % 2 else .02), q * .56, (j + .5) * q, ap - .01)
def krylzo(k, p, w=.8, t=.6, h=.3, ry=0, S=LEM, rh=.5, stufen=3, dach='tonne', hh=.72, treppe=True):
    """Überdachte Freitreppe mit Bauchpfosten; p = Mitte an der Wand, h = Höhe der Bühne"""
    with k.at(p, ry):
        h and bx(k, STA2, (0, 0, t / 2), (w, h, t)); h and [bx(k, STA3, (0, h - .03, t / 2), (w + .06, .05, t + .06))]; treppe and h and [bx(k, mix(STA3, STA, k.R()), (0, 0, t + (stufen - i) * .13 / 2), (w * .7, h * (i + 1) / (stufen + 1), (stufen - i) * .13)) for i in range(stufen)]
        for s in (1, -1):
            pfosten(k, (s * (w / 2 - .05), h, t - .06), hh); [bx(k, T if j % 2 else WST, (s * (w / 2 - .05), h + .03, .1 + j * (t - .25) / 2), (.03, .2, .06)) for j in range(3)]; bx(k, STA3, (s * (w / 2 - .05), h + .23, t / 2), (.05, .035, t - .1))
        bx(k, STA2, (0, h + hh, t / 2 - .02), (w + .1, .06, t + .06))
        if dach == 'tonne': tonne(k, (0, h + hh + .05, t / 2), w * 1.0, t + .12, rh, 0, S, 2, hinten=False)
        elif dach == 'zelt': wf(k, S, (0, h + hh + .06, t / 2 - .02), w, t, rh, .1, 0, 3, .22, lambda u, j, i: j == 0, None, 0); k.ball(GOLD, (0, h + hh + rh + .12, t / 2 - .02), .045, 0)
        else: pf(k, S, (0, h + hh + .04, t / 2 - .04), w, t, rh, .1, 0, 2, .22, RAND, T)
def ziegel(k, p, w, h, d, ry=0, c=RZ, stock=1, ecken=True, n=None, fries=True, sock=.16):
    """Roter Ziegelbau mit weißem Sockel, Ecklisenen, Gurten und Zahnfries; Wandfläche vorn bei d/2"""
    with k.at(p, ry):
        bx(k, WST2, (0, 0, 0), (w + .1, sock, d + .1)); bx(k, c, (0, sock, 0), (w, h - sock, d)); e = (h - sock) / stock
        for _ in range(n if n is not None else int((w + d) * h * 3)):
            s = k.pick((0, 0, 1, 2, 3)); L, D, r = ((w, d, 0), (d, w, PI / 2), (w, d, PI), (d, w, -PI / 2))[s]
            with k.at((0, 0, 0), r): pl(k, mix(c, k.pick((RZ2, RZ3)), k.R(.4, 1)), (k.R(-.42, .42) * L, k.R(sock, h - .14), D / 2), (.14, .05, .01))
        if ecken: [bx(k, WST, (x * w / 2, sock, z * d / 2), (.11, h - sock, .11)) for x in (1, -1) for z in (1, -1)]
        [bx(k, WST, (0, sock + e * i - .05, 0), (w + .07, .07, d + .07)) for i in range(1, stock + 1)]
        if fries: m = max(3, round(w / .17)); [pl(k, WST, (-w / 2 + w * (i + .5) / m, h - .17, q * d / 2), (w / m * .5, .1, .025), 0 if q > 0 else PI) for i in range(m) for q in (1, -1)]
def zinne(k, x, y, z, w=.2, h=.24, t=.1, ry=0, c=RZ):
    """Schwalbenschwanzzinne mit weißer Deckplatte"""
    with k.at((x, y, z), ry): a = w / 2; O = [(-a, 0), (a, 0), (a, h), (a * .42, h), (0, h * .6), (-a * .42, h), (-a, h)]; k.add([(u, v, t / 2) for u, v in O] + [(u, v, -t / 2) for u, v in O], [(0, 1, 2, 3, 4, 5, 6), (13, 12, 11, 10, 9, 8, 7)], c, jit=.03); k.add([(u, v, q) for q in (-t / 2, t / 2) for u, v in O], [(1, 2, 9, 8), (6, 0, 7, 13)], c, jit=.03); k.add([(u, v + .004, q) for q in (-t * .55, t * .55) for u, v in O], [(i, i + 1, 8 + i, 7 + i) for i in range(2, 6)], WST, jit=.02)
def kmauer(k, a, b, h=.8, d=.3, c=RZ, tor=0, bogen=True, innen=False):
    """Mauer von a nach b (x, z), Außenseite links von a → b, also +z im örtlichen System; Blendbögen, Gurt, Schwalbenschwanzzinnen, Wehrgang"""
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
        bx(k, WST2, (0, 0, 0), (L, .13, d + .1)); bx(k, c, (0, .13, 0), (L, h - .13, d)); bx(k, WST, (0, h - .1, .01), (L, .05, d + .05)); n = max(1, round(L / .3))
        [zinne(k, -L / 2 + L * (i + .5) / n, h, d / 2 - .05, L / n * .72, .24, .09, 0, c) for i in range(n)]; m = max(1, round(L / .55))
        bogen and [(qd(k, RZ2, (-L / 2 + L * (i + .5) / m, .16, d / 2 + .003), (L / m * .5, h * .34)), disc_half(k, RZ2, (-L / 2 + L * (i + .5) / m, .16 + h * .34, d / 2 + .003), L / m * .25, 6)) for i in range(m)]
        for _ in range(int(L * 3)): pl(k, mix(c, k.pick((RZ2, RZ3)), k.R(.4, 1)), (k.R(-.46, .46) * L, k.R(.15, h - .18), -d / 2), (.13, .05, .01), PI)
def rturm32(k, p, r, h, dh=.9, c=RZ, n=10, S=GRD, spitze='fahne', steine_=8):
    """Runder Ziegelturm: weißer Fuß, Gurte, ausladender Zinnenkranz, Zeltdach"""
    with k.at(p):
        lat(k, [(r * 1.16, 0), (r * 1.06, .22), (r, .24), (r * .96, h - .24), (r * 1.18, h - .1), (r * 1.18, h)], [WST2, WST, c, tint(c, .85), c], n, cap=0x6b5a4c); lat(k, [(r * 1.0, h * .55), (r * .995, h * .55 + .06)], WST, n, cap=False); lat(k, [(r * 1.2, h - .05), (r * 1.2, h)], WST, n, cap=False)
        [pl(k, mix(c, k.pick((RZ2, RZ3)), .7), (math.sin(a) * r * .97, k.R(.3, h - .4), math.cos(a) * r * .97), (.13, .05, .02), a) for a in [k.R(0, TAU) for _ in range(steine_)]]; [qd32(k, HOLZD, a, r * 1.0, h * .3, .06, .2) for a in (0, PI / 2, PI, -PI / 2)]
        m = 8; [zinne(k, math.sin(i / m * TAU) * r * 1.1, h, math.cos(i / m * TAU) * r * 1.1, r * .52, .2, .07, i / m * TAU, c) for i in range(m)]
        if dh: lat(k, [(r * .78, h), (r * .74, h + .22)], c, 8, ph=PI / 8, cap=False); zelt(k, (0, h + .22, 0), r * .86, dh, 8, S, 4, spitze=spitze, z=.8)
def qd32(k, c, a, r, y, w, h, m=None):
    with k.at((0, 0, 0), a): qd(k, c, (0, y, r), (w, h), m)
def kirche32(k, p, w=1.3, h=1.1, c=WST, F=None, s=1., ry=0, apsis=True, tuer=True, hf=.36, hals=.34):
    """Kreuzkuppelkirche: Würfel mit Lisenen, Kokoschnik-Reihe, fünf Zwiebelkuppeln (F = Mitte, dann vier Ecken: (Farbe, Muster, Zweitfarbe))"""
    F = F or [(GOLD, 'glatt', None)] + [(BLA32, 'stern', GOLD)] * 4; g = RZ if c == WST else WST; o = WST if c != WST else WST2
    with k.at(p, ry, s):
        bx(k, WST2, (0, 0, 0), (w + .12, .12, w + .12)); bx(k, c, (0, .12, 0), (w, h - .12, w)); q = w / 3
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2):
                z = w / 2; [bx(k, o, (x, .12, z), (.07, h - .14, .05)) for x in (-w / 2, -q / 2, q / 2, w / 2)]; bx(k, o, (0, h * .52, z), (w, .045, .04)); [koko(k, (x, h - .02, z - .07), q * .98, q * .72, 0, o if c != WST else WST, T if x == 0 else g, .09, False) for x in (-q, 0, q)]
                if a != 2 or not apsis: [bogfen(k, (x, h * .6, z), .11, .28, 0, o) for x in ((-q, q) if a == 0 else (-q, 0, q))]
                if a == 0: tuer and tor32(k, (0, .02, z), .3, .44, 0, o); [bogfen(k, (x, .2, z), .1, .24, 0, o) for x in (-q, q)]; disc(k, GOLD, (0, h * .74, z + .005), .1, 8); stern32(k, (0, h * .74, z + .012), .07, BLA32)
        if apsis: [lat(k, [(q * .62, .0), (q * .56, .1), (q * .56, h * .58), (q * .62, h * .62), (q * .1, h * .86)], [WST2, c, o, GRD[0]], 8, (x, 0, -w / 2 - .02)) for x in (-q * 1.0, 0, q * 1.0)]
        stumpf(k, GRD[1], (0, h - .02, 0), w * .95, w * .95, w * .5, w * .5, .26); [koko(k, (math.sin(a) * w * .3, h + .13, math.cos(a) * w * .3), q * .95, q * .7, a, o, g, .05, False) for a in (0, PI / 2, PI, -PI / 2)]
        zwiebel32(k, (0, h + .2, 0), w * .24, w * .56, F[0][0], F[0][1], F[0][2], 12, hals + .12, c if c != WST else WST, s=1.15); [zwiebel32(k, (x * w * .34, h + .1, z * w * .34), w * .15, w * .36, f[0], f[1], f[2], 8, hals * .8, WST, s=.75) for (x, z), f in zip(((1, 1), (-1, 1), (1, -1), (-1, -1)), F[1:])]
BUNT = [(GOLD, 'glatt', None), (T, 'streif', WST), (GRN32, 'schuppe', OCK32), (KAR32, 'spirale', WST), (BLA32, 'stern', GOLD)]
# ---------- Beiwerk ----------
def lt32(k, p, ry=0, c=T, s=1., saum=PELZ):
    """Zierfigur im langen Kaftan mit Pelzmütze"""
    x, y, z = p
    with k.at(p, ry, s): lat(k, [(.095, 0), (.093, .035), (.075, .2), (.085, .27), (.055, .35)], [saum, c, WST, c], 6, m=None); k.ball(HAUT, (0, .4, 0), .053, 0); lat(k, [(.066, .42), (.068, .455), (.045, .5), (0, .51)], [saum, c, c], 6)
def flagge32(k, p, h=1.7, w=.5, l=.42, ry=0, r=.026):
    """Banner in Spielerfarbe mit Goldkante, Stern und zwei langen Zungen"""
    x, y, z = p; ry = PI if not ry and x > .95 else ry; k.rod(STA2, p, (x, y + h, z), r, 6, .7); lat(k, [(.02, 0), (.045, .04), (.0, .13)], GOLD, 5, (x, y + h, z))
    with k.at((x, y + h - l - .04, z), ry):
        Q = [((0, 0), (0, l), (w * .3, l, .03), (w * .3, 0, .03)), ((w * .3, 0, .03), (w * .3, l, .03), (w * .6, l * .97, -.015), (w * .6, l * .06, -.015)), ((w * .6, l * .53, -.015), (w * .6, l * .97, -.015), (w * 1.05, l * .8, .03)), ((w * .6, l * .06, -.015), (w * .6, l * .5, -.015), (w * 1.05, l * .22, .03))]; [two_(k, [(a[0], a[1], a[2] if len(a) > 2 else 0) for a in q]) for q in Q]
        for e in (.008, -.008):
            f = lambda u: .03 * (u / .3 if u < .3 else 1 - (u - .3) / .2) if u < .6 else -.015; k.add([(0, l * .9, e), (w * .3, l * .9, .03 + e), (w * .6, l * .87, -.015 + e), (w * .6, l * .95, -.015 + e), (w * .3, l * .98, .03 + e), (0, l * .98, e)], [(0, 1, 4, 5), (1, 2, 3, 4)] if e > 0 else [(5, 4, 1, 0), (4, 3, 2, 1)], GOLD, jit=0)
            for a in (0, PI / 4): P = [(w * .28 + math.sin(a + i * PI / 2) * .075, l * .47 + math.cos(a + i * PI / 2) * .075, .032 + e + .002 * (1 if e > 0 else -1)) for i in range(4)]; k.add(P, [(3, 2, 1, 0) if e > 0 else (0, 1, 2, 3)], GOLD, jit=0)
def behang32(k, p, w=.26, h=.6, ry=0):
    """Wandbanner mit Goldsaum und Stern"""
    with k.at(p, ry): k.rod(GOLD, (-w / 2 - .04, .01, .02), (w / 2 + .04, .01, .02), .016, 4); k.add([(-w / 2, 0, .03), (-w / 2, -h * .85, .04), (0, -h, .04), (w / 2, -h * .85, .04), (w / 2, 0, .03)], [(0, 1, 2, 3, 4)], T, 't', jit=0); stern32(k, (0, -h * .42, .042), w * .3); k.add([(-w / 2, -h * .75, .041), (-w / 2, -h * .85, .043), (0, -h, .043), (w / 2, -h * .85, .043), (w / 2, -h * .75, .041), (0, -h * .9, .043)], [(0, 1, 2, 5), (5, 2, 3, 4)], GOLD, jit=0)
def fichte(k, p, s=1.):
    x, y, z = p; k.cyl(0x5a4030, p, .05 * s, .25 * s, 5, .8); q = k.R(0, 6); [k.cone(mix(0x2c5a45, 0x41714f, k.R()), (x, y + a * s, z), r * s, h * s, 7, ph=q + i) for i, (r, a, h) in enumerate(((.3, .14, .42), (.25, .36, .4), (.19, .58, .36), (.12, .78, .3)))]
def brunnen32(k, p, s=1., ry=0):
    """Ziehbrunnen: kleines Blockgeviert unter Satteldach, Kurbel und Eimer"""
    with k.at(p, ry, s):
        for i in range(3): [stamm(k, mix(STA, STA2, k.R()), .62, .055, .06 + i * .1, e * .22, n=5) for e in (1, -1)]; [stamm(k, mix(STA, STA2, k.R()), .62, .055, .06 + i * .1, 0, e * .22, True, n=5) for e in (1, -1)]
        bx(k, 0x2f5f78, (0, .2, 0), (.4, .02, .4)); [bx(k, STA2, (e * .27, 0, 0), (.06, .95, .06)) for e in (1, -1)]; k.rod(STA3, (-.34, .68, 0), (.34, .68, 0), .045, 6); k.rod(IRON, (.34, .68, 0), (.38, .55, 0), .014, 4); k.rod(ROPE, (0, .66, 0), (0, .46, 0), .012, 3); lat(k, [(.06, .32), (.08, .46)], STA3, 7, cap=0x3f7f9a); dach32(k, .62, .55, .92, .32, 0, LEM, .1, .08, 2, .24, RAND, False, False)
def schlitten(k, p, ry=0, s=1., last=True):
    """Bemalter Schlitten mit geschwungenen Kufen und Pelzdecke"""
    with k.at(p, ry, s):
        for e in (1, -1): k.tube(STA2, [(e * .17, .03, -.45), (e * .17, .03, .3), (e * .17, .1, .46), (e * .17, .27, .5), (e * .17, .33, .42)], .022, 4); [k.rod(STA2, (e * .17, .03, z), (e * .15, .2, z), .018, 4) for z in (-.3, .15)]
        bx(k, STA3, (0, .18, -.05), (.36, .04, .75)); [k.add([(e * .18, .2, -.42), (e * .2, .52, -.48), (e * .2, .44, -.1), (e * .18, .32, .2), (e * .18, .2, .3)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], T, 't', jit=0) for e in (1, -1)]; k.add([(-.18, .2, -.42), (.18, .2, -.42), (.2, .52, -.48), (-.2, .52, -.48)], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0); [stern32(k, (0, .35, -.4), .06)]
        if last: k.blob(PELZ, (0, .26, -.18), (.16, .1, .2), 1, .06); k.blob(PELZ2, (.02, .27, .08), (.14, .07, .12), 0, .06)
def pelze(k, p, ry=0, w=.9, n=3):
    """Gestell mit aufgespannten Fellen"""
    with k.at(p, ry):
        [k.rod(STA2, (e * w / 2, 0, 0), (e * w / 2, .78, 0), .028, 5) for e in (1, -1)]; k.rod(STA3, (-w / 2 - .06, .74, 0), (w / 2 + .06, .74, 0), .022, 5)
        for i in range(n): x = -w / 2 + w * (i + .5) / n; c = (PELZ, 0xb8733c, 0xd9d4c8)[i % 3]; b = w / n * .4; two_(k, [(x + u * b, .72 + v * .5, .02) for u, v in ((-.5, 0), (-.7, -.25), (-1, -.35), (-.75, -.5), (-.75, -.8), (-1, -.98), (-.3, -.92), (0, -1.15), (.3, -.92), (1, -.98), (.75, -.8), (.75, -.5), (1, -.35), (.7, -.25), (.5, 0))], c)
def scheite(k, p, w=.7, ry=0, r=3):
    """Aufgeschichtetes Birkenholz mit Brettchendach"""
    with k.at(p, ry): [k.cyl(k.pick((HIRN, 0xefe6d2, 0xd9b67c)), (-w / 2 + .06 + i * .115 + (j % 2) * .03, .06 + j * .1, .13), .055, .26, 5, 1, (-PI / 2, 0, 0)) for j in range(r) for i in range(int(w / .115) - 1)]; [bx(k, STA2, (s * w / 2, 0, 0), (.04, r * .1 + .12, .26)) for s in (1, -1)]; k.box(LEM[0], (0, r * .1 + .1, .02), (w + .14, .03, .38), (.14, 0, 0), b=0)
def zaun32(k, a, b, h=.32):
    """Lattenzaun mit spitzen Brettern, jedes dritte in Spielerfarbe"""
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0]); n = max(2, round(L / .15))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
        bx(k, STA2, (0, h * .55, -.02), (L, .035, .025))
        for i in range(n): x = -L / 2 + L * (i + .5) / n; c = T if i % 3 == 1 else mix(STA3, STA, k.R()); w = L / n * .36; two_(k, [(x - w, 0, 0), (x + w, 0, 0), (x + w, h * .8, 0), (x, h, 0), (x - w, h * .8, 0)], c)
def baer(k, p, ry=0, s=1., c=0x5a3b26):
    """Braunbär auf vier Beinen"""
    with k.at(p, ry, s): [k.rod(tint(c, .8), (x, 0, z), (x, .2, z), .05, 5, 1.1) for x in (.09, -.09) for z in (.17, -.17)]; k.blob(c, (0, .28, -.02), (.15, .15, .29), 1, .03); k.blob(tint(c, 1.1), (0, .35, .12), (.12, .11, .13), 0, .03); k.ball(c, (0, .37, .32), (.095, .09, .1), 1, 0, (0, 0, 0)); k.rod(0xa9805a, (0, .345, .38), (0, .33, .46), .045, 5, .7); k.ball(0x1c1512, (0, .345, .465), .02, 0); [k.ball(c, (e * .07, .45, .3), .033, 0) for e in (1, -1)]
def glocke32(k, p, s=1., c=BRONZE): lat(k, [(.2 * s, 0), (.175 * s, .04 * s), (.13 * s, .16 * s), (.115 * s, .27 * s), (.05 * s, .33 * s), (.03 * s, .38 * s)], [c, tint(c, 1.15), c, tint(c, 1.1), c], 10, p, cap=c)
def glockenstuhl(k, p, ry=0, n=3, w=1.1):
    """Offener Glockenträger mit Schindeldach"""
    with k.at(p, ry): [pfosten(k, (x, 0, 0), .9, .05) for x in (-w / 2, w / 2)]; bx(k, STA2, (0, .86, 0), (w + .2, .08, .1)); [(glocke32(k, (-w / 2 + w * (i + .5) / n, .86 - q * .42, 0), q), k.rod(ROPE, (-w / 2 + w * (i + .5) / n, .86 - q * .36, 0), (-w / 2 + w * (i + .5) / n + .06, .3, .16), .008, 3)) for i, q in enumerate((.8, 1.05, .65)[:n])]; dach32(k, w + .1, .4, .92, .28, 0, LEM, .1, .1, 2, .22, RAND, False, False)
def honig(k, p, s=1.): lat(k, [(.09, 0), (.1, .06), (.09, .17), (.1, .18)], [STA3, STA2, STA3], 8, p, cap=0xe8a02c, s=s)
def rohr32(k, p, ry=0, s=1.):
    """Kanone mit Löwenkopf auf bemalter Lafette"""
    with k.at(p, ry, s): [rad(k, (e * .2, .2, 0), .2, 0, 0, HOLZD, .06, KAR32) for e in (1, -1)]; k.beam(KAR32, (0, .22, .05), (0, .05, -.6), .12, .09, 0); k.rod(BRONZE, (0, .3, -.2), (0, .37, .42), .08, 8, .85); [k.rod(GOLD, (0, .325 + q * .11, q), (0, .33 + q * .11, q + .05), .09, 8) for q in (-.12, .12)]; k.rod(GOLD, (0, .365, .4), (0, .376, .5), .072, 8, 1.2); k.rod(0x1c1512, (0, .3765, .5), (0, .377, .504), .058, 8); k.ball(BRONZE, (0, .29, -.24), .05, 0)
def esse_(k, p, h=.6, w=.22, c=RZ):
    """Ziegelkamin mit weißem Kranz und Kielbogen-Kappe"""
    with k.at(p): bx(k, c, (0, 0, 0), (w, h, w)); bx(k, WST, (0, h - .1, 0), (w + .04, .04, w + .04)); bx(k, WST, (0, h, 0), (w + .08, .05, w + .08)); bx(k, 0x17120f, (0, h + .05, 0), (w * .6, .01, w * .6)); k.mark('smoke', (0, h + .12, 0))
# ====================================================================== Haupthallen
def hall_0_32(k):                                                       # Gorodischtsche: Fürstenhalle aus Rundstämmen mit Tonnengiebel über der Treppe, achteckiger Wachturm mit Zeltdach, Badehaus, Palisade, Schlitten
    bod(k, 5.85, 5.85, GRAS32); pfl(k, (0, 0, 1.0), .9, 2.4, STA3, STA2, .42); isba(k, (.2, 0, -1.45), 2.9, 1.15, 1.6, 1.15, 0, True, nf=4, y=.42, rows=5, tuer=None, sfen=2, over=.26, eo=.26); krylzo(k, (.2, 0, -.6), .95, .62, .3, 0, LEM, .62, 3); tor32(k, (.2, .3, -.6), .36, .5, 0, WST, STA2, False); esse_(k, (.95, 1.85, -1.75), .55, .22, FELD)
    oktsrub(k, (-2.02, 0, -.55), .56, 1.5); bx(k, STA2, (-2.02, 1.5, -.55), (1.2, .06, 1.2)); [bx(k, T if i % 2 else STA3, (-2.02 + math.sin(a) * .56, 1.56, -.55 + math.cos(a) * .56), (.34, .2, .04), (0, a, 0)) for i, a in enumerate([j / 8 * TAU for j in range(8)])]; [pfosten(k, (-2.02 + math.sin(a) * .5, 1.56, -.55 + math.cos(a) * .5), .56, .035) for a in [(j + .5) / 8 * TAU for j in range(0, 8, 2)]]; zelt(k, (-2.02, 2.12, -.55), .62, 1.15, 8, LEM, 4, spitze='fahne'); tor32(k, (-2.02, .02, -.04), .28, .46); fen32(k, (-2.02, .95, -.03), .13, .18, 0, WST, False)
    isba(k, (2.05, 0, .75), 1.15, .72, 1.1, .7, -.25, False, nf=1, y=.3, tuer=0, sfen=0, gf=False, rows=3, c=STA2); k.mark('smoke', (2.05, 1.5, .5)); pal22(k, (-2.7, -2.62), (2.7, -2.62), .85, STA); pal22(k, (-2.75, -2.5), (-2.75, 2.1), .7, STA); pal22(k, (2.75, -2.5), (2.75, -.3), .7, STA)
    brunnen32(k, (-1.35, 0, 1.05), 1.05, .3); schlitten(k, (1.05, 0, 1.75), -.9, 1.15); pelze(k, (-1.75, 0, 2.2), .25, 1.05, 3); scheite(k, (1.35, 0, -.15), .8, 0, 3); lt32(k, (-.75, 0, 1.75), .5); lt32(k, (-.5, 0, 2.05), -2.4, TUE); [flagge32(k, (.2 + e * .75, 0, .35), 1.75) for e in (-1, 1)]
    [fichte(k, (x, 0, z), s) for x, z, s in ((-2.3, -2.05, 1.5), (2.4, -.55, 1.1), (2.35, 2.35, 1.15))]; birke(k, (-2.45, 0, .9), 1.05); honig(k, (1.75, 0, 2.1), 1.1); honig(k, (1.95, 0, 1.95), 1.); k.mark('spots', (0, 0, 2.4), PI)
def hall_1_32(k):                                                       # Terem: Holzpalast aus drei Baukörpern, Haupthaus mit großem Tonnendach, Zeltdachturm mit Zwiebel, Söller, Freitreppe
    bod(k, 5.85, 5.85, mix(GRAS32, ERD32, .5)); pfl(k, (0, 0, 1.35), 2.2, 2.3, STEIN, FELD, .44)
    with k.at((.1, 0, -1.35)):                                          # Haupthaus
        srub(k, (0, 0, 0), 2.1, 1.75, 1.8); [fen32(k, (x, .34, .97), .15, .2, 0, WST, False) for x in (-.78, .78)]; [fen32(k, (x, 1.12, .97), .2, .32) for x in (-.66, 0, .66)]; [fen32(k, (s * 1.12, 1.12, z), .18, .3, s * PI / 2) for s in (1, -1) for z in (-.45, .45)]; [fen32(k, (x, 1.12, -.97), .18, .3, PI) for x in (-.5, .5)]; bx(k, STA3, (0, .88, 0), (2.34, .06, 2.04))
        bx(k, STA2, (0, 1.74, 0), (2.3, .08, 2.0)); tonne(k, (0, 1.82, 0), 2.2, 1.98, 1.35, 0, LEM, 6, stern=False); fen32(k, (0, 1.98, 1.03), .2, .3); schild32(k, (0, 2.56, 1.03), .14)
    with k.at((-1.85, 0, -1.1)): oktsrub(k, (0, 0, 0), .72, 2.15); [fen32(k, (math.sin(a) * .74, y, math.cos(a) * .74), .16, .27, a, WST, y > 1) for y in (.6, 1.45) for a in (0, -PI / 2, PI / 4, -PI / 4) if y > 1 or a in (0, -PI / 2)]; lat(k, [(.86, 2.12), (.86, 2.2)], WST, 8, ph=PI / 8); zelt(k, (0, 2.22, 0), .84, 1.55, 8, LEM, 5, c=GRN32, art='schuppe', z=1.35)
    with k.at((1.9, 0, -1.45)): srub(k, (0, 0, 0), 1.3, 1.15, 1.5); [fen32(k, (x, .5, .82), .16, .26) for x in (-.3, .3)]; [fen32(k, (.72, .5, z), .16, .26, PI / 2) for z in (-.38, .38)]; wf(k, LEM, (0, 1.17, 0), 1.4, 1.6, .85, .2, 0, 4, .26, lambda u, j, i: j == 0, None, 0); zwiebel32(k, (0, 1.95, 0), .17, .42, KAR32, 'streif', OCK32, 8, .16, s=.8)
    krylzo(k, (.1, 0, -.38), 1.0, .7, .45, 0, LEM, .62, 4, 'tonne', .78); tor32(k, (.1, .45, -.4), .38, .5, 0, WST, STA2, False)
    [pfosten(k, (x, 0, -.3), .86, .05) for x in (1.3, 1.9, 2.5)]; bx(k, STA3, (1.9, .86, -.42), (1.34, .06, .5)); [bx(k, T if i % 3 == 1 else STA3, (1.32 + i * .145, .92, -.2), (.1, .2, .03)) for i in range(9)]; bx(k, WST, (1.9, 1.12, -.2), (1.34, .035, .05))
    brunnen32(k, (-1.75, 0, .95), 1.05, .2); schlitten(k, (1.75, 0, 1.0), -2.1, 1.1); nag(k, (1.3, 0, 1.9), -2.1, 0x8a5a34, 1.); lt32(k, (.9, 0, 1.3), .9); lt32(k, (-.9, 0, 1.55), 2.2, KAR32); lt32(k, (-1.15, 0, 1.75), .4); [flagge32(k, (.1 + e * .85, 0, .75), 2.0, .52, .46) for e in (-1, 1)]; [birke(k, (x, 0, z), s) for x, z, s in ((-2.45, 0, 1.2), (2.5, .2, 1.05))]; [fichte(k, (x, 0, z), s) for x, z, s in ((-2.4, -2.35, 1.5), (1.05, -2.65, 1.2))]
    zaun32(k, (-2.6, 2.55), (-.75, 2.68)); zaun32(k, (.75, 2.68), (2.6, 2.55)); scheite(k, (-2.35, 0, 1.75), .8, PI / 2, 3); k.mark('spots', (0, 0, 2.75), PI)
def glockturm(k, p, w=.9, h=1.9, rh=1.3, c=RZ, F=(GOLD, 'glatt', None), S=GRD, ry=0):
    """Turm in Stufen: Würfel, offenes Glockengeschoss mit Kokoschniki, achteckiges Zeltdach mit Zwiebel"""
    o = WST if c != WST else WST2
    with k.at(p, ry):
        ziegel(k, (0, 0, 0), w, h, w, 0, c, 2, n=8) if c != WST else (bx(k, WST2, (0, 0, 0), (w + .1, .14, w + .1)), bx(k, WST, (0, .14, 0), (w, h - .14, w)), [bx(k, WST2, (0, y, 0), (w + .07, .06, w + .07)) for y in (h * .5, h - .06)]); w2 = w * .8
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2): [koko(k, (x, h, w / 2 - .08), w * .33, w * .28, 0, o, T, .07, False) for x in (-w * .33, 0, w * .33)]; bx(k, c, (w2 * .42, h, w2 * .42), (w2 * .17, w * .62, w2 * .17)); bogfen(k, (0, h * .62, w / 2), .13, .32, 0, o)
        glocke32(k, (0, h + .16, 0), .9 * w); bx(k, o, (0, h + w * .6, 0), (w2 * 1.12, .08, w2 * 1.12)); [koko(k, (math.sin(a) * w2 * .5, h + w * .6 + .08, math.cos(a) * w2 * .5), w2 * .6, w2 * .42, a, o, KAR32 if c == WST else T, .05, False) for a in (0, PI / 2, PI, -PI / 2)]
        zelt(k, (0, h + w * .6 + .1, 0), w2 * .56, rh, 8, S, 5, c=F[0], art=F[1], z=w * 1.25)
def hall_2_32(k):                                                       # Zarenpalast: weißes Erdgeschoss mit Arkaden, rotes Obergeschoss, grünes Walmdach, Torturm in der Mitte, zwei Tonnenpavillons, Riesenglocke und Prunkkanone
    bod(k, 5.9, 5.9, HOF32); pfl(k, (0, 0, 1.3), 4.6, 2.6, STEIN, FELD, .46)
    with k.at((0, 0, -1.4)):
        bx(k, WST2, (0, 0, 0), (4.5, .13, 1.95)); bx(k, WST, (0, .13, 0), (4.35, .82, 1.8)); [arkade(k, (e * 1.32, .1, .902), 1.35, .82, 3, 0, WST, 0x4a3a30) for e in (1, -1)]; ziegel(k, (0, .93, 0), 4.35, .95, 1.8, 0, RZ, 1, n=26, sock=.05); [fen32(k, (e * x, 1.16, .902), .17, .3) for e in (1, -1) for x in (.8, 1.28, 1.76)]; [fen32(k, (x, 1.16, -.902), .17, .3, PI) for x in (-1.7, -.85, 0, .85, 1.7)]; [bogfen(k, (x, .34, -.902), .15, .3, PI, WST2) for x in (-1.7, -.85, 0, .85, 1.7)]; [fen32(k, (e * 2.177, 1.16, z), .17, .3, e * PI / 2) for e in (1, -1) for z in (-.45, .45)]
        [koko(k, (-2.0 + i * .4, 1.86, .82), .39, .3, 0, WST, T if i % 2 else GRN32, .07, False) for i in range(11) if i != 5]; wf(k, GRD, (0, 1.9, 0), 4.3, 1.7, 1.0, .08, 0, 5, .28, lambda u, j, i: j == 1, GOLD); [k.ball(GOLD, (x, 2.98, 0), .035, 0) for x in (-1.1, -.8, -.5, .5, .8, 1.1)]
    glockturm(k, (0, 0, -.55), 1.05, 2.05, 1.5); tor32(k, (0, .02, -.02), .46, .56, 0, WST, STA2); schild32(k, (0, 1.72, -.02), .16)
    for e, f in ((1, (BLA32, 'stern', GOLD)), (-1, (KAR32, 'spirale', OCK32))):
        with k.at((e * 2.12, 0, .55)): ziegel(k, (0, 0, 0), 1.2, 1.55, 1.3, 0, RZ, 2, n=12); [fen32(k, (x, 1.02, .652), .15, .26) for x in (-.27, .27)]; tor32(k, (0, .02, .652), .3, .42); [fen32(k, (s * .602, y, 0), .15, .26, s * PI / 2) for s in (1, -1) for y in (.36, 1.02)]; tonne(k, (0, 1.55, 0), 1.24, 1.36, .85, 0, GRD, 4); zwiebel32(k, (0, 2.36, 0), .19, .46, *f, 10, .2, s=.85)
    with k.at((-1.1, 0, 1.65)): lat(k, [(.42, 0), (.4, .1)], WST2, 8, cap=WST); glocke32(k, (0, .1, 0), 1.75); k.box(tint(BRONZE, .85), (.42, .0, .28), (.22, .3, .06), (-.3, .8, 0), b=0)      # Riesenglocke mit ausgebrochenem Stück
    bx(k, WST2, (1.2, 0, 1.6), (.75, .1, 1.1)); rohr32(k, (1.2, .1, 1.7), 0, 1.35); [k.ball(IRON, (1.02 + i * .17, .09, 2.35), .085, 1) for i in range(3)]; k.ball(IRON, (1.19, .23, 2.32), .085, 1)
    lt32(k, (-.45, 0, 1.35), .4); lt32(k, (.4, 0, 1.95), -2.2, GRN32); lt32(k, (.6, 0, 2.1), .9); [flagge32(k, (e * .82, 0, .3), 2.1, .54, .48, 0.01 if e > 0 else PI) for e in (1, -1)]; [lampost(k, (e * 2.45, 0, 2.4), .85, IRON, 1.15) for e in (1, -1)]; k.mark('spots', (0, 0, 2.9), PI)
# ====================================================================== Wohnhäuser
def fhome_32_0(k):                                                      # Isba: Giebelhaus mit drei geschnitzten Fenstern, Scheitholz, Krautgarten, Gänse
    bod(k, 2.85, 2.85, GRAS32); isba(k, (-.1, 0, -.45), 1.5, .85, 1.45, .8, nf=3, y=.36, fw=.14, fh=.22, rows=4, sfen=0); esse_(k, (.3, 1.2, -.75), .45, .19, FELD); tor32(k, (.72, .04, -.6), .26, .46, PI / 2, WST, STA2); fen32(k, (.72, .36, .05), .14, .22, PI / 2); fen32(k, (-.92, .36, .05), .14, .22, -PI / 2); scheite(k, (-1.18, 0, -.6), .7, -PI / 2); feld22(k, (-.75, 0, .95), .9, .5, 'kohl'); zaun32(k, (-1.28, 1.3), (-.25, 1.3)); [gans(k, (x, 0, z), r) for x, z, r in ((.45, .75, .4), (.75, .95, 1.4))]; birke(k, (1.12, 0, .35), .8); pfl(k, (.95, 0, -.6), .4, .5, STA3, STA2, .3)
def fhome_32_0_b(k):                                                    # Hof mit Badehaus: Haus quer zur Straße mit Vordach, rauchende Banja, Heuhaufen, Schlitten
    bod(k, 2.85, 2.85, GRAS32); isba(k, (.2, 0, -.65), 1.75, .8, 1.0, .75, 0, True, nf=2, y=.34, tuer=0, fw=.15, fh=.22, rows=4); krylzo(k, (.2, 0, -.1), .6, .36, 0, 0, LEM, .3, 0, 'pult', .62)
    isba(k, (-.85, 0, .55), .8, .55, .75, .5, .15, False, nf=0, sfen=0, gf=False, rows=3, c=STA2, r=.055, zier=False, tuer=0); k.mark('smoke', (-.85, 1.15, .4)); esse_(k, (.7, 1.15, -.85), .42, .19, FELD); lat(k, [(.3, 0), (.34, .22), (.2, .5), (0, .62)], [STRAW, STRAW2, STRAW], 9, (1.02, 0, .55)); k.rod(STA2, (1.02, 0, .55), (1.02, .75, .55), .02, 4); schlitten(k, (.35, 0, .85), 1.9, .75, False); lt32(k, (-.2, 0, .95), .6); lat(k, [(.13, 0), (.15, .2)], STA3, 8, (-.3, 0, .45), cap=0x5fa8bf)
def fhome_32_0_c(k):                                                    # Waldhof: hohes Haus auf Unterbau mit Außentreppe, Speicherhütte auf Wurzelstümpfen (Labas), Pilze, Fichten
    bod(k, 2.85, 2.85, GRAS32); isba(k, (-.45, 0, -.4), 1.3, 1.15, 1.35, .75, nf=2, y=.66, fw=.15, fh=.24, rows=4, sfen=0); fen32(k, (-.45, .22, .345), .13, .13, 0, WST, False, False, False); fen32(k, (-1.17, .66, -.4), .15, .24, -PI / 2)
    with k.at((.27, 0, -.5)): [bx(k, mix(STA3, STA, k.R()), (.17, 0, .7 - i * .14), (.34, .09 + i * .12, .14)) for i in range(4)]; bx(k, STA3, (.17, 0, .0), (.36, .48, .42)); tor32(k, (0, .48, 0), .26, .44, PI / 2, WST, STA2, False); [pfosten(k, (.31, .48, z), .58, .035) for z in (-.17, .17)]; k.box(LEM[0], (.16, 1.09, 0), (.5, .04, .56), (0, 0, -.25), b=0); k.box(T, (.4, 1.025, 0), (.03, .05, .58), b=0, m='t')
    with k.at((.92, 0, .85), -.35):                                     # Hütte auf Hühnerbeinen
        for x in (-.16, .16): k.rod(STA2, (x, 0, 0), (x * .8, .42, 0), .07, 5, .8); [k.rod(STA2, (x, .08, 0), (x + math.sin(a) * .17, .0, math.cos(a) * .17), .04, 4, .5) for a in (0, 1.1, -1.1, PI)]
        with k.at((0, .4, 0)): bx(k, STA2, (0, 0, 0), (.62, .05, .6)); srub(k, (0, .04, 0), .5, .4, .5, 0, STA, .045, False); tor32(k, (0, .06, .29), .18, .26, 0, WST, STA2, False); gab(k, (0, .44, 0), .58, .5, .4, STA2, PI / 2); dach32(k, .5, .5, .44, .42, PI / 2, LEM, .1, .1, 2, .22, RAND, True, False)
    [fichte(k, (x, 0, z), s) for x, z, s in ((1.15, -1.0, 1.2), (-1.2, .75, .85))]; [(k.rod(WST, (x, 0, z), (x, .1, z), .025, 4), lat(k, [(.07, .08), (.05, .13), (0, .15)], KAR32 if i % 2 else 0x8a5a34, 7, (x, 0, z))) for i, (x, z) in enumerate(((-.85, 1.05), (-.68, .95), (-.75, 1.2)))]; scheite(k, (-.25, 0, .98), .6, .1, 2); esse_(k, (-.15, 1.55, -.7), .42, .18, FELD)
def fhome_32_1(k):                                                      # Haus der Handwerker: Vorbau mit Tonnengiebel, Freitreppe, Blumenbeet, Zaun
    bod(k, 2.9, 2.9, GRAS32); isba(k, (-.1, 0, -.6), 2.0, 1.05, 1.15, .9, 0, True, nf=2, y=.42, rows=4, tuer=None, over=.18); krylzo(k, (-.1, 0, 0), .72, .42, .24, 0, LEM, .52, 2, 'tonne', .62); tor32(k, (-.1, .24, -.0), .3, .46, 0, WST, STA2, False); esse_(k, (.5, 1.5, -.8), .55, .2)
    beet(k, (-.95, 0, .85), .7, .5, 4, 0, (KAR32, OCK32, 0x7fae4a, 0xd86bb0), STA2); zaun32(k, (-1.32, 1.32), (-.45, 1.32)); zaun32(k, (.35, 1.32), (1.32, 1.32)); birke(k, (1.18, 0, .3), .85); lt32(k, (.55, 0, .85), -.6, KAR32); pfl(k, (-.1, 0, 1.0), .5, .5, STEIN, FELD, .3); honig(k, (.98, 0, .8), .9)
def fhome_32_1_b(k):                                                    # Kaufmannshof: Haus mit Söllerturm unter Zeltdach, Schlitten, Pelze zum Trocknen
    bod(k, 2.9, 2.9, mix(GRAS32, ERD32, .4)); isba(k, (.3, 0, -.6), 1.55, .95, 1.2, .85, 0, True, nf=2, y=.38, tuer=.0, rows=4, over=.16); oktsrub(k, (-.85, 0, -.5), .5, 1.45); [fen32(k, (-.85 + math.sin(a) * .53, 1.0, -.5 + math.cos(a) * .53), .14, .22, a) for a in (0, -PI / 2, PI / 4, -PI / 4)]; fen32(k, (-.85, .34, .03), .14, .2, 0, WST, False); zelt(k, (-.85, 1.48, -.5), .6, .95, 8, LEM, 4, c=TUE, art='schuppe', z=.95)
    esse_(k, (.85, 1.4, -.85), .5, .2); pelze(k, (.75, 0, .75), -.15, .85, 3); schlitten(k, (-.45, 0, .8), 1.75, .8); zaun32(k, (-1.32, 1.32), (.1, 1.32)); flagge32(k, (1.25, 0, .25), 1.45, .4, .36); lt32(k, (.2, 0, .55), .5)
def fhome_32_1_c(k):                                                    # Kleiner Terem: zwei Stockwerke mit umlaufendem Söller, Tonnendach, Bienenkörbe
    bod(k, 2.9, 2.9, GRAS32)
    with k.at((-.12, 0, -.45)):
        srub(k, (0, 0, 0), 1.5, 1.5, 1.3); bx(k, STA3, (0, .76, .1), (1.95, .05, 1.7)); [bx(k, T if i % 3 == 1 else STA3, (-.88 + i * .16, .81, .93), (.11, .18, .03)) for i in range(12)]; bx(k, WST, (0, 1.0, .93), (1.96, .035, .05)); [pfosten(k, (x, 0, .9), .76, .045) for x in (-.9, -.32, .32, .9)]; [pfosten(k, (x, 1.03, .9), .5, .035) for x in (-.9, .9)]; [bx(k, STA3, (e * .96, .81, .3), (.03, .2, 1.24)) for e in (1, -1)]
        tor32(k, (0, .02, .7), .32, .5, 0, WST, STA2, False); [fen32(k, (x, .32, .72), .13, .2, 0, WST, False) for x in (-.48, .48)]; [fen32(k, (x, 1.04, .72), .16, .24) for x in (-.42, .42)]; [fen32(k, (s * .82, 1.04, -.1), .15, .24, s * PI / 2) for s in (1, -1)]; bx(k, STA2, (0, 1.5, .04), (1.7, .07, 1.55)); tonne(k, (0, 1.57, .04), 1.6, 1.5, 1.0, 0, LEM, 5, stern=False); fen32(k, (0, 1.68, .82), .15, .22, 0, WST, False)
        zwiebel32(k, (0, 2.5, -.35), .13, .32, KAR32, 'streif', OCK32, 8, .14, s=.7)
    bienen(k, (.98, 0, .85), .95, -.4); beet(k, (-.95, 0, 1.0), .7, .4, 4, 0, (OCK32, 0x7fae4a, KAR32, 0x5f9440), STA2); birke(k, (1.2, 0, -.9), .85); lt32(k, (.35, 0, .95), .3, TUE)
def palaty(k, p, w, h, d, rh, ry=0, c=RZ, stock=2, S=GRD, nf=3, tx=0, kn=4, band=lambda u, j, i: j == 0, laeden=True):
    """Steinhaus der Bojaren: Ziegel oder weißer Stein, geschnitzte Fensterrahmen, Reihe von Kokoschniki, steiles grünes Walmdach mit Goldknäufen"""
    with k.at(p, ry):
        ziegel(k, (0, 0, 0), w, h, d, 0, c, stock) if c != WST else (bx(k, WST2, (0, 0, 0), (w + .1, .14, d + .1)), bx(k, WST, (0, .14, 0), (w, h - .14, d)), [bx(k, RZ, (0, .1 + (h - .14) * (i + 1) / stock - .03, 0), (w + .06, .06, d + .06)) for i in range(stock)], [bx(k, RZ, (x * w / 2, .14, z * d / 2), (.1, h - .2, .1)) for x in (1, -1) for z in (1, -1)])
        e = (h - .14) / stock; z = d / 2 + .002; r = WST if c != WST else RZ3; m = min(.26, e - .32)
        for s in range(stock):
            for i in range(nf):
                x = (i - (nf - 1) / 2) * w / nf * .94
                if s or tx is None or abs(x - tx) > .3: fen32(k, (x, .14 + e * s + .14, z), min(.16, w / nf - .28), m, 0, r, laeden, s == stock - 1, s > 0)
            [fen32(k, (q * (w / 2 + .002), .14 + e * s + .14, u), .14, m, q * PI / 2, r, laeden) for q in (1, -1) for u in ((-d * .22, d * .22) if d > 1.1 else (0,))]; [bogfen(k, (u, .14 + e * s + .12, -z), .13, m, PI, r) for u in (-w * .25, w * .25)]
        tx is not None and tor32(k, (tx, .02, z), .3, min(.44, e - .16), 0, r); b = w / kn; [koko(k, (-w / 2 + b * (i + .5), h + .02, d / 2 - .08), b * .98, b * .72, 0, WST if c != WST else RZ3, T if i % 2 else (GRN32 if c != WST else KAR32), .08, False) for i in range(kn)]
        wf(k, S, (0, h, -.02), w - .02, d - .08, rh, .05, 0, 5, .25, band, GOLD); L = max(0, (w - d) / 2) * .8; [(k.rod(GOLD, (x, h + rh, 0), (x, h + rh + .13, 0), .018, 4), k.ball(GOLD, (x, h + rh + .15, 0), .038, 0)) for x in ((-L, L) if L > .12 else (0,))]
def fhome_32_2(k):                                                      # Bojarenhaus: roter Ziegel, zwei Stockwerke, Kokoschniki, Freitreppe unter Tonnendach
    bod(k, 2.95, 2.95, HOF32); pfl(k, (0, 0, 1.0), 2.4, .8, STEIN, FELD, .38); palaty(k, (-.1, 0, -.5), 2.05, 1.6, 1.35, 1.0, tx=.55, nf=3); krylzo(k, (.45, 0, .18), .66, .5, .2, 0, GRD, .46, 2, 'tonne', .66); esse_(k, (-.6, 2.0, -.75), .65, .2); flagge32(k, (-1.22, 0, .5), 1.6, .42, .38); lt32(k, (-.35, 0, .85), .5, KAR32); beet(k, (-.95, 0, 1.12), .6, .32, 3, 0, (KAR32, OCK32, 0xd86bb0, 0x7fae4a), WST2); birke(k, (1.22, 0, -.1), .85)
def fhome_32_2_b(k):                                                    # Eckhaus des Händlers: weißer Stein mit Laden, achteckiger Eckturm mit Zeltdach und Zwiebel
    bod(k, 2.95, 2.95, HOF32); pfl(k, (0, 0, 1.0), 2.4, .8, STEIN, FELD, .38); palaty(k, (.2, 0, -.55), 1.9, 1.5, 1.25, .95, c=WST, tx=-.15, nf=3, kn=4)
    with k.at((-.85, 0, .0)): lat(k, [(.44, 0), (.42, .14)], WST2, 8, ph=PI / 8); lat(k, [(.38, .14), (.38, .82), (.42, .85), (.42, .92), (.38, .94), (.38, 1.75), (.46, 1.82), (.46, 1.88)], [WST, RZ, RZ, WST2, WST, RZ, WST], 8, ph=PI / 8, cap=WST); [bogfen(k, (math.sin(a) * .353, 1.15, math.cos(a) * .353), .13, .36, a, RZ3) for a in (0, PI / 4, -PI / 4, -PI / 2)]; tor32(k, (0, .02, .355), .24, .46, 0, RZ3); zelt(k, (0, 1.88, 0), .46, .95, 8, GRD, 4, c=BLA32, art='stern', z=.95)
    awn(k, (.62, .82, .08), .95, .42, .16, 5); bx(k, STA3, (.62, .26, .32), (.85, .05, .3)); [bx(k, STA2, (.62 + x, 0, .32), (.05, .26, .26)) for x in (-.36, .36)]; [honig(k, (.35 + i * .2, .31, .32), .6) for i in range(2)]; [k.rod(c, (.8 + i * .1, .35, .2), (.8 + i * .1, .35, .45), .045, 6, m=mt(c)) for i, c in enumerate((KAR32, T))]; esse_(k, (.75, 1.9, -.75), .6, .2); lt32(k, (.55, 0, .75), PI); lt32(k, (-.3, 0, .95), .7, TUE)
def fhome_32_2_c(k):                                                    # Hof des Dieners am Zarenhof: rotes Haus mit Giebel als Tonne, Torbogen, Hauskapelle mit blauer Sternkuppel
    bod(k, 2.95, 2.95, HOF32); pfl(k, (0, 0, .95), 2.4, .8, STEIN, FELD, .38)
    with k.at((-.55, 0, -.5)): ziegel(k, (0, 0, 0), 1.45, 1.65, 1.4, 0, RZ, 2); [fen32(k, (x, 1.06, .702), .16, .28) for x in (-.36, .36)]; tor32(k, (0, .02, .702), .32, .42); [fen32(k, (x, .34, .702), .13, .22, 0, WST, False) for x in (-.46, .46)]; [fen32(k, (-.727, y, z), .15, .26, -PI / 2) for y in (.36, 1.06) for z in (-.32, .32)]; tonne(k, (0, 1.65, 0), 1.5, 1.46, 1.0, 0, GRD, 5, stern=False); fen32(k, (0, 1.78, .745), .15, .24, 0, WST, False)
    with k.at((.42, 0, .05)): [bx(k, WST, (x, 0, 0), (.13, .72, .24)) for x in (-.24, .24)]; bx(k, RZ, (0, .7, 0), (.66, .16, .22)); koko(k, (0, .86, -.08), .66, .4, 0, WST, T, .16, True, True, True); [bx(k, STA2, (e * .1, 0, -.02), (.18, .66, .05)) for e in (1, -1)]
    with k.at((.85, 0, -.7)): bx(k, WST2, (0, 0, 0), (.86, .12, .86)); bx(k, WST, (0, .12, 0), (.78, .82, .78)); [koko(k, (math.sin(a) * .33, .92, math.cos(a) * .33), .74, .46, a, RZ3, KAR32 if a else T, .07, True) for a in (0, PI / 2, PI, -PI / 2)]; [bogfen(k, (math.sin(a) * .392, .4, math.cos(a) * .392), .13, .34, a, RZ3) for a in (0, PI / 2, PI)]; stumpf(k, GRD[1], (0, .94, 0), .74, .74, .4, .4, .28); zwiebel32(k, (0, 1.12, 0), .24, .56, BLA32, 'stern', GOLD, 10, .3)
    esse_(k, (-.95, 2.1, -.9), .6, .2); flagge32(k, (1.26, 0, .55), 1.5, .4, .36); lt32(k, (.1, 0, .85), -.6); lt32(k, (.75, 0, .75), 2.8, GRN32)
# ====================================================================== Volksbau
def torturm(k, p, w=1.05, h=1.5, s=1.):
    """Haupttor des Kreml: Torblock, verjüngte Stufen mit Uhr und weißen Zierbögen, Zeltdach mit goldener Spitze"""
    with k.at(p, 0, s):
        ziegel(k, (0, 0, 0), w, h, w * .9, 0, RZ, 1, n=8); d = w * .45
        for e in (0, PI):
            with k.at((0, 0, 0), e): qd(k, HOLZD, (0, .02, d + .012), (w * .4, h * .36)); disc_half(k, HOLZD, (0, .02 + h * .36, d + .012), w * .2, 8); m = 8; f = w * .2; k.add([(math.cos(j / m * PI) * f * q, .02 + h * .36 + math.sin(j / m * PI) * f * q, d + .05) for q in (1, 1.28) for j in range(m + 1)], [(j, m + 1 + j, m + 2 + j, j + 1) for j in range(m)], WST, jit=.02); [bx(k, WST, (u * w * .23, 0, d + .02), (.07, .02 + h * .36, .06)) for u in (1, -1)]; [k.rod(IRON, (x, .02, d + .03), (x, h * .5, d + .03), .012, 4) for x in (-.13, 0, .13)]; koko(k, (0, h * .62, d), w * .4, w * .3, 0, WST, T, .05, True, True); [bogfen(k, (u * w * .34, h * .5, d), .09, .3, 0) for u in (1, -1)]
        [zinne(k, x * w * .36, h, q * (d - .05), w * .24, .22, .09, 0 if q > 0 else PI) for x in (-1, 0, 1) for q in (1, -1)]; [zinne(k, e * (w / 2 - .05), h, z, w * .24, .22, .09, e * PI / 2) for e in (1, -1) for z in (-.16, .16)]
        w2 = w * .68; y = h; ziegel(k, (0, y, 0), w2, .82, w2, 0, RZ, 1, n=0, sock=.05, fries=False)
        for a in range(4):
            with k.at((0, 0, 0), a * PI / 2): uhr32(k, (0, y + .46, w2 / 2), .21); koko(k, (0, y + .82, w2 / 2 - .05), w2 * .52, w2 * .42, 0, WST, KAR32, .06, False); k.cone(WST, (w2 * .46, y + .82, w2 * .46), .05, .26, 4)
        y += .82; lat(k, [(w2 * .42, y), (w2 * .42, y + .42), (w2 * .5, y + .46)], [RZ, WST], 8, ph=PI / 8, cap=WST); [qd32(k, HOLZD, i * PI / 4, w2 * .392, y + .12, .1, .24) for i in range(8)]; zelt(k, (0, y + .46, 0), w2 * .5, 1.05, 8, GRD, 5, lambda i, j: False, 'knauf'); k.rod(GOLD, (0, y + 1.5, 0), (0, y + 1.82, 0), .018, 4); k.ball(GOLD, (0, y + 1.58, 0), .055, 0); two_(k, [(0, y + 1.82, 0), (.27, y + 1.78, 0), (.17, y + 1.72, 0), (.27, y + 1.66, 0), (0, y + 1.65, 0)])
def uhr32(k, p, r=.2):
    """Turmuhr: dunkles Blatt mit goldenen Punkten und Zeigern"""
    with k.at(p):
        rng(k, GOLD, (0, 0, 0), r, .03, 12); disc(k, 0x24242c, (0, 0, .034), r * .84, 12); [disc(k, GOLD, (math.sin(q) * r * .68, math.cos(q) * r * .68, .038), r * .08, 4) for q in [i / 8 * TAU for i in range(8)]]
        for q, l in ((.8, .62), (-.9, .46)): c, s = math.cos(q) * r * .06, math.sin(q) * r * .06; k.add([(-c, s, .042), (c, -s, .042), (math.sin(q) * l * r, math.cos(q) * l * r, .042)], [(0, 1, 2)], GOLD, jit=0)
def uniq_32(k):                                                         # Kreml: rote Mauer mit Schwalbenschwanzzinnen, Torturm mit Zeltdach und Uhr, vier Ecktürme, im Hof Kirche mit fünf bunten Kuppeln und Glockenturm
    bod(k, 4.45, 4.45, HOF32); pfl(k, (0, 0, .75), 1.7, 1.3, STEIN, FELD, .4); pfl(k, (0, 0, 2.05), .7, .35, STEIN, FELD, .35)
    kmauer(k, (-1.72, 1.62), (-.4, 1.62), .82); kmauer(k, (.4, 1.62), (1.72, 1.62), .82); kmauer(k, (1.85, 1.5), (1.85, -1.75), .82); kmauer(k, (-1.85, -1.75), (-1.85, 1.5), .82); kmauer(k, (1.72, -1.88), (-1.72, -1.88), .82); torturm(k, (0, 0, 1.55), .92, 1.25, .92)
    [rturm32(k, (x, 0, z), .33, 1.35 if z > 0 else 1.6, .85, n=10, S=GRD) for x, z in ((-1.84, 1.62), (1.84, 1.62), (-1.84, -1.86), (1.84, -1.86))]
    kirche32(k, (.2, 0, -.62), 1.45, 1.35, RZ, BUNT); glockturm(k, (-1.15, 0, -.95), .62, 1.35, .95, WST); palaty(k, (1.28, 0, .38), 1.0, .72, .62, .5, -PI / 2, WST, 1, nf=2, tx=None, kn=3)
    lt32(k, (-.45, 0, .6), .5); lt32(k, (-.75, 0, .85), 1.9, KAR32); lt32(k, (.55, 0, .8), -.6, GRN32); [flagge32(k, (e * .72, 0, 2.05), 1.5, .4, .36, .01 if e > 0 else PI) for e in (1, -1)]; k.mark('spots', (0, 0, 2.15), PI)
# ====================================================================== Höfe
def puppe32(k, p, ry=0): x, y, z = p; k.rod(STA2, p, (x, y + .5, z), .035, 5); k.ball(STRAW, (x, y + .36, z), (.1, .13, .08), 0); k.ball(STRAW2, (x, y + .57, z), .065, 0); k.rod(STA2, (x - .2, y + .42, z), (x + .2, y + .42, z), .022, 4); lat(k, [(.08, .58), (.075, .62), (0, .74)], STEEL, 7, p)
def schilde32(k, p, ry=0, n=4, w=1.0):
    """Bock mit Tropfenschilden und Speeren"""
    with k.at(p, ry):
        [k.beam(STA2, (q * w / 2, 0, e * .13), (q * w / 2, .55, 0), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; bx(k, STA3, (0, .5, 0), (w + .12, .06, .06))
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n; O = [(math.sin(a) * .1, .12 + math.cos(a) * .1) for a in (1.6, .8, 0, -.8, -1.6)] + [(-.07, -.05), (0, -.2), (.07, -.05)]; c = T if i % 2 == 0 else KAR32
            with k.at((x, .36, .1), 0, 1, -.2): prisma(k, c, O, -.02, .02, GOLD, True, True); stern32(k, (0, .08, .026), .05, GOLD if c is T else WST)
            k.rod(STA3, (x + .1, .02, -.12), (x + .1, 1.15, .02), .013, 4); k.cone(STEEL, (x + .1, 1.14, .02), .025, .15, 4)
def berdysche(k, p, ry=0, n=5, w=.9):
    """Gestell mit Bardichen und Musketen im Wechsel"""
    with k.at(p, ry):
        [k.beam(STA2, (q * w / 2, 0, e * .15), (q * w / 2, .62, 0), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; bx(k, KAR32, (0, .56, 0), (w + .14, .06, .06))
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n
            if i % 2 == 0: k.rod(STA3, (x, .02, .15), (x, 1.12, -.08), .016, 4); two_(k, [(x + .01, .72, .03), (x + .1, .78, .025), (x + .14, .95, -.02), (x + .11, 1.1, -.05), (x + .03, 1.24, -.08), (x + .05, 1.08, -.05), (x + .02, 1.02, -.03)], STEEL)
            else: k.rod(STA2, (x, .02, .15), (x, .4, .07), .03, 4, .7); k.rod(IRON, (x, .38, .075), (x, 1.0, -.055), .014, 5)
def n32_barracks_0(k):                                                  # Lager der Druschina: Langhaus aus Rundstämmen, Schildbock, Strohpuppen, Wachfeuer
    bod(k, 4.45, 4.45, GRAS32); isba(k, (0, 0, -1.2), 2.7, 1.0, 1.35, 1.0, 0, True, nf=4, y=.38, tuer=0, rows=5); tonne(k, (0, 1.12, -.62), .8, .75, .6, 0, LEM, 2, hinten=False); schilde32(k, (-1.45, 0, .45), .6, 4, 1.05); schilde32(k, (1.45, 0, .45), -.6, 4, 1.05); [puppe32(k, (x, 0, z)) for x, z in ((-.95, 1.65), (.95, 1.65))]; feuerstelle(k, (0, 0, .55), 1.1); [flagge32(k, (x, 0, -.15), 1.9, .5, .44, r) for x, r in ((-2.05, .01), (2.05, PI))]; fichte(k, (-1.9, 0, -1.75), 1.3); birke(k, (1.95, 0, -1.6), 1.0); lt32(k, (-.6, 0, .85), 1.1); lt32(k, (.5, 0, .95), -2.0, KAR32); k.mark('spots', (0, 0, 1.4), PI)
def n32_barracks_1(k):                                                  # Strelizenhof: Ziegelkaserne mit Kokoschniki, Eckturm mit Zinnen, Bardichen, Kanone, Trommel
    bod(k, 4.45, 4.45, HOF32); pfl(k, (0, 0, .75), 3.6, 1.9, STEIN, FELD, .44); palaty(k, (-.35, 0, -1.15), 2.9, 1.45, 1.4, 1.0, tx=0, nf=5, kn=6); rturm32(k, (1.55, 0, -1.05), .5, 1.75, 1.0)
    berdysche(k, (-1.72, 0, .45), PI / 2 - .2, 6, 1.1); rohr32(k, (1.45, 0, .55), -.35, 1.1); [k.ball(IRON, (1.85 + (i % 2) * .12, .06 + (i // 2) * .1, 1.05), .06, 0) for i in range(3)]; lat(k, [(.17, 0), (.18, .03), (.18, .24), (.17, .27)], [STA3, T, STA3], 9, (.55, 0, .3), cap=KREIDE); puppe32(k, (-1.2, 0, 1.7)); lt32(k, (.15, 0, .6), .2); lt32(k, (-.35, 0, .6), -.2); [flagge32(k, (x, 0, 1.45), 1.9, .5, .44, r) for x, r in ((-2.05, .01), (2.05, PI))]; k.mark('spots', (0, 0, 1.4), PI)
def scheibe32(k, p, ry=0, s=1.):
    """Rundholzscheibe als Ziel, bemalt"""
    with k.at(p, ry, s): [k.beam(STA2, (x, 0, -.18), (x * .6, .95, 0), .05, .05, 0) for x in (-.36, .36)]; k.beam(STA2, (0, 0, -.45), (0, .8, -.04), .05, .05, 0); rng(k, STA2, (0, .6, -.0), .34, .08, 12); [disc(k, c, (0, .6, .085 + i * .006), r, 12) for i, (c, r) in enumerate(((HIRN, .32), (T, .24), (WST, .16), (KAR32, .08)))]; [k.rod(STA3, (x, y, .1), (x * 1.2, y + .03, .4), .008, 3) for x, y in ((.05, .64), (-.1, .52))]
def n32_range_0(k):                                                     # Schießplatz im Wald: offener Unterstand, Holzscheiben, Bogenständer
    bod(k, 4.45, 4.45, GRAS32); scheune(k, (-1.0, 0, -1.25), 1.9, .95, 1.1, LEM); [scheibe32(k, (x, 0, z), 0, 1.05) for x, z in ((.6, -1.45), (1.55, -1.3))]; zaun32(k, (.1, .55), (2.0, .55)); stand_(k, (-.55, 0, .35), .15, 1.0, 'bow', 4, STA2); [hayb(k, (x, 0, z), r) for x, z, r in ((-1.95, .1, .3), (-1.75, .45, -.2))]; lt32(k, (.75, 0, 1.15), PI); pelze(k, (-1.45, 0, 1.35), .3, .9, 3); [flagge32(k, (x, 0, z), 1.8, .48, .42, r) for x, z, r in ((-2.05, -.4, .01), (2.05, 1.1, PI))]; fichte(k, (1.95, 0, -1.9), 1.2); fichte(k, (-1.95, 0, -2.0), 1.05); k.mark('spots', (0, 0, 1.95), PI)
def n32_range_1(k):                                                     # Schützenhof: Ziegelbau mit offener Loggia im Obergeschoss, grünes Walmdach, Kugelfang
    bod(k, 4.45, 4.45, HOF32); pfl(k, (-.6, 0, .4), 2.6, 1.3, STEIN, FELD, .42)
    with k.at((-.85, 0, -1.1)):
        bx(k, WST2, (0, 0, 0), (2.4, .12, 1.65)); bx(k, WST, (0, .12, 0), (2.3, .82, 1.55)); arkade(k, (.35, .08, .777), 1.45, .78, 3, 0, WST, 0x4a3a30, .04); tor32(k, (-.8, .02, .777), .34, .46); bx(k, RZ, (0, .94, -.3), (2.25, .8, .9)); [bx(k, WST2, (0, y, 0), (2.4, .07, 1.62)) for y in (.92, 1.74)]; [lat(k, [(.075, 0), (.06, .1), (.09, .36), (.06, .56), (.085, .76)], [WST, WST2, WST, WST2], 7, (x, .99, .7), cap=False) for x in (-1.08, -.54, 0, .54, 1.08)]; [bx(k, T if i % 3 == 1 else KAR32, (-1.08 + i * .154, .99, .74), (.1, .2, .03)) for i in range(15)]; bx(k, WST, (0, 1.19, .74), (2.3, .04, .06)); [bogfen(k, (x, 1.12, .152), .15, .4) for x in (-.8, -.27, .27, .8)]
        [koko(k, (-.92 + i * .46, 1.8, .7), .45, .33, 0, WST, T if i % 2 else GRN32, .08, False) for i in range(5)]; wf(k, GRD, (0, 1.8, 0), 2.25, 1.5, 1.0, .06, 0, 5, .27, lambda u, j, i: j == 1, GOLD); [fen32(k, (e * 1.152, .36, 0), .17, .26, e * PI / 2, WST2) for e in (1, -1)]; zwiebel32(k, (0, 2.68, 0), .16, .4, GOLD, 'glatt', None, 8, .14, s=.8)
    [scheibe32(k, (x, 0, -1.45), 0, 1.) for x in (1.05, 1.8)]; kmauer(k, (.75, -2.0), (2.1, -2.0), 1.05, .2, RZ, bogen=False); stand_(k, (1.55, 0, .6), -.3, .9, 'bow', 4, STA2); [flagge32(k, (x, 0, z), 1.9, .5, .44, r) for x, z, r in ((-2.05, .45, .01), (2.05, 0, PI))]; lt32(k, (-.6, 0, .75), .4); berdysche(k, (-1.55, 0, 1.4), .2, 5, .85); k.mark('spots', (.2, 0, 1.75), PI)
def n32_stable_0(k):                                                    # Pferdehof: Blockstall mit Boxen, Koppel, Schlitten, Heu
    bod(k, 4.45, 4.45, GRAS32)
    with k.at((-.2, 0, -1.2)): srub(k, (0, 0, 0), 3.0, 1.2, 1.25); boxen(k, (0, .08, .7), 4, 2.9, .84, (0x8a5a34, None, 0x3a2a20, 0xd8cbb4), STA3, STA2, STAD); gab(k, (0, 1.2, 0), 3.05, 1.25, .8, STA2); dach32(k, 3.0, 1.25, 1.2, .82, 0, LEM, .2, .12, 5, .3)
    zaun32(k, (-2.0, .4), (-1.95, 1.8), .36); zaun32(k, (-1.95, 1.85), (-.6, 1.95), .36); nag(k, (-1.3, 0, 1.0), .7, 0xc9b896, 1.0, False); nag(k, (1.35, 0, .85), -.9, 0x7a4e30, 1.05); schlitten(k, (.3, 0, 1.25), 1.2, 1.0); trough(k, (1.5, 0, 1.65), .1, .8, STA2); [hayb(k, (x, 0, z), r) for x, z, r in ((1.9, -.2, .2), (1.8, -.55, -.1))]; flagge32(k, (2.05, 0, .1), 1.8, .48, .42, PI); birke(k, (1.95, 0, -1.6), 1.0); k.mark('spots', (0, 0, 2.05), PI)
def n32_stable_1(k):                                                    # Marstall: Ziegelbau mit Boxenreihe, Torhaus mit Tonnendach, Troika-Schlitten
    bod(k, 4.45, 4.45, HOF32); pfl(k, (-.2, 0, .2), 3.3, 1.1, STEIN, FELD, .44)
    with k.at((-.85, 0, -1.2)): ziegel(k, (0, 0, 0), 2.5, 1.1, 1.3, 0, RZ, 1, n=10); boxen(k, (0, .06, .655), 4, 2.3, .74, (0x5a3c26, 0xd8cbb4, None, 0x8a5a34), STA3, STA2, STAD); wf(k, GRD, (0, 1.1, 0), 2.45, 1.3, .8, .1, 0, 4, .28, lambda u, j, i: j == 1, GOLD)
    with k.at((1.15, 0, -1.1)): ziegel(k, (0, 0, 0), 1.35, 1.5, 1.6, 0, RZ, 2, n=8); tor32(k, (0, .02, .802), .5, .48); [fen32(k, (x, .98, .802), .15, .26) for x in (-.33, .33)]; [fen32(k, (.677, y, 0), .15, .26, PI / 2) for y in (.36, .98)]; tonne(k, (0, 1.5, 0), 1.4, 1.66, .95, 0, GRD, 5); zwiebel32(k, (0, 2.38, 0), .18, .44, KAR32, 'streif', WST, 8, .16, s=.8)
    schlitten(k, (.5, 0, 1.45), 1.35, 1.1); [nag(k, (1.35 + i * .06, 0, .95 + i * .42), 1.35, c, .92) for i, c in enumerate((0x3a2a20, 0xe2dccf))]; lt32(k, (.1, 0, .7), 1.2); trough(k, (-1.4, 0, .75), 0, .9, STA2); [hayb(k, (-1.85, y, z), .1) for y, z in ((0, 1.5), (0, 1.8), (.24, 1.65))]; flagge32(k, (-2.05, 0, .15), 1.9, .5, .44, .01); k.mark('spots', (-.2, 0, 2.05), PI)
def stand32(k, p, ry=0, art='pelz', w=1.1):
    """Marktstand unter gestreiftem Giebeldach auf Bauchpfosten"""
    with k.at(p, ry):
        [pfosten(k, (x * w / 2, 0, z), .84, .035) for x in (1, -1) for z in (-.3, .3)]; bx(k, STA3, (0, .3, .05), (w - .06, .05, .46)); bx(k, STA2, (0, 0, .05), (w - .16, .3, .36)); [awn(k, (0, 1.16, 0), w + .16, .46, .26, 6, ry=r) for r in (0, PI)]; k.rod(STA3, (-w / 2 - .14, 1.17, 0), (w / 2 + .14, 1.17, 0), .03, 5)
        for i in range(4):
            x = -w / 2 + w * (i + .5) / 4
            if art == 'pelz': k.blob((PELZ, 0xb8733c, 0xd9d4c8, PELZ2)[i], (x, .4, .05), (.12, .06, .17), 0, .08)
            elif art == 'honig': honig(k, (x, .35, .05), .75)
            elif art == 'fisch': bx(k, STA2, (x, .35, .05), (.2, .06, .34)); [k.ball(0xaebcc4, (x + q * .05, .42, .05), (.03, .025, .12), 0) for q in (1, -1)]
            else: [k.ball((KAR32, OCK32, 0x6f9a4a, KAR32)[i], (x + q * .05, .39, .05 + r * .07), .05, 0) for q in (1, -1) for r in (1, -1)]
def n32_market_0(k):                                                    # Markt von Nowgorod: Stände mit Pelzen, Honig und Fisch, Ratsglocke, Bär, Schlitten
    bod(k, 4.45, 4.45, mix(GRAS32, ERD32, .5)); pfl(k, (0, 0, .1), 2.4, 2.0, STA3, STA2, .42); stand32(k, (-1.25, 0, -1.3), .1, 'pelz'); stand32(k, (-1.55, 0, .5), PI / 2 - .2, 'honig'); stand32(k, (1.55, 0, .6), -PI / 2 + .2, 'fisch'); isba(k, (1.25, 0, -1.35), 1.25, .8, 1.1, .7, nf=2, y=.32, fw=.13, fh=.2, rows=3, sfen=0); glockenstuhl(k, (0, 0, -.95), 0, 1, .55); schlitten(k, (-.7, 0, 1.75), 1.75, 1.0); baer(k, (.75, 0, 1.65), -.9, .85); lt32(k, (-.6, 0, -.2), PI); lt32(k, (.55, 0, .55), 1.5, TUE); lt32(k, (-.2, 0, .55), -1.2, KAR32); [flagge32(k, (x, 0, z), 1.8, .48, .42, r) for x, z, r in ((-2.05, -.45, .01), (2.05, -.4, PI))]; k.mark('spots', (0, 0, 1.75), PI)
def n32_market_1(k):                                                    # Gostiny Dwor: Handelshof mit langer Arkade, Torhaus mit Zwiebelkuppel, Stände
    bod(k, 4.45, 4.45, HOF32); pfl(k, (0, 0, .75), 3.7, 2.0, STEIN, FELD, .44)
    with k.at((0, 0, -1.2)):
        for e in (1, -1):
            with k.at((e * 1.22, 0, 0)): bx(k, WST2, (0, 0, 0), (1.5, .12, 1.35)); bx(k, WST, (0, .12, 0), (1.45, .92, 1.25)); arkade(k, (0, .1, .627), 1.4, .86, 3, 0, WST, 0x4a3a30, .045); [bogfen(k, (e * .727, .35, z), .15, .34, e * PI / 2, RZ3) for z in (-.3, .3)]; [bogfen(k, (x, .4, -.627), .15, .34, PI, RZ3) for x in (-.4, .4)]; [koko(k, (-.48 + i * .48, 1.04, .55), .47, .34, 0, RZ3, T if i % 2 == 0 else GRN32, .08, False) for i in range(3)]; wf(k, GRD, (0, 1.04, 0), 1.45, 1.2, .72, .06, 0, 4, .27, lambda u, j, i: j == 0, GOLD, 0)
        ziegel(k, (0, 0, .08), 1.05, 1.6, 1.45, 0, RZ, 2, n=10); tor32(k, (0, .02, .807), .46, .5); [bogfen(k, (x, 1.02, .807), .14, .34) for x in (-.26, .26)]; [koko(k, (math.sin(a) * .47, 1.6, .08 + math.cos(a) * .67), 1.02 if a in (0, PI) else 1.4, .62, a, WST, T if a == 0 else KAR32, .07, True, a == 0) for a in (0, PI / 2, PI, -PI / 2)]; stumpf(k, GRD[1], (0, 1.62, .08), .95, 1.3, .5, .5, .4); zwiebel32(k, (0, 1.95, .08), .28, .68, TUE, 'spirale', OCK32, 12, .28)
    stand32(k, (-1.5, 0, .7), PI / 2 - .2, 'pelz'); stand32(k, (1.5, 0, .7), -PI / 2 + .2, 'obst'); lt32(k, (.55, 0, .65), .5); lt32(k, (-.45, 0, 1.25), 2.4, TUE); lt32(k, (-.2, 0, 1.45), -.8); karre(k, (1.05, 0, 1.75), .2, (0xd2b98a, OCK32)); [honig(k, (-1.5 + i * .22, 0, 1.65), 1.) for i in range(3)]; [flagge32(k, (x, 0, -.2), 2.0, .48, .44, r) for x, r in ((-2.05, .01), (2.05, PI))]; k.mark('spots', (0, 0, 1.75), PI)
def grab32(k, p): x, y, z = p; bx(k, STA2, p, (.05, .4, .05)); bx(k, STA2, (x, y + .24, z), (.2, .04, .05)); k.box(LEM[0], (x - .07, y + .37, z), (.17, .025, .12), (0, 0, .6), b=0); k.box(LEM[0], (x + .07, y + .37, z), (.17, .025, .12), (0, 0, -.6), b=0)
def n32_temple_0(k):                                                    # Holzkirche des Nordens: Blockwürfel, Achteck, hohes Zeltdach mit Schindelzwiebel, Tonnengiebel über Chor und Vorraum
    bod(k, 4.45, 4.45, GRAS32)
    with k.at((.1, 0, -.6)):
        srub(k, (0, 0, 0), 1.6, 1.15, 1.6); bx(k, STA2, (0, 1.14, 0), (1.8, .07, 1.8)); [tonne(k, (math.sin(a) * .6, 1.2, math.cos(a) * .6), 1.0, .62, .72, a, LEM, 1, hinten=False) for a in (0, PI / 2, -PI / 2, PI)]; oktsrub(k, (0, 1.2, 0), .66, .85); [fen32(k, (math.sin(a) * .67, 1.75, math.cos(a) * .67), .13, .2, a, WST, False, True, False) for a in (PI / 4, -PI / 4)]; zelt(k, (0, 2.05, 0), .74, 1.45, 8, LEM, 6, c=0xb9b5aa, art='schuppe', z=1.35)
        isba(k, (0, 0, 1.15), 1.05, .72, .7, .55, nf=0, tuer=0, sfen=1, gf=False, rows=3, y=.3, over=.12, eo=.12); [fen32(k, (s * .87, .5, z), .15, .3, s * PI / 2) for s in (1, -1) for z in (-.35, .35)]
        with k.at((0, 0, -1.15)): srub(k, (0, 0, 0), 1.0, .75, .7); tonne(k, (0, .76, 0), 1.15, .85, .75, PI, LEM, 2); zwiebel32(k, (0, 1.45, 0), .14, .34, 0xb9b5aa, 'schuppe', LEM[1], 8, .12, s=.7)
    [grab32(k, (x, 0, z)) for x, z in ((-1.6, .3), (-1.85, .7), (-1.45, .85), (-1.8, -.2))]; glockenstuhl(k, (1.5, 0, .85), -.3, 3, .95); [birke(k, (x, 0, z), s) for x, z, s in ((1.75, -1.5, 1.2), (-1.7, -1.55, 1.1))]; fichte(k, (1.95, 0, -.5), 1.1); flagge32(k, (-2.0, 0, 1.35), 1.7, .44, .4, .01); lt32(k, (.75, 0, 1.55), -.4, 0x2a2523); k.mark('spots', (.1, 0, 1.95), PI)
def n32_temple_1(k):                                                    # Kathedrale: weißer Stein, fünf Kuppeln in Gold und Sternenblau, freistehender Glockenturm mit Zeltdach
    bod(k, 4.45, 4.45, HOF32); pfl(k, (.3, 0, 1.4), 1.8, 1.2, STEIN, FELD, .4); kirche32(k, (.42, 0, -.55), 1.95, 1.75, WST, tuer=False); glockturm(k, (-1.4, 0, .05), .82, 1.75, 1.15, WST); krylzo(k, (.42, 0, .45), .72, .5, .12, 0, GRD, .5, 2, 'tonne', .72); tor32(k, (.42, .12, .43), .34, .46, 0, WST2, STA2, False)
    birke(k, (-1.75, 0, -1.5), 1.15); beet(k, (-1.2, 0, 1.45), .9, .45, 4, 0, (KAR32, OCK32, 0xd86bb0, 0x7fae4a), WST2); flagge32(k, (2.02, 0, 1.1), 1.8, .46, .42, PI); lt32(k, (-.3, 0, 1.3), .5, 0x2a2523); lt32(k, (1.2, 0, 1.35), -.5); k.mark('spots', (.3, 0, 2.0), PI)
def wagenburg(k, p, ry=0, s=1.):
    """Guljai-Gorod: fahrbare Bretterwand mit Schießscharten"""
    with k.at(p, ry, s):
        [rad(k, (e * .5, .16, -.12), .16, 0, 0, HOLZD, .05, STA2) for e in (1, -1)]; bx(k, STA2, (0, .14, -.12), (1.0, .06, .3))
        for i in range(6): x = -.5 + (i + .5) / 6; bx(k, T if i % 3 == 1 else mix(STA3, STA, k.R()), (x, .1, .06), (.15, .85 + .05 * (i % 2), .05)); i in (0, 2, 3, 5) and qd(k, 0x1c1512, (x, .52, .087), (.06, .14))
        bx(k, IRON, (0, .32, .09), (1.02, .04, .015)); bx(k, IRON, (0, .78, .09), (1.02, .04, .015)); [k.beam(STA2, (x, .2, -.25), (x, .7, .03), .05, .05, 0) for x in (-.35, .35)]
def n32_siege_0(k):                                                     # Kanonenhof: Schmelzofen aus Ziegel, offene Halle, Riesengeschütz, Guljai-Gorod
    bod(k, 4.45, 4.45, HOF32); scheune(k, (-.8, 0, -1.3), 2.3, 1.05, 1.15, LEM)
    with k.at((1.15, 0, -1.25)): ziegel(k, (0, 0, 0), 1.1, .95, 1.1, 0, RZ, 1, n=12); lat(k, [(.46, .95), (.24, 1.6), (.19, 2.25), (.26, 2.32), (.26, 2.42)], [RZ, RZ2, WST, RZ], 8, ph=PI / 8, cap=HOLZD); [koko(k, (math.sin(a) * .5, .95, math.cos(a) * .5), .85, .42, a, WST, T, .06, False) for a in (0, PI / 2, PI, -PI / 2)]; qd(k, 0x2b1f16, (0, .12, .56), (.42, .42)); qd(k, 0xff9a3c, (0, .14, .565), (.3, .28), 'g'); k.mark('smoke', (0, 2.5, 0)); k.mark('fire', (0, .2, .55))
    [k.rod(STA2, (-.25, .06, .75 + z), (.55, .06, .75 + z), .06, 5) for z in (-.2, .2)]; glocke32(k, (.15, .12, .75), 1.45); k.rod(BRONZE, (-.8, .3, -1.2), (-.1, .3, -1.2), .11, 9, .8); [bx(k, STA2, (x, 0, -1.2), (.14, .22, .4)) for x in (-.7, -.2)]; rohr32(k, (1.2, 0, .45), -.35, 1.35); wagenburg(k, (-1.25, 0, .75), .25, 1.05); [k.ball(IRON, (1.75 + (i % 3) * .13 - (.13 if i > 2 else 0), .07 + (i // 3) * .1, 1.15), .065, 0) for i in range(5)]; brt(k, (-.9, 0, -1.25), 3, .4, .9, .1); lt32(k, (.35, 0, -.05), .6); lt32(k, (-.25, 0, .3), 2.2, 0x6b5a48); [flagge32(k, (x, 0, -.25), 1.9, .5, .44, r) for x, r in ((-2.05, .01), (2.05, PI))]; k.mark('spots', (.1, 0, 1.4), PI)
# ====================================================================== kleine Bauten
def n32_tower_0(k):                                                     # Wachturm: achteckiger Blockturm, auskragender Wehrgang, Zeltdach
    bod(k, 2.85, 2.85, GRAS32)
    with k.at((0, 0, -.1)):
        [k.rock(mix(FELD, FELD2, k.R()), (math.sin(a) * .68, .0, math.cos(a) * .68), (.2, .16, .16), 7) for a in [i / 8 * TAU for i in range(1, 8)]]; oktsrub(k, (0, .04, 0), .66, 1.7); tor32(k, (0, .04, .64), .28, .46); fen32(k, (0, 1.05, .65), .12, .2, 0, WST, False)
        lat(k, [(.66, 1.62), (.86, 1.8), (.86, 1.86)], [STA2, STA3], 8, ph=PI / 8, cap=STA2); [bx(k, T if i % 2 == 0 else STA3, (math.sin(i * TAU / 8) * .78, 1.86, math.cos(i * TAU / 8) * .78), (.6, .3, .05), (0, i * TAU / 8, 0)) for i in range(8)]; [pfosten(k, (math.sin(a) * .72, 1.86, math.cos(a) * .72), .72, .045) for a in [(i + .5) / 8 * TAU for i in range(8)]]; zelt(k, (0, 2.58, 0), .82, 1.2, 8, LEM, 5, spitze='fahne')
    k.rod(IRON, (-1.05, 0, .8), (-1.05, .8, .8), .03, 5); lat(k, [(.06, .78), (.15, .98)], IRON, 7, (-1.05, 0, .8), cap=EMBER); k.mark('fire', (-1.05, 1.0, .8)); flagge32(k, (1.18, 0, .6), 1.6, .42, .38, PI); fichte(k, (1.15, 0, -1.1), .9); scheite(k, (-1.1, 0, -.6), .7, -PI / 2, 3); k.mark('spots', (0, 0, 1.25), PI)
def n32_tower_1(k):                                                     # Kremlturm: runder Ziegelturm mit Schwalbenschwanzzinnen und grünem Zeltdach
    bod(k, 2.85, 2.85, HOF32); rturm32(k, (0, 0, -.1), .8, 2.35, 1.35, RZ, 12, spitze='zwiebel', steine_=16); tor32(k, (0, .02, .74), .36, .5); koko(k, (0, 1.05, .66), .5, .4, 0, WST, T, .1, True, True); [behang32(k, (math.sin(a) * .8, 1.25, -.1 + math.cos(a) * .8), .24, .55, a) for a in (.85, -.85)]; [k.ball(IRON, (.95 + (i % 2) * .12, .06 + (i // 2) * .1, .75), .06, 0) for i in range(3)]; [flagge32(k, (x, 0, .95), 1.5, .4, .36, r) for x, r in ((-1.2, .01), (1.2, PI))]; k.mark('spots', (0, 0, 1.25), PI)
def n32_arms_0(k):                                                      # Rüstkammer: Schmiede aus Ziegel und Blockholz, Spitzhelme, Kettenhemden, Bardichen
    bod(k, 2.85, 2.85, HOF32); isba(k, (-.35, 0, -.65), 1.5, .95, 1.05, .8, 0, True, nf=2, y=.36, tuer=-.38, rows=4, fw=.15, fh=.22)
    with k.at((.95, 0, -.5)): ziegel(k, (0, 0, 0), .62, .55, .62, 0, RZ, 1, n=5, fries=False); bx(k, RZ, (0, .55, -.1), (.42, 1.3, .36)); bx(k, WST, (0, 1.8, -.1), (.52, .07, .46)); bx(k, RZ2, (0, 1.87, -.1), (.34, .16, .3)); qd(k, 0xff9a3c, (0, .32, .312), (.26, .14), 'g'); k.mark('smoke', (0, 2.1, -.1)); k.mark('fire', (0, .5, .15))
    anvil(k, (.55, 0, .2)); berdysche(k, (-.9, 0, .7), .45, 5, .7); lt32(k, (.85, 0, .4), -1.9); [(k.rod(STA2, (x, 0, .85), (x, .35, .85), .03, 5), lat(k, [(.09, .3), (.115, .42), (.07, .54)], IRON if i else STEEL, 7, (x, 0, .85)), lat(k, [(.08, .56), (.075, .62), (.03, .72), (0, .8)], [GOLD, STEEL, STEEL], 7, (x, 0, .85))) for i, x in enumerate((.3, .62))]; flagge32(k, (-1.24, 0, .05), 1.5, .4, .36, .01); k.mark('spots', (-.2, 0, 1.25), PI)
def n32_know_0(k):                                                      # Druckhof und Schule: weißes Haus mit Tonnengiebel, Bücherturm, Lesepult, Erdkugel
    bod(k, 2.85, 2.85, HOF32); pfl(k, (0, 0, .85), 2.2, .7, STEIN, FELD, .36)
    with k.at((-.25, 0, -.5)): bx(k, WST2, (0, 0, 0), (1.65, .13, 1.4)); bx(k, WST, (0, .13, 0), (1.55, 1.4, 1.3)); [bx(k, RZ, (0, y, 0), (1.61, .06, 1.36)) for y in (.78, 1.48)]; [bx(k, TUE, (x * .775, .13, z * .65), (.1, 1.36, .1)) for x in (1, -1) for z in (1, -1)]; tor32(k, (-.35, .02, .652), .32, .42, 0, RZ3); fen32(k, (.35, .34, .652), .17, .26, 0, RZ3); [fen32(k, (x, 1.0, .652), .16, .26, 0, RZ3) for x in (-.46, .02, .5)]; [fen32(k, (-.777, y, 0), .16, .26, -PI / 2, RZ3) for y in (.34, 1.0)]; tonne(k, (0, 1.54, 0), 1.6, 1.36, .95, 0, GRD, 5, stern=False); disc(k, WST, (0, 1.86, .712), .19, 12); stern32(k, (0, 1.86, .72), .16)
    with k.at((.85, 0, -.55)): lat(k, [(.42, 0), (.4, .13), (.36, .15), (.36, 1.7), (.44, 1.76), (.44, 1.82)], [WST2, WST2, WST, RZ, WST], 8, ph=PI / 8, cap=WST); [bogfen(k, (math.sin(a) * .333, y, math.cos(a) * .333), .12, .34, a, RZ3) for a in (0, PI / 4, PI / 2) for y in (.4, 1.15)]; zelt(k, (0, 1.82, 0), .44, .8, 8, GRD, 4, c=GOLD, z=.9)
    lat(k, [(.12, 0), (.06, .1), (.05, .4)], STA3, 7, (.95, 0, .6)); k.ball(0x3f7fa8, (.95, .56, .6), .15, 1); k.tube(GOLD, [(.95 + math.cos(a) * .2, .56 + math.sin(a) * .1, .6 + math.sin(a) * .17) for a in [i / 9 * TAU for i in range(10)]], .014, 3); bx(k, STA3, (-.95, .3, .65), (.5, .04, .3)); [bx(k, STA2, (-.95 + x, 0, .65), (.05, .3, .26)) for x in (-.18, .18)]; [book(k, (-1.05 + i * .2, .34, .65), .8, .2 * i, .1, c) for i, c in enumerate((KAR32, BLA32))]; lt32(k, (.4, 0, .75), 1.2); flagge32(k, (1.22, 0, .1), 1.5, .4, .36, PI); k.mark('spots', (-.25, 0, 1.25), PI)
def nmauer(k, a, b, h=1.1, d=.4):
    """Mauer aus hellem Feldstein mit überdachtem Holzwehrgang (Nowgoroder Art)"""
    L = math.dist(a, b); r = math.atan2(-(b[1] - a[1]), b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), r):
        bx(k, WST2, (0, 0, 0), (L, .16, d + .08)); bx(k, WST, (0, .16, 0), (L, h - .16, d)); [pl(k, mix(WST2, k.pick((FELD, 0xc79a7a, WST)), k.R(.2, .8)), (k.R(-.46, .46) * L, k.R(.05, h - .12), e * d / 2), (k.R(.12, .2), .08, .014), 0 if e > 0 else PI) for _ in range(int(L * 4)) for e in (1, -1)]; bx(k, STA2, (0, h, 0), (L, .06, d + .16)); m = max(2, round(L / .28)); [pl(k, T if i % 3 == 1 else mix(STA3, STA, k.R()), (-L / 2 + L * (i + .5) / m, h + .06, d / 2 + .04), (L / m * .9, .22, .03)) for i in range(m)]; n = max(2, round(L / .6)); [bx(k, STA2, (-L / 2 + .04 + (L - .08) * i / n, h + .06, e * d / 2), (.05, .42, .05)) for i in range(n + 1) for e in (1, -1)]; rf(k, LEM, (0, h + .46, 0), L - .04, d + .1, .26, .08, 0, 2, .28, None, None, .0)
def n32_castle_0(k):                                                    # Detinez: weiße Feldsteinburg mit hölzernen Wehrgängen, Rundtürme mit hohen Schindelkegeln, Palas mit Kokoschniki, Zeltdach-Bergfried
    bod(k, 6.0, 6.0, mix(GRAS32, HOF32, .5)); pfl(k, (0, 0, .5), 2.6, 2.6, STEIN, FELD, .5); [k.rock(FELD2, (x, .02, z), (.4, .3, .34), 9) for x, z in ((-2.65, -1.0), (2.65, -.8), (-1.2, -2.6), (1.3, -2.6), (2.62, .9))]
    nmauer(k, (-2.15, 2.2), (-.72, 2.2)); nmauer(k, (.72, 2.2), (2.15, 2.2)); nmauer(k, (-2.35, -2.0), (-2.35, 1.95)); nmauer(k, (2.35, 1.95), (2.35, -2.0)); nmauer(k, (2.1, -2.22), (-2.1, -2.22))
    for x, z in ((-2.28, 2.13), (2.28, 2.13), (-2.1, -2.1), (2.1, -2.1)):
        with k.at((x, 0, z)): lat(k, [(.62, 0), (.55, .22), (.5, 1.8), (.5, 1.85)], [WST2, WST, WST2], 10, cap=STA2); lat(k, [(.535, .9), (.53, .98)], RZ, 10, cap=False); lat(k, [(.6, 1.72), (.62, 1.78), (.62, 2.2)], [STA2, STA], 8, ph=PI / 8, cap=STA2); [qd32(k, HOLZD, i * PI / 4, .577, 1.92, .16, .13) for i in range(8)]; [qd32(k, HOLZD, a, .53, .55, .07, .26) for a in (0, PI / 2, PI, -PI / 2)]; zelt(k, (0, 2.2, 0), .64, 1.15, 8, LEM, 4, spitze='fahne' if z > 0 else 'knauf')
    with k.at((0, 0, 2.2)): [bx(k, WST, (e * .6, 0, 0), (.38, 1.15, .78)) for e in (1, -1)]; bx(k, WST, (0, 1.1, 0), (1.58, .8, .78)); [bx(k, RZ, (0, y, 0), (1.64, .06, .84)) for y in (1.1, 1.86)]; [arch22(k, (0, .98, e * .4), .42, RZ) for e in (1, -1)]; schild32(k, (0, 1.5, .392), .18); [bogfen(k, (x, 1.32, .392), .12, .34, 0, RZ3) for x in (-.5, .5)]; qd(k, HOLZD, (0, .02, -.1), (.9, 1.15)); [k.rod(IRON, (x, .02, .22), (x, 1.12, .22), .018, 4) for x in (-.3, -.1, .1, .3)]; [koko(k, (x, 1.9, e * .32), .5, .38, 0 if e > 0 else PI, RZ3, T, .08, False) for x in (-.52, 0, .52) for e in (1, -1)]; wf(k, LEM, (0, 1.9, 0), 1.5, .62, .7, .02, 0, 3, .26, None, GOLD); zwiebel32(k, (0, 2.5, 0), .16, .4, GOLD, 'glatt', None, 8, .14, s=.8)
    with k.at((-1.05, 0, -1.05)): bx(k, WST2, (0, 0, 0), (1.5, .25, 1.5)); bx(k, WST, (0, .25, 0), (1.36, 2.35, 1.36)); [bx(k, RZ, (0, y, 0), (1.42, .06, 1.42)) for y in (1.0, 1.8)]; [bogfen(k, (math.sin(a) * .682, y, math.cos(a) * .682), .14, .38, a, RZ3) for a in (0, -PI / 2, PI) for y in (1.15, 1.95) if a or y > 1.2]; tor32(k, (0, .02, .76), .34, .5, 0, RZ3); srub(k, (0, 2.6, 0), 1.6, .6, 1.6, 0, STA, .07, False); [fen32(k, (math.sin(a) * .88 + math.cos(a) * u, 2.78, math.cos(a) * .88 - math.sin(a) * u), .14, .22, a) for a in (0, PI / 2, -PI / 2, PI) for u in (-.4, .4)]; wf(k, LEM, (0, 3.2, 0), 1.6, 1.6, 1.35, .2, 0, 6, .26, lambda u, j, i: j == 1, None, 0); k.ball(GOLD, (0, 4.6, 0), .06, 0); behang32(k, (0, 1.75, .7), .4, .7)
    palaty(k, (.95, 0, -1.15), 1.9, 1.6, 1.4, 1.05, c=WST, tx=-.4, nf=3, kn=4, S=LEM); brunnen32(k, (-1.15, 0, .75), 1.05); rohr32(k, (1.35, 0, .75), 0, 1.05); berdysche(k, (1.7, 0, 1.5), -.2, 5, .8); lt32(k, (.45, 0, 1.2), .3); lt32(k, (-.45, 0, 1.2), -.3); [flagge32(k, (e * .95, 0, 2.75), 1.9, .46, .42, .01 if e < 0 else PI) for e in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def n32_store_0(k):                                                     # Vorratshaus: zwei Speicher auf Stelzen mit Pilzsteinen, Säcke, Honigfässer
    bod(k, 4.4, 2.9, GRAS32)
    for x, z, w, h, d, rh in ((-1.05, -.5, 1.55, 1.05, 1.25, .85), (.8, -.6, 1.0, .85, 1.0, .65)):
        with k.at((x, 0, z)): [lat(k, [(.1, 0), (.07, .2), (.17, .26), (.17, .31)], [FELD2, FELD, FELD], 7, (u * (w / 2 - .1), 0, v * (d / 2 - .1)), cap=FELD) for u in (1, -1) for v in (1, -1)]; bx(k, STA2, (0, .3, 0), (w + .2, .06, d + .2), ohne=()); isba(k, (0, .34, 0), w, h, d, rh, nf=0, sfen=0, gf=False, rows=4, tuer=0, over=.18); k.beam(STA3, (0, .02, d / 2 + .55), (0, .36, d / 2 + .1), .28, .04, 0)
    karre(k, (1.45, 0, .8), .15, (0xd2b98a, OCK32), s=1.1); [sck(k, p, 1.15) for p in ((-.1, 0, .55), (.15, 0, .45), (-1.95, 0, .7))]; [honig(k, (.45 + (i % 2) * .22, 0, .75 + (i // 2) * .22), 1.1) for i in range(3)]; [fass(k, (x, 0, z), .95) for x, z in ((1.75, -.4), (1.85, -.05))]; flagge32(k, (-2.0, 0, .3), 1.6, .44, .4, .01); lt32(k, (-.35, 0, 1.0), .5); k.mark('spots', (.1, 0, 1.2), PI)
def n32_wood_0(k):                                                      # Holzfällerhof im Birkenwald: Sägeschuppen, Stämme auf dem Schlitten, Bär am Waldrand
    bod(k, 4.4, 2.9, GRAS32); scheune(k, (-1.05, 0, -.6), 1.9, .95, 1.1, LEM); lg(k, (-1.05, .22, -.5), 1.4, .13, 0, 0xe8e2d4); [bx(k, STA2, (x, 0, -.5), (.12, .22, .3)) for x in (-1.5, -.6)]; stp(k, (1.3, 0, -.65), 3, 4, 1.3, .12, 0, STA, STA3); brt(k, (1.45, 0, .55), 4, .5, 1.1, .1); lat(k, [(.13, 0), (.12, .16)], BARK, 7, (.5, 0, .72), cap=HIRN); axe(k, (.42, .15, .72), 0, -.4, .4); lt32(k, (.45, 0, .25), 1.2); baer(k, (-1.55, 0, .8), .9, .8); bienen(k, (-.75, 0, .85), .9, .3); [birke(k, (x, 0, z), s) for x, z, s in ((.25, -1.15, 1.1), (-2.02, -1.1, 1.05))]; fichte(k, (.6, 0, -1.2), .95); flagge32(k, (2.05, 0, .05), 1.6, .44, .4, PI); k.mark('spots', (.3, 0, 1.15), PI)
def n32_stone_0(k):                                                     # Steinbruch: heller Kalkfels, Quader, Hebebock, Ziegelstapel
    bod(k, 4.4, 2.9, mix(GRAS32, HOF32, .5)); [k.rock(mix(WST2, 0xb9ad96, k.R()), (x, .05, z), d, 13) for x, z, d in ((-1.45, -.85, (.6, 1.1, .5)), (-.6, -1.0, (.7, .8, .42)), (.35, -1.05, (.55, .55, .36)), (-1.8, -.1, (.32, .5, .4)))]; [bx(k, mix(WST, WST2, k.R()), (x, y, z), (.36, .22, .26)) for x, y, z in ((-1.1, 0, .55), (-.7, 0, .7), (-.9, .22, .62))]
    [bx(k, mix(RZ, RZ3 if (i + j) % 2 else RZ2, k.R()), (1.25 + i * .19, j * .1, .65 + q * .15), (.17, .09, .13)) for i in range(4) for j in range(3 - (i == 3)) for q in (0, 1)]; [k.beam(STA2, (1.2 + math.sin(a) * .5, 0, -.45 + math.cos(a) * .45), (1.2, 1.55, -.45), .08, .08, 0) for a in (0, 2.1, 4.2)]; k.rod(ROPE, (1.2, 1.5, -.45), (1.2, .7, -.45), .013, 4); bx(k, WST, (1.2, .48, -.45), (.32, .22, .24), ohne=()); karre(k, (.15, 0, .1), .4, (WST, WST2)); lt32(k, (.35, 0, .8), -.8); flagge32(k, (2.05, 0, .1), 1.6, .44, .4, PI); fichte(k, (1.95, 0, -1.1), 1.0); k.mark('spots', (.4, 0, 1.0), PI)
def boot32(k, p, ry=0, s=1.):
    """Kleine Ladja: Boot mit hohen Steven und gestreiftem Rahsegel"""
    with k.at(p, ry, s):
        U = [(-.76, .05, .42), (-.55, .16, .2), (-.2, .24, .12), (.2, .24, .12), (.55, .16, .22), (.78, .05, .48)]; V = []
        for z, w, y in U: V += [(-w, y, z), (w, y, z), (-w * .5, -.13 + max(0, abs(z) - .4) * .7, z * .9), (w * .5, -.13 + max(0, abs(z) - .4) * .7, z * .9)]
        k.add(V, [f for i in range(5) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a, a + 4, a + 5, a + 1))] + [(0, 1, 3, 2), (20, 22, 23, 21)], STA2, jit=.05); [k.tube(T if e > 0 else STA3, [(e * w, y + .01, z) for z, w, y in U], .022, 4, m='t' if e > 0 else 'v') for e in (1, -1)]; k.rod(STA3, (0, .4, .76), (0, .62, .82), .035, 4, .7); k.rod(STA3, (0, .62, .82), (0, .58, .93), .03, 4, .6)
        k.rod(STA2, (0, .1, .05), (0, 1.1, .05), .022, 5); k.rod(STA2, (-.36, 1.02, .07), (.36, 1.02, .07), .015, 4); [two_(k, [(x0, 1.0, .08), (x1, 1.0, .08), (x1 * .95, .46, .15), (x0 * .95, .46, .15)], c) for x0, x1, c in ((-.34, -.11, T), (-.11, .11, WST), (.11, .34, T))]; [k.blob(c, (x, .16, z), (.1, .08, .11), 0, .08) for x, z, c in ((-.08, -.3, PELZ), (.08, -.18, 0xd2b98a))]
def n32_harbor_0(k):                                                    # Hafen von Archangelsk: Lagerhaus mit Tonnendach, Hebekran, zwei Stege, Ladjas, Pelzballen
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, mix(GRAS32, HOF32, .5))
    see(k); bx(k, FELD, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, STEIN, FELD, .4, .205); [steg(k, x, .7, .25, 2.7, (STA3, 0xa58258), STA) for x in (-1.45, .45)]; stu(k, (1.5, -.45, .55), .5, 5, .1, .13, STEIN)
    with k.at((-1.0, 0, -1.75)): srub(k, (0, 0, 0), 1.7, 1.1, 1.25); tor32(k, (0, .04, .68), .42, .55); [fen32(k, (x, .42, .7), .15, .24) for x in (-.55, .55)]; [fen32(k, (s * .92, .42, 0), .15, .24, s * PI / 2) for s in (1, -1)]; bx(k, STA2, (0, 1.1, 0), (1.9, .06, 1.45)); tonne(k, (0, 1.16, 0), 1.8, 1.42, 1.05, 0, LEM, 5, stern=False); fen32(k, (0, 1.28, .74), .16, .24, 0, WST, False); fen32(k, (0, 1.28, -.74), .16, .24, PI, WST, False)
    with k.at((1.1, 0, -1.7)): ziegel(k, (0, 0, 0), 1.05, .85, .95, 0, RZ, 1, n=8); srub(k, (0, .85, 0), 1.0, .5, .9, 0, STA, .06, False); wf(k, GRD, (0, 1.36, 0), 1.05, .95, .75, .16, 0, 4, .25, lambda u, j, i: j == 0, None, 0); k.ball(GOLD, (0, 2.15, 0), .05, 0); k.beam(STA2, (0, 1.2, .4), (0, 1.6, 1.45), .1, .1, 0); k.beam(STA2, (0, .9, .5), (0, 1.4, .95), .07, .07, 0); k.rod(ROPE, (0, 1.57, 1.4), (0, .85, 1.4), .014, 4); bx(k, 0xd2b98a, (0, .62, 1.4), (.24, .24, .22), ohne=()); tor32(k, (0, .02, .477), .3, .44)
    boot32(k, (-.5, -.3, 1.45), .05, 1.15); boot32(k, (1.5, -.3, 1.95), -.06, .95); net(k, (-1.8, .2, -.45), .6, .5, .2, 0xc9b07a, T); [fass(k, (x, .2, z), .85) for x, z in ((-.75, -.5), (-.55, -.35))]; [k.blob((PELZ, 0xb8733c, 0xd9d4c8)[i], (1.85, .28 + (i == 2) * .14, -.35 + (i % 2) * .26), (.15, .1, .13), 0, .08) for i in range(3)]; lt32(k, (.3, .2, -.1), 0); [flagge32(k, (x, .2, .1), 1.6, .46, .4, r) for x, r in ((-2.02, .01), (2.02, PI))]; k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n32_walls_c(k):                                                     # Pfosten: quadratischer Ziegelturm mit Zinnen und grünem Zeltdach
    k.ao = .6; k.aos = .5; bx(k, WST2, (0, 0, 0), (.76, .15, .76)); bx(k, RZ, (0, .15, 0), (.64, .95, .64)); bx(k, WST, (0, 1.08, 0), (.76, .06, .76)); [zinne(k, math.sin(a) * .32 + math.cos(a) * u, 1.14, math.cos(a) * .32 - math.sin(a) * u, .2, .2, .08, a) for a in (0, PI / 2, PI, -PI / 2) for u in (-.2, .2)]; [qd32(k, HOLZD, a, .323, .5, .07, .22) for a in (0, PI / 2, PI, -PI / 2)]
    cf(k, GRD, (0, 1.16, 0), .36, .72, 8, 3, lambda i, j: False, PI / 8); k.rod(GOLD, (0, 1.86, 0), (0, 2.14, 0), .013, 4); two_(k, [(0, 2.13, 0), (.22, 2.08, 0), (0, 1.99, 0)])
def n32_walls_a(k):                                                     # Mauerstück: roter Ziegel mit weißem Gurt und Schwalbenschwanzzinnen auf beiden Seiten
    k.ao = .6; k.aos = .35; bx(k, WST2, (.375, 0, 0), (.75, .14, .5)); bx(k, RZ, (.375, .14, 0), (.75, .6, .38)); bx(k, WST, (.375, .7, 0), (.75, .05, .46)); [zinne(k, x, .75, e * .16, .24, .26, .08, 0 if e > 0 else PI) for x in (.19, .56) for e in (1, -1)]
    for e in (1, -1):
        with k.at((.375, 0, 0), 0 if e > 0 else PI): [(qd(k, RZ2, (x, .16, .193), (.24, .26)), disc_half(k, RZ2, (x, .42, .193), .12, 6)) for x in (-.19, .19)]; [pl(k, RZ3, (x, y, .19), (.13, .05, .01)) for x, y in ((-.02, .6), (.3, .57), (-.28, .6))]
def n32_gates(k):                                                       # Tor: breiter Torturm mit Kokoschniki, Zeltdach und Zwiebel, seitlich Zinnenmauer
    bod(k, 4.4, 1.5, HOF32, 18); k.ao = .9; k.aos = .5
    for s in (1, -1): bx(k, WST2, (s * 1.72, 0, 0), (1.06, .14, .5)); bx(k, RZ, (s * 1.72, .14, 0), (1.06, .6, .38)); bx(k, WST, (s * 1.72, .7, 0), (1.06, .05, .46)); [zinne(k, s * x, .75, e * .16, .24, .26, .08, 0 if e > 0 else PI) for x in (1.42, 1.79, 2.13) for e in (1, -1)]; ziegel(k, (s * 1.03, 0, 0), .46, 1.3, 1.1, 0, RZ, 1, n=3, ecken=False, fries=False)
    bx(k, RZ, (0, 1.24, 0), (2.52, 1.0, 1.1), ohne=()); [bx(k, WST, (0, y, 0), (2.62, .07, 1.2)) for y in (1.3, 2.2)]; [bx(k, WST, (x * 1.26, .16, z * .55), (.11, 2.05, .11)) for x in (1, -1) for z in (1, -1)]; [k.beam(WST, (q * .84, .9, e * .5), (q * .5, 1.27, e * .5), .11, .12, 0) for e in (1, -1) for q in (1, -1)]
    for e in (0, PI):
        with k.at((0, 0, 0), e): koko(k, (0, 1.42, .55), .62, .6, 0, WST, T, .06, True, True); [bogfen(k, (x, 1.52, .552), .15, .42) for x in (-.55, .55)]; [behang32(k, (x, 2.04, .57), .24, .55) for x in (-.95, .95)]; [koko(k, (-1.0 + i * .5, 2.27, .47), .49, .36, 0, WST, GRN32 if i % 2 else T, .08, False) for i in range(5)]
    [koko(k, (e * 1.2, 2.27, 0), .9, .4, e * PI / 2, WST, GRN32, .07, False) for e in (1, -1)]; wf(k, GRD, (0, 2.26, 0), 2.35, .95, .55, .02, 0, 3, .27, None, GOLD); lat(k, [(.42, 2.4), (.4, 3.05), (.5, 3.12), (.5, 3.17)], [RZ, WST, WST], 8, ph=PI / 8, cap=WST); [qd32(k, HOLZD, i * PI / 4, .382, 2.76, .12, .24) for i in range(8)]; zelt(k, (0, 3.17, 0), .5, 1.05, 8, GRD, 5, c=GOLD, z=1.05)
    with k.part('door', (0, 0, 0)): [bx(k, mix(STA, STA3, k.R()), (-.66 + i * .19, .04, 0), (.18, 1.18, .07)) for i in range(8)]; [bx(k, IRON, (0, y, 0), (1.52, .05, .1)) for y in (.2, .6, 1.02)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_32|fhome_32_\d(_[bc])?|uniq_32|n32_\w+)$', n)}
