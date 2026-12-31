# Volk 57 Hethiter, frei nach der Geschichte: Bergland um Hattuša. Unten riesige, unregelmäßig gefügte Steinblöcke, darüber heller Lehmputz mit dunklem Holzfachwerk, flache Lehmdächer mit abgerundeten Zinnen,
# auf denen gearbeitet wird (Teppiche, Leitern, Trockenmatten), parabelförmige Tore, halb eingegrabene Vorratsgefäße, Felsen und Schwarzkiefern, steinerne Löwen. Zeichen: Hirsch und schreitender Löwe.
# Bewusst anders als Assyrer (Stufenzinnen, Rundbögen, Glasurziegel), Terrakotta (geschweifte Ziegeldächer) und Babylonier (blaue Ziegel). Die Spielerfarbe liegt in Dachrand, Zinnenkronen, Dachteppichen, Türen und Bannern.
from imm import *
from mathutils import Matrix
from schlank import kiste, stange, schlauch, rohr, perle
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
ST, FUGE, STH = (0xb4ada0, 0x9f988b, 0xc3bcad, 0xaba392), 0x6f685d, 0xcfc8b8          # Blöcke, Fugen, heller Stein
PU, PU2, PU3, DA = 0xe6d2a6, 0xcdb688, 0xeee0bd, 0xc6a87c                    # Lehmputz, Schatten, Zinnen, Lehmdach
HO, HO2, HOH, DU = 0x855c38, 0x553a26, 0xb58a58, 0x2b221b
LEI, OCK, ROT, TON, TON2 = 0xeee3cc, 0xcb9544, 0x9c4632, 0xb0613c, 0x8a4529
BRZ, SIL, SIL2, EIS_ = 0xcf9440, 0xc6ced3, 0x7d878f, 0x565d64
GND, WEG, PFL, PFL2 = 0xb0a374, 0xcbb78c, 0xc6beae, 0xaea697
KIE, KIE2, BUS = 0x47663f, 0x587a49, 0x8a9455
HAUT, HAUT2, HAUT3 = 0xcf9668, 0xb27a50, 0xe2b48c
RO = (0x7d5334, 0xc9c0b2, 0x3f2e24, 0xb98f60, 0x9a6a40)
def fl(k, c, P, m=None): k.add(P, [tuple(range(len(P)))], c, m or mt(c), jit=.03)      # eine Seite, Punkte gegen den Uhrzeigersinn
def two_(k, c, P): n = tuple(range(len(P))); k.add(P, [n, n[::-1]], c, mt(c), jit=.03)
def flach(k, c, P, y, m=None):
    """Waagrechte Fläche in Höhe y, Blick nach oben; Umlaufsinn egal"""
    a = sum(x0 * z1 - x1 * z0 for (x0, z0), (x1, z1) in zip(P, P[1:] + P[:1])); fl(k, c, [(x, y, z) for x, z in (P if a < 0 else P[::-1])], m)
def bild(k, P, c, s, z=0.): a = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(P, P[1:] + P[:1])); fl(k, c, [(x * s, y * s, z) for x, y in (P if a > 0 else P[::-1])])
# ---------- Zeichen (flach, Blick +z) ----------
def hirsch(k, p, s=.15, c=LEI, ry=0):
    """Hirschkopf von vorn mit breitem Geweih"""
    with k.at(p, ry):
        bild(k, [(-.09, -.95), (.09, -.95), (.2, -.2), (.13, .12), (-.13, .12), (-.2, -.2)], c, s)
        for e in (1, -1): bild(k, [(e * .19, -.12), (e * .52, .0), (e * .16, .08)], c, s); bild(k, [(e * x, y) for x, y in ((.03, .1), (.14, .1), (.45, .28), (.78, .3), (.6, .42), (.95, .72), (.68, .66), (.68, 1.05), (.48, .62), (.3, .95), (.3, .5))], c, s)
def loewe(k, p, s=.15, c=LEI, m=OCK, ry=0):
    """Schreitender Löwe nach links"""
    with k.at(p, ry):
        bild(k, [(-.5, .1), (-.88, -.5), (-.98, -.66), (-.62, -.66), (-.28, -.12), (.42, -.02), (.42, -.3), (.24, -.55), (.24, -.66), (.6, -.66), (.72, -.2), (.92, .0), (.9, .36), (.7, .46), (-.4, .42)], c, s); bild(k, [(-.3, -.1), (-.18, -.66), (.12, -.66), (.0, -.55), (.02, -.07)], c, s); bild(k, [(.52, -.04), (.8, -.35), (.78, -.66), (1.12, -.66), (1.0, -.5), (.98, -.25), (.9, .1)], c, s)
        bild(k, [(.8, .4), (1.12, .4), (1.28, .72), (1.1, .98), (1.14, .7), (1.04, .52), (.8, .46)], c, s); bild(k, [(1.14, .86), (1.2, 1.02), (1.02, 1.14), (.92, 1.0)], m, s, .003); bild(k, [(-.34, .08), (-.2, .4), (-.3, .74), (-.58, .92), (-.9, .84), (-1.02, .56), (-.94, .14), (-.62, -.12)], m, s, .005); bild(k, [(-.62, .3), (-.64, .62), (-.86, .7), (-1.08, .58), (-1.3, .46), (-1.3, .28), (-1.14, .2), (-.84, .16)], c, s, .01)
def zacken(k, p, w, n, h=.07, ry=0, C=(T, LEI)):
    """Webmuster: Reihe aus Dreiecken im Wechsel"""
    with k.at(p, ry): [fl(k, C[i % 2], [(-w / 2 + (i + a) / n * w, y, 0) for a, y in (((0, 0), (1, 0), (.5, h)) if i % 2 == 0 else ((0, h), (.5, 0), (1, h)))]) for i in range(n)]
# ---------- Mauerwerk ----------
def steine(k, p, w, h, ry=0, rows=1, bw=.4, t=.035, ext=0., C=ST):
    """Vorderseite aus riesigen, schief gefügten Blöcken (Blick +z, Mitte unten): jeder Block eine gefaste Platte vor der dunklen Fuge"""
    W = w + 2 * ext; Y = lambda j, x: h * j / rows + (0 if j in (0, rows) else math.sin(x * 5.3 + j * 2.4) * .14 * h / rows)
    with k.at(p, ry):
        for j in range(rows):
            n = max(1, round(W / (bw * k.R(.88, 1.12)))); X = [-W / 2] + [-W / 2 + W * (i + k.R(-.22, .22)) / n for i in range(1, n)] + [W / 2]; L = [0.] + [k.R(-.07, .07) * min(1, h / rows / .3) for _ in range(n - 1)] + [0.]
            for i in range(n):
                g = .012; B = [(X[i] + L[i] * -.5 + g, X[i]), (X[i + 1] + L[i + 1] * -.5 - g, X[i + 1]), (X[i + 1] + L[i + 1] * .5 - g, X[i + 1]), (X[i] + L[i] * .5 + g, X[i])]; Q = [(B[0][0], Y(j, B[0][1]) + (g if j else 0)), (B[1][0], Y(j, B[1][1]) + (g if j else 0)), (B[2][0], Y(j + 1, B[2][1]) - g), (B[3][0], Y(j + 1, B[3][1]) - g)]
                mx, my = sum(x for x, _ in Q) / 4, sum(y for _, y in Q) / 4; f = min(.03, (X[i + 1] - X[i]) * .16); I = [(x + (f if x < mx else -f), y + (f * .8 if y < my else -f * .8)) for x, y in Q]; q = t * k.R(.8, 1.15); c = tint(C[int(k.R(0, len(C) - .01))], k.R(.95, 1.05))
                k.add([(x, y, 0) for x, y in Q] + [(x, y, q) for x, y in I], [(4, 5, 6, 7)] + [(a, (a + 1) % 4, (a + 1) % 4 + 4, a + 4) for a in range(4) if a or j], c, jit=.04)
def fels(k, p, w, d, h, ry=0, rows=1, bw=.4, t=.035, seiten=(0, 1, 2, 3), deck=True):
    """Mauerblock aus Riesensteinen; seiten 0 vorn, 1 rechts, 2 hinten, 3 links"""
    with k.at(p, ry):
        bx(k, FUGE, (0, 0, 0), (w, h, d), ohne=(0, 1)); deck and flach(k, ST[1], [(-w / 2 - t * .6, d / 2 + t * .6), (w / 2 + t * .6, d / 2 + t * .6), (w / 2 + t * .6, -d / 2 - t * .6), (-w / 2 - t * .6, -d / 2 - t * .6)], h)
        for s in seiten: a = s * PI / 2; L, D = ((w, d), (d, w))[s % 2]; steine(k, (math.sin(a) * D / 2, 0, math.cos(a) * D / 2), L, h, a, rows, bw, t, t if s % 2 == 0 else 0)
def zinne(k, p, w=.2, h=.2, t=.08, ry=0, c=PU3, krone=T):
    """Abgerundete Zinne; die Rundung oben in Spielerfarbe"""
    P = [(-w / 2, 0), (w / 2, 0)] + [(math.cos(a) * w / 2, h - w / 2 + math.sin(a) * w / 2) for a in (0, PI / 4, PI / 2, PI * .75, PI)]; n = len(P); z = t / 2
    with k.at(p, ry): k.add([(x, y, z) for x, y in P] + [(x, y, -z) for x, y in P], [tuple(range(n)), tuple(range(n, 2 * n))[::-1], (1, 1 + n, 2 + n, 2), (6, 6 + n, n, 0)], c, mt(c), jit=.03); k.add([(x, y, q) for x, y in P[2:] for q in (z, -z)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(4)], krone or tint(c, 1.05), mt(krone) if krone else 'v', jit=.03)
def kranz(k, w, d, y, s=.34, zw=.19, zh=.19, seiten=(0, 1, 2, 3), p=(0, 0), krone=T, t=.08):
    """Zinnen rund um ein Flachdach (Außenmaß w × d)"""
    for q in seiten:
        a = q * PI / 2; L, D = ((w, d), (d, w))[q % 2]; n = max(2, round(L / s)); D = D / 2 - t / 2
        for i in range(n):
            if q % 2 and i in (0, n - 1) and (0 in seiten or 2 in seiten): continue      # Ecken gehören Vorder- und Rückseite
            x = -L / 2 + zw / 2 + (L - zw) * i / (n - 1); c, s_ = math.cos(a), math.sin(a); zinne(k, (p[0] + x * c + D * s_, y, p[1] - x * s_ + D * c), zw, zh, t, a, PU3, krone)
def parab(w, h, n=6, e=1.3): return [(w / 2 * math.cos(PI * i / n), h * math.sin(PI * i / n) ** e) for i in range(n + 1)]      # rechts unten → links unten
def pbogen(k, w, h, W, H, d, n=8, C=ST, innen=FUGE):
    """Freistehender Block mit durchgehendem Parabeltor aus Keilsteinen, Mitte unten im Ursprung"""
    P = parab(w, h, n, 1.55); q = n // 4; O = [(W / 2, H * i / q) for i in range(q)] + [(W / 2 - W * i / (n - 2 * q), H) for i in range(n - 2 * q + 1)] + [(-W / 2, H * (1 - i / q)) for i in range(1, q + 1)]; z = d / 2
    for i in range(n):
        a, b, o, u = P[i], P[i + 1], O[i], O[i + 1]; c = tint(C[(i * 3 + 1) % len(C)], k.R(.95, 1.06)); m = ((a[0] + b[0] + o[0] + u[0]) / 4, (a[1] + b[1] + o[1] + u[1]) / 4); g = lambda p_: (p_[0] + (m[0] - p_[0]) * .045, p_[1] + (m[1] - p_[1]) * .045)
        for e in (1, -1): Q = [(x, y, e * z) for x, y in (a, o, u, b)]; fl(k, FUGE, Q[::e]); R = [(*g(p_), e * (z + .022)) for p_ in (a, o, u, b)]; fl(k, c, R[::e]); k.add(Q + R, [((j, (j + 1) % 4, (j + 1) % 4 + 4, j + 4)[::e]) for j in range(4)], tint(c, .92), jit=.03)
        fl(k, tint(innen, 1.25), [(*a, z), (*b, z), (*b, -z), (*a, -z)]); fl(k, c, [(*o, z), (*o, -z), (*u, -z), (*u, z)])
# ---------- Öffnungen ----------
def ptuer(k, p, w=.34, h=.6, ry=0, c=T, n=6, zier=True):
    """Parabeltür: Rahmen aus hellem Stein, Blatt in Farbe mit Mittelfuge, Bronzebuckeln und Webstreifen"""
    P, O = parab(w, h, n), [(x * (w + .15) / w, y * (h + .075) / h) for x, y in parab(w, h, n)]
    with k.at(p, ry):
        for i in range(n): a, b, o, u = P[i], P[i + 1], O[i], O[i + 1]; g = tint(STH, k.R(.94, 1.05)); k.add([(*a, .066), (*o, .066), (*u, .066), (*b, .066), (*o, -.01), (*u, -.01), (*a, .0), (*b, .0)], [(0, 1, 2, 3), (1, 4, 5, 2), (0, 3, 7, 6)], g, jit=.03)
        fl(k, c, [(x, y, .03) for x, y in P]); qd(k, HO2, (0, 0, .034), (.018, h * .97)); zier and ([qd(k, OCK if c == T else ROT, (0, h * u, .037), (w * math.cos(math.asin((u + .05) ** (1 / 1.3))) * .97, h * .05)) for u in (.16, .62)], [k.cone(BRZ, (q * w * .13, h * .5, .03), .02, .02, 5, (PI / 2, 0, 0)) for q in (1, -1)])
def fen(k, p, w=.17, h=.24, ry=0, c=T):
    """Kleines Fenster im Holzrahmen mit Gitterstab, darunter ein Tuch in Spielerfarbe"""
    with k.at(p, ry): qd(k, HO2, (0, -.03, .004), (w + .07, h + .06)); qd(k, DU, (0, 0, .009), (w, h)); qd(k, HOH, (0, 0, .013), (.02, h)); c and bx(k, c, (0, -.015, .012), (w, h * .42, .012), ohne=(0, 3))
# ---------- Haus ----------
def haus(k, p, w, d, h, ry=0, s=.3, tuer_=(0,), fv=(), fh=(), fr=(), fl_=(), rows=1, teppich_=None, luke=None, zs=.34, seiten=(0, 1, 2, 3), tw=.32, th=.56, band=T, posten=True, stock=False, bw=.42, zk=T, fy=None):
    """Haus: Sockel aus Riesensteinen, Lehmwand mit Holzrahmen und Balkenköpfen, Dachrand in Spielerfarbe, Lehmdach mit runden Zinnen. fv/fh/fr/fl_ = Fenster vorn/hinten/rechts/links; stock = zweite Fensterreihe; Dach bei h + .09"""
    with k.at(p, ry):
        fels(k, (0, 0, 0), w, d, s, 0, rows, bw, .035, seiten); W, D = w - .06, d - .06; bx(k, PU, (0, s, 0), (W, h - s, D), ohne=(0, 1)); bx(k, HO2, (0, s, 0), (W + .045, .05, D + .045), ohne=())
        if stock: y = s + (h - s) * .52; bx(k, HO2, (0, y, 0), (W + .035, .05, D + .035), ohne=())
        if posten: [bx(k, HO, (a * (W / 2 - .02), s + .05, b * (D / 2 - .02)), (.09, h - s - .05, .09), ohne=(0, 1)) for a in (1, -1) for b in (1, -1)]
        m = max(2, round(w / .3)); [bx(k, HO2, ((i + .5) / m * W - W / 2, h - .085, e * (D / 2 + .03)), (.055, .06, .08), ohne=(3 if e > 0 else 2,)) for i in range(m) for e in (1, -1)]; bx(k, band, (0, h, 0), (w + .06, .09, d + .06), ohne=(1,))
        y = h + .09; a, b = w / 2 + .03, d / 2 + .03; flach(k, DA, [(-a, b), (a, b), (a, -b), (-a, -b)], y); kranz(k, w + .06, d + .06, y, zs, krone=zk); fy = fy or s + .16
        for x in tuer_: ptuer(k, (x, 0, d / 2 + .02), tw, th)
        Y = [fy] + ([s + (h - s) * .52 + .12] if stock else [])
        for F, a_, D_ in ((fv, 0, D), (fr, PI / 2, W), (fh, PI, D), (fl_, -PI / 2, W)):
            with k.at((0, 0, 0), a_): [fen(k, (x, q, D_ / 2)) for x in F for q in Y]
            if stock and a_ == 0:                                       # über der Tür ist nur oben Platz für ein Fenster
                [fen(k, (x, Y[1], D_ / 2)) for x in tuer_]
        if teppich_: x, z, tw_, td, *c = teppich_; teppich(k, (x, y, z), tw_, td, 0, *(c or [T]))
        if luke: x, z, r = luke; dachluke(k, (x, y, z), r)
def teppich(k, p, w, d, ry=0, c=T):
    """Gewebter Teppich mit Streifen und Fransen, flach auf Dach oder Boden"""
    with k.at(p, ry): c2 = LEI if c == T else T; bx(k, c, (0, 0, 0), (w, .018, d)); [bx(k, c2, (0, .018, e * d * .36), (w, .004, d * .09)) for e in (1, -1)]; bx(k, OCK, (0, .018, 0), (w * .4, .004, d * .26)); [fl(k, LEI, [(-w / 2, .012, e * d / 2), (w / 2, .012, e * d / 2), (w / 2, .006, e * (d / 2 + .05)), (-w / 2, .006, e * (d / 2 + .05))][::e]) for e in (1, -1)]
def dachluke(k, p, ry=0):
    """Dachluke mit Leiterenden"""
    with k.at(p, ry): bx(k, HO, (0, 0, 0), (.32, .06, .3)); qz_(k, DU, (0, .063, 0), (.22, .2)); [k.beam(HOH, (q * .07, .05, .05), (q * .07, .34, -.04), .028, .028, 0) for q in (1, -1)]; [k.beam(HOH, (-.07, y, .05 - (y - .05) * .3), (.07, y, .05 - (y - .05) * .3), .02, .02, 0) for y in (.14, .25)]
def qz_(k, c, p, d): x, y, z = p; w, l = d[0] / 2, d[1] / 2; k.add([(x - w, y, z + l), (x + w, y, z + l), (x + w, y, z - l), (x - w, y, z - l)], [(0, 1, 2, 3)], c, mt(c), jit=.03)
def leiter(k, a, b, n=5, w=.2):
    """Leiter von a (Fuß) nach b (Dachkante), quer zur Laufrichtung w breit"""
    a, b = V3(a), V3(b); d = b - a; q = V3((d.z, 0, -d.x)); q = (q.normalized() if q.length > 1e-3 else V3((1, 0, 0))) * w / 2; [k.beam(HO, a + q * e, b + q * e, .035, .035, 0) for e in (1, -1)]; [k.beam(HOH, a + d * (i + .6) / (n + .4) - q, a + d * (i + .6) / (n + .4) + q, .024, .024, 0) for i in range(n)]
def markise(k, p, w, d, h, ry=0, n=5, drop=.14, c2=LEI):
    """Sonnendach aus Tuchbahnen auf vier Holzpfosten, hinten h, vorn h − drop"""
    with k.at(p, ry): [stange(k, HO, (q * (w / 2 - .05), 0, z), (q * (w / 2 - .05), y, z), .032, 5) for q in (1, -1) for z, y in ((-d / 2 + .05, h), (d / 2 - .05, h - drop * .92))]; [k.beam(HO2, (-w / 2, y, z), (w / 2, y, z), .045, .045, 0) for z, y in ((-d / 2 + .05, h - .02), (d / 2 - .05, h - drop * .92 - .02))]; awn(k, (0, h + .03, -d / 2), w + .06, d, drop, n, T, c2)
# ---------- Kleinteile ----------
def pithos(k, p, s=1., fill=0xe0be6a, tief=.0, band=OCK):
    """Vorratsgefäß, bis zur Schulter eingegraben: Wulst und breiter Rand schauen aus dem Boden"""
    x, y, z = p; lat(k, [(.2, 0), (.205, .03 + tief), (.15, .14 + tief), (.11, .17 + tief), (.14, .21 + tief), (.105, .215 + tief)], [TON2, TON, tint(TON, 1.1), TON, TON], 9, p, cap=False, s=s); lat(k, [(.105, .213 + tief), (.1, .19 + tief)], TON2, 9, p, cap=fill, s=s); band and lat(k, [(.186, .078 + tief), (.176, .1 + tief)], band, 9, p, cap=False, s=s)
def deckel(k, p, s=1.): x, y, z = p; lat(k, [(.15, .21), (.14, .235), (.03, .25), (.035, .28)], [T, T, HO], 9, p, s=s)
def kanne(k, p, s=1., ry=0, c=TON):
    """Schnabelkanne"""
    with k.at(p, ry, s): lat(k, [(.04, 0), (.1, .07), (.09, .14), (.035, .19), (.032, .23)], [c, tint(c, 1.12), c, c], 7, cap=False); schlauch(k, c, [(0, .22, -.01), (0, .29, .03), (0, .36, .12)], [.034, .042, .006], 5, 'v'); schlauch(k, TON2, [(0, .24, -.02), (0, .22, -.1), (0, .11, -.09)], [.014, .014, .014], 3, 'v')
def kiefer(k, p, s=1.):
    """Schwarzkiefer der Berge: schiefer Stamm, flache Schirme"""
    with k.at(p, k.R(0, 6), s): schlauch(k, HO2, [(0, -.02, 0), (.03, .4, .02), (-.03, .85, 0), (0, 1.12, 0)], [.06, .05, .038, .02], 5, 'v'); [k.blob(c, q, r, 0, .14) for c, q, r in ((KIE, (.17, .62, .05), (.22, .1, .2)), (KIE2, (-.17, .8, -.04), (.23, .11, .2)), (KIE, (.08, .98, -.02), (.22, .11, .22)), (KIE2, (0, 1.14, 0), (.16, .1, .15)))]
def busch(k, p, s=1.): [k.blob(BUS if i else KIE2, (p[0] + x * s, p[1] + .05 * s, p[2] + z * s), (.1 * s, .08 * s, .09 * s), 0, .2) for i, (x, z) in enumerate(((0, 0), (.12, .05), (-.05, .11)))]
def klippe(k, p, s=1.): x, y, z = p; [k.rock(c, (x + a * s, y + b * s, z + e * s), (w * s, h * s, d * s), 12) for c, a, b, e, w, h, d in ((ST[1], 0, .1, 0, .32, .42, .24), (ST[0], .28, .04, .08, .2, .22, .17), (ST[3], -.24, .03, .1, .17, .16, .15))]
def schaf(k, p, ry=0, s=1., c=0xe9dfc8):
    """Bergschaf mit gebogenen Hörnern"""
    with k.at(p, ry, s): [stange(k, 0x57453a, (x, 0, z), (x, .14, z), .02, 4) for x in (.05, -.05) for z in (.09, -.09)]; k.blob(c, (0, .2, 0), (.1, .09, .16), 0, .12); stange(k, 0x57453a, (0, .28, .13), (0, .22, .25), .046, 5, .6, ende=True); [schlauch(k, 0xc9b48a, [(q * .025, .3, .15), (q * .08, .32, .11), (q * .095, .25, .13)], [.02, .017, .004], 4, 'v') for q in (1, -1)]
def ofen(k, p, ry=0, s=1.):
    """Lehmofen mit glühendem Feuerloch"""
    with k.at(p, ry, s): lat(k, [(.3, 0), (.31, .16), (.24, .34), (.1, .44), (.09, .5)], [PU2, PU, PU, PU2], 9, cap=DU); bx(k, STH, (0, 0, .26), (.24, .2, .09)); bx(k, EMBER, (0, .03, .3), (.14, .12, .014), m='g', ohne=(0, 3)); k.mark('fire', (0, .12, .34)); k.mark('smoke', (0, .52, 0))
def webstuhl(k, p, ry=0, s=1.):
    """Gewichtswebstuhl mit halb fertigem Tuch und Tongewichten"""
    with k.at(p, ry, s): [k.beam(HO, (q * .3, 0, .05), (q * .3, .78, -.06), .05, .05, 0) for q in (1, -1)]; k.rod(HOH, (-.36, .74, -.05), (.36, .74, -.05), .03, 5); f = lambda y: .058 - y * .14; two_(k, T, [(-.25, .36, f(.36)), (.25, .36, f(.36)), (.25, .72, f(.72)), (-.25, .72, f(.72))]); [two_(k, LEI, [(-.25, y, f(y) + e), (.25, y, f(y) + e), (.25, y + .045, f(y + .045) + e), (-.25, y + .045, f(y + .045) + e)]) for y in (.5,) for e in (.004, -.004)]; [(k.rod(LEI, (x, .1, .05), (x, .37, .012), .007, 3), k.ball(TON, (x, .09, .05), .032, 0)) for x in (-.2, -.1, 0, .1, .2)]
def garben(k, p, n=3, s=1.):
    for i in range(n): x, z = p[0] + (i - (n - 1) / 2) * .22 * s, p[2] + (i % 2) * .1 * s; lat(k, [(.08, 0), (.045, .2), (.11, .36), (.0, .42)], [0xd2b05a, 0xe0c270, 0xe8cf86], 6, (x, p[1], z), k.R(), s=s); lat(k, [(.052, .17), (.052, .22)], T, 6, (x, p[1], z), cap=False, s=s)
def banner57(k, p, h=1.6, ry=0, art='hirsch', w=.42, l=.62):
    """Standarte: hängendes Tuch am Querholz mit Fransen, Hirsch oder Löwe auf beiden Seiten, Bronzespitze"""
    x, y, z = p
    with k.at(p, ry):
        stange(k, HO, (0, 0, 0), (0, h, 0), .03, 6, .8); k.cone(BRZ, (0, h, 0), .045, .12, 5); stange(k, HO2, (-w / 2 - .05, h - .08, .035), (w / 2 + .05, h - .08, .035), .02, 5, anfang=True, ende=True); two_(k, T, [(-w / 2, h - .08 - l, .06), (w / 2, h - .08 - l, .06), (w / 2, h - .08, .04), (-w / 2, h - .08, .04)]); m = 5; [two_(k, OCK if i % 2 else LEI, [(-w / 2 + w * i / m, h - .08 - l, .06), (-w / 2 + w * (i + 1) / m, h - .08 - l, .06), (-w / 2 + w * (i + .5) / m, h - .16 - l, .066)]) for i in range(m)]
        for e in (1, -1): hirsch(k, (0, h - .1 - l * .52, .05 + e * .014), w * .36, LEI, 0 if e > 0 else PI) if art == 'hirsch' else loewe(k, (0, h - .1 - l * .48, .05 + e * .014), w * .34, LEI, OCK, 0 if e > 0 else PI)
def fahne(k, p, h=1.5): mast(k, p, h, .6, .42)
def lt(k, p, ry=0, c=T, art='helm', s=1., haut=HAUT):
    """Zierfigur: helm = Spitzhelm mit Schweif · hut = spitzer Filzhut · frau = Rundhut und Schleier · kappe = runde Kappe"""
    with k.at(p, ry, s):
        lat(k, [(.075, 0), (.092, .03), (.08, .2), (.06, .34)], [LEI if c == T else T, c, c], 6, cap=False); lat(k, [(.082, .185), (.08, .215)], ROT if c != ROT else OCK, 6, cap=False); k.ball(haut, (0, .4, 0), .056, 0); [stange(k, c, (q * .06, .32, 0), (q * .1, .2, .03), .026, 4, .8, m=mt(c), ende=True) for q in (1, -1)]
        if art == 'helm': lat(k, [(.064, .415), (.05, .48), (0, .57)], BRZ, 7); schlauch(k, T, [(0, .55, -.005), (0, .56, -.05), (0, .4, -.1)], [.012, .024, .004], 4, 't')
        elif art == 'hut': lat(k, [(.075, .42), (.066, .45), (0, .6)], [LEI if c == T else T, T if c != T else LEI], 7)
        elif art == 'frau': lat(k, [(.06, .43), (.062, .49), (0, .495)], OCK, 7); two_(k, T if c != T else LEI, [(-.05, .49, -.035), (.05, .49, -.035), (.085, .14, -.1), (-.085, .14, -.1)])
        else: lat(k, [(.064, .41), (.055, .455), (0, .48)], T if c != T else ROT, 7)
def tafel(k, p, w=.8, h=1.1, ry=0, c=SIL, n=5, bein=True):
    """Vertragstafel aus Silber im Bronzerahmen auf einem Steinsockel; die Keilschrift nur als Reihen kleiner Kerben angedeutet (keine lesbaren Zeichen)"""
    with k.at(p, ry):
        fels(k, (0, 0, 0), w + .3, .42, .22, 0, 1, .42); bx(k, HO2, (0, .22, 0), (w + .12, h + .12, .12)); [bx(k, BRZ, (0, .22, e * .065), (w + .1, h + .1, .02), ohne=(0, 3 if e > 0 else 2)) for e in (1, -1)]
        for e in (0, PI):
            with k.at((0, 0, 0), e):
                bx(k, c, (0, .27, .08), (w, h, .02), ohne=(0, 3)); m = max(4, round(w / .105))
                for j in range(n):
                    y = .27 + h * (.88 - .8 * j / (n - .4)); qd(k, tint(c, .82), (0, y - h * .055, .1015), (w * .9, .012))
                    for i in range(m):
                        if k.R() < .12: continue
                        x = -w * .42 + w * .84 * i / (m - 1); a = h * .055; r = (0, .5, -.5, PI / 2)[int(k.R(0, 3.99))]; S = [(-.022, a * .5), (.022, a * .5), (0, -a * .75)]; ca, sa = math.cos(r), math.sin(r); fl(k, SIL2, [(x + u * ca - v * sa, y + u * sa + v * ca, .1025) for u, v in S][::-1])
def steinloewe(k, p, ry=0, s=1., c=STH):
    """Torlöwe: Vorderleib aus dem Block gehauen, gezackte dunklere Mähne, offenes Maul, Pranken"""
    c2, c3, cm = tint(c, .86), tint(c, 1.06), 0xb8ab94
    with k.at(p, ry, s):
        [(stange(k, c, (q * .15, .46, .2), (q * .155, .05, .3), .098, 6, .82), bx(k, c3, (q * .155, 0, .35), (.19, .11, .26)), [bx(k, c2, (q * .155 + a * .05, .02, .482), (.012, .07, .008), ohne=(0, 3)) for a in (-.5, .5)]) for q in (1, -1)]
        k.ball(c, (0, .5, .06), (.25, .28, .28), 1, .03); O = (0, .72)                       # Mähne: drei Kränze aus Zotteln, hinten breit, vorn schmal
        for z0, z1, r0, r1, n, cc in ((-.06, .08, .2, .37, 11, tint(cm, .86)), (.06, .2, .2, .315, 11, cm), (.17, .29, .15, .245, 10, tint(cm, 1.12))):
            V = []; F = []
            for i in range(2 * n): t = PI * i / n + (z0 > 0) * .14; r = r1 if i % 2 == 0 else r1 * .87; V += [(math.sin(t) * r, O[1] + math.cos(t) * r * 1.02, z0 + (.02 if i % 2 else 0)), (math.sin(t) * r0 * .8, O[1] + math.cos(t) * r0 * .8, z1)]
            m = len(V); F = [(2 * i, (2 * i + 2) % m, (2 * i + 3) % m, 2 * i + 1) for i in range(2 * n)]; k.add(V + [(0, O[1], z0 - .05)], F + [((2 * i + 2) % m, 2 * i, m) for i in range(2 * n)], cc, jit=.07)
        k.ball(c3, (0, .76, .33), (.165, .165, .17), 1, .02); bx(k, c3, (0, .69, .47), (.18, .1, .13), ohne=()); bx(k, c, (0, .57, .44), (.15, .045, .13), ohne=()); bx(k, 0x5d4a42, (0, .615, .45), (.13, .076, .1), ohne=()); [bx(k, LEI, (q * .055, .652, .53), (.022, .04, .015), ohne=(1,)) for q in (1, -1)]; bx(k, 0x5d564c, (0, .765, .525), (.07, .035, .025), ohne=())
        [(perle(k, 0x4a443c, (q * .078, .815, .47), .026), k.ball(cm, (q * .118, .89, .33), (.045, .055, .035), 0)) for q in (1, -1)]
def schildwand(k, p, s=1., ry=0, c=T):
    """Achtförmiger Schild als Wandschmuck"""
    R = [(.5, -1), (.88, -.86), (1, -.55), (.5, 0), (1, .55), (.88, .86), (.5, 1)]; O = [(x * .16, y * .25) for x, y in R] + [(-x * .16, y * .25) for x, y in R[::-1]]
    with k.at(p, ry, s): n = len(O); k.add([(x * 1.12, y * 1.08, .008) for x, y in O] + [(0, 0, .02)], [(i, (i + 1) % n, n) for i in range(n)], BRZ); k.add([(x, y, .018) for x, y in O] + [(0, 0, .055)], [(i, (i + 1) % n, n) for i in range(n)], c, mt(c)); [k.cone(BRZ, (0, e * .13, .03), .035, .03, 6, (PI / 2, 0, 0)) for e in (1, -1)]
def saeule(k, p, h=.9, r=.055, c=T):
    """Holzsäule auf rundem Steinfuß, Schaft unten in Spielerfarbe"""
    lat(k, [(r * 2.1, 0), (r * 1.7, .1), (r * 1.15, .1), (r * 1.05, h * .5)], [ST[0], ST[2], c], 8, p, cap=False); lat(k, [(r * 1.05, h * .5), (r * .95, h - .06), (r * 1.6, h - .05), (r * 1.6, h)], [HO, HO2, HO2], 8, p, cap=False)
def halle(k, p, w, d, h, n=5, ry=0, dach=T, tep=True, hinten=True):
    """Offene Pfeilerhalle: n Säulen vorn, Rückwand, flaches Dach mit Zinnen"""
    with k.at(p, ry):
        bx(k, STH, (0, 0, 0), (w + .06, .07, d + .06)); hinten and (bx(k, PU, (0, .07, -d / 2 + .06), (w, h - .07, .12), ohne=(0, 1)), steine(k, (0, .0, -d / 2), w + .02, .3, PI, 1, .42), bx(k, HO2, (0, .3, -d / 2 - .002), (w + .02, .05, .05), ohne=(2,)), [fen(k, (-w / 2 + w * (i + .5) / (n - 1), .46, -d / 2), .16, .22, PI) for i in range(n - 1)]); [saeule(k, (-w / 2 + .1 + (w - .2) * i / (n - 1), .07, d / 2 - .1), h - .07) for i in range(n)]; bx(k, HO2, (0, h - .02, d / 2 - .1), (w + .04, .09, .13), ohne=()); m = max(3, round(w / .32)); [bx(k, HO, (-w / 2 + w * (i + .5) / m, h + .07, 0), (.06, .06, d + .12), ohne=()) for i in range(m)]
        bx(k, dach, (0, h + .13, 0), (w + .1, .09, d + .1), ohne=()); y = h + .22; a, b = w / 2 + .05, d / 2 + .05; flach(k, DA, [(-a, b), (a, b), (a, -b), (-a, -b)], y + .002); kranz(k, w + .1, d + .1, y); tep and teppich(k, (0, y, 0), w * .5, d * .42)
def turm(k, p, w, h, ry=0, s=.6, rows=2, tuer_=None, fe=(0, 1, 2, 3), d=None, bild_=None, zs=.3, zb=.17, posten=True):
    """Gedrungener Turm: hoher Blocksockel, Lehmgeschoss, vorkragender Zinnenkranz; Standfläche bei h + .13"""
    d = d or w
    with k.at(p, ry):
        fels(k, (0, 0, 0), w, d, s, 0, rows, .4, .04); W, D = w - .07, d - .07; bx(k, PU, (0, s, 0), (W, h - s, D), ohne=(0, 1)); bx(k, HO2, (0, s, 0), (W + .064, .055, D + .064), ohne=()); posten and [bx(k, HO, (a * (W / 2 - .02), s + .05, b * (D / 2 - .02)), (.09, h - s - .05, .09), ohne=(0, 1)) for a in (1, -1) for b in (1, -1)]
        for q in range(4):
            L, E = ((W, D), (D, W))[q % 2]; m = max(2, round(L / .28))
            with k.at((0, 0, 0), q * PI / 2): [bx(k, HO2, ((i + .5) / m * L - L / 2, h - .07, E / 2 + .045), (.055, .07, .1), ohne=(3,)) for i in range(m)]; q in fe and fen(k, (0, s + (h - s) * .32, E / 2), .16, .26)
        bx(k, T, (0, h, 0), (w + .13, .13, d + .13), ohne=(1,)); a, b = w / 2 + .065, d / 2 + .065; flach(k, DA, [(-a, b), (a, b), (a, -b), (-a, -b)], h + .13); kranz(k, w + .13, d + .13, h + .13, zs, zb, .21); tuer_ and ptuer(k, (0, 0, d / 2 + .03), *tuer_)
def mauer(k, a, b, h=1.05, t=.3, s=.45, y=0., rows=1):
    """Stadtmauer von a nach b (x, z): Blocksockel, Lehmoberbau, Farbband, runde Zinnen auf beiden Kanten"""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); ry = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), ry): fels(k, (0, 0, 0), L, t, s, 0, rows, .4, .035, (0, 2)); bx(k, PU, (0, s, 0), (L, h - s, t - .06), ohne=(0, 1)); bx(k, T, (0, h, 0), (L, .08, t + .03), ohne=(1,)); flach(k, DA, [(-L / 2, t / 2 + .015), (L / 2, t / 2 + .015), (L / 2, -t / 2 - .015), (-L / 2, -t / 2 - .015)], h + .08); n = max(1, round(L / .33)); [zinne(k, ((i + .5) / n * L - L / 2, h + .08, t / 2 - .03), .18, .18, .08) for i in range(n)]
def zaun(k, P, h=.3):
    """Niedrige Feldsteinmauer entlang P [(x, z), …]"""
    for i, (a, b) in enumerate(zip(P, P[1:])): L = math.hypot(b[0] - a[0], b[1] - a[1]); fels(k, ((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), L, .15, h + .014 * (i % 2), -math.atan2(b[1] - a[1], b[0] - a[0]), 1, .3, .03)
def karren(k, p, ry=0, s=1., last='korn'):
    """Zweirädriger Lastkarren"""
    with k.at(p, ry, s):
        bx(k, HO, (0, .25, 0), (.5, .05, .7), ohne=()); [bx(k, HOH, (q * .25, .3, 0), (.035, .15, .7), ohne=(0,)) for q in (1, -1)]; [bx(k, HOH, (0, .3, e * .35), (.5, .15, .035), ohne=(0,)) for e in (1, -1)]; [k.beam(HO2, (q * .12, .27, .3), (q * .1, .05, .95), .04, .04, 0) for q in (1, -1)]; k.rod(HO2, (-.36, .23, 0), (.36, .23, 0), .025, 4)
        for q in (1, -1): lat(k, [(0, -.03), (.23, -.03), (.23, .03), (0, .03)], [HO, HO2, HO], 10, (q * .32, .23, 0), rz=PI / 2, cap=False); [k.beam(HOH, (q * .355, .23 - math.cos(a) * .19, -math.sin(a) * .19), (q * .355, .23 + math.cos(a) * .19, math.sin(a) * .19), .02, .035, 0) for a in (0, PI / 2)]
        if last == 'korn': k.blob(0xe0c270, (0, .36, 0), (.21, .16, .3), 0, .08); bx(k, T, (0, .3, .0), (.47, .22, .1))
        elif last == 'stein': [bx(k, ST[i % 3], (x, .3, z), (.2, .17, .24), (0, .1 * i, 0)) for i, (x, z) in enumerate(((-.11, -.14), (.11, .12), (-.1, .16)))]
        elif last == 'kruege': [topf(k, (x, .3, z), 1.05, c, None, 0) for x, z, c in ((-.11, -.2, TON), (.11, -.05, OCK), (-.1, .14, TON))]
def platz(k, p, w, d): pfl(k, p, w, d, PFL, PFL2, .4)
def wegplatz(k, p, w, d): sand(k, p, w, d, WEG)
def wagen(k, p, ry=0, s=1., pferde=True):
    """Abgestellter Streitwagen"""
    with k.at(p, ry, s):
        bx(k, HO, (0, .25, 0), (.62, .05, .46), ohne=()); [bx(k, T, (0, .3, .22), (.62, .26, .035), ohne=(0,)), *[bx(k, T, (q * .3, .3, 0), (.035, .22, .46), ohne=(0,)) for q in (1, -1)]]; loewe(k, (0, .43, .241), .11); k.beam(HO2, (0, .27, .2), (0, .12 if not pferde else .45, 1.1), .045, .045, 0); k.rod(HO2, (-.42, .25, 0), (.42, .25, 0), .025, 4)
        for q in (1, -1):
            with k.at((q * .4, .25, 0), PI / 2): lat(k, [(.25, -.025), (.25, .025)], HO2, 12, rx=PI / 2, cap=False); [lat(k, [(.25, .025 * e), (.2, .025 * e)][::e], HO, 12, rx=PI / 2, cap=False) for e in (1, -1)]; lat(k, [(.2, .025), (.2, -.025)], HO2, 12, rx=PI / 2, cap=False); [k.beam(HOH, (-math.cos(a) * .21, -math.sin(a) * .21, 0), (math.cos(a) * .21, math.sin(a) * .21, 0), .03, .03, 0) for a in (0, PI / 3, 2 * PI / 3)]; k.rod(BRZ, (0, 0, -.05), (0, 0, .05), .04, 6)
def glacis(k, p, w, d, h, b=.35, ry=0):
    """Geböschte Terrasse, mit hellen Platten belegt; oben w × d"""
    with k.at(p, ry):
        stumpf(k, FUGE, (0, 0, 0), w + 2 * b, d + 2 * b, w, d, h); L_ = math.hypot(h, b); tilt = math.atan2(b, h)
        for q in range(4):
            L, D = ((w, d), (d, w))[q % 2]; n = max(3, round((L + b) / .5))
            with k.at((0, 0, 0), q * PI / 2):
                for j in range(2):
                    for i in range(n):
                        f = lambda u, v: ((u - .5) * (L + 2 * b * (1 - v)), v * h, D / 2 + b * (1 - v)); u0, u1, v0, v1 = (i + .015) / n, (i + .985) / n, j / 2 + .012, (j + 1) / 2 - .012; m = V3((0, b, h)).normalized() * .02 if False else V3((0, math.sin(tilt), math.cos(tilt))) * .02; P = [V3(f(u, v)) + m for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]; fl(k, tint(ST[(i * 2 + j + q) % 4], k.R(.95, 1.05)), [tuple(x) for x in P])
        flach(k, PFL, [(-w / 2, d / 2), (w / 2, d / 2), (w / 2, -d / 2), (-w / 2, -d / 2)], h + .002)
def treppe(k, p, w, n, d, h, ry=0): stu(k, p, w, n, d, h, STH, ry)
# ====================================================================== Haupthallen
def hall_0_57(k):                                                       # Lager: Haus des Stammesfürsten auf Felsblöcken, Rundhütten der Hirten, Vorratsgefäße im Boden, Feldsteinmauer
    bod(k, 5.85, 5.85, GND); wegplatz(k, (0, 0, 1.0), 1.7, 3.0); haus(k, (0, 0, -1.55), 2.9, 1.5, 1.2, 0, .42, (0,), (-.95, .95), (-.9, 0, .9), (0,), (0,), tw=.46, th=.74, teppich_=(.75, .1, 1.0, .8), luke=(-.8, -.1, 0))
    haus(k, (-2.0, 0, .55), 1.15, 1.25, .8, PI / 2, .26, (0,), (), (0,), (), (0,), zs=.36, teppich_=(0, 0, .6, .6)); markise(k, (2.0, 0, .25), 1.15, 1.1, .82, -PI / 2); webstuhl(k, (2.1, 0, .25), -PI / 2, .85); leiter(k, (1.75, 0, -1.3), (1.5, 1.26, -1.3), 5)
    for P in (((-2.7, 1.75), (-2.7, 2.6), (-.75, 2.6)), ((.75, 2.6), (2.7, 2.6), (2.7, 1.45))): zaun(k, P, .32)
    [bx(k, c, (q * .78, 0, 2.6), (.26, .85, .26), (0, q * .1, 0)) for q, c in ((1, ST[2]), (-1, ST[0]))]; [hirsch(k, (q * .78, .55, 2.6 + .137), .11, T, q * .1) for q in (1, -1)]
    [pithos(k, (x, .03, z), s) for x, z, s in ((1.35, 1.35, 1.), (1.85, 1.3, .9), (1.6, 1.75, 1.05))]; deckel(k, (1.85, .03, 1.3), .9); ofen(k, (-1.05, 0, 1.75), .5, .85); [schaf(k, (x, 0, z), a) for x, z, a in ((-2.2, 1.75, 1.), (-1.85, 2.15, 2.4))]; klippe(k, (2.4, 0, -2.3), 1.1); klippe(k, (-2.35, 0, -2.0), 1.); kiefer(k, (-2.45, 0, -1.35), .95); kiefer(k, (2.5, 0, -1.55), .85)
    lt(k, (-.35, 0, .2), .3, T, 'helm'); lt(k, (.55, 0, 1.55), -.8, LEI, 'frau', 1, HAUT3); lt(k, (.4, 0, .1), 1., OCK, 'kappe', 1, HAUT2); banner57(k, (-1.0, 0, -.45), 1.75); banner57(k, (1.0, 0, -.45), 1.75, 0, 'loewe'); k.mark('spots', (0, 0, 2.1), PI)
def hall_1_57(k):                                                       # Bergfestung: zweistöckiges Fürstenhaus, zwei Flügel um einen Hof, Eckturm, Löwen am Eingang
    bod(k, 5.88, 5.88, GND); platz(k, (0, 0, .95), 2.3, 3.2); haus(k, (0, 0, -1.7), 3.3, 1.6, 1.85, 0, .5, (0,), (-1.15, 1.15), (-1.1, 0, 1.1), (0,), (), 2, (.7, .1, 1.3, .85), (-.85, -.15, 0), tw=.52, th=.86, stock=True); turm(k, (-2.16, 0, -1.95), 1.15, 2.5, 0, .9, 2)
    for q in (1, -1): haus(k, (q * 2.02, 0, .6), 2.2, 1.2, 1.05, -q * PI / 2, .36, (0,), (-.7, .7), (-.6, .6), (0,), (0,), teppich_=(0, 0, 1.0, .6), luke=(.75, 0, 0) if q > 0 else None, tw=.36)
    [(bx(k, ST[0], (q * .62, 0, -.62), (.5, .18, .55)), steinloewe(k, (q * .62, .18, -.72), 0, .72)) for q in (1, -1)]; [pithos(k, (x, .03, z), .9) for x, z in ((-1.95, 2.2), (-1.5, 2.3), (-2.35, 2.35))]; deckel(k, (-1.5, .03, 2.3), .9); topf(k, (1.45, 0, 2.2), 1.2, TON); kanne(k, (1.75, 0, 2.3), 1., 2.); ofen(k, (2.1, 0, 2.2), -.3, .8); klippe(k, (2.35, 0, -2.2), 1.15); kiefer(k, (2.45, 0, -1.35), .9)
    lt(k, (-.3, 0, .8), .4, T, 'helm'); lt(k, (-.75, 0, 1.9), 1.4, LEI, 'frau', 1, HAUT3); lt(k, (.75, 0, .95), -.4, OCK, 'kappe', 1, HAUT2); [banner57(k, (q * .9, 0, 2.55), 1.8, 0, a) for q, a in ((1, 'hirsch'), (-1, 'loewe'))]; k.mark('spots', (0, 0, 2.3), PI)
def hall_2_57(k):                                                       # Hattuša: Königsburg auf geböschter Terrasse mit Rampe, Pfeilerhalle, Archivturm, unten Löwentor im Kleinen und zwei Flügel
    bod(k, 5.9, 5.9, GND); platz(k, (0, 0, 1.5), 2.6, 2.4); glacis(k, (0, 0, -1.35), 4.6, 2.2, .75, .3)
    with k.at((0, .75, -1.35)):
        haus(k, (0, 0, -.4), 2.3, 1.3, 1.95, 0, .42, (0,), (-.75, .75), (-.75, 0, .75), (), (), 1, (0, 0, 1.2, .7), tw=.5, th=.84, stock=True); turm(k, (-1.72, 0, -.38), 1.12, 2.2, 0, .55, 1, None, (0, 2, 3)); turm(k, (1.72, 0, -.38), 1.12, 1.7, 0, .55, 1, None, (0, 1, 2)); [saeule(k, (x, 0, .72), .86) for x in (-1.05, -.45, .45, 1.05)]; bx(k, HO2, (0, .84, .72), (2.4, .09, .14), ohne=()); bx(k, T, (0, .93, .5), (2.46, .08, .66), ohne=()); flach(k, DA, [(-1.23, .83), (1.23, .83), (1.23, .27), (-1.23, .27)], 1.012); [zinne(k, (x, 1.01, .79), .18, .17, .08) for x in (-1.1, -.73, -.37, 0, .37, .73, 1.1)]
    treppe(k, (0, 0, -.2), 1.0, 5, .15, .15); [(bx(k, STH, (q * .72, 0, .28), (.34, .62, 1.0)), steinloewe(k, (q * .72, 0, .82), 0, .78)) for q in (1, -1)]
    for q in (1, -1): haus(k, (q * 2.15, 0, 1.0), 1.8, 1.15, 1.0, -q * PI / 2, .36, (0,), (-.55, .55), (-.5, .5), (0,), (0,), teppich_=(0, 0, .9, .55), tw=.36); turm(k, (q * 2.35, 0, 2.38), .72, 1.35, 0, .55, 1, None, (0, 1 if q > 0 else 3))
    [mauer(k, (q * 1.98, 2.42), (q * 1.05, 2.42), .7, .26, .38) for q in (1, -1)] if False else [mauer(k, (min(q * 1.95, q * 1.0), 2.45), (max(q * 1.95, q * 1.0), 2.45), .7, .26, .38) for q in (1, -1)]
    tafel(k, (-.95, 0, 1.35), .42, .58, .5, SIL, 4); [pithos(k, (x, .03, z), .85) for x, z in ((.95, 1.35), (1.3, 1.5))]; deckel(k, (1.3, .03, 1.5), .85); kiefer(k, (-2.55, 0, -.15), .7); [banner57(k, (q * .78, 0, 2.62), 1.85, 0, a) for q, a in ((1, 'hirsch'), (-1, 'loewe'))]
    lt(k, (-.35, 0, 1.0), .5, T, 'helm'); lt(k, (.45, 0, 1.5), -.7, LEI, 'frau', 1, HAUT3); lt(k, (.3, 0, 2.05), 2.4, OCK, 'kappe', 1, HAUT2); k.mark('spots', (0, 0, 2.35), PI)
# ====================================================================== Wohnhäuser
def fhome_57_0(k):                                                      # a: kleines Berghaus mit Dachteppich, zwei Vorratsgefäße im Boden, Leiter
    bod(k, 2.85, 2.85, GND); haus(k, (-.2, 0, -.4), 1.75, 1.25, .92, 0, .32, (-.3,), (.45,), (-.4, .4), (0,), (0,), teppich_=(.3, .05, .75, .65), luke=(-.5, -.1, 0)); leiter(k, (1.05, 0, -.45), (.72, .98, -.45), 4); [pithos(k, (x, .03, z), .85) for x, z in ((.55, .65), (.95, .8))]; deckel(k, (.95, .03, .8), .85); lt(k, (-.05, 0, .85), .4, LEI, 'frau', 1, HAUT3); busch(k, (-1.15, 0, .75)); banner57(k, (-1.0, 0, .72), 1.25, 0, 'hirsch', .34, .48); klippe(k, (1.1, 0, -1.1), .62)
def fhome_57_0_b(k):                                                    # b: Hirtengehöft: Rundhütte aus Feldsteinen mit Lehmkuppel, Pferch mit Bergschafen
    bod(k, 2.85, 2.85, GND)
    with k.at((-.5, 0, -.4)):
        lat(k, [(.72, 0), (.7, .34)], FUGE, 12, cap=False)
        for j in range(2):
            for i in range(12): a = (i + (j % 2) * .5) / 12 * TAU; steine(k, (math.sin(a) * .69, j * .17, math.cos(a) * .69), .34, .165, a, 1, .5, .035)
        lat(k, [(.7, .34), (.68, .6), (.76, .62), (.76, .7)], [PU, HO2, T], 12, cap=False); lat(k, [(.74, .7), (.58, .92), (.32, 1.06), (.14, 1.1)], [DA, tint(DA, 1.08), DA], 12, cap=False); lat(k, [(.15, 1.08), (.15, 1.16)], HO2, 7, cap=DU); [zinne(k, (math.sin(a) * .7, .7, math.cos(a) * .7), .17, .17, .07, a) for a in [i / 10 * TAU for i in range(10)]]; ptuer(k, (0, 0, .71), .32, .52); [fen(k, (math.sin(a) * .675, .39, math.cos(a) * .675), .13, .15, a) for a in (PI / 2, PI, -PI / 2)]
    zaun(k, ((.25, .3), (1.3, .3), (1.3, 1.25), (.25, 1.25)), .24); [schaf(k, (x, 0, z), a) for x, z, a in ((.6, .65, .8), (1.0, .9, 2.6))]; markise(k, (.85, 0, -.7), .85, .8, .66, 0, 3); garben(k, (.85, 0, -.75), 3, .9); lt(k, (-.4, 0, .85), .3, OCK, 'hut', 1, HAUT2); feuerstelle(k, (-1.0, 0, .9), .6); fahne(k, (-1.25, 0, .3), 1.3)
def fhome_57_0_c(k):                                                    # c: Haus der Weberin: Webstuhl unter dem Sonnendach, Wolle, niedriger Anbau
    bod(k, 2.85, 2.85, GND); haus(k, (-.55, 0, -.45), 1.25, 1.4, .95, 0, .32, (0,), (), (0,), (-.2,), (-.3, .35), teppich_=(.05, .1, .7, .8, LEI), luke=None); haus(k, (.7, 0, -.7), 1.0, .85, .62, 0, .24, (), (-.22, .22), (0,), (0,), (), zs=.34, fy=.32); markise(k, (.78, 0, .3), 1.05, .8, .72, 0, 4); webstuhl(k, (.78, 0, .1), 0, .8); lt(k, (.7, 0, .62), PI, T, 'frau', 1, HAUT3); [k.blob(c, (x, .05, z), (.09, .07, .08), 0, .15) for c, x, z in ((LEI, .3, .75), (ROT, .15, .85), (OCK, .35, .92))]; topf(k, (-1.0, 0, .55), 1., TON); pithos(k, (-.6, .03, .85), .85); fahne(k, (-1.25, 0, .85), 1.35)
def fhome_57_1(k):                                                      # a: zweistöckiges Bauernhaus mit Dachterrasse, Brotofen, Kornkammer im Boden
    bod(k, 2.9, 2.9, GND); haus(k, (-.45, 0, -.5), 1.55, 1.35, 1.45, 0, .36, (0,), (-.5, .5), (-.4, .4), (), (0,), stock=True, teppich_=(.25, .05, .75, .75), luke=(-.45, -.15, 0)); haus(k, (.82, 0, -.62), .95, 1.1, .8, 0, .3, (), (0,), (0,), (0,), (), fy=.4); leiter(k, (.62, .89, -.5), (.38, 1.53, -.5), 3); ofen(k, (.95, 0, .5), -.25, .8); [pithos(k, (x, .03, z), .85) for x, z in ((-1.0, .75), (-.6, .95), (-1.05, 1.15))]; deckel(k, (-.6, .03, .95), .85); lt(k, (.45, 0, .85), .9, LEI, 'frau', 1, HAUT3); lt(k, (-.1, 0, .65), -.4, T, 'kappe', 1, HAUT2); banner57(k, (1.25, 0, 1.0), 1.45, 0, 'hirsch', .36, .5)
def fhome_57_1_b(k):                                                    # b: Töpferhof: Haus im Winkel, Brennofen, Schnabelkannen auf dem Brett
    bod(k, 2.9, 2.9, GND); haus(k, (-.15, 0, -.8), 2.1, 1.0, 1.05, 0, .34, (.35,), (-.3, .85), (-.6, 0, .6), (0,), (), teppich_=(.55, 0, .7, .55), luke=(-.6, 0, 0)); haus(k, (-.85, 0, .3), .85, 1.15, .78, 0, .3, (0,), (), (), (0,), (0,), teppich_=(0, 0, .45, .6), tw=.28, th=.5)
    lat(k, [(.36, 0), (.38, .24), (.28, .5), (.14, .62), (.14, .82)], [TON2, TON, tint(TON, 1.1), PU2], 9, (.95, 0, .15), cap=DU); bx(k, EMBER, (.95, .06, .5), (.17, .15, .05), m='g'); bx(k, STH, (.95, 0, .46), (.3, .26, .08)); k.mark('smoke', (.95, .9, .15)); k.mark('fire', (.95, .18, .56)); bx(k, HOH, (.2, .26, .75), (.95, .04, .26), ohne=()); [bx(k, HO, (.2 + q * .38, 0, .75), (.06, .26, .2)) for q in (1, -1)]; [kanne(k, (-.12 + i * .22, .3, .75), .62, .3, (TON, OCK, TON, ROT)[i]) for i in range(4)]; lt(k, (.25, 0, .4), 0, OCK, 'kappe', 1, HAUT2); topf(k, (.75, 0, 1.1), 1.2, TON); topf(k, (1.0, 0, 1.05), 1., OCK); fahne(k, (-1.3, 0, 1.15), 1.4)
def fhome_57_1_c(k):                                                    # c: Haus am Hang: untere Stube, obere Stube über dem Fels, Außentreppe, Kiefer
    bod(k, 2.9, 2.9, GND); fels(k, (-.35, 0, -.75), 2.0, 1.05, .55, 0, 2, .45, .04); haus(k, (-.55, .55, -.78), 1.4, .9, .92, 0, .2, (.0,), (-.45, .45), (-.4, .4), (0,), (0,), teppich_=(.25, 0, .7, .5), luke=(-.42, 0, 0), th=.52); haus(k, (-.65, 0, .32), 1.25, .95, .66, 0, .28, (0,), (-.42, .42), (), (0,), (0,), teppich_=(0, .02, .75, .5), th=.48, fy=.36); [bx(k, ST[i % 3], (.35 + i * -.0, .0, .55 - i * .2), (.42, .11 * (i + 1), .2)) for i in range(4)]
    klippe(k, (1.05, 0, -.75), .95); kiefer(k, (1.05, 0, -.15), .85); [pithos(k, (x, .03, z), .8) for x, z in ((.75, .75), (1.1, .95))]; lt(k, (.3, 0, 1.05), .4, T, 'hut', 1, HAUT); fahne(k, (-1.3, 0, 1.1), 1.45)
def fhome_57_2(k):                                                      # a: Stadthaus: zwei Geschosse, Pfeilerlaube vor der Tür, große Dachterrasse mit Sonnensegel
    bod(k, 2.95, 2.95, GND); haus(k, (0, 0, -.55), 2.2, 1.45, 1.6, 0, .42, (0,), (-.72, .72), (-.7, 0, .7), (0,), (0,), stock=True, luke=(-.75, -.2, 0), tw=.4, th=.7)
    with k.at((.35, 1.69, -.55)): markise(k, (0, 0, 0), 1.05, .8, .52, 0, 4, .1); teppich(k, (0, 0, 0), .8, .5, 0, LEI)
    [saeule(k, (x, 0, .55), .72) for x in (-.85, -.35, .35, .85)]; bx(k, HO2, (0, .7, .55), (1.95, .07, .12), ohne=()); bx(k, T, (0, .77, .36), (2.0, .07, .52), ohne=()); [zinne(k, (x, .84, .58), .16, .15, .07) for x in (-.88, -.44, 0, .44, .88)]; [topf(k, (q * 1.2, 0, .6), 1.2, TON) for q in (1, -1)]; lt(k, (.35, 0, 1.0), .5, T, 'helm'); lt(k, (-.4, 0, 1.05), -.7, LEI, 'frau', 1, HAUT3); banner57(k, (1.25, 0, 1.05), 1.55, 0, 'loewe', .36, .5); pithos(k, (-1.05, .03, 1.1), .8)
def fhome_57_2_b(k):                                                    # b: Haus des Wagenlenkers: Turmstube, Stall, abgestellter Streitwagen
    bod(k, 2.95, 2.95, GND); turm(k, (-.8, 0, -.75), 1.05, 1.95, 0, .6, 2, (.32, .56), (0, 2, 3)); haus(k, (.62, 0, -.8), 1.55, 1.05, .98, 0, .36, (), (.55,), (-.4, .4), (0,), (), teppich_=(.1, 0, .85, .6)); k.st.append(k.st[-1] @ Matrix.Translation((.38, 0, -.25))); ptuer(k, (0, 0, 0), .56, .74, 0, HO); k.st.pop(); wagen(k, (.65, 0, .55), .35, .82, False); nag(k, (-.55, 0, .65), .9, RO[0], .72); lt(k, (-.05, 0, 1.0), .6, T, 'helm'); fahne(k, (-1.3, 0, .95), 1.6)
def fhome_57_2_c(k):                                                    # c: Haus des Schreibers: Hof mit Mauer, Tontafeln auf dem Regal, silberne Tafel an der Wand
    bod(k, 2.95, 2.95, GND); haus(k, (-.1, 0, -.75), 2.3, 1.15, 1.5, 0, .4, (.45,), (-.7,), (-.75, 0, .75), (0,), (0,), stock=True, teppich_=(.5, .05, .95, .6), luke=(-.75, 0, 0), tw=.38, th=.66); haus(k, (-.95, 0, .42), .8, 1.1, .82, 0, .3, (), (0,), (), (0,), (0,), teppich_=(0, 0, .45, .55), fy=.42); mauer(k, (.55, 1.2), (1.3, 1.2), .42, .18, .24)
    bx(k, HOH, (.42, .3, .45), (.7, .04, .3), ohne=()); [bx(k, HO, (.42 + q * .28, 0, .45), (.06, .3, .22)) for q in (1, -1)]; [bx(k, (TON, OCK, tint(TON, 1.2))[i % 3], (.18 + i * .16, .34, .45), (.11, .15, .04), (-.25, 0, 0)) for i in range(4)]; lt(k, (.42, 0, .14), 0, OCK, 'kappe', 1, HAUT3); lt(k, (.0, 0, 1.0), .5, T, 'helm', 1, HAUT2); banner57(k, (1.25, 0, .3), 1.6, 0, 'hirsch', .36, .5); topf(k, (1.1, 0, .85), 1.1, TON)
# ====================================================================== Volksbau: Löwentor von Hattuša
def uniq_57(k):                                                         # Löwentor: Parabelbogen zwischen zwei gedrungenen Türmen, zwei steinerne Löwen, daneben die silberne Vertragstafel
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, .9), 1.9, 2.5); klippe(k, (2.0, 0, -1.75), .72); kiefer(k, (-1.9, 0, -1.85), .85)
    for q in (1, -1): turm(k, (q * 1.36, 0, -.65), 1.28, 2.55, 0, 1.35, 3, None, (0, 2, 1 if q > 0 else 3), 1.65, zs=.32, zb=.19); schildwand(k, (q * 1.36, 2.26, .163), .7)
    with k.at((0, 0, -.65)): pbogen(k, 1.02, 1.72, 1.44, 2.05, 1.15, 12); bx(k, PU, (0, 2.05, 0), (1.44, .42, 1.05), ohne=(0, 1, 4, 5)); bx(k, T, (0, 2.47, 0), (1.44, .1, 1.18), ohne=(1, 4, 5)); flach(k, DA, [(-.72, .59), (.72, .59), (.72, -.59), (-.72, -.59)], 2.57); [zinne(k, (x, 2.57, e * .55), .2, .2, .08) for x in (-.45, 0, .45) for e in (1, -1)]; loewe(k, (.02, 2.24, .532), .16, T, BRZ); loewe(k, (.02, 2.24, -.532), .16, T, BRZ, PI)
    [(fels(k, (q * .7, 0, .02), .5, .5, .16, 0, 1, .5, .03), bx(k, ST[2], (q * .7, .16, -.02), (.46, 1.0, .2), ohne=(0,)), steinloewe(k, (q * .7, .16, .12), 0, 1.0)) for q in (1, -1)]
    [bx(k, HO, (q * .3, .0, -.72), (.36, .95, .06), (0, q * 1.1, 0)) for q in ()]
    tafel(k, (-1.5, 0, 1.15), .82, 1.12, .3, SIL, 6); [saeule(k, (x, 0, z), .5, .05) for x, z in ((-.85, 1.72), (-2.0, 1.7))]; [lat(k, [(.1, .5), (.13, .56), (.06, .57)], BRZ, 8, (x, 0, z), cap=EMBER) for x, z in ((-.85, 1.72), (-2.0, 1.7))]; [(k.ball(0xffb04a, (x, .62, z), (.05, .08, .05), 0, .1, m='g'), k.mark('fire', (x, .62, z))) for x, z in ((-.85, 1.72), (-2.0, 1.7))]
    [pithos(k, (x, .03, z), .9) for x, z in ((1.3, 1.1), (1.75, 1.25))]; deckel(k, (1.3, .03, 1.1), .9); lt(k, (.62, 0, 1.35), -.3, T, 'helm'); lt(k, (-.62, 0, 1.0), -1.9, LEI, 'frau', 1, HAUT3); banner57(k, (1.95, 0, 1.85), 1.7, 0, 'hirsch'); k.mark('spots', (.1, 0, 2.1), PI)
# ====================================================================== Militär
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .55, 0), .035, 5); k.blob(0xd2bb74, (0, .4, 0), (.1, .15, .08), 0, .1); k.ball(0xd2bb74, (0, .62, 0), .07, 0); k.rod(HO2, (-.22, .48, 0), (.22, .48, 0), .024, 4); lat(k, [(.108, .33), (.108, .39)], T, 7, cap=False); lat(k, [(.08, .63), (.055, .71), (0, .82)], BRZ, 7); schildwand(k, (-.2, .42, .04), .55)
def n57_barracks_0(k):                                                  # Exerzierhof: Wachhaus, Strohpuppen mit Spitzhelm, Speerständer
    bod(k, 4.45, 4.45, GND); wegplatz(k, (0, 0, .8), 2.6, 2.2); haus(k, (-.1, 0, -1.3), 3.1, 1.3, 1.1, 0, .4, (0,), (-1.0, 1.0), (-1., 0, 1.), (0,), (0,), teppich_=(.8, 0, 1.0, .7), luke=(-.9, 0, 0), tw=.42, th=.68); [schildwand(k, (x, .78, -.678), .8) for x in (-.5, .5)]; [puppe(k, (x, 0, .75), a) for x, a in ((-1.25, .3), (-.55, -.1))]; stand_(k, (1.35, 0, .3), -.4, .9, 'spear', 4, HO); stand_(k, (1.6, 0, 1.1), -.7, .8, 'axe', 3, HO); lt(k, (-.95, 0, 1.4), PI, T, 'helm'); lt(k, (-.2, 0, 1.5), PI + .4, T, 'helm', 1, HAUT2); lt(k, (.55, 0, 1.0), -.8, OCK, 'helm', 1, HAUT3); banner57(k, (-2.0, 0, 1.95), 1.6); banner57(k, (2.0, 0, 1.95), 1.6, 0, 'loewe'); [pithos(k, (x, .03, z), .85) for x, z in ((-1.95, .1), (-1.9, .55))]; klippe(k, (1.95, 0, -1.2), .6); k.mark('spots', (.1, 0, 1.9), PI)
def n57_barracks_1(k):                                                  # Festungskaserne: zweistöckiger Bau, zwei Türme, Pfeilergang, Übungshof
    bod(k, 4.45, 4.45, GND); platz(k, (.1, 0, .85), 2.6, 2.3); haus(k, (0, 0, -1.4), 2.4, 1.2, 1.55, 0, .45, (0,), (-.8, .8), (-.8, 0, .8), (), (), 1, (0, 0, 1.3, .6), stock=True, tw=.44, th=.72); [turm(k, (q * 1.62, 0, -1.35), .98, 2.15, 0, .8, 2, None, (0, 2, 1 if q > 0 else 3)) for q in (1, -1)]; haus(k, (-1.65, 0, .55), 1.7, .95, .85, PI / 2, .32, (0,), (-.55, .55), (0,), (0,), (0,), teppich_=(0, 0, .9, .45), fy=.42, tw=.3, th=.52); [schildwand(k, (q * 1.62, 1.78, -.878), .72) for q in (1, -1)]
    puppe(k, (.0, 0, .75), .2); puppe(k, (.7, 0, .85), -.2); stand_(k, (1.75, 0, .2), -.6, .9, 'spear', 4, HO); wagen(k, (1.55, 0, 1.2), -.4, .75, False); lt(k, (.0, 0, 1.35), PI, T, 'helm'); lt(k, (.72, 0, 1.45), PI, T, 'helm', 1, HAUT2); lt(k, (-.6, 0, .3), .4, OCK, 'kappe', 1, HAUT3); banner57(k, (-.95, 0, 1.95), 1.7); banner57(k, (2.0, 0, 1.95), 1.7, 0, 'loewe'); k.mark('spots', (.3, 0, 1.9), PI)
def n57_range_0(k):                                                     # Bogenplatz am Fels: drei Scheiben, offene Halle
    bod(k, 4.45, 4.45, GND); wegplatz(k, (.45, 0, .3), 2.7, 3.0); haus(k, (-1.45, 0, -.6), 2.0, 1.05, .92, PI / 2, .34, (0,), (-.65, .65), (-.6, .6), (0,), (0,), teppich_=(.4, 0, .8, .6), luke=(-.55, 0, 0)); [target(k, (x, 0, -1.4), 0) for x in (.05, .85, 1.65)]; [klippe(k, (x, 0, -1.98), s) for x, s in ((.35, .7), (1.45, .75))]; stand_(k, (-.1, 0, 1.5), .3, .8, 'bow', 3, HO); [lt(k, (x, 0, .95), PI, c, a, 1, h) for x, c, a, h in ((.35, T, 'hut', HAUT), (1.1, LEI, 'kappe', HAUT2))]; ballen(k, (1.7, 0, 1.4)); kiefer(k, (-1.85, 0, -1.9), .8); [pithos(k, (x, .03, 1.25), .85) for x in (-1.85, -1.4)]; fahne(k, (2.02, 0, 2.0), 1.5); banner57(k, (-.75, 0, 2.0), 1.5); k.mark('spots', (.35, 0, 1.9), PI)
def n57_range_1(k):                                                     # Schützenhof: Turm mit Schießplattform, Halle über den Scheiben
    bod(k, 4.45, 4.45, GND); wegplatz(k, (.5, 0, .5), 2.7, 2.8); turm(k, (-1.45, 0, -1.4), 1.2, 2.0, 0, .75, 2, None, (0, 1, 2, 3)); haus(k, (-1.5, 0, .35), 1.9, 1.1, 1.0, PI / 2, .36, (0,), (-.6, .6), (-.5, .5), (), (0,), teppich_=(0, 0, 1.0, .6)); halle(k, (.85, 0, -1.6), 2.4, .85, .95, 4); [target(k, (x, .07, -1.45), 0, .9) for x in (.42, 1.28)]; mauer(k, (-.35, .75), (1.5, .75), .36, .18, .22); [lt(k, (x, 0, 1.12), PI, c, a, 1, h) for x, c, a, h in ((-.05, T, 'hut', HAUT), (.6, OCK, 'kappe', HAUT3), (1.2, T, 'hut', HAUT2))]; stand_(k, (1.8, 0, 1.4), -.5, .8, 'bow', 3, HO); lt(k, (-1.45, 2.13, -1.35), .5, T, 'helm'); banner57(k, (2.0, 0, .1), 1.55, 0, 'loewe'); banner57(k, (-.75, 0, 2.0), 1.6); k.mark('spots', (.4, 0, 1.9), PI)
def ross(k, p, ry=0, c=RO[0], s=.8, cloth=True):
    """Bergpferd mit Stirnbüschel"""
    nag(k, p, ry, c, s, cloth)
    with k.at(p, ry, s): schlauch(k, T, [(0, .77, .36), (0, .87, .37), (0, .86, .44)], [.02, .035, .005], 4, 't')
def stallwand(k, p, w, h, n, cs, ry=0):
    """Reihe offener Boxen mit Halbtüren und Pferdeköpfen"""
    with k.at(p, ry):
        for i in range(n):
            x = (i + .5) / n * w - w / 2; b = w / n - .16; qd(k, DU, (x, .04, .004), (b, h)); [bx(k, HO2, (x + q * (b / 2 + .03), 0, .012), (.06, h + .08, .05), ohne=(0, 3)) for q in (1, -1)]; bx(k, HO2, (x, h + .03, .012), (b + .1, .06, .06), ohne=(3,)); bx(k, T, (x, .04, .025), (b, .3, .03), ohne=(0, 3)); qd(k, LEI, (x, .16, .041), (b * .9, .05)); c = cs[i % len(cs)]
            if c: roskopf_(k, (x, .33, .0), c)
def roskopf_(k, p, c):
    with k.at(p): stange(k, c, (0, 0, -.02), (0, .2, .1), .075, 5, .75); stange(k, c, (0, .22, .07), (0, .13, .24), .058, 5, .65, anfang=True, ende=True); [k.cone(c, (q * .032, .245, .075), .018, .06, 3) for q in (1, -1)]; schlauch(k, T, [(0, .25, .09), (0, .33, .1), (0, .32, .16)], [.016, .028, .004], 4, 't')
def n57_stable_0(k):                                                    # Stall aus Bruchblöcken mit Koppel
    bod(k, 4.45, 4.45, GND); haus(k, (0, 0, -1.35), 3.5, 1.2, 1.05, 0, .34, (), (), (-1.2, -.4, .4, 1.2), (0,), (0,), teppich_=(1.0, 0, .9, .65), luke=(-1.2, 0, 0)); stallwand(k, (0, 0, -.71), 3.2, .68, 4, (RO[0], None, RO[1], RO[3])); zaun(k, ((.35, .3), (2.0, .3), (2.0, 1.8), (.35, 1.8)), .26); ross(k, (1.2, 0, 1.05), 1.9, RO[3], .8, False); trough(k, (-.55, 0, .3), 0, .8, ST[0]); hayb(k, (-1.75, 0, .2), .3, .9); hayb(k, (-1.7, .22, .22), .5, .85); lt(k, (-.6, 0, .85), PI, OCK, 'hut', 1, HAUT2); wagen(k, (-1.5, 0, 1.15), .5, .72, False); fahne(k, (2.02, 0, 2.05), 1.5); banner57(k, (-.45, 0, 2.0), 1.5); k.mark('spots', (-.2, 0, 1.75), PI)
def n57_stable_1(k):                                                    # Wagenhof: Torhaus, zwei Stallflügel, zwei Streitwagen auf dem Platz
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, .75), 2.0, 2.5); haus(k, (0, 0, -1.45), 3.7, 1.2, 1.45, 0, .42, (0,), (-1.2, 1.2), (-1.3, -.45, .45, 1.3), (), (), 1, (-1.0, 0, 1.0, .65), (1.1, 0, 0), stock=True, tw=.72, th=.86)
    for q in (1, -1): haus(k, (q * 1.62, 0, .5), 2.2, 1.0, .95, -q * PI / 2, .32, (), (), (-.6, .6), (0,), (0,), teppich_=(0, 0, 1.1, .5)); stallwand(k, (q * 1.08, 0, .5), 1.95, .62, 3, ((RO[0], RO[1], None), (RO[3], None, RO[4]))[q > 0], -q * PI / 2)
    wagen(k, (-.35, 0, .25), .25, .78, False); ross(k, (.4, 0, .5), -.4, RO[1], .8); lt(k, (.35, 0, 1.15), -1.2, T, 'helm'); lt(k, (-.5, 0, 1.45), .6, OCK, 'kappe', 1, HAUT2); hirsch(k, (0, 1.12, -.86), .16, T); [banner57(k, (q * .85, 0, 2.05), 1.7, 0, a) for q, a in ((1, 'loewe'), (-1, 'hirsch'))]; k.mark('spots', (0, 0, 1.75), PI)
# ====================================================================== Markt, Tempel, Turm
def stand57(k, p, ry=0, art=0, w=.95):
    """Marktstand: Lehmtheke mit Farbband, Sonnentuch, Ware (0 Krüge, 1 Korn und Früchte, 2 Tuch, 3 Bronze)"""
    with k.at(p, ry):
        markise(k, (0, 0, 0), w, .72, .82, 0, 5, .16); bx(k, PU2, (0, 0, .12), (w - .16, .28, .28)); bx(k, T, (0, .28, .12), (w - .1, .05, .34), ohne=()); y = .33
        if art == 0: [kanne(k, (-.27 + i * .18, y, .12), .55, .4 * i, (TON, OCK, ROT, TON)[i]) for i in range(4)]
        elif art == 1: [korb(k, (-.25 + i * .25, y, .12), .85, c) for i, c in enumerate((0xe0c270, 0x7a2f4a, 0x8a9a4a))]
        elif art == 2: [bx(k, c, (-.27 + i * .18, y, .12), (.14, .1 + .03 * (i % 2), .24)) for i, c in enumerate((ROT, T, OCK, LEI))]
        else: [bx(k, BRZ, (-.25 + i * .17, y, .12), (.12, .04, .2), (0, .3 * i, 0)) for i in range(3)]; topf(k, (.28, y, .1), .7, BRZ)
def n57_market_0(k):                                                    # Dorfmarkt: Kaufhaus, drei Stände, Getreidegruben
    bod(k, 4.45, 4.45, GND); wegplatz(k, (0, 0, .7), 3.6, 2.7); haus(k, (0, 0, -1.4), 3.0, 1.2, 1.1, 0, .38, (-.5, .5), (-1.1, 1.1), (-.9, 0, .9), (0,), (0,), teppich_=(-.8, 0, 1.0, .65), luke=(.95, 0, 0)); stand57(k, (-1.66, 0, .2), PI / 2, 0); stand57(k, (1.6, 0, .25), -PI / 2, 1); stand57(k, (-1.66, 0, 1.38), PI / 2, 2); [pithos(k, (x, .03, z), .9) for x, z in ((1.35, 1.35), (1.8, 1.4), (1.55, 1.75))]; deckel(k, (1.35, .03, 1.35), .9); lt(k, (-.6, 0, .6), -1.2, T, 'frau', 1, HAUT3); lt(k, (.6, 0, .55), .9, OCK, 'kappe', 1, HAUT2); lt(k, (-.45, 0, 1.6), -.9, LEI, 'hut'); karren(k, (.35, 0, 1.0), .5, .62); [fahne(k, (q * 2.05, 0, 2.05), 1.45) for q in (1, -1)]; k.mark('spots', (-.1, 0, 1.95), PI)
def n57_market_1(k):                                                    # Kaufhof der Stadt: Pfeilerhalle vor zweistöckigem Kontor, vier Stände, Brunnen mit Schnabelkanne
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, .7), 3.7, 2.8); haus(k, (0, 0, -1.65), 3.4, .95, 1.6, 0, .42, (-.9, 0, .9), (), (-1.2, -.4, .4, 1.2), (0,), (0,), stock=True, teppich_=(-.9, 0, 1.1, .5), luke=(1.2, 0, 0), tw=.36, th=.6); [saeule(k, (-1.55 + i * .62, 0, -.82), .82) for i in range(6)]; bx(k, HO2, (0, .8, -.82), (3.3, .08, .13), ohne=()); bx(k, T, (0, .88, -.96), (3.36, .08, .46), ohne=()); [zinne(k, (-1.5 + i * .375, .96, -.78), .17, .16, .07) for i in range(9)]
    [stand57(k, p, a, i) for i, (p, a) in enumerate((((-1.68, 0, .2), PI / 2), ((1.68, 0, .2), -PI / 2), ((-1.68, 0, 1.38), PI / 2), ((1.68, 0, 1.38), -PI / 2)))]; lat(k, [(.42, 0), (.4, .22), (.32, .22), (.32, .13)], [ST[0], STH, 0x5fa3b4], 10, (0, 0, .65), cap=0x5fa3b4); bx(k, STH, (0, .1, .65), (.16, .3, .16)); kanne(k, (0, .4, .65), 1.05, 0, BRZ); lt(k, (-.75, 0, .7), -1.2, T, 'frau', 1, HAUT3); lt(k, (.75, 0, 1.2), .9, OCK, 'kappe', 1, HAUT2); lt(k, (.05, 0, 1.5), .3, LEI, 'hut'); [banner57(k, (q * 2.05, 0, 2.08), 1.55, 0, a, .34) for q, a in ((1, 'hirsch'), (-1, 'loewe'))]; k.mark('spots', (0, 0, 1.95), PI)
def quelle(k, p, w, d, ry=0):
    """Gefasstes Quellbecken aus großen Blöcken"""
    with k.at(p, ry): [fels(k, (0, 0, e * (d / 2 + .06)), w + .26, .14, .2, 0, 1, .3, .025) for e in (1, -1)]; [fels(k, (e * (w / 2 + .06), 0, 0), .14, d - .02, .2, 0, 1, .3, .025) for e in (1, -1)]; qz_(k, 0x5fa3b4, (0, .13, 0), (w, d)); qz_(k, 0x86c4cc, (0, .134, 0), (w * .5, d * .4))
def n57_temple_0(k):                                                    # Heilerhof: Kräuterdach, Quellbecken, Kessel
    bod(k, 4.45, 4.45, GND); haus(k, (-.65, 0, -1.2), 2.3, 1.4, 1.1, 0, .38, (0,), (-.75, .75), (-.7, 0, .7), (0,), (0,), teppich_=(.55, 0, .9, .75, LEI), luke=(-.65, 0, 0), tw=.4, th=.66); heil(k, (0 - .65, .88, -.5), .12); quelle(k, (1.35, 0, -1.0), .95, 1.1); beet(k, (-1.25, 0, 1.1), 1.2, .5, 5, 0, (0x8e6bd8, BUS, OCK, KIE2), ST[0]); markise(k, (1.35, 0, .75), 1.2, .95, .84, 0, 5); kessel(k, (1.35, 0, .7), .8); lt(k, (.75, 0, 1.15), 1., LEI, 'frau', 1, HAUT3); lt(k, (.05, 0, .55), .2, T, 'frau', 1, HAUT2); kanne(k, (.75, 0, -.35), 1.1, .5); [pithos(k, (x, .03, .3), .8) for x in (-1.9, -1.5)]; kiefer(k, (1.95, 0, -1.9), .8); [banner57(k, (q * 2.0, 0, 2.0), 1.5, 0, a) for q, a in ((1, 'hirsch'), (-1, 'loewe'))]; k.mark('spots', (.1, 0, 1.8), PI)
def n57_temple_1(k):                                                    # Großes Heilhaus: Hof mit Pfeilerhallen, heilige Quelle, Magazinreihe mit Vorratsgefäßen
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, .75), 1.7, 2.5); haus(k, (0, 0, -1.45), 2.5, 1.2, 1.6, 0, .55, (0,), (-.85, .85), (-.8, 0, .8), (0,), (0,), 2, (0, 0, 1.3, .6), stock=True, tw=.48, th=.8, bw=.46); heil(k, (0, 1.05, -.84), .15)
    for q in (1, -1): halle(k, (q * 1.62, 0, .1), 2.0, .85, .85, 4, -q * PI / 2); [pithos(k, (q * 1.72, .07, -.55 + i * .43), .72) for i in range(4)]; [saeule(k, (q * .62, 0, -.55), 1.05, .06)]
    bx(k, HO2, (0, 1.03, -.55), (1.5, .08, .14), ohne=()) if False else None; quelle(k, (0, 0, .75), .8, .8); beet(k, (-1.35, 0, 1.6), 1.1, .42, 4, 0, (0x8e6bd8, BUS, OCK, KIE2), ST[0]); beet(k, (1.35, 0, 1.6), 1.1, .42, 4, 0, (OCK, KIE2, 0x8e6bd8, BUS), ST[0]); [lat(k, [(.1, 1.05), (.14, 1.12), (.07, 1.13)], BRZ, 8, (q * .62, 0, -.55), cap=EMBER) for q in (1, -1)]; [k.mark('fire', (q * .62, 1.18, -.55)) for q in (1, -1)]
    lt(k, (.72, 0, 1.2), -.8, LEI, 'frau', 1, HAUT3); lt(k, (-.72, 0, .7), 1.4, T, 'frau', 1, HAUT2); [banner57(k, (q * .82, 0, 2.05), 1.6, 0, a) for q, a in ((1, 'loewe'), (-1, 'hirsch'))]; k.mark('spots', (0, 0, 1.8), PI)
def n57_tower_0(k):                                                     # Wachturm: Steinsockel, Holzgerüst, Plattform mit Zinnen, Signalfeuer
    bod(k, 2.85, 2.85, GND)
    with k.at((0, 0, -.2)):
        h = 1.85; fels(k, (0, 0, 0), 1.25, 1.25, .62, 0, 2, .42, .045); [k.beam(HO, (a * .48, .6, b * .48), (a * .42, h, b * .42), .1, .1, 0) for a in (1, -1) for b in (1, -1)]
        for r in range(4):
            with k.at((0, 0, 0), r * PI / 2): [k.beam(HO2, (q * .46, .68, .47), (-q * .4, 1.5, .435), .05, .05, 0) for q in (1, -1)]; two_(k, T, [(-.4, 1.5, .47), (.4, 1.5, .47), (.4, h, .47), (-.4, h, .47)]) if r != 0 else hirsch(k, (0, 1.68, .47), .01, T)
        bx(k, HO2, (0, h, 0), (1.24, .07, 1.24), ohne=()); bx(k, T, (0, h + .07, 0), (1.3, .11, 1.3), ohne=(1,)); flach(k, DA, [(-.65, .65), (.65, .65), (.65, -.65), (-.65, -.65)], h + .18); kranz(k, 1.3, 1.3, h + .18, .32, .19, .24); leiter(k, (0, .0, 1.02), (0, h + .1, .7), 8, .24); lat(k, [(.06, 0), (.05, .34), (.2, .42), (.17, .43)], [HO2, BRZ, BRZ], 8, (.28, h + .18, -.28), cap=EMBER); k.ball(0xffb04a, (.28, h + .66, -.28), (.09, .13, .09), 0, .1, m='g'); k.mark('fire', (.28, h + .66, -.28)); lt(k, (-.15, h + .18, .1), .2, T, 'helm')
    klippe(k, (-1.05, 0, -.95), .55); [pithos(k, (x, .03, z), .75) for x, z in ((-1.05, .6), (-.8, .95))]; banner57(k, (1.15, 0, .85), 1.35, 0, 'hirsch', .34, .48); k.mark('spots', (.35, 0, 1.25), PI)
def n57_tower_1(k):                                                     # Wehrturm aus Riesenblöcken mit geböschtem Fuß, Löwe über der Tür
    bod(k, 2.85, 2.85, GND); glacis(k, (0, 0, -.25), 1.5, 1.5, .34, .22); turm(k, (0, .34, -.25), 1.3, 2.35, 0, 1.1, 3, None, (0, 1, 2, 3), zs=.32, zb=.19); ptuer(k, (0, .34, .435), .42, .72); treppe(k, (0, 0, .68), .56, 3, .13, .113); loewe(k, (.02, 2.42, .372), .15, T, BRZ); [schildwand(k, (q * .42, 1.9, .372), .65) for q in (1, -1)]; lt(k, (0, 2.82, -.2), .2, T, 'helm'); fahne(k, (.4, 2.82, -.65), .85); [bx(k, ST[i], (q * 1.0, 0, .85), (.34, .3 + .1 * i, .3), (0, .2 * q, 0)) for i, q in enumerate((1, -1))]; lt(k, (.55, 0, 1.15), .3, T, 'helm', 1, HAUT2); banner57(k, (-1.15, 0, .55), 1.4, 0, 'hirsch', .34, .48); k.mark('spots', (0, 0, 1.3), PI)
# ====================================================================== Schmiede, Schule, Wagenbau, Burg, Lager
def n57_arms_0(k):                                                      # Eisenschmiede: Rennofen, Amboss unter dem Tuch, Schilde an der Wand
    bod(k, 2.85, 2.85, GND); haus(k, (-.45, 0, -.65), 1.6, 1.15, 1.05, 0, .36, (-.35,), (), (-.4, .4), (), (0,), teppich_=(.3, 0, .7, .6), luke=(-.45, 0, 0)); schildwand(k, (.12, .72, -.105), .9); markise(k, (.72, 0, .42), .95, .85, .78, 0, 4); lat(k, [(.34, 0), (.36, .3), (.24, .62), (.15, .78), (.14, 1.5)], [ST[1], TON2, TON, PU2], 9, (.95, 0, -.72), cap=DU); bx(k, STH, (.95, 0, -.42), (.3, .3, .1)); bx(k, EMBER, (.95, .08, -.36), (.18, .16, .014), m='g', ohne=(0, 3)); k.mark('smoke', (.95, 1.58, -.72)); k.mark('fire', (.95, .2, -.32)); k.cyl(HO2, (.72, 0, .42), .13, .22, 7); bx(k, EIS_, (.72, .22, .42), (.14, .1, .28)); bx(k, EMBER, (.72, .32, .44), (.04, .025, .2), m='g'); lt(k, (.42, 0, .5), 1.4, OCK, 'kappe', 1, HAUT2); stand_(k, (-.6, 0, .55), 0, .85, 'spear', 4, HO); lat(k, [(.14, 0), (.15, .24)], HO, 8, (1.12, 0, .12), cap=0x5f9fb0); lt(k, (.0, 0, 1.0), .5, T, 'helm'); banner57(k, (-1.2, 0, 1.0), 1.35, 0, 'hirsch', .34, .48); k.mark('spots', (.25, 0, 1.22), PI)
def n57_know_0(k):                                                      # Tontafelarchiv: Haus mit Turmstube, Regale voller Tafeln, silberner Vertrag
    bod(k, 2.85, 2.85, GND); haus(k, (-.3, 0, -.6), 1.75, 1.1, 1.15, 0, .38, (.3,), (-.45,), (-.5, .3), (), (0,), teppich_=(-.35, 0, .75, .55)); turm(k, (.82, 0, -.65), .8, 1.85, 0, .5, 1, None, (0, 1, 2)); tafel(k, (.85, 0, .4), .5, .62, -.25, SIL, 4)
    with k.at((-.8, 0, .55)):
        [bx(k, HO, (q * .38, 0, 0), (.05, .68, .24)) for q in (1, -1)]; [bx(k, HOH, (0, y, 0), (.76, .035, .24), ohne=()) for y in (.05, .27, .49)]; bx(k, T, (0, .68, 0), (.86, .05, .3), ohne=()); [bx(k, (TON, OCK, tint(TON, 1.25), PU2)[(i + j) % 4], (-.27 + i * .135, y, .02), (.09, .13, .05), (-.12, 0, 0)) for i in range(5) for j, y in enumerate((.09, .31, .53))]
    lt(k, (-.25, 0, .8), -1.2, OCK, 'kappe', 1, HAUT3); lt(k, (.3, 0, .75), .9, T, 'hut', 1, HAUT2); banner57(k, (-1.2, 0, 1.1), 1.4, 0, 'hirsch', .34, .48); k.mark('spots', (.15, 0, 1.2), PI)
def widder(k, p, ry=0, s=1.):
    """Rammbock im Fellgerüst mit bronzenem Löwenkopf"""
    with k.at(p, ry, s):
        [k.beam(HO, (a * .34, .22, b * .55), (a * .3, .92, b * .5), .07, .07, 0) for a in (1, -1) for b in (1, -1)]; [bx(k, HO2, (a * .34, .17, 0), (.09, .1, 1.4), ohne=()) for a in (1, -1)]; [bx(k, HO2, (0, .19, b * .58), (.76, .07, .08), ohne=()) for b in (1, -1)]; k.add([(-.44, .86, .7), (.44, .86, .7), (0, 1.16, .7), (-.44, .86, -.7), (.44, .86, -.7), (0, 1.16, -.7)], [(1, 4, 5, 2), (3, 0, 2, 5), (0, 1, 2), (4, 3, 5), (3, 4, 1, 0)], T, 't', jit=.03); [bx(k, LEI, (0, 1.12, z), (.1, .06, .12), ohne=()) for z in (-.45, 0, .45)]
        k.rod(HO, (0, .55, -.75), (0, .55, .85), .085, 7); lat(k, [(.1, 0), (.12, .08), (.08, .2), (0, .24)], BRZ, 8, (0, .55, .83), rx=PI / 2); [k.rod(ROPE, (0, .63, z), (0, .98, z), .014, 3) for z in (-.4, .4)]
        for a in (1, -1):
            for b in (1, -1): lat(k, [(0, -.04), (.19, -.04), (.19, .04), (0, .04)], [HO, HO2, HO], 9, (a * .44, .19, b * .42), rz=PI / 2, cap=False)
def n57_siege_0(k):                                                     # Wagen- und Belagerungswerkstatt: Halle, Rammbock, Wagen im Bau
    bod(k, 4.45, 4.45, GND); wegplatz(k, (0, 0, .8), 3.4, 2.2); haus(k, (-1.0, 0, -1.4), 2.2, 1.2, 1.15, 0, .4, (0,), (-.75, .75), (-.7, 0, .7), (), (0,), teppich_=(.5, 0, .9, .65), luke=(-.65, 0, 0), tw=.6, th=.78); halle(k, (1.15, 0, -1.4), 1.85, 1.2, 1.0, 3); wagen(k, (1.15, .07, -1.4), .1, .8, False); widder(k, (-.95, 0, .7), .25, 1.05); onager(k, (.75, 0, .85), -.2, .82, 4); stp(k, (1.8, 0, .55), 3, 4, .9, .075, PI / 2, HO, HOH); [k.rock(ST[i], (x, .07, z), .1, 8) for i, (x, z) in enumerate(((1.45, 1.55), (1.7, 1.6), (1.57, 1.8)))]; lt(k, (-.1, 0, 1.0), -1.2, OCK, 'kappe', 1, HAUT2); lt(k, (.05, 0, .1), .7, T, 'helm'); [banner57(k, (q * 2.05, 0, 2.02), 1.5, 0, a) for q, a in ((1, 'hirsch'), (-1, 'loewe'))]; k.mark('spots', (-.1, 0, 1.9), PI)
def n57_castle_0(k):                                                    # Bergburg: geböschte Mauer aus Riesenblöcken, vier Türme, Parabeltor mit Löwen, hoher Wohnturm
    bod(k, 6.0, 6.0, GND); A = 2.2; platz(k, (0, 0, 1.2), 1.5, 3.2); [turm(k, (q * A, 0, z), 1.05, 1.75 if z > 0 else 2.05, 0, .85, 2, None, ((0, 1 if q > 0 else 3) if z > 0 else (2, 1 if q > 0 else 3))) for q in (1, -1) for z in (A, -A)]
    mauer(k, (A - .5, -A), (-A + .5, -A), 1.15, .36, .7, rows=2); mauer(k, (A, A - .5), (A, -A + .5), 1.15, .36, .7, rows=2); mauer(k, (-A, -A + .5), (-A, A - .5), 1.15, .36, .7, rows=2); mauer(k, (-A + .5, A), (-.86, A), 1.15, .36, .7, rows=2); mauer(k, (.86, A), (A - .5, A), 1.15, .36, .7, rows=2)
    with k.at((0, 0, A)): pbogen(k, .92, 1.2, 1.76, 1.45, .84, 8); bx(k, PU, (0, 1.45, 0), (1.7, .3, .76), ohne=(0, 1)); bx(k, T, (0, 1.75, 0), (1.84, .1, .92), ohne=(1,)); bx(k, T, (0, 1.76, 0), (1.8, .01, .88), ohne=(1,)); flach(k, DA, [(-.92, .46), (.92, .46), (.92, -.46), (-.92, -.46)], 1.85); kranz(k, 1.84, .92, 1.85, .36); loewe(k, (.02, 1.58, .385), .11, T, BRZ); [steinloewe(k, (q * .68, 0, .42), 0, .62) for q in (1, -1)]; [bx(k, HO2, (-.3 + i * .15, .62, 0), (.035, .7, .035)) for i in range(5)] if False else None
    with k.at((-.45, 0, -1.25)): haus(k, (0, 0, 0), 2.1, 1.1, 1.7, 0, .5, (0,), (-.7, .7), (-.65, 0, .65), (), (0,), 1, (0, 0, 1.1, .55), stock=True, tw=.44, th=.76)
    turm(k, (1.2, 0, -1.2), 1.15, 2.9, 0, 1.0, 2, None, (0, 1, 2, 3), zs=.32, zb=.19); loewe(k, (1.22, 2.62, -.658), .15, T, BRZ); haus(k, (-1.45, 0, .65), 1.4, .85, .8, PI / 2, .3, (0,), (-.45, .45), (), (0,), (0,), teppich_=(0, 0, .75, .4), fy=.4, tw=.28, th=.5); [pithos(k, (1.35 + (i % 2) * .4, .03, .1 + (i // 2) * .42), .85) for i in range(4)]; deckel(k, (1.35, .03, .1), .85); wagen(k, (1.05, 0, 1.25), -.5, .7, False); lt(k, (.0, 0, .45), .1, T, 'helm'); lt(k, (-.5, 0, 1.3), 1., T, 'helm', 1, HAUT2); lt(k, (.5, 0, .1), -.6, LEI, 'frau', 1, HAUT3); lt(k, (1.2, 3.03, -1.15), .2, T, 'helm'); [hang(k, (q * 1.28, .98, A + .235), .32, .6) for q in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def n57_store_0(k):                                                     # Großer Speicher: lange Reihe eingegrabener Vorratsgefäße neben dem Kornhaus
    bod(k, 4.4, 2.9, GND); haus(k, (-1.15, 0, -.55), 1.75, 1.35, 1.1, 0, .4, (0,), (-.55, .55), (-.5, .5), (), (0,), teppich_=(.35, 0, .8, .7), luke=(-.5, 0, 0), tw=.46, th=.7); bx(k, PU2, (1.05, 0, -.45), (2.0, .06, 1.35)); [pithos(k, (.3 + i * .5, .06, -.85 + j * .45), 1.02, (0xe0be6a, 0xe8d8a8, 0x7a2f4a, 0xe0be6a)[(i + j) % 4]) for i in range(4) for j in range(3)]; [deckel(k, (.3 + i * .5, .06, -.85 + j * .45), 1.02) for i, j in ((0, 1), (2, 0), (3, 2), (1, 2))]; [bx(k, HO, (x, 0, -1.2), (.09, 1.0, .09)) for x in (.1, 1.05, 2.0)]; bx(k, HO2, (1.05, .96, -1.2), (2.1, .08, .12), ohne=()); awn(k, (1.05, 1.06, -1.24), 2.1, .75, .12, 7, T, LEI); karren(k, (.55, 0, .75), PI / 2 + .1, .8); [sck(k, (x, 0, z), 1., c) for x, z, c in ((-.45, .6, LEI), (-.25, .8, T))]; lt(k, (1.4, 0, .75), .8, OCK, 'hut', 1, HAUT2); lt(k, (-1.0, 0, .75), .2, T, 'kappe'); fahne(k, (2.0, 0, 1.15), 1.35); k.mark('spots', (0, 0, 1.25), PI)
def n57_wood_0(k):                                                      # Holzplatz im Bergwald: Kiefernstämme, Sägebock, Balkenhaus
    bod(k, 4.4, 2.9, GND); haus(k, (-1.35, 0, -.55), 1.35, 1.2, .95, 0, .34, (0,), (), (-.35, .35), (0,), (0,), teppich_=(0, 0, .75, .65)); stp(k, (.45, 0, -.75), 4, 5, 1.4, .1, 0, 0x7a5638, HOH); [k.beam(HO2, (.45 + q * .38, 0, .4 + e * .16), (.45 + q * .38, .55, .4 - e * .16), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; k.rod(0x8a6440, (-.2, .52, .4), (1.15, .52, .4), .11, 7); bx(k, EIS_, (.47, .48, .4), (.02, .28, .9), (.25, 0, 0), ohne=()); lt(k, (.47, 0, .95), PI, T, 'kappe', 1, HAUT2); lt(k, (.47, 0, -.08), 0, OCK, 'hut'); [kiefer(k, (x, 0, z), s) for x, z, s in ((1.55, -.95, 1.05), (1.95, -.35, .9))]; k.cyl(0x8a6440, (1.5, 0, .4), .16, .22, 8); axe(k, (1.52, .18, .42), .4, .3); brt(k, (-1.15, 0, .65), 4, .5, 1.1, 0, HOH, HO); [stange(k, T, (-1.15 + q * .3, .33, .65 - .26), (-1.15 + q * .3, .33, .65 + .26), .02, 4, m='t') for q in ()]; fahne(k, (2.0, 0, 1.1), 1.35); k.mark('spots', (0, 0, 1.25), PI)
def n57_stone_0(k):                                                     # Steinbruch: Felswand, Riesenblock auf Schlitten, Keillöcher
    bod(k, 4.4, 2.9, GND); [k.rock(c, p, d, 13) for c, p, d in ((ST[1], (-1.15, .34, -.8), (1.0, 1.0, .5)), (ST[0], (-.05, .26, -1.0), (.8, .75, .38)), (ST[3], (-1.85, .18, -.2), (.4, .5, .4)))]; fels(k, (.95, 0, -.75), 1.1, .7, .5, 0, 1, .55, .04); fels(k, (.75, .5, -.8), .6, .5, .36, .1, 1, .6, .04); [bx(k, HO, (.6 + q * .25, 0, .55), (.09, .09, 1.15), ohne=()) for q in (1, -1)]; [k.rod(HO2, (.25, .03, z), (.95, .03, z), .04, 6) for z in ()]; fels(k, (.6, .09, .5), .62, .72, .5, 0, 1, .7, .04); [bx(k, ROPE, (.6, .09, z), (.72, .56, .035), ohne=()) for z in (.32, .7)]; [stange(k, ROPE, (.6 + q * .2, .3, .9), (.6 + q * .35, .3, 1.25), .012, 3) for q in (1, -1)]; markise(k, (1.75, 0, .1), .75, .85, .8, 0, 3); [bx(k, ST[i % 4], (1.62 + (i % 2) * .28, .2 * (i // 2), .1), (.25, .19, .3)) for i in range(4)]
    lt(k, (-.35, 0, .2), PI, T, 'kappe', 1, HAUT2); lt(k, (.05, 0, .75), .9, OCK, 'hut'); karren(k, (-1.0, 0, .75), PI / 2, .8, 'stein'); [k.rock(GOLD, p, .09, 9) for p in ((-.6, .06, .15), (-1.5, .06, .3))]; leiter(k, (-.7, 0, .0), (-.75, .95, -.4), 5); fahne(k, (2.05, 0, 1.15), 1.35); k.mark('spots', (.15, 0, 1.3), PI)
def kahn(k, p, ry=0, s=1.):
    """Fischerkahn mit Entenkopf am Bug"""
    with k.at(p, ry, s):
        S = [(-.78, .02, .2), (-.6, .17, .1), (-.2, .23, .04), (.25, .23, .04), (.62, .15, .12), (.86, .02, .28)]; V = []; [V.extend([(-w, .22 + y, z), (-w * .6, -.08 + y * .4, z), (w * .6, -.08 + y * .4, z), (w, .22 + y, z)]) for z, w, y in S]; n = len(S); F = [(j * 4 + i, j * 4 + i + 1, j * 4 + i + 5, j * 4 + i + 4) for j in range(n - 1) for i in range(3)]; k.add(V, F + [f[::-1] for f in F], HO, jit=.06); [k.tube(T, [(q * w, .23 + y, z) for z, w, y in S], .024, 4, 't') for q in (1, -1)]; [bx(k, HOH, (0, .12, z), (.4, .03, .1), ohne=()) for z in (-.3, .15)]
        schlauch(k, HO2, [(0, .4, .84), (0, .62, .92), (0, .7, .86)], [.035, .035, .03], 5, 'v'); k.ball(T, (0, .73, .89), (.055, .055, .07), 0, m='t'); k.cone(OCK, (0, .71, .93), .03, .1, 4, (PI / 2, 0, 0))
def n57_harbor_0(k):                                                    # Hafen von Ura: Speicherhaus, Turm, Kai aus Blöcken, zwei Stege, Kähne
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, FUGE, (0, -.45, -.25), (4.3, .6, 1.0)); steine(k, (0, -.45, .25), 4.3, .6, 0, 2, .55, .04); [bx(k, mix(ST[0], PFL2, k.R()), (-1.95 + i * .43, .15, -.25), (.415, .035, 1.07), ohne=(0,)) for i in range(10)]
    haus(k, (-.85, 0, -1.75), 2.4, 1.15, 1.15, 0, .4, (0,), (-.8, .8), (-.8, 0, .8), (), (0,), teppich_=(.6, 0, .9, .6), luke=(-.7, 0, 0), tw=.46, th=.7); turm(k, (1.4, 0, -1.75), 1.05, 1.95, 0, .7, 2, (.32, .56), (0, 1, 2)); [steg(k, x, .62, .25, 2.1, (HO, HOH), HO2) for x in (-1.35, 1.35)]; kahn(k, (.05, -.1, 1.15), .06, 1.05); kahn(k, (-2.0, -.1, 1.25), -.03, .78)
    with k.at((.55, .185, -.05)): k.beam(HO2, (0, 0, 0), (0, 1.25, 0), .09, .09, 0); k.beam(HO, (0, 1.15, -.3), (0, 1.5, .72), .06, .06, 0); k.rod(ROPE, (0, 1.48, .68), (0, .82, .68), .01, 3); topf(k, (0, .55, .68), 1.2, TON); bx(k, T, (0, .85, 0), (.12, .16, .12), ohne=())
    net(k, (1.6, .185, -.45), .7, .5, .1); [topf(k, (x, .185, z), 1.1, c) for x, z, c in ((-2.0, -.5, TON), (-1.75, -.35, OCK), (-1.95, -.15, TON))]; ballen(k, (-.35, .185, -.45)); sck(k, (-.08, .185, -.5), 1., LEI); lt(k, (-1.35, .22, .9), 0, T, 'kappe', 1, HAUT2); lt(k, (1.35, .22, 1.2), .2, OCK, 'hut'); lt(k, (.15, .185, -.35), .6, LEI, 'frau', 1, HAUT3); mast(k, (2.02, .18, .1), 1.5, .6, .42); mast(k, (-2.02, .18, .1), 1.5, .6, .42); k.mark('spots', (.1, .19, .1), 0)
# ====================================================================== Mauern
def n57_walls_c(k):                                                     # Eckturm: Riesenblöcke, Lehmgeschoss, runde Zinnen
    k.ao = .6; k.aos = .5; fels(k, (0, 0, 0), .7, .7, .62, 0, 2, .4, .035, deck=False); bx(k, PU, (0, .62, 0), (.64, .48, .64), ohne=(0, 1)); bx(k, HO2, (0, .62, 0), (.7, .05, .7), ohne=()); [qd_r(k, DU, r, .323, .78, .09, .16) for r in range(4)]; bx(k, T, (0, 1.1, 0), (.8, .12, .8), ohne=(1,)); flach(k, DA, [(-.4, .4), (.4, .4), (.4, -.4), (-.4, -.4)], 1.22); [zinne(k, (a * .29, 1.22, b * .36), .2, .24, .08) for a in (1, -1) for b in (1, -1)]; [zinne(k, (b * .36, 1.22, 0), .2, .24, .08, PI / 2) for b in (1, -1)]
def qd_r(k, c, r, z, y, w, h):
    with k.at((0, 0, 0), r * PI / 2): qd(k, c, (0, y, z), (w, h))
def n57_walls_a(k):                                                     # Mauerstück: Blocksockel, Lehmwand, Farbband, zwei runde Zinnen
    k.ao = .6; k.aos = .35; bx(k, FUGE, (.375, 0, 0), (.75, .42, .24), ohne=(0, 1, 4, 5)); [steine(k, (.375, 0, e * .12), .75, .42, 0 if e > 0 else PI, 1, .4, .03) for e in (1, -1)]; flach(k, ST[1], [(0, .15), (.75, .15), (.75, -.15), (0, -.15)], .42); bx(k, PU, (.375, .42, 0), (.75, .34, .2), ohne=(0, 1, 4, 5)); bx(k, T, (.375, .76, 0), (.75, .08, .27), ohne=(1, 4, 5)); flach(k, DA, [(0, .135), (.75, .135), (.75, -.135), (0, -.135)], .84); [zinne(k, (x, .84, .06), .2, .2, .1) for x in (.1875, .5625)]
def n57_gates(k):                                                       # Tor: zwei gedrungene Blocktürme, dazwischen Parabelbogen
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for q in (1, -1):
        with k.at((q * 1.95, 0, 0)): bx(k, FUGE, (0, 0, 0), (.54, .42, .24), ohne=(0, 1)); [steine(k, (0, 0, e * .12), .54, .42, 0 if e > 0 else PI, 1, .3, .03) for e in (1, -1)]; flach(k, ST[1], [(-.27, .15), (.27, .15), (.27, -.15), (-.27, -.15)], .42); bx(k, PU, (0, .42, 0), (.54, .34, .2), ohne=(0, 1)); bx(k, T, (0, .76, 0), (.54, .08, .27), ohne=(1,)); flach(k, DA, [(-.27, .135), (.27, .135), (.27, -.135), (-.27, -.135)], .84); zinne(k, (.06 * q, .84, .06), .2, .2, .1)
        turm(k, (q * 1.2, 0, 0), .84, 1.75, 0, .85, 2, None, (0, 2), .98, zs=.29, zb=.17); [schildwand(k, (q * 1.2, 1.56, e * .458), .42, 0 if e > 0 else PI) for e in (1, -1)]
    pbogen(k, 1.3, 1.32, 1.58, 1.52, .42, 12); bx(k, T, (0, 1.52, 0), (1.56, .1, .5), ohne=(1,)); flach(k, DA, [(-.78, .25), (.78, .25), (.78, -.25), (-.78, -.25)], 1.62); [zinne(k, (x, 1.62, e * .2), .19, .19, .08) for x in (-.5, 0, .5) for e in (1, -1)]
    with k.part('door', (0, 0, 0)):
        P = parab(1.24, 1.26, 10, 1.55); n = len(P); k.add([(x, y + .02, .04) for x, y in P] + [(x, y + .02, -.04) for x, y in P], [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)], HO, jit=.02)
        for e in (0, PI):
            with k.at((0, 0, 0), e): [qd(k, HO2, (x, .02, .043), (.014, 1.26 * (1 - (2 * x / 1.24) ** 2) ** .775 - .02)) for x in (-.4, -.2, 0, .2, .4)]; [bx(k, T, (q * u, y, .042), (w_, .24, .014), ohne=(3,)) for q in (1, -1) for y, u, w_ in ((.18, .25, .42), (.54, .2, .32))]; [k.cone(BRZ, (q * u + a * .09, y + .12, .056), .032, .03, 5, (PI / 2, 0, 0)) for q in (1, -1) for y, u in ((.18, .25), (.54, .2)) for a in (1, -1)]
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_57|fhome_57_\d(_[bc])?|uniq_57|n57_\w+)$', n)}
