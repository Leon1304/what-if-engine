# Volk 30 Spanier (Kastilien und Andalusien, 15.–17. Jahrhundert), frei nach der Geschichte: weiß gekalkte Wände mit ockerfarbenem Sockel, flache Mönch-Nonnen-Dächer in heller Terrakotta,
# Arkaden und Innenhöfe mit Kachelbrunnen, bemalte Kacheln, Fenster mit Eisengittern, schmiedeeiserne Balkone mit Geranien, Mudéjar-Türme aus Ziegel mit Rautennetz, Wehrtürme mit runden Eckerkern,
# Zinnen mit Pyramidenhut, Glockenwände, Windmühlen der Mancha, Orangenbäume, Ölbäume, Agaven, Stiere, Bodegafässer. Zeichen: das geästete Schrägkreuz (Burgunderkreuz), hell auf Spielerfarbe.
# Haupthallen, Wohnhäuser (je Stufe drei Varianten), Volksbau Mission, alle Bauten, Mauern, Tor.
from polen import *
from nations import brunnen, qz, lat as lat_
from mathutils import Vector
import byzanz as BY, empires as R, east as E, schweiz as CH
KALK, KALK2, KALK3 = 0xfff7e2, 0xf0e4c8, 0xcfc2a8                       # Kalkputz
OCK, OCK2, ALM = 0xdc9f42, 0xb87c30, 0x8d3f34                           # Ockersockel, dunkler Ocker, Almagrarot
MZ, MZ2, MZ3 = 0xbe6a45, 0xa35337, 0xd68a62                             # Mudéjar-Ziegel
SA, SA2, SA3 = 0xe0c692, 0xc9ab74, 0xa68a5a                             # goldener Sandstein Kastiliens
KOB, GELB, GRUEN, WS = 0x2c64a8, 0xf0bd3c, 0x3f8f6a, 0xfbf7ee           # Kacheln
HO, HO2, HO3, EI, DU = 0x5f3d26, 0x84583a, 0xb08050, 0x33323a, 0x2a1f1a
ERD, HOF, HOF2 = 0xc2a16c, 0xe2cfa6, 0xcf9c6c
ZS = (0xc8713f, 0xe39a62, 0xa4532d)                                     # Dachziegel: Nonne, Mönch, First
ROTG, HAUT = 0xd8342f, 0xdfae84
CREME, BUR = 0xfff3d6, 0xc8232c                                          # Tuch, Burgunderrot
# ====================================================================== Dächer, Wände
def lat(k, P, C, *a, **kw): lat_(k, P, (C + C[-1:] * len(P))[:len(P) - 1] if isinstance(C, list) else C, *a, **kw)        # fehlende Ringfarben: letzte weiter
def zd(k, p, w, d, h, over=.15, ry=0, gi=0, band=(.5,), rows=2, cw=.16, gc=KALK, first=True, eo=.08):
    """Mönch-Nonnen-Dach, First entlang x; gi 0 Satteldach mit gekalktem Giebel, 1 Walmdach; p = Mitte auf Traufhöhe"""
    if gi and w < d - .01: return zd(k, p, d, w, h, over, ry + PI / 2, gi, band, rows, cw, gc, first)
    B = d / 2 + over; A = w / 2 + (over if gi else eo); y0 = -h * over / (d / 2); L = max(0., A - B * .92) if gi else A
    with k.at(p, ry), k.at((0, .075, 0)):
        for s in (1, -1): BY.dfl(k, (-s * A, y0, s * B), (s * A, y0, s * B), (s * L, h, 0), (-s * L, h, 0), ZS, cw, rows if s > 0 else 1, band)
        if gi: [BY.dfl(k, (s * A, y0, s * B), (s * A, y0, -s * B), (s * L, h, 0), (s * L, h, 0), ZS, cw, 1) for s in (1, -1)]; [k.rod(ZS[1], (sx * A, y0 + .02, sz * B), (sx * L, h + .02, 0), .034, 4) for sx in (1, -1) for sz in (1, -1)]
        elif gc is not None: [E.ori(k, [(s * w / 2, -.08, -d / 2), (s * w / 2, -.08, d / 2), (s * w / 2, h, 0)], gc, (s, 0, 0)) for s in (1, -1)]
        first and L > .06 and k.rod(ZS[1], (-L - .02, h + .025, 0), (L + .02, h + .025, 0), .048, 5)
def pd(k, p, w, d, h, over=.1, ry=0, band=(), rows=1, c=KALK, cw=.16):
    """Pultdach, hinten um h höher; p = Mitte auf vorderer Traufhöhe"""
    with k.at(p, ry): y0 = -h * over / d; BY.dfl(k, (-w / 2 - .05, y0 + .03, d / 2 + over), (w / 2 + .05, y0 + .03, d / 2 + over), (w / 2 + .05, h + .03, -d / 2), (-w / 2 - .05, h + .03, -d / 2), ZS, cw, rows, band); [E.ori(k, [(s * w / 2, -.02, d / 2), (s * w / 2, -.02, -d / 2), (s * w / 2, h, -d / 2)], c, (s, 0, 0)) for s in (1, -1)]
def wa(k, p, w, h, d, ry=0, c=KALK, sock=OCK, sh=.15, ges=OCK):
    """Gekalkter Mauerkörper mit farbigem Sockel und Traufband"""
    with k.at(p, ry): bx(k, c, (0, 0, 0), (w, h, d)); sock is not None and bx(k, sock, (0, 0, 0), (w + .035, sh, d + .035)); ges is not None and bx(k, ges, (0, h - .05, 0), (w + .06, .055, d + .06))
def hs(k, p, w, h, d, rh=.4, ry=0, gi=0, band=(.5,), c=KALK, sock=OCK, over=.15, stock=0, rows=2, ges=OCK):
    """Haus: Wand, Gurtband bei stock, Ziegeldach"""
    wa(k, p, w, h, d, ry, c, sock, .15, ges)
    with k.at(p, ry): stock and bx(k, OCK, (0, stock, 0), (w + .045, .045, d + .045)); zd(k, (0, h, 0), w, d, rh, over, 0, gi, band, rows, gc=c)
def bg(k, x, y, z, w, h, c=DU, t=.05, rc=OCK, seg=6, m=None):
    """Rundbogenfläche mit einfarbigem Rahmen, Blick +z"""
    BY.bog(k, x, y, z, w, h, c, m, True, t, seg, rc, None, False); h > w / 2 and [qd(k, rc, (x + s * (w / 2 + t / 2), y, z + .006), (t, h - w / 2)) for s in (1, -1)]
def fe(k, p, w=.17, h=.3, ry=0, art='reja', rahm=OCK, licht=True, topf_=False):
    """Fenster: reja = vorstehendes Eisengitter, laden = Klappläden in Spielerfarbe, rund = Rundbogen"""
    with k.at(p, ry):
        if art == 'rund': bg(k, 0, 0, .012, w, h, GLOW if licht else 0x3f3a3a, .045, rahm, 4, 'g' if licht else 'v')
        else: pl(k, rahm, (0, -.035, 0), (w + .08, h + .075, .02)); qd(k, GLOW if licht else 0x3f3a3a, (0, 0, .023), (w, h), 'g' if licht else 'v')
        if art == 'reja':
            [k.box(EI, (x * w * .5, -.02, .06), (.013, h + .04, .013), b=0) for x in (-1, -.34, .34, 1)]; [k.box(EI, (0, h * y, .06), (w + .02, .013, .014), b=0) for y in (.06, .55, 1.02)]; pl(k, KALK2, (0, -.075, 0), (w + .1, .04, .085)); pl(k, ZS[0], (0, h + .05, 0), (w + .12, .035, .1))
        elif art == 'laden': [(pl(k, T, (s * (w * .5 + .065), -.01, 0), (.085, h + .02, .03)), [qd(k, tint(0x8a8a8a, .6), (s * (w * .5 + .065), h * (.12 + .2 * i), .032), (.06, .012)) for i in range(4)]) for s in (1, -1)]; pl(k, KALK2, (0, -.07, 0), (w + .1, .035, .06))
        if topf_: ger(k, (0, -.035, .055), w * .9, 2)
def ger(k, p, w, n=3):
    """Geranien in Töpfen auf einem Brett oder Sims"""
    for i in range(n): x = p[0] - w / 2 + w * (i + .5) / n; k.cyl(T if i % 2 else ZS[0], (x, p[1], p[2]), .024, .045, 5, 1.35, m='t' if i % 2 else 'v'); k.ball(GRUEN, (x, p[1] + .06, p[2]), (.038, .028, .034), 0, .1); k.ball((ROTG, 0xf06a8a)[i % 3 == 2], (x + .005, p[1] + .08, p[2] + .015), (.03, .024, .028), 0, .1)
def bal(k, p, w=.42, ry=0, t=.17, tuer=True, dach=False, h=.36, blumen=True):
    """Schmiedeeiserner Balkon mit Glastür; p = Mitte auf Bodenhöhe an der Wand"""
    with k.at(p, ry):
        if tuer: pl(k, OCK, (0, 0, 0), (w * .56, h + .05, .02)); qd(k, GLOW, (0, .01, .023), (w * .4, h), 'g'); qd(k, HO, (0, .01, .027), (.016, h)); qd(k, HO, (0, h * .45, .027), (w * .4, .014))
        bx(k, KALK2, (0, -.045, t / 2), (w, .045, t)); [bx(k, EI, (s * w * .32, -.1, t * .35), (.022, .06, t * .6)) for s in (1, -1)]; n = max(4, round(w / .075)); X = [-w / 2 + w * i / n for i in range(n + 1)]
        [k.rod(EI, (x, 0, t), (x, .165, t), .0065, 3) for x in X]; [k.rod(EI, (s * w / 2, 0, t * .45), (s * w / 2, .165, t * .45), .0065, 3) for s in (1, -1)]; k.box(EI, (0, .16, t), (w + .02, .014, .018), b=0); [k.box(EI, (s * w / 2, .16, t / 2), (.018, .014, t), b=0) for s in (1, -1)]
        blumen and ger(k, (0, .172, t), w * .92, max(2, round(w / .14))); dach and pd(k, (0, h + .1, .1), w + .06, .2, .09, .05)
def tor(k, p, w=.4, h=.66, ry=0, c=HO2, rahm=SA, alfiz=None, st=True):
    """Rundbogentor aus genagelten Bohlen in Steinrahmen; alfiz = Kachelfeld im rechteckigen Rahmen nach Mudéjar-Art"""
    with k.at(p, ry):
        if alfiz is not None: pl(k, OCK, (0, 0, 0), (w + .34, h + .2, .014)); pl(k, alfiz, (0, 0, .004), (w + .27, h + .165, .014))
        bg(k, 0, 0, .026, w, h, c, .075, rahm); [qd(k, tint(c, .72), (-w / 2 + w * i / 4, .02, .029), (.012, h * (.92 if i == 2 else .78))) for i in (1, 2, 3)]; [k.ball(GOLD, (w * (i - 1.5) / 4, h * y, .034), .012, 0) for i in range(4) for y in (.25, .6)]; st and bx(k, SA2, (0, 0, .09), (w + .16, .04, .18))
def ka(k, p, w, h, ry=0, n=6, m=2, C=(T, WS, KOB, GELB), t=.016, rahm=OCK2):
    """Bemalte Kacheln: Felder mit Rauten; p = Mitte unten auf der Wand"""
    with k.at(p, ry):
        pl(k, rahm, (0, -.018, 0), (w + .036, h + .036, t)); u, v = w / n, h / m
        for i in range(n):
            for j in range(m): x, y = -w / 2 + u * (i + .5), v * j; a = C[0] if (i + j) % 2 == 0 else C[1]; b = C[1] if (i + j) % 2 == 0 else C[2 + (i + j) // 2 % 2]; qd(k, a, (x, y + .004, t + .003), (u - .008, v - .008)); r = min(u, v) * .34; y += v / 2; k.add([(x - r, y, t + .007), (x, y - r, t + .007), (x + r, y, t + .007), (x, y + r, t + .007)], [(0, 1, 2, 3)], b, mt(b), jit=.02)
def bk(k, w, h, z=0., c=BUR, s=1, f=lambda x: 0., d=.14, o=(0, 0)):
    """Geästetes Schrägkreuz auf der Fläche 0…w × 0…h; s = Seite, f = Welle des Tuchs"""
    for a, b in (((.06, .08), (.94, .92)), ((.06, .92), (.94, .08))):
        A, B = Vector((o[0] + a[0] * w, o[1] + a[1] * h, 0)), Vector((o[0] + b[0] * w, o[1] + b[1] * h, 0)); D = (B - A).normalized(); N = Vector((-D.y, D.x, 0)); q = d * h * .5; L = (B - A).length; g = lambda v: (v.x, v.y, f(v.x) + z * s)
        [k.add([g(A + D * L * i / 3 - N * q), g(A + D * L * (i + 1) / 3 - N * q), g(A + D * L * (i + 1) / 3 + N * q), g(A + D * L * i / 3 + N * q)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], c, jit=0) for i in range(3)]
        for i, u in enumerate((.2, .8)):
            for e in (1, -1): r = A + D * L * u + N * e * q * .9; P = [r - D * q * 1.1, r + D * q * 1.1, r + D * q * 1.9 * (1 if u < .5 else -1) + N * e * q * 1.7]; k.add([g(v) for v in P], [(0, 1, 2) if e * s > 0 else (2, 1, 0)], c, jit=0)
def fa(k, p, h=1.6, w=.54, l=.44, ry=0, r=.024):
    """Fahne in Spielerfarbe mit hellem Astkreuz"""
    x, y, z = p; ry = PI if not ry and x > .95 else ry; k.rod(HO2, p, (x, y + h, z), r, 6, .7); k.ball(GOLD, (x, y + h + .02, z), r * 1.7, 0)
    with k.at((x, y + h - l - .05, z), ry):
        X = [(0, 0), (w * .34, .03), (w * .67, -.02), (w, .035)]; f = lambda u: next(a[1] + (b[1] - a[1]) * (u - a[0]) / (b[0] - a[0]) for a, b in zip(X, X[1:]) if u <= b[0] + 1e-6)
        for a, b in zip(X, X[1:]): k.add([(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], l, b[1]), (a[0], l, a[1])], [(0, 1, 2, 3), (3, 2, 1, 0)], T, 't', jit=0)
        a, b = w * .13, w * .87; U = [a] + [x for x, _ in X if a < x < b] + [b]
        for s in (1, -1): [k.add([(u, l * .15, f(u) + s * .007), (v, l * .15, f(v) + s * .007), (v, l * .85, f(v) + s * .007), (u, l * .85, f(u) + s * .007)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], CREME, jit=0) for u, v in zip(U, U[1:])]; bk(k, b - a, l * .7, .013, BUR, s, f, o=(a, l * .15))
def beh(k, p, w=.32, h=.72, ry=0):
    """Hängende Bahn in Spielerfarbe mit Astkreuz und Goldsaum"""
    with k.at(p, ry):
        k.rod(GOLD, (-w / 2 - .04, 0, .02), (w / 2 + .04, 0, .02), .014, 4); k.add([(-w / 2, 0, .02), (w / 2, 0, .02), (w / 2, -h, .03), (0, -h * 1.13, .032), (-w / 2, -h, .03)], [(4, 3, 2, 1, 0), (0, 1, 2, 3, 4)], T, 't', jit=0); qd(k, GOLD, (0, -.06, .027), (w, .025))
        with k.at((-w / 2, -h * .5 - w / 2, .034)): qd(k, CREME, (w / 2, w * .1, 0), (w * .8, w * .8)); bk(k, w * .8, w * .8, .004, o=(w * .1, w * .1))
        qd(k, GOLD, (0, -h * .97, .035), (w, .03))
def ziw(k, w, d, y, seiten='vhlr', c=KALK, hut=OCK, s=.13, h=.15, sp=.27, t=.1, p=(0, 0, 0)):
    """Zinnen mit Pyramidenhut"""
    for q, L, D, r in (('v', w, d, 0), ('r', d, w, PI / 2), ('h', w, d, PI), ('l', d, w, -PI / 2)):
        if q in seiten:
            n = max(2, round(L / sp))
            with k.at(p), k.at((0, 0, 0), r):
                for i in range(n if q in 'vh' or not ('v' in seiten and 'h' in seiten) else n - 1): x = -L / 2 + s / 2 + (L - s) * (i + (0 if q in 'vh' or not ('v' in seiten and 'h' in seiten) else .5)) / (n - 1); bx(k, c, (x, y, D / 2 - t / 2), (s, h, t)); k.cone(hut, (x, y + h - .005, D / 2 - t / 2), s * .74, s * .62, 4, ph=PI / 4)
def gar(k, p, r=.2, h=.5, c=SA, dach=True, n=8):
    """Runder Eckerker auf Konsolringen, Kegeldach aus Ziegeln oder Zinnenkranz"""
    with k.at(p):
        lat(k, [(.02, -.34), (r * .45, -.24), (r * .5, -.2), (r * .8, -.12), (r * .84, -.07), (r, 0), (r, h), (r * 1.12, h + .03), (r * 1.12, h + .07)], [tint(c, .8), c, tint(c, .86), c, tint(c, .9), c, tint(c, 1.05), tint(c, .9)], n, cap=c); [qd8(k, DU, i, r * math.cos(PI / 8) + .004, h * .4, .045, h * .4) for i in range(0, 8, 2)] if n == 8 else None
        if dach: lat(k, [(r * 1.25, h + .06), (r * .62, h + .06 + r * .95), (0, h + .06 + r * 1.9)], [ZS[0], ZS[1]], n); lat(k, [(r * .95, h + .06 + r * .48), (r * .8, h + .06 + r * .7)], T, n, cap=False); k.ball(GOLD, (0, h + .08 + r * 1.9, 0), .035, 0)
        else: [bx(k, c, (math.sin(a) * r, h + .07, math.cos(a) * r), (r * .42, .11, .07), (0, a, 0)) for a in [i / 6 * TAU for i in range(6)]]
def seb(k, p, w, h, ry=0, n=3, m=4, c=MZ3, t=.022):
    """Rautennetz (Sebka) aus Ziegelstegen auf einem Blendfeld"""
    with k.at(p, ry):
        pl(k, MZ2, (0, 0, 0), (w, h, .008)); u, v = w / n, h / m
        for i in range(n):
            for j in range(m):
                x, y = -w / 2 + u * i, v * j
                for a, b in (((x, y), (x + u / 2, y + v / 2)), ((x + u / 2, y + v / 2), (x + u, y)), ((x, y + v), (x + u / 2, y + v / 2)), ((x + u / 2, y + v / 2), (x + u, y + v))): D = Vector((b[0] - a[0], b[1] - a[1], 0)).normalized(); N = Vector((-D.y, D.x, 0)) * t / 2; A, B = Vector((*a, .016)), Vector((*b, .016)); k.add([tuple(A - N), tuple(B - N), tuple(B + N), tuple(A + N)], [(0, 1, 2, 3)], c, jit=.03)
        [pl(k, c, (0, y - .015, 0), (w + .05, .03, .028)) for y in (0, h)]; [pl(k, c, (s * (w / 2 + .012), 0, 0), (.028, h, .026)) for s in (1, -1)]
def glo(k, p, s=1.): lat(k, [(.075, 0), (.06, .03), (.045, .1), (.02, .13)], [0xb98a34, GOLD, GOLD], 7, p, s=s); k.rod(HO, (p[0], p[1] + .12 * s, p[2]), (p[0], p[1] + .18 * s, p[2]), .014 * s, 4)
def mt30(k, p, w=.8, h=2.2, ry=0, stube=.6, dach=.42, felder=1, c=MZ, seiten=(0, 1, 2, 3), fahn=False):
    """Mudéjar-Turm: Ziegelschaft mit Rautennetz, Kachelband, Glockenstube mit offenen Bögen, Ziegelhelm"""
    with k.at(p, ry):
        bx(k, SA2, (0, 0, 0), (w + .08, .16, w + .08)); bx(k, c, (0, .16, 0), (w, h - .16, w)); f = (h - .5) / felder
        for q in seiten:
            with k.at((0, 0, 0), q * PI / 2):
                [pl(k, tint(c, k.R(.82, 1.16)), (k.R(-.38, .38) * w, k.R(.2, h - .1), w / 2), (.12, .045, .008)) for _ in range(int(6 * h * w))]
                for i in range(felder): y = .32 + f * i; seb(k, (0, y + f * .36, w / 2), w * .66, f * .5, 0, 2, max(2, round(f * .5 / .2))); bg(k, 0, y + .02, w / 2 + .01, w * .2, f * .28, GLOW, .035, MZ3, 4, 'g')
                ka(k, (0, h - .13, w / 2), w * .94, .1, 0, 6, 1, rahm=MZ2)
        bx(k, SA, (0, h, 0), (w + .12, .06, w + .12)); b = w * .86; y = h + .06
        if stube:
            [bx(k, c, (x * b * .4, y, z * b * .4), (b * .2, stube, b * .2)) for x in (1, -1) for z in (1, -1)]; bx(k, DU, (0, y, 0), (b * .55, .02, b * .55)); bogen(k, (0, y, 0), b, stube - .14, 1, 0, b * .98, .14, 0, c, MZ3, beid=True, enden=False, saeule=False); bogen(k, (0, y, 0), b, stube - .14, 1, PI / 2, b * .98, .14, 0, c, MZ3, beid=True, enden=False, saeule=False); glo(k, (0, y + stube * .42, 0), 1.5 * w); y += stube; bx(k, SA, (0, y - .02, 0), (b + .1, .06, b + .1)); y += .04
        if dach: zd(k, (0, y, 0), b, b, dach, .1, 0, 1, (), 1, .14); lat(k, [(.05, 0), (.07, .05), (.02, .1), (.015, .3)], [GOLD, GOLD, EI], 6, (0, y + dach + .06, 0)); fahn and two(k, [(0, y + dach + .34, 0), (.3, y + dach + .28, .03), (0, y + dach + .18, 0)], [(0, 1, 2)], T, 't')
        else: ziw(k, b + .06, b + .06, y, c=c, hut=SA)
def two(k, P, F, c, m=None): k.add(P, [f for a in F for f in (a, tuple(reversed(a)))], c, m or mt(c), jit=0)
def bogen(k, p, L, h, n, ry=0, t=.16, top=.12, tief=0., c=KALK, rc=OCK, vor=(), beid=False, enden=True, saeule=True, r=.036, sc=WS, innen=0x6a5444, gs=False):
    """Bogengang: schlanke Säulen, Rundbögen mit farbigem Rand; tief = Abstand der Rückwand; vor = Felder mit Vorhang"""
    u = L / n; rr = u / 2 - (.045 if saeule else L * .2); H = h + top; ys = h - rr; sg = 6
    with k.at(p, ry):
        if saeule: [(lat(k, [(r * 1.6, 0), (r * 1.2, .05), (r, .06), (r * .9, ys - .1), (r * 1.6, ys - .02)], [sc, sc, sc, OCK], 6, (-L / 2 + u * i, 0, 0), cap=False), bx(k, sc, (-L / 2 + u * i, ys - .03, 0), (.09, .035, t))) for i in range(0 if enden else 1, n + (1 if enden else 0))]
        for j in range(n):
            x = -L / 2 + u * (j + .5); A = [(x - math.cos(i / sg * PI) * rr, ys + math.sin(i / sg * PI) * rr) for i in range(sg + 1)]
            for e in (1, -1) if beid else (1,):
                z = e * t / 2
                if saeule or n > 1: [E.ori(k, [(x + s * u / 2, ys, z), (x + s * rr, ys, z), (x + s * rr, H, z), (x + s * u / 2, H, z)], c, (0, 0, e)) for s in (1, -1)]
                else: [E.ori(k, [(x + s * u / 2, ys, z), (x + s * rr, ys, z), (x + s * rr, H, z), (x + s * u / 2, H, z)], c, (0, 0, e)) for s in (1, -1)]
                for i in range(sg): (a, b), (g, d) = A[i], A[i + 1]; E.ori(k, [(a, b, z), (g, d, z), (g, H, z), (a, H, z)], c, (0, 0, e)); q = 1 + .04 / rr; f = lambda s, v: (x + (s - x) * q, ys + (v - ys) * q, z + e * .008); E.ori(k, [(a, b, z + e * .008), (g, d, z + e * .008), f(g, d), f(a, b)], rc, (0, 0, e))
            for i in range(sg): (a, b), (g, d) = A[i], A[i + 1]; E.ori(k, [(a, b, t / 2), (g, d, t / 2), (g, d, -t / 2), (a, b, -t / 2)], tint(c, .86), (x - (a + g) / 2, ys - (b + d) / 2, 0))
            tief and qd(k, innen, (x, 0, -tief), (u, H - .02))
            if j in vor: [E.zwei(k, [(x + s * rr, .02, -.03), (x + s * rr * .62, .02, 0), (x + s * rr * .5, ys * .5, .02), (x + s * rr * .1, ys + rr * .4, -.02), (x + s * rr, ys + rr * .4, -.03)], T) for s in (1, -1)]
        E.ori(k, [(-L / 2, H, t / 2), (L / 2, H, t / 2), (L / 2, H, -t / 2), (-L / 2, H, -t / 2)], c, (0, 1, 0)); gs and bx(k, OCK, (0, H - .02, 0), (L + .06, .05, t + .06))
def mr(k, a, b, h=.5, t=.12, c=KALK, sock=OCK):
    """Hofmauer: gekalkt, Sockelstreifen, Ziegelkappe"""
    L = math.dist(a, b)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])):
        bx(k, c, (0, 0, 0), (L, h, t)); sock is not None and bx(k, sock, (0, 0, 0), (L + .02, .1, t + .03)); w = t / 2 + .05; m = max(2, round(L / .17)); [E.ori(k, [(-L / 2 + L * i / m, h - .01, g * w), (-L / 2 + L * (i + 1) / m, h - .01, g * w), (-L / 2 + L * (i + 1) / m, h + .075, 0), (-L / 2 + L * i / m, h + .075, 0)], ZS[i % 2], (0, 1, g)) for g in (1, -1) for i in range(m)]; [E.ori(k, [(s * L / 2, h - .01, -w), (s * L / 2, h - .01, w), (s * L / 2, h + .075, 0)], ZS[2], (s, 0, 0)) for s in (1, -1)]; [E.ori(k, [(-L / 2, h - .01, g * w), (L / 2, h - .01, g * w), (L / 2, h - .01, 0), (-L / 2, h - .01, 0)], ZS[2], (0, -1, 0)) for g in (1, -1)]
def ht(k, p, w=.8, h=.95, ry=0, t=.26, kach=True):
    """Hoftor: freistehender Bogen mit Kachelfeld und Ziegeldach"""
    with k.at(p, ry): [(bx(k, KALK, (s * (w / 2 + .1), 0, 0), (.2, h + .14, t)), bx(k, OCK, (s * (w / 2 + .1), 0, 0), (.23, .16, t + .03))) for s in (1, -1)]; bogen1(k, w, h, t); kach and ka(k, (0, h + .025, t / 2), w * .9, .095, 0, 6, 1); zd(k, (0, h + .14, 0), w + .42, t, .13, .08, 0, 0, ())
def bogen1(k, w, h, t, top=.14, c=KALK, rc=OCK, seg=8, f=1.):
    """Offener Bogendurchgang der lichten Weite w, Scheitel h"""
    r = w / 2; ys = h - r * f; H = h + top; A = [(-math.cos(i / seg * PI) * r, ys + math.sin(i / seg * PI) * r * f) for i in range(seg + 1)]
    for (a, b), (g, d) in zip(A, A[1:]):
        E.ori(k, [(a, b, t / 2), (g, d, t / 2), (g, d, -t / 2), (a, b, -t / 2)], tint(c, .86), (-(a + g), ys - (b + d) / 2, 0))
        for e in (1, -1): z = e * t / 2; q = 1 + .06 / r; E.ori(k, [(a, b, z), (g, d, z), (g, H, z), (a, H, z)], c, (0, 0, e)); E.ori(k, [(a, b, z + e * .01), (g, d, z + e * .01), (g * q, ys + (d - ys) * q, z + e * .01), (a * q, ys + (b - ys) * q, z + e * .01)], rc, (0, 0, e))
    E.ori(k, [(-r, H, t / 2), (r, H, t / 2), (r, H, -t / 2), (-r, H, -t / 2)], c, (0, 1, 0))
def scheib(k, P, c, z, t, m=None):
    """Umriss P (gegen den Uhrzeigersinn, x/y) zur Platte der Dicke t ausgezogen, Vorderseite bei z"""
    n = len(P); k.add([(x, y, z) for x, y in P] + [(x, y, z - t) for x, y in P], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], c, m or mt(c), jit=.02)
def schwung(w, h):
    """Umriss eines geschwungenen Missionsgiebels über der Breite w, Höhe h; beginnt bei (-w/2, 0)"""
    Q = [(.5, 0), (.5, .16), (.47, .2), (.43, .21), (.4, .27), (.385, .36), (.35, .45), (.29, .5), (.25, .52), (.235, .6), (.22, .74), (.17, .87), (.09, .97), (0, 1.)]
    return [(x * w, y * h) for x, y in Q] + [(-x * w, y * h) for x, y in Q[-2::-1]]
def gibel(k, p, w, h, ry=0, t=.14, c=KALK, rand=OCK):
    """Geschwungener Giebel mit abgesetztem Rand"""
    with k.at(p, ry): P = schwung(w, h); scheib(k, [(x * 1.07, y * 1.05) for x, y in P], rand, t / 2 - .02, t - .04); scheib(k, [(x * .98, y * .97) for x, y in P], c, t / 2 + .012, t + .024)
def espa(k, p, w=.62, h=.6, ry=0, n=2, t=.15, c=KALK, kr=True):
    """Glockenwand mit offenen Bögen und Glocken"""
    with k.at(p, ry):
        bx(k, OCK, (0, 0, 0), (w + .08, .05, t + .06)); u = w / n
        if n:
            [bx(k, c, (-w / 2 + (i * u if 0 < i < n else (.04 if i == 0 else w - .04)), .05, 0), (.08, h * .8, t)) for i in range(n + 1)]
            for i in range(n):
                with k.at((-w / 2 + u * (i + .5), .05, 0)): bogen1(k, u - .08, h * .66, t, h * .14, c)
        [glo(k, (-w / 2 + u * (i + .5), .05 + h * .2, 0), min(1.1, u * 3)) for i in range(n)]; [k.rod(HO, (-w / 2 + u * (i + .5) - u * .3, .06 + h * .47, 0), (-w / 2 + u * (i + .5) + u * .3, .06 + h * .47, 0), .016, 4) for i in range(n)]
        with k.at((0, .05 + h * .8, 0)): bx(k, OCK, (0, 0, 0), (w + .08, .04, t + .06)); scheib(k, [(-w * .4, .04), (w * .4, .04), (w * .32, .1), (w * .14, .13), (w * .1, .24), (0, .3), (-w * .1, .24), (-w * .14, .13), (-w * .32, .1)], c, t / 2 - .02, t - .04); kr and kreuz(k, (0, .28, 0), 1.0)
def rose(k, p, r=.17, ry=0):
    """Rosenfenster als Vierpass"""
    with k.at(p, ry): rng(k, OCK, (0, 0, 0), r * 1.3, .025, 12); disc(k, HO, (0, 0, .028), r * 1.05, 12); [disc(k, GLOW, (math.sin(a) * r * .5, math.cos(a) * r * .5, .033), r * .42, 7, 'g') for a in (0, PI / 2, PI, -PI / 2)]; disc(k, T, (0, 0, .038), r * .2, 6)
def br(k, p, s=1.):
    """Kachelbrunnen: achteckiges Becken, Schale, Wasserstrahlen"""
    with k.at(p, 0, s):
        lat(k, [(.58, 0), (.58, .06), (.5, .07), (.5, .28), (.55, .29), (.55, .34), (.42, .34), (.42, .26)], [SA2, SA, KALK2, SA, SA, SA, KALK3], 8, ph=PI / 8, cap=0x4fb0cc); [(lambda a: ka(k, (math.sin(a) * .462, .1, math.cos(a) * .462), .32, .15, a, 4, 2, t=.008, rahm=KALK2))(i / 8 * TAU) for i in range(8)]
        lat(k, [(.1, .2), (.06, .3), (.05, .5), (.09, .54)], [WS, KOB, WS], 7, cap=False); lat(k, [(.05, .53), (.24, .62), (.25, .65), (.2, .64)], [WS, T, WS], 10, cap=0x6fc6dc); lat(k, [(.04, .62), (.035, .76), (.1, .82), (.0, .9)], [WS, GELB, GOLD], 7); [k.tube(0xc9ecf2, [(math.sin(a) * .06, .82, math.cos(a) * .06), (math.sin(a) * .17, .86, math.cos(a) * .17), (math.sin(a) * .3, .62, math.cos(a) * .3), (math.sin(a) * .34, .28, math.cos(a) * .34)], .011, 3) for a in [i / 4 * TAU + .4 for i in range(4)]]
def ora(k, p, s=1., kuebel=False):
    """Orangenbaum, auf Wunsch im Kübel"""
    with k.at(p, 0, s):
        y = .2 if kuebel else 0; kuebel and (lat(k, [(.12, 0), (.16, .18), (.17, .22)], [ZS[0], T], 8, cap=0x5a4030)); k.rod(0x7a5638, (0, y, 0), (0, y + .36, 0), .032, 5, .8); k.blob(0x3f7f3c, (0, y + .52, 0), (.24, .21, .24), 1, .07); k.blob(0x5a9a48, (.03, y + .63, .03), (.16, .12, .16), 1, .07)
        for i in range(9): a = i * 2.4; q = (.1, .2, .19)[i % 3]; k.ball(0xf58a1f, (math.sin(a) * q * 1.13, y + (.72, .5, .6)[i % 3], math.cos(a) * q * 1.13), .036, 0)
def ag(k, p, s=1.): [k.add([(math.cos(a + .5) * .03 * s + p[0], p[1], math.sin(a + .5) * .03 * s + p[2]), (math.cos(a - .5) * .03 * s + p[0], p[1], math.sin(a - .5) * .03 * s + p[2]), (p[0] + math.cos(a) * (.2 if i % 2 else .11) * s, p[1] + (.17 if i % 2 else .27) * s, p[2] + math.sin(a) * (.2 if i % 2 else .11) * s)], [(0, 1, 2), (2, 1, 0)], (0x7fa88a, 0x9cc0a0)[i % 2], jit=.05) for i, a in enumerate([j / 9 * TAU for j in range(9)])]
def zy(k, p, s=1.): BY.zyp(k, p, s)
def ol(k, p, s=1.): R.oliv(k, p, s, 0x97a56c)
def lt(k, p, ry=0, c=T, s=1., art=0):
    """Zierfigur: 0 Mann mit breitem Hut, 1 Frau mit Mantilla und weitem Rock, 2 Mönch, 3 Soldat mit Morion und Kragen"""
    with k.at(p, ry, s):
        if art == 2: c = 0x7a5638
        lat(k, [(.13 if art == 1 else .07, 0), (.12 if art == 1 else .09, .05 if art == 1 else .2), (.055, .27 if art == 1 else .355)] + ([(.06, .355)] if art == 1 else []), [c, c, c], 7, m=mt(c)); k.ball(HAUT, (0, .4, 0), .055, 0)
        if art == 0: k.cyl(HO, (0, .43, 0), .11, .015, 8); k.cyl(HO, (0, .44, 0), .055, .055, 7, .85); k.cyl(CREME, (0, .44, 0), .058, .015, 7)
        elif art == 1: k.ball(EI, (0, .425, -.015), (.06, .06, .055), 0); k.box(GOLD, (0, .47, -.03), (.06, .06, .012), b=0); [lat(k, [(r, y), (r * .97, y + .025)], CREME, 7, cap=False) for r, y in ((.126, .02),)]
        elif art == 2: k.ball(c, (0, .4, -.03), (.066, .066, .055), 0); k.rod(CREME, (.06, .24, .05), (.065, .05, .07), .008, 3)
        else: k.cyl(CREME, (0, .345, 0), .075, .025, 8); CH_mor(k, .43)
def CH_mor(k, y, r=.062):
    lat(k, [(r * 1.5, y), (r * 1.05, y + .012), (r * .8, y + .05), (0, y + .075)], [STEEL, STEEL, STEEL], 8, cap=False); two(k, [(0, y + .02, .1), (0, y + .09, .045), (0, y + .105, 0), (0, y + .09, -.045), (0, y + .02, -.1)], [(0, 1, 2, 3, 4)], STEEL)
def stier(k, p, ry=0, s=1., c=0x2c2522):
    """Kampfstier"""
    with k.at(p, ry, s):
        [k.rod(c, (x, 0, z), (x, .2, z), .026, 4, 1.5) for x in (.075, -.075) for z in (.17, -.18)]; k.blob(c, (0, .3, .03), (.125, .135, .27), 1, .02); k.blob(c, (0, .37, .14), (.1, .1, .13), 1, .02); k.beam(c, (0, .36, .25), (0, .24, .42), .11, .1, 0); k.ball(0x8a7a6a, (0, .23, .44), (.045, .035, .03), 0)
        for e in (1, -1): k.rod(0xf0e6cc, (e * .04, .37, .3), (e * .12, .39, .33), .02, 5, .8); k.rod(0xf0e6cc, (e * .12, .39, .33), (e * .13, .49, .4), .016, 4, .15)
        k.tube(c, [(0, .38, -.22), (0, .28, -.29), (0, .12, -.27)], .012, 3)
def mue(k, p, s=1., ry=0, h=1.35, r=.46):
    """Windmühle der Mancha: weißer Turm, Kegelhaube, vier Gatterflügel mit Segeltuch"""
    with k.at(p, ry, s):
        lat(k, [(r * 1.05, 0), (r * 1.04, .14), (r * 1.0, .15), (r * .86, h)], [KOB, KOB, KALK], 14, cap=False); lat(k, [(r * .88, h - .02), (r * .88, h + .03)], OCK, 14, cap=False); lat(k, [(r * 1.05, h), (r * .5, h + .3), (0, h + .5)], [0x6e5a48, 0x86705a], 12); lat(k, [(r * .87, h - .16), (r * .86, h - .09)], T, 14, cap=False); k.ball(GOLD, (0, h + .52, 0), .04, 0); tor(k, (0, 0, r * 1.01), .28, .5, 0, HO2, OCK); [fe(k, (math.sin(a) * r * .9, h * .72, math.cos(a) * r * .9), .1, .13, a, 'rund') for a in (-.55, .55)]
        with k.at((0, h + .1, r * .8), 0, 1, -.12):
            k.rod(HO, (0, 0, -.4), (0, 0, .16), .045, 6); k.ball(HO2, (0, 0, .16), .06, 0)
            for i in range(4):
                with k.at((0, 0, .13), 0, 1, 0, PI / 4 + i * PI / 2):
                    k.rod(HO2, (0, 0, 0), (0, .92, 0), .02, 4); [k.box(HO3, (.09, y, 0), (.2, .014, .014), b=0) for y in (.26, .42, .58, .74, .9)]; k.box(HO3, (.19, .26, 0), (.014, .65, .014), b=0); two(k, [(.01, .25, .012), (.185, .25, .012), (.185, .72, .012), (.01, .9, .012)], [(0, 1, 2, 3)], T if i % 2 == 0 else CREME)
def fab(k, p, n=3, ry=0, s=1.):
    """Bodega-Fässer liegend gestapelt"""
    with k.at(p, ry, s):
        for j in range(n):
            for i in range(n - j):
                with k.at(((i - (n - j - 1) / 2) * .3, .14 + j * .25, 0), 0, 1, PI / 2): lat(k, [(.11, -.18), (.14, -.05), (.14, .05), (.11, .18)], [HO, HO2, HO], 8, cap=HO3); [lat(k, [(.128, y), (.132, y + .03)], EI, 8, cap=False) for y in (-.12, .09)]
def ka_kan(k, p, ry=0, s=1.): kanone22(k, p, ry, s)
def puppe(k, p, ry=0): CH.puppe27(k, p, ry)
def lam(k, p, h=1.0):
    """Schmiedeeiserne Laterne"""
    x, y, z = p; k.cyl(SA2, p, .08, .08, 6, .8); k.rod(EI, p, (x, y + h, z), .02, 5); k.box(EI, (x, y + h, z), (.12, .02, .12), b=0); k.box(GLOW, (x, y + h + .02, z), (.09, .13, .09), b=0, m='g'); k.cone(EI, (x, y + h + .15, z), .09, .08, 4, ph=PI / 4)
def rodst(k, p, ry=0, n=3, w=.9):
    """Gestell mit Rundschilden und Degen"""
    with k.at(p, ry):
        [k.beam(HO, (q * w / 2, 0, e * .13), (q * w / 2, .6, 0), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; bx(k, HO2, (0, .55, 0), (w + .12, .055, .055))
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n
            with k.at((x, .33, .1), 0, 1, -.18): lat(k, [(.15, -.01), (.15, .012), (.05, .045), (0, .05)], [GOLD if i % 2 else STEEL, T if i % 2 else STEEL, GOLD], 10, rx=PI / 2)
            k.rod(STEEL, (x + w / n / 2, .06, .1), (x + w / n / 2, .62, .02), .012, 4); k.box(GOLD, (x + w / n / 2, .6, .02), (.12, .02, .03), b=0); k.rod(HO, (x + w / n / 2, .61, .02), (x + w / n / 2, .7, .01), .014, 4)
def pik(k, p, ry=0, n=6, w=.8, h=1.5): CH.piken(k, p, ry, n, w, h)
def stand(k, p, ry=0, art=0, w=1.05):
    """Marktstand mit gestreiftem Tuch: 0 Orangen und Zitronen, 1 Kacheln und Krüge, 2 Wein und Schinken, 3 Tuche und Silber"""
    with k.at(p, ry):
        [k.rod(HO2, (x * w / 2, 0, z), (x * w / 2, .82 if z > 0 else .98, z), .026, 5) for x in (1, -1) for z in (-.3, .32)]; awn(k, (0, 1.02, -.36), w + .14, .82, .19, 6, T, (CREME, GELB, CREME, 0xefdcb0)[art]); bx(k, HO, (0, 0, .08), (w - .02, .3, .38)); bx(k, HO3, (0, .3, .08), (w + .05, .035, .44)); X = [-w * .38 + w * .76 * i / 3 for i in range(4)]
        if art == 0: [korb(k, (x, .33, .08), .95, c) for x, c in zip(X, (0xf58a1f, GELB, 0xf58a1f, 0x7fae4a))]
        elif art == 1: ka(k, (0, .03, .272), w * .8, .22, 0, 8, 2); [topf(k, (x, .335, .08), .95, c, WS, i % 2) for i, (x, c) in enumerate(zip(X, (KOB, ZS[0], KOB, GELB)))]
        elif art == 2: [k.cyl(HO2, (x, .335, .08), .075, .17, 8, .9) for x in X[:2]]; [jug(k, (X[2] + i * .13, .335, .04), .7, ZS[0], CREME) for i in range(2)]; [(k.rod(EI, (x, .86, -.05), (x, .8, -.05), .006, 3), k.blob(0x9a4a34, (x, .68, -.05), (.06, .12, .045), 0, .05), k.rod(0xe8d8b8, (x, .74, -.05), (x, .83, -.05), .018, 4)) for x in (-w * .3, 0, w * .3)]
        else: [k.rod(c, (x, .39, -.08), (x, .39, .26), .05, 6, m=mt(c)) for x, c in zip(X, (T, ALM, KOB, T))]; [k.cyl(STEEL, (X[i] + .1, .335, .2), .04, .025, 7) for i in (0, 2)]
def pal(k, p, w, h, ry=0, t=.025): 
    with k.at(p, ry): pl(k, OCK, (0, 0, 0), (w, h, t))
def sonne(k, p, ry=0, r=.13):
    """Sonnenuhr aus Kacheln"""
    with k.at(p, ry): rng(k, OCK, (0, 0, 0), r * 1.2, .02, 12); disc(k, WS, (0, 0, .024), r, 12); [k.add([(math.sin(a - .06) * r * .62, math.cos(a - .06) * r * .62, .028), (math.sin(a) * r * .95, math.cos(a) * r * .95, .028), (math.sin(a + .06) * r * .62, math.cos(a + .06) * r * .62, .028)], [(2, 1, 0), (0, 1, 2)], KOB, jit=0) for a in [i / 8 * TAU for i in range(8)]]; disc(k, T, (0, 0, .029), r * .4, 8); k.rod(EI, (0, 0, .03), (0, -r * .3, .11), .008, 3)
# ====================================================================== Haupthallen
def hall_0_30(k):                                                       # Lager: Cortijo: weißes Gutshaus, Stallflügel, Hoftor mit Glockenwand, Windmühle, Ölbäume, Ziehbrunnen
    bod(k, 5.85, 5.85, ERD); pfl(k, (0, 0, .75), 2.6, 2.4, HOF, HOF2, .42)
    hs(k, (-.35, 0, -1.6), 3.3, 1.3, 1.35, .55, 0, 0, (.12, .5, .88), stock=.72, rows=3); tor(k, (-.35, 0, -.92), .5, .66); [fe(k, (x, .2, -.925), .18, .32) for x in (-1.5, .8)]; [fe(k, (x, .86, -.925), .17, .26, 0, 'laden', topf_=True) for x in (-1.5, .8)]; bal(k, (-.35, .8, -.925), .62); [fe(k, (-2.0, y, -1.6), .17, .28, -PI / 2) for y in (.2, .86)]; chimney(k, (-1.3, 1.55, -1.95), .55, KALK, .24)
    hs(k, (-2.15, 0, .65), 1.75, .78, .95, .36, PI / 2, 0, (.5,)); [bg(k, 0, 0, 0, .1, .1) for _ in ()]
    with k.at((-1.675, 0, .65), PI / 2): tor(k, (.42, 0, 0), .4, .56, 0, HO); fe(k, (-.35, .22, 0), .17, .26)
    mr(k, (-2.6, 2.4), (-.72, 2.4), .5); mr(k, (.72, 2.4), (2.6, 2.4), .5); mr(k, (2.6, 2.4), (2.6, .4), .5)
    ht(k, (0, 0, 2.4), .96, 1.05, 0, .3); espa(k, (0, 1.36, 2.4), .5, .42, 0, 1, .16)
    mue(k, (2.1, 0, -1.35), 1.05, .15); ol(k, (2.0, 0, .55), 1.05); ol(k, (-2.55, 0, -2.35), .7); brunnen(k, (.95, 0, .95), None, SA2, .27); [topf(k, (x, 0, z), 1.3, ZS[0], None, 1) for x, z in ((1.35, -.65), (1.15, -.5))]; ag(k, (2.3, 0, 1.95), 1.1); ag(k, (-2.2, 0, 1.95), 1.); fab(k, (1.75, 0, 1.75), 2, .1, .9); [fa(k, (e * .95, 0, 2.0), 1.75, .56, .46) for e in (1, -1)]; lt(k, (-.5, .05, 1.35), .5); lt(k, (.35, .05, 1.65), -.6, ALM, 1, 1); k.mark('spots', (0, 0, 2.75), PI)
def hall_1_30(k):                                                       # Dorf: Herrenhaus am Platz: Laubengang, Balkonreihe, Mudéjar-Turm, zwei Seitenflügel um den Hof, Kachelbrunnen, Orangen
    bod(k, 5.85, 5.85, ERD); pfl(k, (0, 0, .8), 3.1, 2.9, HOF, HOF2, .42)
    wa(k, (0, 0, -1.75), 4.7, 1.72, 1.3); bx(k, OCK, (0, .92, -1.75), (4.76, .05, 1.36)); [fe(k, (x, 1.05, -1.1), .19, .36, 0, 'laden') for x in (-2.0, -1.4, 1.4, 2.0)]; bal(k, (0, 1.0, -1.1), 1.1, 0, .2, True, False, .42); [bal(k, (e * .8, 1.0, -1.1), .4) for e in (1, -1)]; [zd(k, (e * 1.55, 1.72, -1.75), 1.62, 1.3, .5, .16, 0, 1, (.5,)) for e in (1, -1)]
    bogen(k, (0, 0, -.68), 3.1, .74, 5, 0, .16, .1, .4, vor=(0, 4)); pd(k, (0, .84, -.83), 3.1, .5, .16, .08, 0, (.1, .3, .5, .7, .9)); mt30(k, (0, 0, -1.95), 1.15, 2.5, 0, .55, .42)
    for e in (1, -1):
        hs(k, (e * 2.15, 0, .5), 1.9, .95, 1.05, .4, PI / 2, 0, (.12, .5, .88))
        with k.at((e * 1.625, 0, .5), -e * PI / 2): bogen(k, (0, 0, .12), 1.6, .66, 3, 0, .14, .08, .1, vor=(1,)); pd(k, (0, .74, .1), 1.7, .26, .1, .06)
        with k.at((e * 2.15, 0, 1.455)): fe(k, (0, .22, 0), .2, .36); ka(k, (0, .74, 0), .6, .13, 0, 6, 1)
        ora(k, (e * 1.05, .05, 1.9), .95, True); fa(k, (e * 1.12, 0, -.35), 1.95, .56, .46); lam(k, (e * 1.55, .0, 2.2))
    br(k, (0, .05, .85), .98); lt(k, (-.8, .05, .2), .5, KOB, 1, 1); lt(k, (.72, .05, 1.75), -.8); lt(k, (-.55, .05, 1.95), 1., 0, 1, 2); ag(k, (2.5, 0, 1.85), 1.); ag(k, (-2.5, 0, 1.85), 1.); [mr(k, (e * 2.65, 2.45), (e * 1.75, 2.45), .4) for e in (1, -1)]; k.mark('spots', (0, 0, 2.6), PI)
def hall_2_30(k):                                                       # Stadt: Alcázar: hoher Mudéjar-Turm, Prunktor aus Sandstein mit Wappen, doppelte Arkaden, zwei Eckpavillons, Wasserhof mit Kacheln und Orangen
    bod(k, 5.9, 5.9, ERD); pfl(k, (0, 0, .9), 3.4, 3.1, 0xf1e6cc, HOF, .42); bx(k, SA, (0, 0, -1.6), (5.3, .14, 2.3)); stu(k, (0, 0, -.45), 1.5, 2, .14, .07, SA)
    wa(k, (0, .14, -1.8), 4.9, 2.0, 1.4, 0, KALK, OCK, .16); bx(k, SA, (0, 1.12, -1.8), (4.96, .06, 1.46)); ziw(k, 4.9, 1.4, 2.14, 'vh', KALK, OCK, .13, .15, .32, p=(0, 0, -1.8))
    [zd(k, (e * 1.5, 2.1, -1.8), 1.65, 1.1, .5, .02, 0, 1, (.5,)) for e in (1, -1)]
    for e in (1, -1):
        with k.at((e * 1.5, .14, -.98)): bogen(k, (0, 0, 0), 1.7, .76, 3, 0, .18, .12, .1, vor=(1,), gs=True); bogen(k, (0, .93, 0), 1.7, .62, 4, 0, .14, .1, .1, KALK, KOB, gs=True); [k.box(EI, (0, .93 + y, .05), (1.7, .016, .016), b=0) for y in (.08, .2)]; [k.rod(EI, (-.82 + i * .137, .93, .05), (-.82 + i * .137, 1.13, .05), .007, 3) for i in range(13)]; ka(k, (0, .885, .09), 1.7, .1, 0, 12, 1); pd(k, (0, 1.68, -.02), 1.74, .26, .1, .1, 0, (.1, .5, .9))
    with k.at((0, .14, -1.0)):                                          # Prunktor
        bx(k, SA, (0, 0, 0), (1.3, 1.95, .5)); [lat(k, [(.075, 0), (.06, .08), (.05, .8), (.08, .88)], [SA2, WS, SA2], 8, (e * .45, 0, .32)) for e in (1, -1)]; bx(k, SA2, (0, .88, .16), (1.3, .08, .46)); tor(k, (0, 0, .25), .56, .8, 0, HO2, SA2, T); bal(k, (0, .97, .25), .8, 0, .2, True, False, .42); [lat(k, [(.05, .97), (.04, 1.02), (.035, 1.45), (.055, 1.5)], SA2, 7, (e * .5, 0, .3)) for e in (1, -1)]; bx(k, SA2, (0, 1.5, .1), (1.36, .07, .4)); gibel(k, (0, 1.95, .06), 1.15, .62, 0, .3, SA, SA2); beh(k, (0, 1.95, .27), .4, .34); [k.ball(GOLD, (e * .5, 2.08, .1), .055, 0) for e in (1, -1)]
    mt30(k, (0, 0, -2.2), 1.2, 3.3, 0, .62, .5, 2, fahn=True)
    for e in (1, -1):                                                   # Eckpavillons
        with k.at((e * 2.25, 0, .85)):
            wa(k, (0, 0, 0), 1.15, 1.35, 1.35); bx(k, OCK, (0, .8, 0), (1.2, .045, 1.4)); bal(k, (0, .86, .675), .6, 0, .18); tor(k, (0, 0, .675), .4, .62, 0, HO, SA, KOB); [fe(k, (-e * .575, y, z), .17, .3, -e * PI / 2, 'reja' if y < .5 else 'laden') for y in (.24, .94) for z in (-.3, .3)]; [bx(k, KALK, (x * .47, 1.35, z * .57), (.15, .42, .15)) for x in (1, -1) for z in (1, -1)]; bogen(k, (0, 1.35, .6), 1.0, .34, 2, 0, .1, .09, 0, enden=False, r=.025); bogen(k, (-e * .5, 1.35, 0), 1.2, .34, 2, -e * PI / 2, .1, .09, 0, enden=False, r=.025); bx(k, DU, (0, 1.35, 0), (.9, .015, 1.1)); zd(k, (0, 1.78, 0), 1.15, 1.35, .42, .14, 0, 1, (.5,))
        ora(k, (e * 1.32, .05, 2.0), 1., True); ora(k, (e * 1.32, .05, .05), .9, True); fa(k, (e * .92, 0, -.2), 2.2, .62, .5); lam(k, (e * .85, 0, 2.55), 1.1)
    bx(k, KOB, (0, .02, 1.95), (.5, .06, .85)); qz(k, 0x4fb0cc, (0, .085, 1.95), (.4, .75)); br(k, (0, .05, .95), 1.08); [ag(k, (e * 2.4, 0, 2.2), 1.05) for e in (1, -1)]; lt(k, (-.85, .05, 1.35), .5, ALM, 1, 1); lt(k, (.75, .05, 1.8), -.8); [lt(k, (e * .5, .05, .02), 0, T, 1.05, 3) for e in (1, -1)]; k.mark('spots', (0, 0, 2.7), PI)
# ====================================================================== Wohnhäuser
def fhome_30_0(k):                                                      # a: weißes Dorfhaus mit Hofmauer, Ölbaum und Töpfen
    bod(k, 2.85, 2.85, ERD); hs(k, (-.1, 0, -.7), 1.9, .8, 1.05, .42); tor(k, (-.35, 0, -.17), .34, .54, 0, T, OCK); fe(k, (.42, .22, -.175), .2, .3, topf_=False); ger(k, (-.75, .42, -.13), .28, 2); chimney(k, (-.7, .95, -.95), .4, KALK, .2); mr(k, (.35, 1.15), (1.2, 1.15), .34); mr(k, (1.2, 1.15), (1.2, .0), .34); ol(k, (.8, 0, .6), .85); [topf(k, (x, 0, .0), 1.2, c, None, 1) for x, c in ((.05, ZS[0]), (-1.0, KOB))]; ag(k, (-1.0, 0, .75), .9); fa(k, (-1.2, 0, .3), 1.3, .42, .36); k.mark('spots', (0, 0, 1.1), PI)
def fhome_30_0_b(k):                                                    # b: Höhlenhaus im Hang nach Art von Guadix: weiße Front, Kamine aus dem Fels, Feigenkakteen
    bod(k, 2.85, 2.85, ERD); [k.rock(mix(0xcf9f62, 0xb98450, k.R()), p, d, 13) for p, d in (((-.45, .05, -.85), (.85, 1.05, .55)), ((.5, .05, -.8), (.75, .85, .5)), ((.05, .1, -1.0), (.6, 1.25, .38)))]; wa(k, (-.05, 0, -.35), 1.75, .78, .3, 0, KALK, OCK, .13, None); scheib(k, [(-.92, .78), (.82, .78), (.7, .86), (.3, .92), (.12, 1.05), (-.22, 1.05), (-.4, .92), (-.8, .86)], KALK, -.2, .3); tor(k, (-.05, 0, -.195), .34, .56, 0, T, KOB); [fe(k, (x, .25, -.2), .19, .24, 0, 'rund') for x in (-.62, .52)]; pl(k, T, (-.05, .72, -.2), (1.75, .05, .02))
    for x, y, z, h in ((-.55, .85, -.7, .55), (.5, .7, -.75, .55)): lat(k, [(.13, 0), (.1, h * .8), (.15, h * .84), (0, h * 1.15)], [KALK, KALK, OCK], 8, (x, y, z)); k.mark('smoke', (x, y + h * 1.15, z))
    [(k.blob(0x6f9a4f, (x, .14 * s, z), (.09 * s, .15 * s, .035 * s), 0, .05), k.blob(0x7fae5a, (x + .09 * s, .33 * s, z), (.075 * s, .11 * s, .03 * s), 0, .05), k.blob(0x7fae5a, (x - .08 * s, .32 * s, z + .02), (.07 * s, .1 * s, .03 * s), 0, .05), k.ball(ROTG, (x + .1 * s, .45 * s, z), .028 * s, 0)) for x, z, s in ((1.05, .35, 1.2), (-1.1, .3, 1.))]; mr(k, (-1.15, 1.1), (-.35, 1.1), .28); [topf(k, (x, 0, .1), 1.1, c, None, 1) for x, c in ((.4, ZS[0]), (.62, KOB))]; CH.geiss(k, (.5, 0, .7), -1.1, .75); fa(k, (1.2, 0, .85), 1.25, .42, .36); k.mark('spots', (0, 0, 1.1), PI)
def fhome_30_0_c(k):                                                    # c: Winzerhof: niedriges Haus im Winkel, Weinlaube, Kelter und Fässer
    bod(k, 2.85, 2.85, ERD); hs(k, (-.2, 0, -.85), 1.8, .72, .85, .36); hs(k, (.72, 0, -.25), 1.25, .62, .75, .32, PI / 2, 0, (.5,)); tor(k, (-.45, 0, -.42), .32, .5, 0, HO2, OCK); fe(k, (.08, .24, -.425), .15, .22); bg(k, .72, 0, .38, .42, .46, DU); fab(k, (.72, 0, .45), 1, 0, .85); R.rebe(k, (-.55, 0, .25), 1.15, .85, .72, 0, 4); lat(k, [(.22, 0), (.24, .2), (.24, .24)], [HO2, EI], 9, (-.55, 0, .25), cap=0x6a2f4a); fab(k, (.55, 0, 1.0), 2, -.15, .8); ol(k, (-1.1, 0, 1.0), .7); lt(k, (-.1, 0, .8), .5, ALM); fa(k, (1.22, 0, .55), 1.3, .42, .36); k.mark('spots', (0, 0, 1.2), PI)
def fhome_30_1(k):                                                      # a: zweigeschossiges Haus mit Balkon und Geranien, Patio mit Brunnen
    bod(k, 2.9, 2.9, ERD); pfl(k, (0, 0, .65), 2.2, 1.0, HOF, HOF2, .36); hs(k, (-.05, 0, -.7), 2.0, 1.32, 1.1, .45, 0, 0, (.12, .5, .88), stock=.72); tor(k, (-.05, 0, -.145), .38, .6, 0, HO2, SA, KOB); [fe(k, (x, .2, -.15), .18, .32) for x in (-.7, .6)]; bal(k, (-.05, .8, -.15), .62); [fe(k, (x, .84, -.15), .17, .28, 0, 'laden', topf_=True) for x in (-.72, .62)]; chimney(k, (.65, 1.5, -1.0), .42, KALK, .2); ora(k, (1.0, .05, .5), .85); mr(k, (-1.3, 1.25), (-.45, 1.25), .32); ag(k, (-1.05, 0, .85), .9); [ger(k, (x, .05, .02), .3, 2) for x in (-.7, .6)]; fa(k, (-1.25, 0, .25), 1.55, .46, .4); lt(k, (.35, .05, .7), .3, ALM, .95, 1); k.mark('spots', (0, 0, 1.2), PI)
def fhome_30_1_b(k):                                                    # b: Haus mit Laubengang und Außentreppe zum Obergeschoss, Blumenwand
    bod(k, 2.9, 2.9, ERD); hs(k, (.15, 0, -.8), 1.9, 1.25, .95, .42, 0, 1, (.5,)); bogen(k, (.3, 0, -.12), 1.55, .6, 3, 0, .14, .1, .18, vor=(2,)); bx(k, KALK, (.3, .7, -.2), (1.62, .05, .34)); bx(k, OCK, (.3, .68, -.05), (1.62, .04, .04)); [k.rod(EI, (.3 - .78 + i * .13, .75, -.05), (.3 - .78 + i * .13, .93, -.05), .007, 3) for i in range(13)]; k.box(EI, (.3, .93, -.05), (1.6, .015, .02), b=0); [bg(k, x, .75, -.315, .24, .4, GLOW, m='g') for x in (-.1, .3, .7)]; ger(k, (.3, .95, -.05), 1.4, 7); [bx(k, KALK, (-1.05, 0, .55 - i * .17), (.42, .11 * (i + 1), .17)) for i in range(6)]; bx(k, KALK, (-1.05, 0, -.62), (.42, .7, .55)); [ger(k, (-1.22, .11 * (i + 1), .55 - i * .17), .08, 1) for i in range(0, 6, 2)]; [qd(k, KOB, (-1.05, .11 * i + .01, .636 - i * .17), (.4, .09)) for i in range(6)]; ora(k, (.95, 0, .75), .85, True); topf(k, (.35, 0, .35), 1.4, ZS[0], None, 1); lt(k, (-.1, 0, .75), .4); fa(k, (-1.25, 0, 1.0), 1.5, .46, .4); k.mark('spots', (0, 0, 1.2), PI)
def fhome_30_1_c(k):                                                    # c: Müllerhaus der Mancha: Windmühle mit niedrigem Anbau, Kornsäcke, Esel
    bod(k, 2.9, 2.9, ERD); mue(k, (-.35, 0, -.55), 1.06, .12); hs(k, (.72, 0, -.7), 1.05, .72, .85, .32, 0, 0, (.5,)); fe(k, (.72, .24, -.275), .19, .28, topf_=True); [sck(k, p, 1.1) for p in ((.35, 0, .25), (.55, 0, .35), (.45, .2, .3))]; feld22(k, (-.9, 0, .85), .75, .7, 'korn'); mr(k, (.35, 1.2), (1.25, 1.2), .3); nag(k, (.8, 0, .7), -1.2, 0x8f8578, .72, True, 0x4a423c); fa(k, (1.25, 0, .35), 1.45, .46, .4); k.mark('spots', (0, 0, 1.15), PI)
def fhome_30_2(k):                                                      # a: Stadthaus: drei Geschosse, Prunktor, Balkone, offene Loggia unter dem Dach
    bod(k, 2.95, 2.95, ERD); pfl(k, (0, 0, .75), 2.4, 1.1, 0xf1e6cc, HOF, .36); wa(k, (-.1, 0, -.6), 2.0, 1.62, 1.35); [bx(k, OCK, (-.1, y, -.6), (2.05, .045, 1.4)) for y in (.72, 1.27)]; bx(k, DU, (-.1, 1.6, -.6), (1.7, .1, 1.05)); bogen(k, (-.1, 1.62, .0), 1.95, .3, 6, 0, .1, .08, .12, r=.022); [bogen(k, (-.1 + e * .95, 1.62, -.6), 1.25, .3, 4, e * PI / 2, .1, .08, .12, r=.022) for e in (1, -1)]; bx(k, KALK, (-.1, 1.62, -1.2), (1.95, .38, .1)); zd(k, (-.1, 2.0, -.6), 2.0, 1.3, .42, .16, 0, 1, (.5,)); tor(k, (-.1, 0, .08), .42, .62, 0, HO2, SA, T); [fe(k, (x, .2, .075), .19, .34) for x in (-.8, .6)]; bal(k, (-.1, .8, .075), .7, 0, .2); [bal(k, (x, .8, .075), .38, 0, .15) for x in (-.8, .6)]; ka(k, (-.1, 1.36, .075), 1.7, .14, 0, 12, 1); [fe(k, (.9, y, -.6), .18, .3, PI / 2, a) for y, a in ((.22, 'reja'), (.86, 'laden'))]; br(k, (.8, .05, .75), .5); ora(k, (-1.1, .05, .7), .8, True); lam(k, (.35, .05, .6), .75); fa(k, (-1.28, 0, .2), 1.8, .5, .42); lt(k, (-.35, .05, .85), .3, KOB, 1, 1); k.mark('spots', (0, 0, 1.2), PI)
def fhome_30_2_b(k):                                                    # b: Kaufmannspalast mit Mudéjar-Eckturm und Zinnen
    bod(k, 2.95, 2.95, ERD); pfl(k, (0, 0, .8), 2.4, 1.0, 0xf1e6cc, HOF, .36); hs(k, (.3, 0, -.65), 1.75, 1.45, 1.2, .46, 0, 0, (.12, .5, .88), stock=.78); mt30(k, (-.85, 0, -.45), .72, 1.75, 0, .42, .34); tor(k, (.05, 0, -.045), .4, .64, 0, HO2, SA, KOB); fe(k, (.68, .22, -.05), .2, .36); bal(k, (.05, .86, -.05), .5); bal(k, (.7, .86, -.05), .5); ka(k, (.38, 1.29, -.05), 1.2, .11, 0, 10, 1); chimney(k, (.8, 1.65, -.95), .4, KALK, .2); awn(k, (.68, .7, -.02), .55, .32, .1, 4); [korb(k, (x, .05, .25), .9, c) for x, c in ((.55, 0xf58a1f), (.82, GELB))]; ora(k, (1.05, .05, .85), .85, True); fab(k, (-.95, 0, .75), 2, .1, .8); lt(k, (.15, .05, .75), .2); fa(k, (-1.3, 0, .45), 1.7, .5, .42); k.mark('spots', (0, 0, 1.25), PI)
def fhome_30_2_c(k):                                                    # c: Patiohaus mit Dachterrasse: vier Flügel um den Kachelhof, Zinnen, Dachlaube
    bod(k, 2.95, 2.95, ERD); pfl(k, (0, 0, .25), 1.5, 1.6, WS, KOB, .26, .075); wa(k, (0, 0, -.95), 2.6, 1.4, .8); bx(k, OCK, (0, .74, -.95), (2.65, .045, .85)); bogen(k, (0, 0, -.42), 1.5, .62, 3, 0, .13, .1, .1, vor=(1,)); bx(k, OCK, (0, .72, -.42), (1.55, .05, .3)); [bal(k, (x, .86, -.55), .42, 0, .16) for x in (-.45, .45)]; ziw(k, 2.6, .8, 1.4, p=(0, 0, -.95))
    [k.rod(HO2, (x, 1.4, z), (x, 1.85, z), .025, 4) for x in (-.95, .0) for z in (-1.2, -.72)]; awn(k, (-.48, 1.93, -1.25), 1.1, .62, .1, 6); bx(k, HO2, (-.48, 1.4, -.98), (.5, .16, .24)); 
    for e in (1, -1):
        wa(k, (e * 1.02, 0, .28), .56, .92, 1.65); zd(k, (e * 1.02, .92, .28), .56, 1.65, .24, .1, 0, 1, (.5,), 1); fe(k, (e * 1.02, .3, 1.105), .19, .3); [fe(k, (e * .74, .3, z), .15, .28, -e * PI / 2, 'rund') for z in (-.05, .45)]; ger(k, (e * 1.02, .22, 1.19), .3, 2)
    ht(k, (0, 0, 1.08), .62, .72, 0, .2); [mr(k, (e * .42, 1.08), (e * .74, 1.08), .55) for e in (1, -1)]; br(k, (0, .06, .32), .52); fa(k, (1.05, 1.42, -.8), .85, .42, .36, PI); k.mark('spots', (0, 0, 1.25), PI)
# ====================================================================== Volksbau: Mission
def uniq_30(k):                                                         # Mission: Kirche mit geschwungenem Giebel, Glockenwand und Kuppel über der Vierung, Kreuzgang mit Garten und Kachelbrunnen
    bod(k, 4.45, 4.45, ERD); pfl(k, (-1.0, 0, 1.5), 1.5, .9, HOF, HOF2, .36)
    with k.at((-1.12, 0, 0)):                                           # Kirche, Achse z
        wa(k, (0, 0, -.62), 1.5, 1.3, 2.65); zd(k, (0, 1.3, -.5), 2.35, 1.5, .55, .1, PI / 2, 0, (.12, .5, .88), eo=.0); [(bx(k, KALK, (e * .8, 0, z), (.2, .95, .2)), pd(k, (e * .8, .95, z), .16, .16, .1, .03, e * PI / 2)) for e in (1, -1) for z in (-.1, -.8, -1.5)]
        with k.at((0, 0, .76)): wa(k, (0, 0, 0), 1.82, 1.3, .22); bx(k, OCK, (0, 1.28, 0), (1.92, .06, .3)); gibel(k, (0, 1.33, 0), 1.82, .95, 0, .2); rose(k, (0, 1.42, .125), .17); tor(k, (0, 0, .115), .48, .74, 0, HO2, SA, T); [lat(k, [(.06, 0), (.045, .06), (.04, .85), (.065, .92)], WS, 7, (e * .42, 0, .18)) for e in (1, -1)]; bx(k, SA, (0, .92, .16), (1.02, .06, .16)); [(bg(k, e * .7, .42, .118, .2, .42, KOB), lat(k, [(.045, 0), (.05, .12), (.03, .2)], [SA, CREME], 6, (e * .7, .44, .14)), k.ball(SA, (e * .7, .66, .14), .03, 0)) for e in (1, -1)]; ka(k, (0, 1.06, .115), .9, .14, 0, 7, 1); kreuz(k, (0, 2.3, 0), 1.25); [lat(k, [(.06, 0), (.045, .08), (.06, .14), (0, .3)], [OCK, KALK], 7, (e * .86, 1.34, 0)) for e in (1, -1)]
        bx(k, KALK, (0, 1.3, -1.35), (1.06, .72, 1.06)); bx(k, OCK, (0, 2.0, -1.35), (1.14, .05, 1.14)); lat(k, [(.5, 2.03), (.5, 2.24)], KALK, 12, (0, 0, -1.35), cap=False); [fe(k, (math.sin(a) * .5, 2.06, -1.35 + math.cos(a) * .5), .09, .15, a, 'rund') for a in [i / 6 * TAU for i in range(6)]]; [kfeld(k, r, y, q, v, a, b, (T, WS, KOB, WS)[(i + j) % 4]) for j, ((r, y), (q, v)) in enumerate((((.56, 2.24), (.5, 2.44)), ((.5, 2.44), (.34, 2.6)), ((.34, 2.6), (.09, 2.7)))) for i in range(12) for a, b in ((i / 12 * TAU, (i + 1) / 12 * TAU),)]; lat(k, [(.09, 2.69), (.08, 2.85), (.11, 2.87), (0, 2.98)], [KALK, OCK, GOLD], 7, (0, 0, -1.35)); kreuz(k, (0, 2.94, -1.35), .9)
    bx(k, KALK, (.12, 0, .74), (.62, 1.5, .26)); bx(k, OCK, (.12, 0, .74), (.66, .15, .3)); fe(k, (.12, .55, .87), .14, .3, 0, 'rund'); espa(k, (.12, 1.5, .74), .72, .62, 0, 2, .24); beh(k, (.12, 1.42, .88), .24, .3)       # Glockenwand
    L, X, Z = 1.75, 1.05, -.6                                           # Kreuzgang
    for (x, z, r) in ((X, Z - L / 2 - .0, 0), (X + L / 2 - .02, Z, -PI / 2), (X - L / 2 + .02, Z, PI / 2)):
        with k.at((x, 0, z), r): wa(k, (0, 0, -.3), L + (.5 if r == 0 else 0), .86, .14); bogen(k, (0, 0, .12), L - .1, .62, 4, 0, .12, .1, .3, vor=(2,) if r == 0 else ()); pd(k, (0, .74, -.08), L + (.4 if r == 0 else -.1), .42, .18, .08, 0, (.12, .5, .88) if r == 0 else (.5,))
    mr(k, (X - .95, .62), (X - .3, .62), .42); mr(k, (X + .3, .62), (X + 1.0, .62), .42)
    with k.at((X, 0, .62)): bogen1(k, .5, .66, .16); [bx(k, KALK, (s * .31, 0, 0), (.12, .8, .18)) for s in (1, -1)]; zd(k, (0, .8, 0), .74, .18, .1, .06, 0, 0, ())
    bx(k, 0x86a84f, (X, .02, Z + .08), (1.5, .045, 1.55)); [bx(k, HOF, (X, .035, Z + .08), d) for d in ((.24, .045, 1.55), (1.5, .046, .24))]; br(k, (X, .06, Z + .08), .56); [ora(k, (X + a * .5, .06, Z + .08 + b * .53), .62) for a in (1, -1) for b in (1, -1)]
    zy(k, (1.95, 0, 1.1), .85); zy(k, (.38, 0, 1.3), .75); beet(k, (1.2, 0, 1.45), .9, .4, 5, 0, (ROTG, 0x7fae4a, GELB, 0x7fae4a), SA2); lt(k, (.75, 0, 1.75), -.6, 0, 1, 2); lt(k, (-.75, .05, 1.65), .8, ALM, 1, 1); [fa(k, (x, 0, 1.55), 1.8, .52, .44) for x in (-2.0,)]; ag(k, (1.95, 0, 1.75), 1.); k.mark('spots', (-.3, 0, 1.85), PI)
def kfeld(k, r, y, q, v, a, b, c):
    """Ein Kachelfeld einer Kuppel um die Mitte (0, −1.35)"""
    k.add([(math.sin(a) * r, y, math.cos(a) * r - 1.35), (math.sin(b) * r, y, math.cos(b) * r - 1.35), (math.sin(b) * q, v, math.cos(b) * q - 1.35), (math.sin(a) * q, v, math.cos(a) * q - 1.35)], [(0, 1, 2, 3)], c, mt(c), jit=.02)
# ====================================================================== Truppenbauten
def n30_barracks_0(k):                                                  # Lager der Rodeleros: weißes Wachhaus, Fechtplatz, Schildgestelle, Strohpuppen
    bod(k, 4.45, 4.45, ERD); hs(k, (0, 0, -1.4), 3.3, .95, 1.1, .46, 0, 0, (.1, .5, .9)); tor(k, (0, 0, -.845), .46, .66, 0, HO2, SA); [fe(k, (x, .26, -.85), .18, .32) for x in (-1.2, -.6, .6, 1.2)]; sand(k, (0, 0, .6), 2.8, 1.7); [puppe(k, (x, 0, z)) for x, z in ((-.8, .35), (0, .15), (.8, .35))]; rodst(k, (1.75, 0, -.1), -.55); rodst(k, (-1.75, 0, -.1), .55); [mr(k, (e * 2.05, 1.95), (e * .75, 1.95), .38) for e in (1, -1)]; lt(k, (.35, .06, .95), -2.2, T, 1.05, 3); lt(k, (-.35, .06, 1.1), .9, T, 1.05, 3); [fa(k, (e * .62, 0, 1.9), 1.75) for e in (1, -1)]; ol(k, (2.0, 0, 1.45), .75); k.mark('spots', (0, 0, 1.75), PI)
def n30_barracks_1(k):                                                  # Kaserne des Tercios: Ziegelbau mit Sandsteintor, Ecktürme mit runden Erkern, Pikenständer, Trommel, Geschütz
    bod(k, 4.45, 4.45, ERD); pfl(k, (0, 0, .85), 3.4, 1.9, HOF, HOF2, .42); wa(k, (0, 0, -1.25), 2.9, 1.5, 1.35); bx(k, OCK, (0, .8, -1.25), (2.95, .05, 1.4)); zd(k, (0, 1.5, -1.25), 2.9, 1.35, .52, .14, 0, 0, (.1, .5, .9), 3); [fe(k, (x, .26, -.575), .19, .34) for x in (-1.1, 1.1)]; [bal(k, (x, .9, -.575), .42) for x in (-1.05, 1.05)]
    with k.at((0, 0, -.56)): bx(k, SA, (0, 0, 0), (1.15, 1.62, .3)); tor(k, (0, 0, .15), .58, .84, 0, HO2, SA2, T); ka(k, (0, .98, .15), .9, .12, 0, 7, 1); beh(k, (0, 1.6, .16), .36, .36); gibel(k, (0, 1.6, 0), 1.1, .55, 0, .24, SA, SA2)
    for e in (1, -1):
        with k.at((e * 1.68, 0, -1.2)): bx(k, SA2, (0, 0, 0), (.86, .2, .86)); bx(k, SA, (0, .2, 0), (.8, 1.85, .8)); bx(k, T, (0, 1.55, 0), (.82, .09, .82)); [fe(k, (0, y, .4), .13, .26, 0, 'rund') for y in (.5, 1.1)]; ziw(k, .84, .84, 2.05, c=SA, hut=SA2, s=.14); [gar(k, (x * .4, 1.75, z * .4), .15, .42, SA) for x in (1, -1) for z in (1, -1) if z > 0 or x == e]
    ka_kan(k, (.95, .05, .85), -.35, 1.15); [k.ball(0x3f434a, (1.35 + x * .07, .11 + y, 1.25 + z * .07), .055, 0) for x, y, z in ((-1, 0, -1), (1, 0, -1), (0, 0, 1), (0, .09, 0))]; pik(k, (-1.55, 0, .1), .35, 7, .85, 1.55); k.cyl(T, (-.75, .05, .9), .15, .22, 10, m='t'); [k.cyl(CREME, (-.75, y, .9), .155, .03, 10) for y in (.05, .26)]; [lt(k, (x, .05, z), .1, T, 1.05, 3) for x, z in ((-1.35, 1.2), (-1.05, 1.35), (-.35, 1.3))]; [fa(k, (e * 1.0, 0, 1.75), 1.95) for e in (1, -1)]; k.mark('spots', (.1, 0, 1.6), PI)
def n30_range_0(k):                                                     # Schießplatz: Schilfdachstand, Scheiben vor dem Erdwall, Armbrustbock
    bod(k, 4.45, 4.45, ERD); hs(k, (-1.35, 0, -1.35), 1.3, .85, 1.0, .4, 0, 0, (.5,)); tor(k, (-1.35, 0, -.845), .38, .6, 0, HO2, OCK); [k.rock(mix(0xcfa565, ERD, k.R()), (x, .02, -1.75), (.5, .8, .3), 11) for x in (-.2, .5, 1.2, 1.8)]; [target(k, (x, 0, -1.25), 0, 1.25) for x in (.05, .85, 1.65)]; [k.rod(HO2, (x, 0, z), (x, .95 if z < .4 else .82, z), .035, 5) for x in (-.2, .85, 1.9) for z in (.2, .95)]; pd(k, (.85, .86, .58), 2.3, .85, .14, .12, 0, (.1, .5, .9), 2); rail(k, (-.1, 1.1), (1.8, 1.1), HO2, .4); stand_(k, (-1.55, 0, .35), .5, .9, 'bow', 4, HO2); [lat(k, [(.08, 0), (.095, .2)], HO3, 7, (x, 0, .75), cap=DU) for x in (.3, 1.4)]; lt(k, (.4, 0, .5), PI, T, 1.05, 3); lt(k, (1.3, 0, .5), PI, ALM, 1.05); [fa(k, (x, 0, 1.65), 1.65) for x in (-1.0, 1.55)]; ol(k, (-1.85, 0, 1.45), .85); k.mark('spots', (.2, 0, 1.7), PI)
def n30_range_1(k):                                                     # Schützenhof der Arkebusiere: Arkadenhalle mit Galerie, Auflagegabeln, Pulverfässer, Kugelfang
    bod(k, 4.45, 4.45, ERD); pfl(k, (0, 0, .5), 3.8, 1.2, HOF, HOF2, .42); wa(k, (0, 0, -1.4), 3.7, 1.35, 1.0); bx(k, OCK, (0, .74, -1.4), (3.75, .05, 1.05)); zd(k, (0, 1.35, -1.4), 3.7, 1.0, .5, .15, 0, 1, (.1, .5, .9)); bogen(k, (0, 0, -.72), 3.6, .64, 6, 0, .16, .1, .17, vor=(0, 5)); bx(k, KALK, (0, .72, -.76), (3.65, .06, .34)); [k.rod(EI, (-1.78 + i * .148, .78, -.61), (-1.78 + i * .148, .95, -.61), .007, 3) for i in range(25)]; k.box(EI, (0, .95, -.61), (3.6, .016, .02), b=0); [fe(k, (x, .84, -.9), .2, .34, 0, 'rund') for x in (-1.4, -.7, 0, .7, 1.4)]; ka(k, (0, .665, -.635), 3.4, .08, 0, 20, 1)
    [target(k, (x, 0, .1), 0, 1.15) for x in (-1.6, 1.6)]; [(k.rod(HO2, (x, .05, .85), (x, .5, .85), .02, 5), k.tube(EI, [(x - .06, .58, .85), (x, .5, .85), (x + .06, .58, .85)], .013, 3), k.rod(HO, (x, .52, .55), (x, .6, 1.25), .022, 5), k.rod(EI, (x, .57, .9), (x, .64, 1.5), .015, 5)) for x in (-.6, .0, .6)]; [fass(k, (x, .05, z), .85) for x, z in ((1.05, .35), (1.3, .5), (1.15, .65))]; rodst(k, (-1.3, 0, 1.1), .4, 2, .7); lt(k, (.3, .05, .7), .1, T, 1.05, 3); lt(k, (-.3, .05, .7), -.1, T, 1.05, 3); [fa(k, (e * 2.0, 0, 1.2), 1.9) for e in (1, -1)]; ora(k, (1.75, 0, 1.6), .8, True); k.mark('spots', (0, 0, 1.7), PI)
def ros(k, p, ry=0, c=0x9a8f86, s=.98, mane=0x3a332e): nag(k, p, ry, c, s, True, mane, 'horse')
def n30_stable_0(k):                                                    # Hof der Reiter: offener Stall mit Ziegeldach, Koppel, Stier
    bod(k, 4.45, 4.45, ERD); wa(k, (0, 0, -1.9), 3.6, .85, .16); [wa(k, (e * 1.72, 0, -1.45), .16, .85, .95) for e in (1, -1)]; [bx(k, KALK, (x, 0, -1.0), (.14, .84, .14)) for x in (-1.72, -.58, .58, 1.72)]; bx(k, HO, (0, .82, -1.0), (3.6, .07, .1)); zd(k, (0, .88, -1.45), 3.6, .95, .46, .16, 0, 0, (.1, .5, .9)); [ros(k, (x, 0, z), r, c) for x, z, r, c in ((-1.1, -1.35, .1, 0xe6ddd0), (.05, -1.35, -.1, 0x5a4236), (-.95, .4, .8, 0xb0a498))]; stier(k, (.95, 0, .55), -.7, 1.25); trough(k, (1.1, 0, -.75), 0, .8, SA2); hayb(k, (1.3, 0, -1.4), .1); hayb(k, (1.25, .22, -1.45), .3, .9)
    [mr(k, a, b, .36) for a, b in (((-2.05, 1.85), (-.6, 1.85)), ((.6, 1.85), (2.05, 1.85)))]; [rail(k, (e * 2.0, -.8), (e * 2.0, 1.75), HO2, .42) for e in (1, -1)]; ol(k, (-1.6, 0, 1.4), .8); lt(k, (.15, 0, 1.15), 1., ALM); [fa(k, (e * .65, 0, 1.85), 1.65) for e in (1, -1)]; k.mark('spots', (0, 0, 2.0), PI)
def n30_stable_1(k):                                                    # Königliches Gestüt: Marstall mit Boxen und Mittelgiebel, Reitbahn mit Schranken
    bod(k, 4.45, 4.45, ERD); wa(k, (0, 0, -1.4), 3.9, 1.05, 1.15); zd(k, (0, 1.05, -1.4), 3.9, 1.15, .52, .15, 0, 0, (.08, .25, .75, .92)); boxen(k, (-1.28, 0, -.815), 2, 1.2, .62, (0xe6ddd0, 0x5a4236), HO2, OCK); boxen(k, (1.28, 0, -.815), 2, 1.2, .62, (0x9a8f86, 0x7a4a2e), HO2, OCK)
    with k.at((0, 0, -1.25)): wa(k, (0, 0, 0), 1.15, 1.45, 1.35); zd(k, (0, 1.45, -.1), 1.15, 1.15, .4, .05, PI / 2, 0, (.5,), eo=0); gibel(k, (0, 1.45, .6), 1.2, .68, 0, .16); tor(k, (0, 0, .675), .56, .86, 0, HO2, SA, T); ka(k, (0, 1.12, .675), .8, .14, 0, 6, 1); rose(k, (0, 1.66, .69), .12)
    bx(k, SA, (0, .02, .75), (3.0, .04, 1.5)); sand(k, (0, .02, .75), 2.8, 1.3); [rail(k, a, b, CREME, .34) for a, b in (((-1.6, 1.6), (-.4, 1.6)), ((.4, 1.6), (1.6, 1.6)), ((-1.6, .05), (-1.6, 1.6)), ((1.6, .05), (1.6, 1.6)))]; ros(k, (-.65, .06, .75), 1.2, 0xf0e8dc, 1.05, 0xd8cfc0); ros(k, (.75, .06, .85), -.9, 0x4a3a32, 1.05, 0x1f1814); lt(k, (.05, .06, .8), 0, ALM, 1.05); hayb(k, (1.95, 0, -.45), .2); trough(k, (-1.85, 0, -.4), 0, .5, SA2); [fa(k, (e * .5, 0, 1.75), 1.75) for e in (1, -1)]; [ora(k, (e * 1.98, 0, 1.55), .8, True) for e in (1, -1)]; k.mark('spots', (0, 0, 1.85), PI)
def n30_market_0(k):                                                    # Wochenmarkt: Orangen, Kacheln, Wein und Schinken unter gestreiften Tüchern, Brunnen
    bod(k, 4.45, 4.45, ERD); pfl(k, (0, 0, .1), 3.6, 3.2, HOF, HOF2, .45); stand(k, (-1.35, .05, -1.15), .25, 0, 1.15); stand(k, (0, .05, -1.4), 0, 2, 1.15); stand(k, (1.35, .05, -1.15), -.25, 1, 1.15); stand(k, (-1.55, .05, .45), PI / 2 - .2, 3, 1.05); br(k, (.15, .05, .15), .78); karre(k, (1.5, .05, .55), .5, (0xf58a1f, GELB), s=1.05); [topf(k, (x, .05, z), 1.3, c, None, 1) for x, z, c in ((.95, -.55, KOB), (.8, -.75, ZS[0]))]; lt(k, (-.65, .05, -.5), .4, KOB, 1.05, 1); lt(k, (-.8, .05, 1.1), -1.4); lt(k, (.7, .05, 1.25), .8, ALM, 1.05, 1); ora(k, (1.85, 0, 1.5), .85); [fa(k, (e * 2.0, 0, -.2), 1.75) for e in (1, -1)]; wimpel(k, (-2.0, 1.62, -.2), (2.0, 1.62, -.2), 14, .32, (T, CREME, GELB)); k.mark('spots', (.1, 0, 1.55), PI)
def n30_market_1(k):                                                    # Lonja: Kaufmannsbörse mit Bogenhalle, Sonnenuhr am geschwungenen Giebel, Waage, Silberkisten
    bod(k, 4.45, 4.45, ERD); pfl(k, (0, 0, .8), 3.8, 2.2, 0xf1e6cc, HOF, .42); bx(k, SA, (0, 0, -1.2), (3.7, .12, 1.85)); wa(k, (0, .12, -1.4), 3.4, 1.35, 1.2); bogen(k, (0, .12, -.52), 3.4, .78, 5, 0, .18, .12, .28, vor=(0, 4)); [bogen(k, (e * 1.62, .12, -.68), .5, .78, 1, e * PI / 2, .16, .12, 0, saeule=False, enden=False) for e in (1, -1)]; pd(k, (0, 1.02, -.68), 3.5, .5, .2, .1, 0, (.1, .3, .7, .9), 2); [fe(k, (x, 1.12 + .12, -.8), .2, .0, 0) for x in ()]; zd(k, (0, 1.47, -1.4), 3.4, 1.2, .55, .15, 0, 1, (.2, .8)); wa(k, (0, .12, -1.05), 1.05, 1.7, .9, 0, KALK, None); gibel(k, (0, 1.82, -.62), 1.1, .72, 0, .16); zd(k, (0, 1.82, -1.1), .9, 1.0, .4, .04, PI / 2, 0, (), eo=0); sonne(k, (0, 1.5, -.6), 0, .19); fe(k, (0, 1.95, -.535), .13, .24, 0, 'rund')
    stand(k, (-1.4, .05, .55), .15, 0, 1.0); stand(k, (1.4, .05, .55), -.15, 3, 1.0); k.rod(EI, (.0, .05, .75), (.0, .75, .75), .024, 5); k.rod(GOLD, (-.28, .7, .75), (.28, .7, .75), .015, 4); [(k.rod(ROPE, (e * .27, .7, .75), (e * .27, .42, .75), .006, 3), k.cyl(GOLD, (e * .27, .4, .75), .08, .02, 8)) for e in (1, -1)]; [(bx(k, HO, (x, .05, z), (.28, .17, .2)), k.ball(c, (x, .23, z), (.11, .04, .075), 0, .1)) for x, z, c in ((-.35, 1.2, 0xe8eaee), (.3, 1.3, GOLD))]; lt(k, (.0, .05, 1.35), 0); lt(k, (-.6, .05, .75), .9, KOB, 1.05, 1); lt(k, (.65, .05, .9), -.8, 0, 1.05, 2); [fa(k, (e * 2.02, 0, -.15), 1.95) for e in (1, -1)]; [ora(k, (e * 1.85, 0, 1.65), .85, True) for e in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n30_temple_0(k):                                                    # Hospiz der Mönche: kleine Kapelle mit Glockenwand, Kräutergarten, Kessel
    bod(k, 4.45, 4.45, ERD); wa(k, (-.5, 0, -1.0), 1.5, 1.05, 1.9); zd(k, (-.5, 1.05, -1.05), 1.8, 1.5, .5, .12, PI / 2, 0, (.15, .5, .85), eo=0); wa(k, (-.5, 0, -.02), 1.6, 1.12, .18); gibel(k, (-.5, 1.12, -.02), 1.6, .62, 0, .18); espa(k, (-.5, 1.72, -.02), .34, .34, 0, 1, .16); tor(k, (-.5, 0, .075), .42, .66, 0, HO2, SA, KOB); heil(k, (-.5, 1.2, .1), .17); [fe(k, (.255, .4, z), .15, .3, PI / 2, 'rund') for z in (-.6, -1.2)]
    hs(k, (1.2, 0, -1.25), 1.4, .75, .95, .36, 0, 0, (.5,)); tor(k, (1.0, 0, -.77), .32, .5, 0, T, OCK); fe(k, (1.5, .24, -.775), .16, .24, topf_=True); [beet(k, (x, 0, z), .95, .42, 5, 0, cs, SA2) for x, z, cs in ((.75, .55, (0x9a7ad0, 0x7fae4a)), (.75, 1.15, (0x7fae4a, GELB)), (-1.35, 1.2, (ROTG, 0x7fae4a)))]; kessel(k, (1.65, 0, .1), 1.15); lt(k, (1.3, 0, .15), 1.2, 0, 1.05, 2); lt(k, (.0, 0, .75), -.5, 0, 1.05, 2); zy(k, (-1.75, 0, -.6), .95); zy(k, (-1.75, 0, .25), .85); ol(k, (1.75, 0, 1.55), .8); [fa(k, (x, 0, 1.75), 1.6) for x in (-.75, .1)]; k.mark('spots', (-.3, 0, 1.6), PI)
def n30_temple_1(k):                                                    # Hospital mit Kuppelkirche: Mudéjar-Glockenturm, Kachelkuppel, Krankenflügel mit Laubengang
    bod(k, 4.45, 4.45, ERD); pfl(k, (0, 0, 1.0), 3.0, 1.7, HOF, HOF2, .42); wa(k, (-.15, 0, -.85), 1.7, 1.45, 2.1); wa(k, (-.15, 0, .24), 1.85, 1.45, .2); gibel(k, (-.15, 1.45, .24), 1.85, .82, 0, .2); rose(k, (-.15, 1.05, .345), .17); tor(k, (-.15, 0, .345), .5, .74, 0, HO2, SA, T); heil(k, (-.15, 1.68, .365), .19); zd(k, (-.15, 1.45, -.8), 2.0, 1.7, .5, .1, PI / 2, 0, (.12, .5, .88), eo=0)
    with k.at((-.15, 0, .45)): bx(k, KALK, (0, 1.45, -1.35), (1.0, .7, 1.0)); bx(k, OCK, (0, 2.13, -1.35), (1.08, .05, 1.08)); [kfeld(k, r, y, q, v, a, b, (T, WS, KOB, WS)[(i + j) % 4]) for j, ((r, y), (q, v)) in enumerate((((.52, 2.16), (.46, 2.38)), ((.46, 2.38), (.3, 2.54)), ((.3, 2.54), (.0, 2.64)))) for i in range(12) for a, b in ((i / 12 * TAU, (i + 1) / 12 * TAU),)]; k.ball(GOLD, (0, 2.68, -1.35), .05, 0)
    mt30(k, (-1.55, 0, -.35), .85, 2.2, 0, .52, .42); hs(k, (1.35, 0, -.95), 1.45, .95, 1.5, .4, 0, 1, (.5,)); bogen(k, (1.35, 0, -.08), 1.5, .62, 3, 0, .14, .1, .1, vor=(1,)); pd(k, (1.35, .72, -.12), 1.5, .22, .1, .08)
    br(k, (1.25, .05, .95), .62); beet(k, (-1.5, 0, 1.15), .85, .45, 5, 0, (0x9a7ad0, 0x7fae4a, GELB), SA2); lt(k, (.45, .05, 1.0), .6, 0, 1.05, 2); lt(k, (-.6, .05, 1.2), -.5, KOB, 1.05, 1); [fa(k, (x, 0, .7), 1.85) for x in (-2.02, 2.02)]; ora(k, (1.9, 0, 1.6), .8, True); k.mark('spots', (0, 0, 1.7), PI)
def n30_siege_0(k):                                                     # Geschützhof: Gießofen aus Ziegeln, offene Halle, Bronzerohre, Wurfmaschine
    bod(k, 4.45, 4.45, ERD); wa(k, (.35, 0, -1.9), 3.2, 1.15, .16); wa(k, (1.92, 0, -1.4), .16, 1.15, 1.0); [bx(k, MZ, (x, 0, -.92), (.17, 1.12, .17)) for x in (-1.2, .35, 1.9)]; bx(k, HO, (.35, 1.12, -.92), (3.3, .1, .14)); zd(k, (.35, 1.2, -1.4), 3.25, 1.1, .5, .16, 0, 0, (.1, .5, .9)); [beh(k, (x, 1.1, -.83), .32, .5) for x in (-.42, 1.12)]
    with k.at((-1.65, 0, -1.25)): bx(k, MZ2, (0, 0, 0), (1.0, .55, 1.0)); lat(k, [(.48, .55), (.42, .85), (.26, 1.1), (.18, 1.2), (.17, 2.1), (.22, 2.13), (.22, 2.2)], [MZ, MZ3, MZ, MZ2, MZ, SA], 10, cap=DU); bg(k, 0, .06, .51, .4, .4, 0xff9a3c, .07, SA, m='g'); k.mark('smoke', (0, 2.25, 0)); k.mark('fire', (0, .3, .6))
    ka_kan(k, (.95, 0, .55), -.4, 1.55); [k.rod(BRONZE, (x, .16, -1.65), (x + .02, .2, -.95), .085, 8, .75) for x in (.2, .5)]; bx(k, HO2, (.35, 0, -1.55), (.65, .1, .12)); bx(k, HO2, (.35, 0, -1.1), (.65, .13, .12)); onager(k, (-.75, 0, .75), .35, .92, 4); [k.ball(0x3f434a, (1.75 + x * .08, .08 + y, 1.35 + z * .08), .075, 0) for x, y, z in ((-1, 0, -1), (1, 0, -1), (0, 0, 1), (0, .12, 0))]; fass(k, (1.85, 0, -.2), .95); fass(k, (1.65, 0, .0), .9); lt(k, (.3, 0, .95), .8, ALM, 1.05); lt(k, (-1.55, 0, -.4), PI, HO2, 1.05); [fa(k, (e * 2.03, 0, .5), 1.8) for e in (1, -1)]; k.mark('spots', (.35, 0, 1.6), PI)
# ====================================================================== kleine Bauten
def n30_tower_0(k):                                                     # Atalaya: runder weißer Wachturm der Küste mit Feuerkorb unter Ziegelhut
    bod(k, 2.85, 2.85, ERD); lat(k, [(.72, 0), (.68, .18), (.62, .2), (.5, 1.85), (.66, 2.02), (.66, 2.2)], [SA3, SA2, KALK, SA2, KALK], 14, cap=SA2); lat(k, [(.545, 1.4), (.535, 1.52)], T, 14, cap=False); [k.box(tint(SA2, k.R(.85, 1.1)), (math.sin(a) * r, y, math.cos(a) * r), (.16, .07, .03), (0, a, 0), b=0) for a, y, r in [(k.R(0, TAU), k.R(.3, 1.2), .59) for _ in range(9)]]; tor(k, (0, .0, .66), .34, .56, 0, HO2, SA); fe(k, (0, .95, .565), .12, .22, 0, 'rund'); [bx(k, KALK, (math.sin(a) * .58, 2.2, math.cos(a) * .58), (.2, .17, .12), (0, a, 0)) for a in [i / 8 * TAU for i in range(8)]]; [k.rod(HO2, (math.sin(a) * .42, 2.2, math.cos(a) * .42), (math.sin(a) * .42, 2.75, math.cos(a) * .42), .03, 4) for a in [i / 4 * TAU + PI / 4 for i in range(4)]]; lat(k, [(.64, 2.72), (.34, 2.98), (0, 3.18)], [ZS[0], ZS[1]], 12); lat(k, [(.49, 2.862), (.42, 2.922)], T, 12, cap=False); lat(k, [(.1, 2.2), (.17, 2.36)], EI, 7, cap=EMBER); k.ball(EMBER, (0, 2.42, 0), .11, 0, .1, m='g'); k.mark('fire', (0, 2.42, 0)); ag(k, (.95, 0, .7), 1.1); ag(k, (-.95, 0, .3), .9); lt(k, (.55, 0, 1.0), .3, T, 1.05, 3); fa(k, (-1.1, 0, .75), 1.6); k.mark('spots', (0, 0, 1.2), PI)
def n30_tower_1(k):                                                     # Wehrturm: Sandstein mit Rautenputz, vier runde Eckerker, Zinnen mit Pyramidenhut
    bod(k, 2.85, 2.85, ERD); stumpf(k, SA3, (0, 0, 0), 1.75, 1.75, 1.55, 1.55, .35); bx(k, SA, (0, .35, 0), (1.45, 2.3, 1.45))
    for q in range(4):
        with k.at((0, 0, 0), q * PI / 2): [pl(k, mix(SA, SA2, k.R(.3, 1)), (k.R(-.42, .42) * 1.4, k.R(.45, 2.3), .725), (.22, .09, .012)) for _ in range(9)]; [bx(k, SA2, (x, 2.32, .78), (.1, .2, .16)) for x in (-.3, 0, .3)]; q % 2 == 0 and beh(k, (0, 1.68, .728), .42, .62); q % 2 and fe(k, (0, 1.4, .727), .15, .34, 0, 'rund')
    bx(k, SA, (0, 2.5, 0), (1.72, .3, 1.72)); bx(k, T, (0, 2.62, 0), (1.74, .08, 1.74)); ziw(k, 1.7, 1.7, 2.8, c=SA, hut=SA2, s=.16, h=.18, sp=.34); [gar(k, (x * .8, 2.5, z * .8), .25, .5, SA) for x in (1, -1) for z in (1, -1)]; bx(k, SA2, (0, 2.8, -.1), (.6, .5, .6)); zd(k, (0, 3.3, -.1), .6, .6, .3, .08, 0, 1, (), 1); tor(k, (0, .0, .87), .42, .7, 0, HO2, SA2); ka_kan(k, (.95, 0, .95), .3, .8); lt(k, (-.6, 0, 1.1), .2, T, 1.05, 3); fa(k, (0, 3.6, -.1), .75, .44, .36); k.mark('spots', (0, 0, 1.25), PI)
def n30_arms_0(k):                                                      # Klingenschmiede von Toledo: Esse, Amboss, Degengestell, Morion auf dem Bock
    bod(k, 2.85, 2.85, ERD); hs(k, (-.3, 0, -.75), 1.65, .98, 1.0, .42, 0, 0, (.12, .5, .88)); tor(k, (-.65, 0, -.245), .36, .56, 0, HO2, OCK); fe(k, (.1, .3, -.25), .24, .3); ka(k, (-.3, .74, -.25), 1.3, .11, 0, 9, 1)
    with k.at((.9, 0, -.55)): bx(k, MZ2, (0, 0, 0), (.68, .52, .62)); bx(k, MZ, (0, .52, -.1), (.42, 1.4, .38)); bx(k, SA2, (0, 1.92, -.1), (.5, .07, .46)); bg(k, 0, .14, .315, .32, .3, 0xff9a3c, .05, SA, m='g'); k.mark('smoke', (0, 2.05, -.1)); k.mark('fire', (0, .3, .4))
    anvil(k, (.5, 0, .25)); lt(k, (.82, 0, .35), -1.7, HO2, 1.05); rodst(k, (-.95, 0, .55), .4, 3, .8); [(k.rod(HO, (x, 0, .85), (x, .34, .85), .03, 5), lat(k, [(.08, .28), (.115, .42), (.075, .53)], STEEL, 8, (x, 0, .85)), CH_mor(k, .55) if x == 0 else CH_auf(k, (x, 0, .85))) for x in (.75, 1.1)]; fa(k, (-1.22, 0, -.05), 1.5, .46, .38); k.mark('spots', (-.1, 0, 1.2), PI)
def CH_auf(k, p):
    """Morion auf dem Bock"""
    with k.at(p): CH_mor(k, .55)
def n30_know_0(k):                                                      # Haus der Navigation: Hörsaal mit Portal, Himmelskugel, Seekarten, Astrolabium
    bod(k, 2.85, 2.85, ERD); pfl(k, (0, 0, .85), 2.3, .8, 0xf1e6cc, HOF, .36); wa(k, (-.1, 0, -.55), 1.95, 1.35, 1.2); bx(k, OCK, (-.1, .72, -.55), (2.0, .045, 1.25)); zd(k, (-.1, 1.35, -.55), 1.95, 1.2, .48, .14, 0, 1, (.2, .8)); wa(k, (-.1, 0, -.1), .85, 1.5, .5, 0, SA, SA2); gibel(k, (-.1, 1.5, .08), .9, .5, 0, .14, SA, SA2); tor(k, (-.1, 0, .15), .4, .64, 0, HO2, SA2, KOB); sonne(k, (-.1, 1.12, .155), 0, .15); [fe(k, (x, .22, .055), .16, .32) for x in (-.8, .6)]; [fe(k, (x, .86, .055), .16, .28, 0, 'laden') for x in (-.8, .6)]
    lat(k, [(.14, .05), (.06, .12), (.05, .42)], SA2, 7, (.95, 0, .7)); k.ball(0x27406b, (.95, .6, .7), .17, 1); [k.tube(GOLD, [(.95 + math.cos(a) * .22, .6 + math.sin(a) * .22 * s, .7 + math.sin(a) * .22 * c) for a in [i / 10 * TAU for i in range(11)]], .013, 3) for s, c in ((.35, .93), (1, 0))]; bx(k, HO3, (-.9, .3, .75), (.62, .04, .38)); [bx(k, HO, (-.9 + x, .05, .75), (.05, .26, .3)) for x in (-.24, .24)]; two(k, [(-1.15, .35, .9), (-.72, .35, .92), (-.7, .35, .62), (-1.13, .35, .6)], [(0, 1, 2, 3)], CREME); two(k, [(-1.02, .356, .82), (-.86, .356, .84), (-.84, .356, .7), (-.98, .356, .68)], [(0, 1, 2, 3)], 0x7fae8a); k.rod(BUR, (-1.0, .36, .65), (-.76, .36, .86), .006, 3); lt(k, (-.5, .05, .95), -.6, KOB); fa(k, (1.2, 0, .1), 1.6, .46, .4); ora(k, (-1.15, .0, .1), .7, True); k.mark('spots', (0, 0, 1.25), PI)
def rund30(k, p, r=.55, h=1.8, dach=True, fahn=False):
    """Runder Mauerturm der Burg aus Sandstein mit Konsolkranz und Zinnen oder Kegeldach"""
    with k.at(p):
        lat(k, [(r * 1.18, 0), (r * 1.02, .3), (r, h - .25), (r * 1.14, h - .1), (r * 1.14, h + .12)], [SA3, SA, SA2, SA], 14, cap=SA2); lat(k, [(r * 1.012, h * .62), (r * 1.01, h * .62 + .1)], T, 14, cap=False); [pl(k, mix(SA, SA2, k.R(.3, 1)), (math.sin(a) * r * 1.0, k.R(.35, h - .4), math.cos(a) * r * 1.0), (.18, .08, .014), a) for a in [k.R(0, TAU) for _ in range(9)]]; [fe(k, (math.sin(a) * r * 1.01, h * .38, math.cos(a) * r * 1.01), .1, .22, a, 'rund') for a in (-.5, .5)]
        [(bx(k, SA, (math.sin(a) * r * 1.05, h + .12, math.cos(a) * r * 1.05), (.17, .17, .11), (0, a, 0)), k.cone(SA2, (math.sin(a) * r * 1.05, h + .285, math.cos(a) * r * 1.05), .1, .08, 4, (0, a, 0), ph=PI / 4)) for a in [i / 9 * TAU for i in range(9)]]
        if dach: lat(k, [(r * .72, h + .12), (r * .72, h + .5)], KALK, 12, cap=False); lat(k, [(r * .95, h + .46), (r * .5, h + .8), (0, h + 1.05)], [ZS[0], ZS[1]], 12); lat(k, [(r * .74, h + .625), (r * .62, h + .715)], T, 12, cap=False); k.ball(GOLD, (0, h + 1.08, 0), .045, 0)
        fahn and fa(k, (0, h + (1.05 if dach else .1), 0), .9, .5, .4)
def cort(k, a, b, h=1.25, d=.42):
    """Kurtine der Burg: Sandstein, Farbband, Zinnen auf der Außenseite (+z der Strecke)"""
    L = math.dist(a, b)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])): bx(k, SA3, (0, 0, 0), (L, .2, d + .1)); bx(k, SA, (0, .2, 0), (L, h - .2, d)); bx(k, T, (0, h - .24, 0), (L, .08, d + .02)); bx(k, SA2, (0, h - .06, 0), (L, .07, d + .1)); [pl(k, mix(SA, SA2, k.R(.3, 1)), (k.R(-.45, .45) * L, k.R(.25, h - .4), d / 2), (.24, .09, .012)) for _ in range(int(L * 4))]; ziw(k, L, d + .06, h, 'v', SA, SA2, .15, .17, .32)
def n30_castle_0(k):                                                    # Burg nach kastilischer Art (Coca, Segovia): Doppelring, Bergfried mit runden Eckerkern, Rundtürme, Palas mit Laubengang
    bod(k, 6.0, 6.0, ERD); pfl(k, (0, 0, .7), 2.6, 2.7, HOF, SA2, .45); A = 2.42
    cort(k, (-A, A), (-.75, A)); cort(k, (.75, A), (A, A)); cort(k, (A, A), (A, -A)); cort(k, (A, -A), (-A, -A), 1.35); cort(k, (-A, -A), (-A, A))
    [rund30(k, (x * A, 0, z * A), .5, 1.75 if z > 0 else 2.0, z < 0) for x in (1, -1) for z in (1, -1)]; [rund30(k, (x * A, 0, 0), .36, 1.6, False) for x in (1, -1)]
    for e in (1, -1):                                                   # Torbau
        with k.at((e * .78, 0, A)): bx(k, SA3, (0, 0, 0), (.72, .25, .86)); bx(k, SA, (0, .25, 0), (.64, 1.6, .78)); fe(k, (0, .75, .39), .12, .26, 0, 'rund'); beh(k, (0, 1.72, .392), .34, .66); ziw(k, .66, .8, 1.85, c=SA, hut=SA2, s=.14, sp=.24); [gar(k, (x * .32, 1.55, .39), .12, .34, SA) for x in (1, -1)]
    with k.at((0, 0, A)): bogen1(k, .92, 1.0, .6, .5, SA, SA2); bx(k, SA2, (0, 1.48, 0), (.98, .06, .66)); ka(k, (0, 1.1, .3), .8, .16, 0, 6, 1); ziw(k, .92, .6, 1.52, 'vh', SA, SA2, .14, .15, .3); [k.rod(EI, (-.4 + i * .16, .55, .05), (-.4 + i * .16, 1.0, .05), .014, 4) for i in range(6)]; [k.rod(EI, (-.45, y, .05), (.45, y, .05), .014, 4) for y in (.68, .84)]
    with k.at((-.55, 0, -1.25)):                                        # Bergfried
        stumpf(k, SA3, (0, 0, 0), 1.9, 1.9, 1.7, 1.7, .4); bx(k, SA, (0, .4, 0), (1.6, 2.55, 1.6)); bx(k, SA2, (0, 1.7, 0), (1.66, .07, 1.66))
        for q in range(4):
            with k.at((0, 0, 0), q * PI / 2): [pl(k, mix(SA, SA2, k.R(.3, 1)), (k.R(-.42, .42) * 1.5, k.R(.5, 2.6), .8), (.24, .1, .012)) for _ in range(10)]; [fe(k, (x, 1.95, .8), .15, .34, 0, 'rund') for x in (-.4, .4)]; q == 0 and beh(k, (0, 2.55, .805), .42, .95); tor(k, (0, 0, .92), .46, .74, 0, HO2, SA2, T) if q == 0 else None; [bx(k, SA2, (x, 2.75, .85), (.1, .2, .14)) for x in (-.45, -.15, .15, .45)]
        bx(k, SA, (0, 2.95, 0), (1.86, .28, 1.86)); bx(k, T, (0, 3.06, 0), (1.88, .08, 1.88)); ziw(k, 1.84, 1.84, 3.23, c=SA, hut=SA2, s=.16, h=.18, sp=.34); [gar(k, (x * .88, 2.9, z * .88), .25, .55, SA) for x in (1, -1) for z in (1, -1)]; [gar(k, (x, 2.95, z), .17, .4, SA, False) for x, z in ((0, .93), (.93, 0), (-.93, 0), (0, -.93))]; bx(k, SA2, (0, 3.23, 0), (.75, .55, .75)); zd(k, (0, 3.78, 0), .75, .75, .36, .08, 0, 1, (.5,), 1); fa(k, (0, 4.1, 0), .85, .5, .42)
    hs(k, (1.35, 0, -1.4), 1.6, 1.15, 1.1, .45, 0, 0, (.12, .5, .88)); bogen(k, (1.4, 0, -.75), 1.4, .6, 3, 0, .14, .1, .18, vor=(1,)); pd(k, (1.4, .7, -.78), 1.4, .22, .12, .08); [fe(k, (x, .92, -.845), .13, .16, 0, 'rund') for x in (1.0, 1.75)]
    ka_kan(k, (1.35, .05, .95), .2, 1.1); br(k, (-1.4, .05, .7), .62); rodst(k, (1.6, 0, .1), -.3, 3, .8); lt(k, (.55, .05, 1.2), .3, T, 1.05, 3); lt(k, (-.55, .05, 1.2), -.3, T, 1.05, 3); ora(k, (-1.55, 0, 1.6), .8, True); k.mark('spots', (0, 0, 2.6), PI)
def n30_store_0(k):                                                     # Silberspeicher und Bodega: Gewölbehalle, liegende Fässer, Kornmühle, Truhen aus Übersee
    bod(k, 4.4, 2.9, ERD); hs(k, (-.75, 0, -.6), 2.3, .95, 1.3, .48, 0, 0, (.1, .5, .9)); [(bg(k, x, 0, .056, .5, .7, DU, .07, SA)) for x in (-1.4, -.75, -.1)]; [fab(k, (x, .0, .12), 1, 0, 1.0) for x in (-1.4, -.1)]; mue(k, (1.35, 0, -.65), .95, -.1, 1.3); fab(k, (-1.5, 0, .85), 3, .1, .8); [(bx(k, HO, (x, 0, z), (.34, .2, .24)), bx(k, EI, (x, .0, z), (.05, .205, .25)), k.ball(c, (x, .22, z), (.14, .05, .09), 0, .1)) for x, z, c in ((-.3, .85, 0xe8eaee), (.12, .95, GOLD))]; [sck(k, p, 1.1) for p in ((.55, 0, .2), (.75, 0, .35), (.65, .2, .27))]; karre(k, (1.2, 0, .75), .15, (0xe2b356, 0xd09a3c), s=1.05); lt(k, (.55, 0, .85), .7, ALM, 1.05); fa(k, (-2.02, 0, .2), 1.65); k.mark('spots', (.1, 0, 1.15), PI)
def n30_wood_0(k):                                                      # Holzhof der Werft: offener Schuppen, Korkeichen, Stämme, Schiffsspanten
    bod(k, 4.4, 2.9, mix(ERD, 0x8f9f56, .35)); wa(k, (-.85, 0, -1.1), 2.1, .85, .16); [bx(k, KALK, (x, 0, -.3), (.15, .84, .15)) for x in (-1.82, -.85, .12)]; bx(k, HO, (-.85, .82, -.3), (2.1, .08, .11)); zd(k, (-.85, .9, -.7), 2.15, .95, .42, .15, 0, 0, (.12, .5, .88)); lg(k, (-.85, .24, -.6), 1.4, .13, 0, HO3); [bx(k, HO2, (x, 0, -.6), (.12, .24, .32)) for x in (-1.3, -.4)]; stp(k, (1.35, 0, -.7), 3, 4, 1.3, .12, 0, BARK, HO3); brt(k, (1.4, 0, .5), 4, .5, 1.1, .1)
    k.beam(HO2, (-1.6, .1, .75), (-.2, .1, .75), .09, .09, 0); [k.tube(HO3, [(-1.4 + i * .3, .15, .75), (-1.4 + i * .3, .2, .75 + e * .25), (-1.4 + i * .3, .5, .75 + e * .33)], .03, 4) for i in range(4) for e in (1, -1)]
    [(k.rod(0x9a4a34, (x, 0, z), (x + .03, .42 * s, z), .075 * s, 6, .85), k.rod(0x8a7a66, (x + .03, .42 * s, z), (x + .02, .7 * s, z), .06 * s, 6, .8), k.blob(0x5f7f46, (x, .92 * s, z), (.36 * s, .26 * s, .34 * s), 1, .1)) for x, z, s in ((.55, -1.05, 1.15), (1.95, .0, .85))]; axe(k, (.45, .0, .75), 0, .3, .5); lt(k, (.3, 0, .5), 1.2); fa(k, (-2.02, 0, .35), 1.6); k.mark('spots', (.2, 0, 1.05), PI)
def n30_stone_0(k):                                                     # Silberbergwerk: Stollenmund mit Ziegelbogen im Berg, Wasserrad-Göpel, Lore mit Silbererz
    bod(k, 4.4, 2.9, mix(ERD, 0xa58a78, .4)); [k.rock(mix(0xb98a62, 0x9a6f52, k.R()), (x, .03, z), d, 13) for x, z, d in ((-1.45, -.85, (.65, 1.15, .5)), (-.55, -1.0, (.75, 1.35, .42)), (.35, -1.05, (.55, .85, .36)), (-1.8, -.1, (.3, .5, .35)))]; [k.rock(0xe4e8ee, p, d, 7) for p, d in (((-1.2, .55, -.42), .1), ((-1.65, .5, -.38), .12), ((.3, .4, -.72), .1))]; wa(k, (-.62, 0, -.55), .95, .92, .3, 0, MZ, MZ2, .12, SA); bg(k, -.62, 0, -.395, .52, .7, DU, .08, SA2); ka(k, (-.62, .76, -.4), .7, .1, 0, 6, 1)
    [k.rod(EI, (-.62 + e * .12, .055, -.4), (-.35 + e * .12, .055, .7), .014, 4) for e in (1, -1)]; [bx(k, HO, (-.6 + i * .055, .03, -.25 + i * .22), (.42, .03, .07), (0, -.24, 0)) for i in range(5)]; karre(k, (-.42, .03, .35), .24, (0xdfe4ea, 0xaab2bb), s=.95)
    for e in (1, -1): k.beam(HO2, (1.25 + e * .55, 0, -.6), (1.25 + e * .1, 1.55, -.6), .09, .09, 0)
    with k.at((1.25, 1.35, -.52), 0): rng(k, HO3, (0, 0, 0), .32, .07, 12); disc(k, HO, (0, 0, .072), .24, 12); disc(k, T, (0, 0, .076), .09, 8)
    [k.rod(ROPE, (1.25 + e * .3, 1.35, -.48), (1.25 + e * .3, .55 if e > 0 else .2, -.48), .012, 3) for e in (1, -1)]; lat(k, [(.1, .35), (.13, .55)], HO, 8, (1.55, 0, -.48), cap=0xcfd6de); lat(k, [(.34, 0), (.34, .14), (.26, .14)], SA2, 10, (1.25, 0, -.48), cap=DU); [k.rock(mix(0xdfe4ea, 0x9aa2ab, k.R(0, .6)), p, .13, 8) for p in ((1.0, 0, .55), (1.25, 0, .65), (1.1, .14, .6), (1.4, 0, .45))]; lt(k, (.4, 0, .7), -.8); ag(k, (2.0, 0, .75), 1.); fa(k, (2.05, 0, -.1), 1.6); k.mark('spots', (.3, 0, 1.05), PI)
def bark30(k, p, ry=0, s=1., segel=True):
    """Kleine Fischerbarke mit Lateinersegel"""
    with k.at(p, ry, s):
        U = [(-.68, .13, .24), (-.42, .23, .12), (0, .26, .1), (.42, .2, .15), (.74, .04, .36)]; V = []
        for z, w, y in U: V += [(-w, y, z), (w, y, z), (-w * .7, -.12 + max(0, z - .3) * .7, z * .92), (w * .7, -.12 + max(0, z - .3) * .7, z * .92)]
        k.add(V, [f for i in range(4) for a in (i * 4,) for f in ((a, a + 2, a + 6, a + 4), (a + 1, a + 5, a + 7, a + 3), (a, a + 4, a + 5, a + 1))] + [(0, 1, 3, 2), (16, 18, 19, 17)], HO3, jit=.05); [k.tube(T, [(e * w, y + .01, z) for z, w, y in U], .024, 4, m='t') for e in (1, -1)]; [bx(k, c, (x, .11, z), (.16, .12, .18)) for x, z, c in ((-.08, -.25, 0xd2b98a), (.09, -.4, HO))]
        if segel: k.rod(HO, (0, .1, .1), (0, 1.0, .1), .022, 5); k.rod(HO2, (-.1, .5, .62), (.1, 1.32, -.36), .016, 4); two(k, [(-.09, .52, .58), (.1, 1.29, -.33), (.42, .74, -.32), (.4, .4, -.2)], [(0, 1, 2, 3)], CREME); [two(k, [(-.05 + e, .68, .4), (.02 + e, .98, .03), (.43 + e, .58, -.27), (.42 + e, .46, -.22)], [(0, 1, 2, 3)], T) for e in (.012, -.012)]
def n30_harbor_0(k):                                                    # Hafen von Sevilla: Kai, Lagerhaus der Indienflotte, achteckiger Goldturm, zwei Stege, Barken
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, ERD)
    see(k); bx(k, SA2, (0, -.45, -.25), (4.35, .65, 1.05)); pfl(k, (0, 0, -.25), 4.25, 1.0, HOF, SA, .4, .205); [steg(k, x, .7, .25, 2.7, (HO3, 0xa58258), HO) for x in (-1.45, .45)]; stu(k, (1.5, -.45, .27), .5, 5, .1, .13, SA)
    hs(k, (-.9, 0, -1.75), 2.35, 1.2, 1.1, .48, 0, 0, (.1, .5, .9), stock=.78); [bg(k, x, 0, -1.19, .42, .64, DU, .07, SA) for x in (-1.65, -.9, -.15)]; [fe(k, (x, .86, -1.2), .17, .24, 0, 'laden') for x in (-1.65, -.15)]; bal(k, (-.9, .84, -1.2), .5, h=.3)
    with k.at((1.35, 0, -1.6)): lat(k, [(.62, 0), (.58, .12), (.55, .14), (.55, 1.4), (.62, 1.44), (.62, 1.52)], [SA3, SA2, SA, SA2, SA], 8, ph=PI / 8, cap=SA2); [fe(k, (math.sin(a) * .508, y, math.cos(a) * .508), .12, .26, a, 'rund') for a in (0, PI / 4, -PI / 4) for y in ((.95,) if a == 0 else (.45, .95))]; tor(k, (0, 0, .51), .3, .54, 0, HO2, SA2); [(bx(k, SA, (math.sin(a) * .53, 1.52, math.cos(a) * .53), (.16, .16, .1), (0, a, 0))) for a in [i / 8 * TAU for i in range(8)]]; lat(k, [(.32, 1.52), (.32, 2.0), (.36, 2.02), (.36, 2.08)], [SA, SA2, SA], 8, ph=PI / 8, cap=SA2); lat(k, [(.325, 1.86), (.325, 1.95)], T, 8, ph=PI / 8, cap=False); [fe(k, (math.sin(a) * .297, 1.6, math.cos(a) * .297), .1, .2, a, 'rund') for a in (0, PI / 4, -PI / 4)]; lat(k, [(.16, 2.08), (.16, 2.22), (.19, 2.24), (.15, 2.36), (0, 2.46)], [SA, GOLD, GELB, GOLD], 8); k.rod(EI, (0, 2.44, 0), (0, 2.68, 0), .012, 4)
    bark30(k, (-.5, -.3, 1.45), .05, 1.12); bark30(k, (1.45, -.3, 1.95), -.06, .95); net(k, (-1.85, .2, -.45), .6, .5, .2, 0xc9b07a, T); fab(k, (-.95, .2, -.5), 2, .1, .8); [(bx(k, HO, (x, .2, z), (.28, .17, .2)), k.ball(c, (x, .38, z), (.11, .04, .075), 0, .1)) for x, z, c in ((1.2, -.35, 0xe8eaee), (1.55, -.3, GOLD))]; [ballen(k, (x, .2, -.5), .9, c) for x, c in ((-.2, CREME), (.12, 0xd9a55a))]; lt(k, (.3, .2, -.1), 0); lt(k, (-.45, .2, -.05), .5, T, 1, 3); [fa(k, (x, .2, .1), 1.6, .5, .42, r) for x, r in ((-2.02, .01), (2.02, PI))]; k.mark('spots', (-.4, .2, .1), PI)
# ====================================================================== Mauern und Tor
def n30_walls_c(k):                                                     # Pfosten: Sandsteinturm mit Kachelband und Ziegelhut
    k.ao = .6; k.aos = .5; bx(k, SA3, (0, 0, 0), (.8, .16, .8)); bx(k, SA, (0, .16, 0), (.68, .98, .68)); bx(k, T, (0, .94, 0), (.7, .09, .7)); bx(k, SA2, (0, 1.12, 0), (.78, .07, .78))
    for q in range(4):
        with k.at((0, 0, 0), q * PI / 2): [pl(k, mix(SA, SA2, k.R(.3, 1)), (k.R(-.35, .35) * .6, k.R(.2, .8), .34), (.17, .08, .012)) for _ in range(3)]; q % 2 == 0 and bg(k, 0, .52, .346, .1, .24, DU, .035, SA2, 4)
    zd(k, (0, 1.17, 0), .7, .7, .34, .07, 0, 1, (), 1, .17); k.ball(GOLD, (0, 1.62, 0), .04, 0)
def n30_walls_a(k):                                                     # Mauerstück: Sandsteinsockel, gekalkte Wand, Zinnen mit Pyramidenhut
    k.ao = .6; k.aos = .35; bx(k, SA2, (.375, 0, 0), (.75, .2, .54)); bx(k, SA, (.375, .2, 0), (.75, .6, .46)); bx(k, SA2, (.375, .78, 0), (.75, .07, .56)); [pl(k, mix(SA, SA2, k.R(.4, 1)), (.375 + k.R(-.36, .36) * .7, k.R(.24, .62), e * .23), (.18, .08, .012), 0 if e > 0 else PI) for e in (1, -1) for _ in range(3)]
    with k.at((.375, 0, 0)): ziw(k, .75, .54, .85, 'v', SA, SA2, .16, .19, .37); bx(k, SA2, (0, .85, -.22), (.75, .08, .08))
def n30_gates(k):                                                       # Stadttor (nach Toledo): zwei runde Türme mit Ziegelhauben, Kachelwappen über dem Bogen
    bod(k, 4.4, 1.5, ERD, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 1.98, 0, 0)): bx(k, SA2, (0, 0, 0), (.56, .2, .54)); bx(k, SA, (0, .2, 0), (.56, .6, .46)); bx(k, SA2, (0, .78, 0), (.56, .07, .56)); ziw(k, .56, .54, .85, 'v', SA, SA2, .16, .19, .37); bx(k, SA2, (0, .85, -.22), (.56, .08, .08))
        rund30(k, (s * 1.27, 0, 0), .5, 1.9, True); [beh(k, (s * 1.27, 1.45, e * .55), .32, .62, 0 if e > 0 else PI) for e in (1, -1)]
    [bx(k, SA, (s * .84, 0, 0), (.1, 1.88, .8)) for s in (1, -1)]; bogen1(k, 1.6, 1.42, .8, .46, SA, SA2, 10, .78); bx(k, SA2, (0, 1.86, 0), (1.72, .07, .88)); ziw(k, 1.6, .84, 1.92, 'vh', SA, SA2, .15, .17, .3); [ka(k, (0, 1.53, e * .4), 1.15, .24, 0 if e > 0 else PI, 8, 2) for e in (1, -1)]; espa(k, (0, 1.9, 0), .44, .42, 0, 1, .16)
    with k.part('door', (0, 0, 0)): [bx(k, mix(HO2, HO, k.R()), (-.66 + i * .19, .04, 0), (.18, 1.18, .07), ohne=()) for i in range(8)]; [bx(k, EI, (0, y, 0), (1.52, .05, .09), ohne=()) for y in (.2, .64, 1.06)]; [k.ball(GOLD, (x, y, e * .042), .024, 0) for x in (-.6, -.22, .22, .6) for y in (.42, .85) for e in (1, -1)]; [k.box(T, (0, .5, e * .045), (.3, .3, .02), (0, 0, PI / 4), b=0, m='t') for e in (1, -1)]
# ====================================================================== Verzeichnis
_G = dict(globals())
ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_30|fhome_30_\d(_[bc])?|uniq_30|n30_\w+)$', n)}
