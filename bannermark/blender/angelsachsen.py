# Volk 58 Angelsachsen, frei nach der Geschichte (England, 7. bis 11. Jahrhundert): lange Methallen aus stehenden Eichenbohlen mit schrägen Außenstützen, goldgelbes Strohdach bis tief herab,
# weit gekreuzte Giebelbalken mit Eber- und Pferdeköpfen, Firstmatte mit Zackenkante; Erdwälle mit Palisade (Burh), Flechtzäune, Bienenkörbe, Webstühle, Themse-Ufer.
# Metallschmuck aus Gold und Granatrot mit Flechtbändern. Stein nur an der Königshalle, am Heilerhaus der Stadt und an der Burg: Rundbögen, Lisenen im Streifenmuster, Langwerk an den Ecken, Rautenhelm.
# Bewusst anders als Volk 14 (dunkle Langhäuser mit Grasdach und Drachenköpfen), 34 (Rundhäuser, Steinmauer), 2 (dunkle Schindeln, Schnee) und 29 (Fachwerk, Ziegel). Zeichen: weißer Drache mit zwei Beinen und
# Flügel, dazu der Eber; keine Runen, keine Räder und Wirbel. Spielerfarbe in Firstmatte, Strohlage, Giebelbalken, Türen, Schilden und Fahnen.
from imm import *
from mathutils import Matrix
from nations import qz, roskopf
from schlank import kiste, stange, schlauch
from kosaken import flecht, ochs
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
STR, STR2, STR3, STRD = 0xe6b84c, 0xdcaa42, 0xeec45e, 0x8f6a2c               # goldgelbes Langstroh
EI, EI2, EI3, EID = 0xbd8f58, 0x966b3f, 0xd6ac74, 0x5a3e26                   # helle Eiche
GRA, GRA2, GO, GO2, CR = 0xa62238, 0x7a1828, 0xe2ab38, 0xf4cf6c, 0xf7f1e0     # Granat, Gold, Kreideweiß
ERD, WAL, WAL2, GND, WEG = 0x9c7c50, 0x7ea04a, 0x92b257, 0x9db35c, 0xc9ab78   # Erdwall, Rasen
STE, STE2, STE3, LIS = 0xd4c8a8, 0xb5a785, 0xe4dabd, 0xf6efdc                # Kalkstein, Lisenen
LEHM, DU, EIS, BLA, GRU = 0xeedcb4, 0x2c211a, 0x6a6f76, 0x3f6488, 0x5f8a42
HAUT, HAUT2, HAUT3, HAUT4 = 0xe6b48a, 0xc48c62, 0xf0c8a4, 0x8e5e3e
RO = (0x8a5a36, 0xcfc4b0, 0x4a342a, 0xc8985c, 0x6e5a4c)                      # Ponys
def fl(k, c, P, m=None): k.add(P, [tuple(range(len(P)))], c, m or mt(c), jit=.03)      # eine Seite, gegen den Uhrzeigersinn
def two_(k, c, P): n = tuple(range(len(P))); k.add(P, [n, n[::-1]], c, mt(c), jit=.03)
# ---------- Zeichen (flach, Blick +z) ----------
DRA = [(1.02, .5), (.74, .68), (.5, .92), (.5, .6), (.32, .3), (.14, .2), (.2, 1.02), (-.1, .64), (-.42, .94), (-.4, .5), (-.74, .6), (-.36, .02), (-.7, -.08), (-.86, .26), (-1.1, -.1), (-.86, -.3), (-.32, -.34), (-.26, -.5), (-.36, -.88), (-.06, -.88), (.02, -.42), (.3, -.36), (.46, -.64), (.62, -.52), (.5, -.1), (.6, .28), (.78, .38)]
EBR = [(-.72, .02), (-.62, .34), (-.4, .46), (-.3, .62), (-.18, .48), (-.06, .68), (.06, .5), (.2, .66), (.3, .44), (.54, .36), (.6, .5), (.68, .3), (.98, .02), (.94, -.1), (.66, -.14), (.5, -.22), (.5, -.56), (.36, -.56), (.28, -.24), (-.28, -.2), (-.34, -.56), (-.5, -.56), (-.54, -.2)]
def drache(k, p, s=.2, c=CR, ry=0, d=1):
    with k.at(p, ry): P = [(x * s * d, y * s, 0) for x, y in DRA]; fl(k, c, P if d > 0 else P[::-1]); qd(k, GRA, (.7 * s * d, .56 * s, .004), (s * .07, s * .07))
def eber58(k, p, s=.2, c=CR, ry=0, d=1):
    with k.at(p, ry): P = [(x * s * d, y * s, 0) for x, y in EBR]; fl(k, c, P[::-1] if d > 0 else P)
def flechtband(k, p, w, h=.07, ry=0, n=None, grund=GRA, c=GO2):
    """Flechtband: zwei gekreuzte Goldbänder auf Granatrot, p = Mitte"""
    with k.at(p, ry):
        n = n or max(2, round(w / h / 1.7)); qd(k, GO, (0, -h * .62, 0), (w, h * 1.24)); qd(k, grund, (0, -h * .44, .003), (w * .985, h * .88)); u = w / n; t = h * .13
        for i in range(n):
            a, b = -w / 2 + i * u + u * .04, -w / 2 + (i + 1) * u - u * .04
            for s, z in ((1, .006), (-1, .0075)): y = h * .3 * (s if i % 2 == 0 else -s); fl(k, c if s > 0 else CR, [(a, -y - t, z), (b, y - t, z), (b, y + t, z), (a, -y + t, z)])
def rundschild(k, p, r=.17, ry=0, c=T, c2=CR, rx=0, n=12):
    """Runder Holzschild: Viertel in zwei Farben, Goldrand, Eisenbuckel"""
    with k.at(p, ry, 1, rx):
        A = [(math.cos(i / n * TAU) * r, math.sin(i / n * TAU) * r) for i in range(n)]; q = n // 4
        for j in range(4): f = c if j % 2 == 0 else c2; fl(k, f, [(0, 0, .03)] + [(*A[(j * q + i) % n], .018) for i in range(q + 1)])
        k.add([(x * e, y * e, z) for e, z in ((1.0, .02), (1.1, 0)) for x, y in A], [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], GO, jit=.03); k.cone(EIS, (0, 0, .024), r * .3, r * .3, 6, (PI / 2, 0, 0))
KOPF = {'eber': [(-.22, 0), (.26, 0), (.36, .16), (.96, .1), (1.06, .2), (1.02, .42), (.64, .52), (.5, .64), (.42, .9), (.28, .7), (.1, .84), (-.02, .64), (-.2, .7), (-.24, .36)],
        'ross': [(-.1, 0), (.3, 0), (.36, .34), (.7, .22), (.88, .26), (.9, .44), (.62, .72), (.44, .84), (.36, 1.08), (.24, .86), (.04, .7), (-.08, .4)]}
def tierkopf(k, p, s, e=1, c=EI3, art='eber', d=.05, r=0.):
    """Geschnitzter Tierkopf als Brett (beide Seiten), Blick nach e·x"""
    with k.at(p, 0, 1, 0, r):
        art == 'eber' and two_(k, CR, [(e * .7 * s, .3 * s, d * .5 + .006), (e * .9 * s, .3 * s, d * .5 + .006), (e * .84 * s, .62 * s, d * .5 + .006)]); art == 'eber' and two_(k, CR, [(e * .7 * s, .3 * s, -d * .5 - .006), (e * .9 * s, .3 * s, -d * .5 - .006), (e * .84 * s, .62 * s, -d * .5 - .006)])
        P = [(x * s * e, y * s) for x, y in KOPF[art]]; P = P if e < 0 else P[::-1]; n = len(P); P = P[::-1]; V = [(x, y, d / 2) for x, y in P] + [(x, y, -d / 2) for x, y in P]; k.add(V, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))], c, mt(c), jit=.03); k.add(V, [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], tint(c, .8), mt(c), jit=.03)
        for z in (1, -1): qd(k, GRA, (.44 * s * e, .5 * s, d / 2 + .004), (s * .12, s * .12)) if z > 0 else fl(k, GRA, [(.44 * s * e + a * s * .06, .5 * s + b * s * .12, -d / 2 - .004) for a, b in ((-1, 1), (1, 1), (1, 0), (-1, 0))])
# ---------- Dach und Haus ----------
def stroh(k, B, L, h, dh, ov=.26, oz=.2, n=4, band=(), first=T, brett=T, kopf='eber', ks=.24, dick=.11, bauch=.06, seg=None, raut=True):
    """Tief gezogenes Strohdach, First entlang z; Lagen mit zottiger Kante, eine Lage (band) und die Firstmatte mit Zacken in Spielerfarbe, gekreuzte Giebelbalken mit Tierköpfen"""
    Z = L / 2 + oz; sl = dh / (B / 2); X = B / 2 + ov; Y0 = h - sl * ov; H = h + dh; m = seg or max(3, round(2 * Z / .62)); q = math.hypot(X, H - Y0); ux, uy = (H - Y0) / q, X / q
    def pt(t, o): b = math.sin(min(1, t) * PI) * bauch; return X * (1 - t) + ux * (o + b), Y0 + (H - Y0) * t + uy * (o + b)
    for s in (1, -1):
        def F(c, Q, mm=None): fl(k, c, [(s * x, y, z) for x, y, z in (Q if s > 0 else Q[::-1])], mm)
        for j in range(n):
            t0, t1 = j / n - (.035 if j else 0), (j + 1) / n; f = T if j in band else None; oa, ob = dick * (1.12 if j == 0 else .98), dick * .56
            Zs = [-Z + 2 * Z * i / m for i in range(m + 1)]; J = [k.R(-.016, .016) for _ in Zs]
            for i in range(m):
                za, zb = Zs[i], Zs[i + 1]; g = f or (STR, STR2, STR3)[(i * 2 + j + (k.R() < .4)) % 3]; (xa, ya), (xb, yb), (xc, yc), (xd, yd) = pt(t0 + J[i], oa), pt(t0 + J[i + 1], oa), pt(t1, ob), pt(t1, ob); F(g, [(xa, ya, za), (xc, yc, za), (xd, yd, zb), (xb, yb, zb)])
                (x0, y0), (x1, y1) = pt(t0 + J[i], 0), pt(t0 + J[i + 1], 0); F(tint(g, .68), [(x0, y0, za), (xa, ya, za), (xb, yb, zb), (x1, y1, zb)], mt(g))
            (xa, ya), (xc, yc), (x0, y0), (x1, y1) = pt(t0, oa), pt(t1, ob), pt(t0, 0), pt(t1, 0); ze = Z + .0025 * (j % 2); F(STR2, [(x0, y0, ze), (xa, ya, ze), (xc, yc, ze), (x1, y1, ze)]); F(STR2, [(x1, y1, -ze), (xc, yc, -ze), (xa, ya, -ze), (x0, y0, -ze)])
        F(STRD, [(X, Y0, -Z), (X, Y0, Z), (0, H, Z), (0, H, -Z)])
        # Firstmatte: dicke Lage mit Zackenkante
        o = dick * .98; tm = 1 - .17 * (1 if n > 2 else 1.3); (xa, ya), (xb, yb), (xt, yt) = pt(tm, o), pt(tm - .075, o), pt(1, o); top = H + o * 1.25; mz = max(3, round(2 * Z / .24)); W = 2 * Z + .04; f = first or STR3
        F(f, [(xa, ya, -W / 2), (0, top, -W / 2), (0, top, W / 2), (xa, ya, W / 2)])
        for i in range(mz): z0 = -W / 2 + W * i / mz; z1 = z0 + W / mz; F(f, [(xa, ya, z0), (xa, ya, z1), (xb, yb, (z0 + z1) / 2)])
        F(tint(f, .7), [(xa, ya, W / 2), (0, top, W / 2), (0, H, W / 2), pt(tm, .02) + (W / 2,)], mt(f)); F(tint(f, .7), [pt(tm, .02) + (-W / 2,), (0, H, -W / 2), (0, top, -W / 2), (xa, ya, -W / 2)], mt(f))
        if raut:                                                             # Haselruten, über Kreuz gesteckt
            (xp, yp), (xq, yq) = pt(tm + .015, o + .006), pt(.985, o + .006); r = max(2, mz // 2)
            for i in range(r):
                z0, z1 = -W / 2 + W * i / r, -W / 2 + W * (i + 1) / r
                for a, b in ((z0, z1), (z1, z0)): F(CR if first else EI2, [(xp, yp, a - .016), (xq, yq, b - .016), (xq, yq, b + .016), (xp, yp, a + .016)])
    stange(k, EI2, (0, top - .005, -W / 2 - .03), (0, top - .005, W / 2 + .03), .034, 5, anfang=True, ende=True)
    if brett:
        a = math.atan2(H - Y0, X); lg = q + .06; wv = max(.09, min(.13, B * .085))
        for e in (1, -1):
            for s in (1, -1):
                z = e * (Z + .03 + (.022 if s > 0 else -.016)); ca, sa = math.cos(a), math.sin(a); ex = min(.42, B * .3); g = lambda t, o: (s * (X + .02 - t * ca + o * sa), Y0 - .02 + t * sa + o * ca); A, B_, C, D = g(0, -.03), g(lg + ex, -.03), g(lg + ex, wv), g(0, wv)
                V = [(x, y, z + d) for d in (.02, -.02) for x, y in (A, B_, C, D)]; Fc = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7)]; k.add(V, Fc if s > 0 else [f[::-1] for f in Fc], brett, mt(brett), jit=.02)
                nz = max(3, round(lg / .2))
                for i in range(nz):                                          # goldene Kerben auf dem Balken, außen
                    t = lg * (i + .5) / nz; P = [g(t - .045, wv * .36), g(t, wv * .08), g(t + .045, wv * .36), g(t, wv * .68)]; zz = z + e * .0245; P = [(x, y, zz) for x, y in P]; fl(k, GO2 if i % 2 else CR, P if (e > 0) != (s > 0) else P[::-1])
                if kopf: x, y = g(lg + ex - .02, wv * .35); tierkopf(k, (x, y, z), ks, -s, EI3, kopf, .055, s * -.05)
def fenst(k, p, w=.17, h=.22, ry=0, laden=T):
    """Kleines Rundbogenfenster mit hellem Rahmen, ein Klappladen"""
    with k.at(p, ry):
        g = lambda r, y0, z: [(-r, 0 if z > .006 else -.03, z), (r, 0 if z > .006 else -.03, z)] + [(math.cos(i / 4 * PI) * r, y0 + math.sin(i / 4 * PI) * r, z) for i in range(5)]; fl(k, EI3, g(w / 2 + .032, h - w / 2, .006)); fl(k, DU, g(w / 2, h - w / 2, .012)); qd(k, EI3, (0, 0, .016), (.018, h - .02))
        if laden: bx(k, laden, (w / 2 + .085, -.01, .012), (w * .62, h, .018), ohne=(0, 3)); qd(k, GO2, (w / 2 + .085, h * .42, .024), (w * .6, .02))
def tuer58(k, p, w=.34, h=.6, ry=0, c=T, stufe=True, reich=False):
    """Bohlentür mit geschwungenen Eisenbändern im dicken Rahmen; reich = Flechtband am Sturz"""
    with k.at(p, ry):
        [bx(k, EI2, (q * (w / 2 + .045), 0, 0), (.08, h + .05, .07), ohne=(0, 3)) for q in (1, -1)]; bx(k, EI2, (0, h + .02, .005), (w + .28, .09, .09), ohne=(3,)); bx(k, c, (0, 0, -.005), (w, h + .03, .03), ohne=(0, 3)); [qd(k, tint(c, .72), (x * w, 0, .012), (.012, h + .02)) for x in (-.17, .17)] if c != T else None
        for y in (.17, .72): qd(k, GO, (0, h * y, .016), (w * .92, .035)); [fl(k, GO, [(e * w * .2, h * y + .03, .016), (e * w * .2 + e * .02, h * y + .03, .016), (e * w * .4, h * y + .1, .016)][::e]) for e in (1, -1)]
        k.ball(GO2, (w * .32, h * .5, .03), .02, 0); reich and flechtband(k, (0, h + .065, .052), w + .24, .06); stufe and bx(k, STE2, (0, 0, .1), (w + .2, .045, .18))
def bohlen(k, p, L, h, ry=0, c=(EI, EI3, EI, EI2), st=.17):
    """Wand aus stehenden Bohlen, Blick +z, p = Mitte unten"""
    with k.at(p, ry):
        m = max(2, round(L / st)); u = L / m
        for i in range(m): x = -L / 2 + i * u; z = .012 * (i % 2); fl(k, c[(i * 3 + (i // 3)) % len(c)], [(x, 0, z), (x + u, 0, z), (x + u, h, z), (x, h, z)])
def giebel(k, B, h, dh, z, e, c=(EI3, EI), schmuck='band', w=.16):
    """Bohlengiebel über der Traufe"""
    m = max(4, round(B / w)); m += m % 2; H = lambda x: h + dh * (1 - abs(x) / (B / 2))
    for i in range(m):
        a, b = -B / 2 + B * i / m, -B / 2 + B * (i + 1) / m; P = [(a, h, z), (b, h, z), (b, H(b), z), (a, H(a), z)]; P = [p for j, p in enumerate(P) if not (j == 2 and H(b) - h < 1e-4) and not (j == 3 and H(a) - h < 1e-4)]; fl(k, c[i % 2], P if e > 0 else P[::-1])
    ry = 0 if e > 0 else PI; bx(k, EI2, (0, h - .044, z + e * .02), (B + .02, .084, .068), ohne=()); flechtband(k, (0, h, z + e * .058), B * .94, .062, ry)
    if schmuck == 'schild': rundschild(k, (0, h + dh * .36, z + e * .012), min(.2, dh * .2), ry)
    elif schmuck == 'eber': eber58(k, (0, h + dh * .27, z + e * .012), min(.27, dh * .26), GO2, ry)
    elif schmuck == 'drache': drache(k, (0, h + dh * .36, z + e * .012), min(.26, dh * .27), CR, ry)
    elif schmuck == 'luke': k.st.append(k.st[-1] @ Matrix.Translation((0, h + dh * .22, z + e * .004)) @ Matrix.Rotation(ry, 4, 'Y')); fenst(k, (0, 0, 0), .14, .2, 0, None); k.st.pop()
def haus(k, p, B=1.2, L=2.0, h=.8, dh=.95, ry=0, n=4, band=(), vorn='schild', hinten='luke', tv=None, th=None, fv=(), fh=(), fr=(), fl_=(), pr=(), pl=(), stuetz=True, rauch=None, kopf='eber', ks=None, ov=.26, oz=.2, reich=False, tc=T, wand='eiche', dach=True, first=T, seg=None):
    """Langhaus aus stehenden Bohlen, First entlang z, Giebel nach +z. tv/th = Tür vorn/hinten (x), fv/fh = Fenster dort, fr/fl_ = Fenster rechts/links (z), pr/pl = Laube mit eigenem kleinen Dach (z), stuetz = schräge Außenstützen"""
    with k.at(p, ry):
        bx(k, STE2, (0, 0, 0), (B + .08, .09, L + .08)); C = (EI, EI3, EI, EI2) if wand == 'eiche' else (LEHM, tint(LEHM, .95))
        for e in (1, -1): bohlen(k, (0, .09, e * L / 2), B, h - .09, 0 if e > 0 else PI, C); bohlen(k, (e * B / 2, .09, 0), L, h - .09, e * PI / 2, C)
        [stange(k, EI2, (a * B / 2, 0, b * L / 2), (a * B / 2, h, b * L / 2), .055, 6) for a in (1, -1) for b in (1, -1)]
        giebel(k, B, h, dh, L / 2, 1, C[:2] if wand != 'eiche' else (EI3, EI), vorn); giebel(k, B, h, dh, -L / 2, -1, C[:2] if wand != 'eiche' else (EI3, EI), hinten)
        if dach: stroh(k, B, L, h, dh, ov, oz, n, band, first, T, kopf, ks or min(.27, .12 + B * .1), seg=seg)
        if tv is not None: tuer58(k, (tv, 0, L / 2 + .02), .34 if B > 1 else .29, .56 if h > .7 else h * .78, 0, tc, reich=reich)
        if th is not None: tuer58(k, (th, 0, -L / 2 - .02), .3, .54 if h > .7 else h * .78, PI, tc)
        [fenst(k, (x, .3, L / 2 + .012)) for x in fv]; [fenst(k, (x, .3, -L / 2 - .012), ry=PI) for x in fh]
        for s, ff, pp in ((1, fr, pr), (-1, fl_, pl)):
            [fenst(k, (s * (B / 2 + .012), .27, z), .16, .2, s * PI / 2) for z in ff]; [laube(k, (s * (B / 2 + .2), 0, z), s * PI / 2, min(h, .82)) for z in pp]
            if stuetz:                                                       # schräge Außenstützen unter der Traufe
                m = max(2, round(L / .62)); [stange(k, EI2, (s * (B / 2 + ov + .02), 0, z), (s * (B / 2 + .02), h * .82, z), .034, 5) for i in range(m + 1) for z in (-L / 2 + .08 + i * (L - .16) / m,) if not any(abs(z - a) < .36 for a in pp) and not any(abs(z - a) < .17 for a in ff)]
        if rauch is not None: ulenloch(k, (0, h + dh + .06, rauch))
def laube(k, p, ry=0, h=.8, B=.62, T_=.5, tc=T):
    """Türlaube an der Langseite: zwei Pfosten, eigenes kleines Strohdach mit gekreuzten Balken"""
    with k.at(p, ry):
        [bx(k, EI2, (q * B / 2, 0, T_ / 2 - .04), (.08, h, .08)) for q in (1, -1)]; tuer58(k, (0, 0, -.18), .32, .54, 0, tc, False); stroh(k, B, T_ + .22, h, B * .72, .12, .06, 2, (0,), T, T, None, dick=.08, bauch=.02, raut=False); fl(k, EI3, [(-B / 2, h, T_ / 2 + .1), (B / 2, h, T_ / 2 + .1), (0, h + B * .72, T_ / 2 + .1)]); flechtband(k, (0, h + .02, T_ / 2 + .108), B * .92, .05); bx(k, STE2, (0, 0, .04), (B + .1, .05, T_))
def ulenloch(k, p, s=1.):
    """Rauchaufsatz am First: kleine offene Haube"""
    x, y, z = p
    with k.at(p, 0, s): [bx(k, EI2, (q * .1, -.06, 0), (.04, .24, .2)) for q in (1, -1)]; bx(k, DU, (0, -.04, 0), (.17, .14, .16)); [fl(k, STR3, P[::e]) for e in (1, -1) for P in ([(e * .2, .14, -.17), (0, .3, -.17), (0, .3, .17), (e * .2, .14, .17)],)]; [fl(k, STRD, P[::-e]) for e in (1, -1) for P in ([(e * .2, .14, -.17), (0, .3, -.17), (0, .3, .17), (e * .2, .14, .17)],)]; [fl(k, STR2, [(-.2, .14, a * .16), (.2, .14, a * .16), (0, .3, a * .16)][::a]) for a in (1, -1)]
    k.mark('smoke', (x, y + .34 * s, z))
# ---------- Wall und Palisade ----------
def pfahl(k, c, x, z, h, w=.13, y=0.):
    """Palisadenpfahl entlang x: vorn kantig, oben spitz"""
    a = w * .49; V = [(x - a, y, z), (x, y, z + a * .8), (x + a, y, z), (x, y, z - a * .8)]; V += [(p, y + h, r) for p, _, r in V] + [(x, y + h + w * 1.1, z)]; k.add(V, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 8), (5, 6, 8), (6, 7, 8), (7, 4, 8)], c, jit=.06)
def palisade(k, a, b, h=.6, y=0., st=.15, bund=T, innen=True, luecke=None):
    """Spitze Pfähle von a nach b (x, z), außen (links der Laufrichtung) ein Bund in Spielerfarbe"""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); m = max(2, round(L / st)); ry = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), ry):
        for i in range(m): x = (i + .5) / m * L - L / 2; pfahl(k, (EI, EI3, EI2)[(i * 2 + i // 4) % 3], x, 0, h * (1 + .07 * ((i * 3) % 4 - 1.5) / 1.5), L / m)
        for e in (1, -1): bx(k, (bund if e < 0 else EI2) or EI2, (0, h * .62, e * L / m * .4), (L, .075, .03), ohne=()); 
        bx(k, EI2, (0, h * .16, -L / m * .4), (L, .05, .028), ohne=())
def wall(k, a, b, h=.42, w=.5, wo=.24, steg_=False, c=(WAL, WAL2), grab=False):
    """Rasenbedeckter Erdwall von a nach b (x, z), Enden geschlossen"""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); ry = -math.atan2(b[1] - a[1], b[0] - a[0]); m = max(2, round(L / .6))
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry):
        X = [-L / 2 + L * i / m for i in range(m + 1)]
        for i in range(m):
            x0, x1 = X[i], X[i + 1]; g = c[i % 2]; [fl(k, tint(g, 1 if e > 0 else .95), [(x0, 0, e * w / 2), (x1, 0, e * w / 2), (x1, h, e * wo / 2), (x0, h, e * wo / 2)][::e]) for e in (1, -1)]; fl(k, WEG if steg_ else tint(g, 1.08), [(x0, h, wo / 2), (x1, h, wo / 2), (x1, h, -wo / 2), (x0, h, -wo / 2)])
        [fl(k, ERD, [(e * L / 2, 0, w / 2), (e * L / 2, 0, -w / 2), (e * L / 2, h, -wo / 2), (e * L / 2, h, wo / 2)][::e]) for e in (1, -1)]
def turmholz(k, p, w=.8, h=1.3, dh=.95, ry=0, offen=.5, tuer_=True, first=T, unten=True):
    """Wachturm: Bohlenbau mit schrägen Eckstützen, offene Wehrplatte, steiles Strohdach mit gekreuzten Balken"""
    with k.at(p, ry):
        for r in (0, PI / 2, PI, -PI / 2):
            with k.at((0, 0, 0), r): bohlen(k, (0, 0, w / 2), w, h); bx(k, EI2, (0, h * .5, w / 2 + .012), (w, .07, .03), ohne=()); fenst(k, (0, h * .62, w / 2 + .012), .13, .2, 0, None)
        [k.beam(EI2, (a * (w / 2 + .14), 0, b * (w / 2 + .14)), (a * w / 2, h, b * w / 2), .09, .09, 0) for a in (1, -1) for b in (1, -1)]; tuer_ and tuer58(k, (0, 0, w / 2 + .02), .28, .48)
        W = w + .26; bx(k, EI2, (0, h, 0), (W, .07, W), ohne=())
        for r in (0, PI / 2, PI, -PI / 2):
            with k.at((0, 0, 0), r): bx(k, EI, (0, h + .07, W / 2 - .03), (W - .07, .2, .035), ohne=(0,)); [rundschild(k, (x, h + .17, W / 2 - .008), .085, 0, T, (CR, GO)[i % 2], n=8) for i, x in enumerate((-W * .28, 0, W * .28))]
        [stange(k, EI2, (a * (W / 2 - .06), h, b * (W / 2 - .06)), (a * (W / 2 - .06), h + offen + .1, b * (W / 2 - .06)), .04, 5) for a in (1, -1) for b in (1, -1)]; o = h + offen + .08; [fl(k, EI3, [(-W / 2 + .06, o, e * (W / 2 - .06)), (W / 2 - .06, o, e * (W / 2 - .06)), (0, o + dh * .92, e * (W / 2 - .06))][::e]) for e in (1, -1)]; stroh(k, W - .12, W - .12, o, dh, .16, .13, 3, (), first, T, 'eber', .2, dick=.09, bauch=.03)
# ---------- Stein (Königshalle, Heilerhaus, Burg) ----------
def bogenf(k, p, w=.2, h=.36, ry=0, doppel=False, c=DU, rand=LIS):
    """Rundbogenfenster im Steinrahmen; doppel = zwei Bögen mit gebauchter Säule"""
    with k.at(p, ry):
        g = lambda x, r, y0, z: [(x - r, 0, z), (x + r, 0, z)] + [(x + math.cos(i / 6 * PI) * r, y0 + math.sin(i / 6 * PI) * r, z) for i in range(7)]
        for x in ((-w * .56, w * .56) if doppel else (0,)): fl(k, rand, g(x, w / 2 + .045, h - w / 2, .006 + .002 * (x > 0))); fl(k, c, g(x, w / 2, h - w / 2, .012))
        bx(k, rand, (0, -.05, .015), (w * (2.5 if doppel else 1.5), .05, .05), ohne=(3,)); doppel and lat(k, [(.02, 0), (.034, h * .32), (.02, h * .64)], GO, 6, (0, 0, .03), cap=False)
def stein(k, p, w, h, d, ry=0, lis=5, lisd=3, drei=True, c=STE, traufe=True):
    """Steinbau mit Lisenen (helle Streifen), Dreiecksblenden und Langwerk an den Ecken"""
    with k.at(p, ry):
        bx(k, STE2, (0, 0, 0), (w + .12, .16, d + .12)); bx(k, c, (0, .16, 0), (w, h - .16, d))
        for r, W, D, m in ((0, w, d, lis), (PI, w, d, lis), (PI / 2, d, w, lisd), (-PI / 2, d, w, lisd)):
            with k.at((0, 0, 0), r):
                u = W / m; z = D / 2 + .006
                for i in range(1, m): qd(k, LIS, (-W / 2 + i * u, .16, z), (.05, h - .2))
                if drei: 
                    for i in range(m): x = -W / 2 + (i + .5) * u; y0, y1 = h - .1 - min(.2, u * .5), h - .1; [fl(k, LIS, [(x + e * (u / 2 - .02), y0, z + .001), (x + e * (u / 2 + .02), y0, z + .001), (x + e * .02, y1, z + .001), (x - e * .02, y1, z + .001)][::e]) for e in (1, -1)]
                j = max(3, round((h - .16) / .16)); v = (h - .16) / j
                for i in range(j): b = .17 if i % 2 else .09; [qd(k, STE3 if i % 2 else LIS, (e * (W / 2 - b / 2), .16 + i * v, z + .003), (b, v * .92)) for e in (1, -1)]
        traufe and bx(k, LIS, (0, h, 0), (w + .1, .07, d + .1), ohne=())
def rautenhelm(k, p, w, g, H, c=T, wand=STE, grat=GO, ov=.05):
    """Turmhelm aus vier Rauten über vier Giebeln (wie in Sompting), Schindeln in Spielerfarbe"""
    with k.at(p):
        a = w / 2; b = a + ov
        for r in (0, PI / 2, PI, -PI / 2):
            with k.at((0, 0, 0), r):
                fl(k, wand, [(-a, 0, a), (a, 0, a), (0, g, a)]); C, G1, G2, S = (b, -.04, b), (0, g + .03, b), (b, g + .03, 0), (0, H, 0); M = tuple((G1[i] + G2[i]) / 2 for i in range(3)); fl(k, c, [C, G2, G1]); 
                N = 3; L = lambda P, Q, t: tuple(P[i] + (Q[i] - P[i]) * t for i in range(3)); [fl(k, tint(c, (1, .84, 1.)[i]), [L(G1, S, i / N), L(G2, S, i / N)] + ([L(G2, S, (i + 1) / N), L(G1, S, (i + 1) / N)] if i < N - 1 else [S]), mt(c)) for i in range(N)]
                k.beam(LIS, (0, g + .04, b), (0, H, 0), .04, .04, 0); [k.beam(LIS, (e * b, -.04, b), (0, g + .04, b), .035, .035, 0) for e in (1, -1)]; bogenf(k, (0, g * .14, a), w * .13, g * .42)
        k.rod(EI2, (0, H - .05, 0), (0, H + .18, 0), .02, 4); k.ball(grat, (0, H + .2, 0), .055, 0)
def steinturm(k, p, w=.9, h=2.2, g=.6, H=1.5, dach=T, tuer_=False, stufen=2, seiten=(0, 1, 2, 3)):
    """Vierkantiger Steinturm im Streifenmuster, oben Doppelfenster, Rautenhelm"""
    with k.at(p):
        y = 0
        for i in range(stufen):
            hh = h / stufen; ww = w * (1 - .05 * i)
            with k.at((0, y, 0)): stein(k, (0, 0, 0), ww, hh, ww, 0, 3, 3, drei=i == stufen - 1)
            y += hh
        ww = w * (1 - .05 * (stufen - 1))
        for r in seiten:
            with k.at((0, 0, 0), r * PI / 2): bogenf(k, (0, h - h / stufen + h / stufen * .4, ww / 2 + .012), ww * .17, h / stufen * .36, 0, True); bogenf(k, (0, h / stufen * .5, w / 2 + .012), w * .15, h / stufen * .3) if not (tuer_ and r == 0) else None
        tuer_ and steintor(k, (0, 0, w / 2), w * .38, .6); rautenhelm(k, (0, h + .07, 0), ww + .02, g, H, dach)
def steintor(k, p, w=.4, h=.66, ry=0, c=T):
    """Rundbogentür in Stein"""
    with k.at(p, ry): g = lambda r, y0, z: [(-r, 0, z), (r, 0, z)] + [(math.cos(i / 6 * PI) * r, y0 + math.sin(i / 6 * PI) * r, z) for i in range(7)]; fl(k, LIS, g(w / 2 + .09, h - w / 2, .014)); fl(k, GRA, g(w / 2 + .04, h - w / 2, .018)); fl(k, c, g(w / 2, h - w / 2, .024)); [qd(k, GO, (0, h * y, .03), (w * .86, .035)) for y in (.2, .6)]; k.ball(GO2, (w * .28, h * .42, .04), .022, 0); bx(k, STE2, (0, 0, .1), (w + .3, .05, .2))
# ---------- Beiwerk ----------
def bannert(k, p, w, h, d=1, zeichen='drache', r=0):
    """Fahnentuch mit Schwalbenschwanz, von beiden Seiten; p = oben an der Stange, d = Wehrichtung"""
    x, y, z = p; f = lambda t: math.sin(t * 4.4) * .035 * t; m = 4
    for i in range(m):
        a, b = i / m, (i + 1) / m; two_(k, tint(T, (1, .92, 1, .9)[i]) if 0 else T, [(x + d * w * a, y - h, z + f(a)), (x + d * w * b, y - h, z + f(b)), (x + d * w * b, y, z + f(b)), (x + d * w * a, y, z + f(a))])
    [two_(k, T, [(x + d * w, y - h * (.5 + e * .5), z + f(1)), (x + d * w * 1.22, y - h * (.5 + e * .42), z), (x + d * w, y - h * .5, z + f(1))]) for e in (1, -1)]
    s = min(h * .44, w * .42); g = drache if zeichen == 'drache' else eber58
    g(k, (x + d * w * .5, y - h * .5, z + .042), s, CR, 0, d); g(k, (x + d * w * .5, y - h * .5, z - .042), s, CR, PI, -d)
def fahne58(k, p, h=1.6, w=.56, hh=.42, zeichen='drache', d=None):
    """Mast mit Drachenfahne; am rechten Rand weht sie nach innen"""
    x, y, z = p; d = d or (-1 if x > .9 else 1); k.rod(EI2, p, (x, y + h, z), .026, 5); k.cone(GO2, (x, y + h - .02, z), .045, .16, 4); bannert(k, (x + d * .02, y + h - .06, z), w, hh, d, zeichen)
def eberpfahl(k, p, h=1.1, ry=0, s=1.):
    """Geschnitzter Pfahl mit goldenem Eber"""
    with k.at(p, ry, s):
        bx(k, EI2, (0, 0, 0), (.15, h, .15)); [bx(k, c, (0, y, 0), (.17, .07, .17), ohne=()) for y, c in ((h * .3, T), (h * .55, GRA), (h * .8, T))]; bx(k, EI2, (0, h, 0), (.3, .045, .14), ohne=()); P = [(x * .24, h + .175 + y * .24) for x, y in EBR][::-1]; n = len(P); V = [(x, y, .03) for x, y in P] + [(x, y, -.03) for x, y in P]; k.add(V, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))], GO, jit=.03); k.add(V, [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], tint(GO, .8), jit=.03)
def bienenk(k, p, n=3, ry=0):
    """Bank mit geflochtenen Bienenkörben"""
    with k.at(p, ry): L = n * .3; bx(k, EI2, (0, .16, 0), (L + .06, .04, .28), ohne=()); [bx(k, EI2, (q * (L / 2 - .06), 0, 0), (.06, .16, .22)) for q in (1, -1)]; [(lat(k, [(.12, 0), (.135, .08), (.115, .17), (.06, .24), (0, .26)], [STR2, STR3, STR, STR2], 8, ((i - (n - 1) / 2) * .3, .2, 0)), qd(k, DU, ((i - (n - 1) / 2) * .3, .22, .132), (.045, .035))) for i in range(n)]
def schwein58(k, p, ry=0, s=1., c=0xd99a80):
    with k.at(p, ry, s): [k.rod(tint(c, .85), (x, 0, z), (x, .12, z), .026, 4) for x in (.055, -.055) for z in (.1, -.11)]; k.blob(c, (0, .18, 0), (.105, .1, .2), 0, .03); k.rod(c, (0, .19, .16), (0, .15, .29), .065, 6, .55); [k.cone(tint(c, .8), (q * .045, .235, .17), .025, .07, 3, (.6, 0, 0)) for q in (1, -1)]; two_(k, 0x5a4034, [(0, .27, -.12), (0, .27, .1), (0, .315, .06), (0, .315, -.08)])
def schaf58(k, p, ry=0, s=1.):
    with k.at(p, ry, s): [k.rod(0x4a3a30, (x, 0, z), (x, .14, z), .02, 4) for x in (.05, -.05) for z in (.09, -.09)]; k.blob(0xf2ead8, (0, .2, 0), (.105, .095, .16), 0, .1); k.rod(0x4a3a30, (0, .26, .14), (0, .2, .25), .045, 5, .6)
def gans58(k, p, ry=0, s=1.):
    with k.at(p, ry, s): k.blob(CR, (0, .1, 0), (.055, .055, .1), 0, .02); k.rod(CR, (0, .12, .07), (0, .24, .1), .02, 4, .8); k.ball(CR, (0, .25, .105), .03, 0); k.cone(0xe88a2c, (0, .245, .12), .016, .055, 4, (PI / 2, 0, 0)); k.rod(0xe88a2c, (0, 0, 0), (0, .06, 0), .016, 3)
def webstuhl(k, p, ry=0, s=1.):
    """Gewichtswebstuhl mit halb fertigem Tuch in Spielerfarbe"""
    with k.at(p, ry, s):
        [k.beam(EI2, (q * .3, 0, .1), (q * .3, .82, -.08), .05, .05, 0) for q in (1, -1)]; k.rod(EI, (-.36, .78, -.06), (.36, .78, -.06), .032, 6); f = lambda y: .1 - .22 * y + .03; two_(k, T, [(-.25, .42, f(.42)), (.25, .42, f(.42)), (.25, .76, f(.76)), (-.25, .76, f(.76))]); two_(k, GO2, [(-.25, .5, f(.5) + .004), (.25, .5, f(.5) + .004), (.25, .54, f(.54) + .004), (-.25, .54, f(.54) + .004)]); two_(k, 0xe8dcc0, [(-.24, .14, .11), (.24, .14, .11), (.25, .42, f(.42)), (-.25, .42, f(.42))]); [k.ball(LEHM, (x, .12, .11), .035, 0) for x in (-.2, -.1, 0, .1, .2)]
def brunnen58(k, p, s=1., ry=0):
    """Bohlenbrunnen mit Winde und kleinem Strohdach"""
    with k.at(p, ry, s):
        [bx(k, EI2 if q else EI, (0, 0, e * .26), (.6, .34, .07), ohne=(0,)) for q, e in ((0, 1), (1, -1))]; [bx(k, EI, (e * .26, 0, 0), (.07, .34, .46), ohne=(0,)) for e in (1, -1)]; qz(k, 0x5fa0bc, (0, .2, 0), (.46, .46)); [bx(k, EI2, (e * .3, 0, 0), (.07, .95, .07)) for e in (1, -1)]; k.rod(EI, (-.28, .72, 0), (.28, .72, 0), .035, 6); k.rod(ROPE, (0, .72, 0), (0, .46, 0), .012, 3); lat(k, [(.055, .32), (.07, .46)], EI3, 7, cap=0x5fa0bc)
        k.st.append(k.st[-1] @ Matrix.Rotation(PI / 2, 4, 'Y')); stroh(k, .5, .62, .95, .32, .08, .05, 2, (0,), None, None, None, dick=.06, bauch=.02, raut=False); k.st.pop()
def misthaufen(k, p, s=1.): lat(k, [(.32, 0), (.38, .24), (.3, .5), (.14, .74), (.02, .86)], [STR2, STR, STR3, STR2], 9, p, jit=.1, s=s)
def schober58(k, p, s=1.): misthaufen(k, p, s); x, y, z = p; k.rod(EI2, (x, y + .7 * s, z), (x, y + 1.05 * s, z), .022, 4)
def metfass(k, p, s=1., liegend=False, ry=0):
    if not liegend: return bar(k, p, s, EI)
    with k.at(p, ry, s): lat(k, [(.12, -.2), (.155, -.07), (.155, .07), (.12, .2)], [EI, EI3, EI], 9, (0, .16, 0), rx=PI / 2, cap=EI3); [lat(k, [(.151, z - .015), (.156, z + .015)], EIS, 9, (0, .16, 0), rx=PI / 2, cap=False) for z in (-.09, .09)]; bx(k, EI2, (0, 0, 0), (.3, .05, .26))
def lt(k, p, ry=0, c=T, art='bauer', s=1., haut=HAUT):
    """Zierfigur: bauer = Strohhut · frau = Kopftuch und Schürze · krieger = Brillenhelm und Rundschild · kappe = Filzkappe · bar = blond"""
    with k.at(p, ry, s):
        leute(k, (0, 0, 0), 0, c, haut); lat(k, [(.093, .185), (.09, .212)], GRA if c == T else T, 6, cap=False)
        if art == 'frau': lat(k, [(.066, .375), (.056, .45), (0, .475)], CR if c == T else T, 6, (0, 0, -.012)); k.box(CR, (0, .06, .078), (.07, .15, .012), (-.12, 0, 0), b=0)
        elif art == 'bauer': lat(k, [(.125, .43), (.06, .435), (.045, .49), (0, .5)], [STR, STR3, STR], 8)
        elif art == 'krieger': lat(k, [(.066, .4), (.06, .46), (0, .51)], [0xaab2ba, 0xc4ccd2], 7); k.box(GO, (0, .4, .062), (.014, .06, .014), b=0); k.box(GO, (0, .42, .056), (.08, .02, .02), b=0); rundschild(k, (-.13, .22, .06), .11, -.3, T, GO, n=8)
        elif art == 'kappe': lat(k, [(.062, .42), (.052, .475), (.02, .52), (0, .52)], [T if c != T else 0x8a5a3a] * 3, 7)
        else: k.ball(0xd8a84e, (0, .425, -.012), .055, 0)
def stand58(k, p, ry=0, art=0, w=.95):
    """Marktstand: 0 Metkrüge und Honig, 1 Wolltuch, 2 Goldschmied, 3 Brot und Käse, 4 Äpfel und Rüben"""
    with k.at(p, ry):
        bx(k, EI, (0, .28, .05), (w, .05, .5), ohne=()); [bx(k, EI2, (q * w * .42, 0, .05), (.06, .28, .4)) for q in (1, -1)]; flechtband(k, (0, .22, .306), w * .96, .07); [k.rod(EI2, (q * w * .46, 0, z), (q * w * .46, .98 if z < 0 else .82, z), .022, 5) for q in (1, -1) for z in (-.28, .34)]; awn(k, (0, .98, .03), w + .14, .78, .17, 6)
        if art == 0: [jug(k, (x, .33, z), .62, c, CR) for x, z, c in ((-.34, .1, 0xa8683a), (-.12, .02, 0x8a4a2c), (.12, .12, 0xa8683a))]; lat(k, [(.1, 0), (.11, .07), (.05, .2), (0, .22)], [STR2, STR3, STR], 8, (.32, .33, .05))
        elif art == 1: [bx(k, c, (x, .33, .06), (.2, .05 + .03 * (i % 2), .3)) for i, (x, c) in enumerate(((-.34, GRA), (-.11, CR), (.12, BLA), (.35, T)))]; [two_(k, c, [(x - .1, .82, .345), (x + .1, .82, .345), (x + .1, .52, .35), (x - .1, .52, .35)]) for x, c in ((-.25, CR), (.25, GRA))]
        elif art == 2: qz(k, GRA2, (0, .334, .05), (w * .86, .4)); [k.cyl(GO2, (x, .335, z), .045, .02, 8) for x, z in ((-.3, .12), (-.12, .0), (.08, .14))]; [k.ball(GRA, (x, .36, z), .022, 0) for x, z in ((-.3, .12), (-.12, .0), (.08, .14))]; lat(k, [(.05, 0), (.02, .05), (.06, .12), (.065, .17)], GO, 7, (.3, .335, .04), cap=GRA2)
        elif art == 3: [k.blob(0xc58a4a, (x, .37, .05), (.09, .05, .07), 0, .05) for x in (-.33, -.12)]; [k.cyl(0xf0d480, (x, .33, .06), .08, .07, 8) for x in (.12, .33)]
        else: [korb(k, (x, .33, .08), .85, c) for x, c in ((-.3, 0xc8402e), (0, 0xe8dcc8), (.3, 0x9ab83e))]
def karren(k, p, ry=0, s=1., ladung='heu'):
    """Zweirädriger Karren mit Scheibenrädern"""
    with k.at(p, ry, s):
        bx(k, EI, (0, .24, 0), (.44, .05, .8), ohne=()); [bx(k, EI3, (q * .22, .29, 0), (.03, .16, .8), ohne=()) for q in (1, -1)]; bx(k, EI3, (0, .29, -.39), (.44, .16, .03), ohne=()); [(lat(k, [(0, -.03), (.22, -.03), (.22, .03), (0, .03)], [EI3, EI2, EI3], 10, (q * .29, .22, 0), rz=PI / 2, cap=False), k.ball(EIS, (q * .33, .22, 0), .04, 0)) for q in (1, -1)]; [k.rod(EI2, (q * .16, .26, .38), (q * .12, .1, .95), .022, 4) for q in (1, -1)]
        if ladung == 'heu': k.blob(STR3, (0, .46, 0), (.27, .22, .42), 1, .12)
        elif ladung == 'wolle': [k.blob(0xf4ecdc, (x, .4, z), (.16, .12, .17), 0, .08) for x, z in ((-.08, -.2), (.08, .02), (-.06, .22))]
        elif ladung == 'saecke': [sck(k, (x, .29, z), .95, c) for x, z, c in ((-.1, -.24, CR), (.1, -.05, CR), (-.06, .2, T))]
        elif ladung == 'faesser': [bar(k, (0, .29, z), .85, EI) for z in (-.2, .16)]
def eiche(k, p, s=1.):
    x, y, z = p; k.rod(0x7a5a3c, p, (x, y + .5 * s, z), .075 * s, 6, .7); [k.blob(c, (x + a * s, y + b * s, z + d * s), (r * s, r * .86 * s, r * s), 1, .1) for a, b, d, r, c in ((0, .82, 0, .33, 0x6f9a40), (.2, .68, .1, .22, 0x7dab4a), (-.2, .7, -.06, .23, 0x628c38))]
def apfel(k, p, s=1.):
    eiche(k, p, s); x, y, z = p; [k.ball(0xd0382c, (x + math.sin(a) * .3 * s, y + b * s, z + math.cos(a) * .3 * s), .035 * s, 0) for a, b in ((.2, .8), (1.3, .66), (2.6, .85), (3.9, .7), (5.2, .82))]
def garten(k, p, w, d, ry=0, C=(0x7da648, 0xb8c85a, 0x5f8a42)): beet(k, p, w, d, max(3, round(w / .25)), ry, C)
def speerst(k, p, ry=0, n=4): stand_(k, p, ry, .9, 'spear', n)
def schildwand(k, p, n=4, ry=0, r=.15):
    """Gestell mit Rundschilden"""
    with k.at(p, ry): L = n * .34; [bx(k, EI2, (q * L / 2, 0, 0), (.06, .55, .06)) for q in (1, -1)]; [bx(k, EI, (0, y, 0), (L, .045, .035), ohne=()) for y in (.14, .42)]; [rundschild(k, ((i + .5) / n * L - L / 2, .3, .024), r, 0, (T, GRA, T, BLA)[i % 4], (CR, GO, GO, CR)[i % 4]) for i in range(n)]
def platz(k, p, w, d, y=.06): sand(k, p, w, d, WEG, y)
def hallentisch(k, p, ry=0, L=.8):
    """Tafel mit Trinkhorn, Brot und Krug"""
    with k.at(p, ry): bx(k, EI3, (0, .26, 0), (L, .045, .3), ohne=()); [bx(k, EI2, (q * L * .38, 0, 0), (.05, .26, .24)) for q in (1, -1)]; [bx(k, EI, (0, .14, e * .28), (L, .035, .12), ohne=()) for e in (1, -1)]; [bx(k, EI2, (q * L * .38, 0, e * .28), (.05, .14, .1)) for q in (1, -1) for e in (1, -1)]; jug(k, (-L * .3, .305, 0), .5, 0xa8683a, CR); k.blob(0xc58a4a, (0, .33, .03), (.08, .04, .06), 0, .05); k.tube(CR, [(L * .2, .32, 0), (L * .3, .33, .03), (L * .36, .39, .04)], [.034, .024, .008], 5)
# ====================================================================== Haupthallen
def hall_0_58(k):                                                       # Lager: Methalle des Häuptlings, Grubenhaus, Flechtzaun, Eberpfähle, Tafel unter der Eiche
    bod(k, 5.85, 5.85, GND); platz(k, (0, 0, 1.2), 1.7, 2.7)
    haus(k, (-.2, 0, -1.4), 1.6, 3.7, .9, 1.25, -PI / 2, 5, (), 'eber', 'schild', pr=(0,), fr=(-1.15, 1.15), fl_=(-1.1, 0, 1.1), fv=(0,), fh=(0,), rauch=.9, reich=True)
    haus(k, (-1.95, 0, 1.1), .95, 1.35, .42, .85, 0, 3, (), 'luke', 'luke', stuetz=False, kopf='ross', rauch=None); tuer58(k, (-1.95, 0, 1.8), .3, .5)
    [eberpfahl(k, (q * .72, 0, 2.5), 1.1, 0) for q in (1, -1)]
    for P in (((-2.72, 2.1), (-2.72, 2.62), (-.95, 2.62)), ((.95, 2.62), (2.72, 2.62), (2.72, -.3))): flecht(k, P, .4)
    eiche(k, (2.25, 0, -1.95), 1.35); hallentisch(k, (1.65, 0, .55), .25, 1.); lt(k, (1.5, 0, .1), .2, GRA, 'bar', 1, HAUT3); feuerstelle(k, (.95, 0, 1.55), .8); k.mark('fire', (.95, .2, 1.55)); schwein58(k, (1.9, 0, 1.7), 1.); schwein58(k, (2.25, 0, 2.05), 2.4, .8); bienenk(k, (-1.1, 0, 2.3), 2, .2); lt(k, (-.45, 0, 1.2), .3, T, 'krieger'); lt(k, (.4, 0, .7), -.6, 0xe8dcc0, 'frau', 1, HAUT3); lt(k, (-.95, 0, .55), 1., 0x9a7a4e, 'bauer', 1, HAUT2); fahne58(k, (-2.6, 0, -2.45), 1.9); fahne58(k, (2.6, 0, .0), 1.9); k.mark('spots', (0, 0, 2.1), PI)
def hall_1_58(k):                                                       # Königshof: große Halle quer, zwei Seitenhallen, Wachturm, Bohlenweg
    bod(k, 5.88, 5.88, GND); pfl(k, (0, 0, 1.1), 1.7, 3.0, EI3, EI, .3)
    haus(k, (0, 0, -1.6), 1.85, 4.3, 1.2, 1.45, -PI / 2, 5, (), 'drache', 'drache', pr=(0,), fr=(-1.6, -.9, .9, 1.6), fl_=(-1.5, -.5, .5, 1.5), fv=(-.4, .4), fh=(-.4, .4), rauch=1.1, reich=True)
    for q in (1, -1): haus(k, (q * 1.95, 0, 1.0), 1.2, 2.1, .8, 1.0, 0, 4, (), 'eber', 'luke', tv=0, fr=(-.6, 0, .6) if q > 0 else (-.65, .65), fl_=(-.65, .65) if q > 0 else (-.6, 0, .6), rauch=-.4, reich=True, ov=.22)
    turmholz(k, (-2.3, 0, -.45), .62, 1.75, .8, 0, .42, False); [eberpfahl(k, (q * .85, 0, 2.55), 1.25) for q in (1, -1)]; brunnen58(k, (.75, 0, .9), .75, .4); schildwand(k, (2.3, 0, -.42), 2, .0)
    lt(k, (-.35, 0, 1.1), .4, T, 'krieger'); lt(k, (.35, 0, 2.0), -.4, GRA, 'frau', 1, HAUT3); lt(k, (-.75, 0, 1.9), 1.2, BLA, 'bar', 1, HAUT2); lt(k, (.3, 0, .35), .1, T, 'krieger', 1, HAUT4); [fahne58(k, (q * 2.75, 0, 2.6), 1.6) for q in (1, -1)]; k.mark('spots', (0, 0, 2.3), PI)
def hall_2_58(k):                                                       # Königspfalz: Steinhalle im Streifenmuster unter Stroh, Turm mit Rautenhelm, zwei Eichenhallen, gepflasterter Hof
    bod(k, 5.9, 5.9, GND); pfl(k, (0, 0, 1.3), 2.2, 2.9, STE3, STE2, .4); B, L, h, dh = 1.95, 4.4, 1.55, 1.45
    with k.at((0, 0, -1.6), -PI / 2):
        stein(k, (0, 0, 0), B, h, L, 0, 4, 8); [giebel(k, B, h + .07, dh - .07, e * L / 2, e, (LIS, STE3), 'drache' if e < 0 else 'eber') for e in (1, -1)]; stroh(k, B, L, h + .07, dh, .2, .2, 5, (), T, T, 'eber', .3)
        for s in (1, -1):
            for i in range(8):
                z = (i + .5) / 8 * L - L / 2
                if s > 0 and abs(z) < .9: continue
                bogenf(k, (s * (B / 2 + .012), .68, z), .2, .38, s * PI / 2); bogenf(k, (s * (B / 2 + .012), .26, z), .13, .24, s * PI / 2)
        [bogenf(k, (x, .75, e * (L / 2 + .012)), .2, .46, 0 if e > 0 else PI) for x in (-.5, 0, .5) for e in (1, -1)]
    steinturm(k, (0, 0, -.5), 1.15, 2.7, .7, 1.75, T, True, 3); flechtband(k, (0, .86, .1), 1.0, .08)
    for q in (1, -1): haus(k, (q * 2.0, 0, 1.05), 1.15, 2.2, .85, 1.05, 0, 4, (), 'drache' if q < 0 else 'eber', 'luke', tv=0, fr=(-.7, 0, .7), fl_=(-.7, 0, .7), rauch=-.5, reich=True, ov=.22)
    lat(k, [(.42, 0), (.4, .2), (.33, .2), (.33, .12)], [STE2, LIS, 0x5fa9c8], 8, (0, 0, 1.45), cap=0x5fa9c8); eberpfahl(k, (0, .1, 1.45), .55, 0, .9); [eberpfahl(k, (q * .95, 0, 2.6), 1.35) for q in (1, -1)]
    lt(k, (-.6, 0, 1.0), .5, T, 'krieger'); lt(k, (.65, 0, .7), -.7, GRA, 'frau', 1, HAUT3); lt(k, (.75, 0, 1.9), 2.4, BLA, 'bar', 1, HAUT2); lt(k, (-.7, 0, 2.05), .3, T, 'krieger', 1, HAUT4); [fahne58(k, (q * 2.75, 0, 2.65), 1.7) for q in (1, -1)]; [fahne58(k, (q * 2.75, 0, -.4), 1.9) for q in (1, -1)]; k.mark('spots', (0, 0, 2.3), PI)
# ====================================================================== Wohnhäuser
def fhome_58_0(k):                                                      # a: Grubenhaus: das Strohdach reicht fast bis zum Boden, Webstuhl davor
    bod(k, 2.85, 2.85, GND); haus(k, (-.35, 0, -.3), 1.15, 1.7, .5, .98, 0, 4, (), 'schild', 'luke', tv=0, stuetz=False, kopf='ross', rauch=-.3, ov=.24); webstuhl(k, (.85, 0, .4), -.35, .85); lt(k, (.6, 0, .85), 2.6, T, 'frau', 1, HAUT3); flecht(k, ((-1.3, 1.28), (-.75, 1.28)), .3); flecht(k, ((.2, 1.28), (1.3, 1.28)), .3); schwein58(k, (.9, 0, -.55), .5, .85); [k.ball(c, (1.15, .05, .75 + i * .12), .05, 0) for i, c in enumerate((0xf4ecdc, GRA, 0xf4ecdc))]; fahne58(k, (1.22, 0, 1.0), 1.3, .44, .32)
def fhome_58_0_b(k):                                                    # b: Bauernkate quer, Schweinekoben, Heuhaufen
    bod(k, 2.85, 2.85, GND); haus(k, (-.1, 0, -.65), 1.0, 1.9, .66, .85, -PI / 2, 3, (), 'schild', 'luke', pr=(-.3,), fr=(.45,), fl_=(-.5, .5), fh=(0,), rauch=.4, kopf='ross'); flecht(k, ((-1.25, .3), (-.2, .3), (-.2, 1.2), (-1.25, 1.2), (-1.25, .3)), .3); schwein58(k, (-.85, 0, .65), .7); schwein58(k, (-.55, 0, .95), 2.2, .75); schober58(k, (1.05, 0, .55), .75); lt(k, (.3, 0, .8), -.6, 0x9a7a4e, 'bauer', 1, HAUT2); k.rod(EI2, (.45, 0, .88), (.45, .62, .84), .014, 4); fahne58(k, (.6, 0, 1.2), 1.25, .44, .32, d=1)
def fhome_58_0_c(k):                                                    # c: Imkerhof: Haus, Reihe Bienenkörbe, Apfelbaum
    bod(k, 2.85, 2.85, GND); haus(k, (-.55, 0, -.25), .98, 1.75, .64, .85, 0, 3, (), 'eber', 'luke', tv=0, fr=(.35, -.35), fl_=(-.35, .35), rauch=-.45, kopf='ross'); apfel(k, (.95, 0, -.8), 1.05); bienenk(k, (.85, 0, .35), 3, -.25); lt(k, (.35, 0, .85), .9, 0xe8dcc0, 'frau', 1, HAUT3); jug(k, (.15, 0, 1.05), .9, 0xa8683a, CR); [gans58(k, (x, 0, z), a) for x, z, a in ((.8, .95, .4), (1.05, 1.1, 1.4))]; fahne58(k, (-1.25, 0, 1.1), 1.3, .44, .32)
def fhome_58_1(k):                                                      # a: Hof mit Laube, Grubenhaus und Brunnen
    bod(k, 2.9, 2.9, GND); haus(k, (0, 0, -.65), 1.12, 2.2, .8, 1.0, -PI / 2, 4, (), 'schild', 'schild', pr=(-.45,), fr=(.35, .8), fl_=(-.5, .5), fv=(0,), fh=(0,)); haus(k, (.92, 0, .65), .72, .85, .4, .62, 0, 3, (), 'luke', None, stuetz=False, kopf='ross', ov=.17, oz=.12); tuer58(k, (.92, 0, 1.107), .24, .4); brunnen58(k, (-.95, 0, .75), .72, .3); lt(k, (-.35, 0, .85), -.5, T, 'frau', 1, HAUT3); lt(k, (.2, 0, .55), .5, 0x9a7a4e, 'kappe', 1, HAUT2); fahne58(k, (-1.3, 0, .1), 1.5, .46, .34)
def fhome_58_1_b(k):                                                    # b: Haus des Töpfers mit offenem Schuppen und Brennofen
    bod(k, 2.9, 2.9, GND); haus(k, (-.62, 0, -.3), 1.05, 1.9, .78, .95, 0, 4, (), 'eber', 'luke', tv=0, fr=(-.5, .5), fl_=(-.5, .1, .6), rauch=-.4); schuppen(k, (.8, 0, .5), .95, .8, .66); [bx(k, EI, (.8, y, .42), (.78, .035, .24), ohne=()) for y in (.2, .44)]; [jug(k, (.52 + i * .19, y + .035, .42), .5, (0xa8683a, 0x7a4630, 0xc08a52, 0xa8683a)[(i + j) % 4], CR) for i in range(4) for j, y in enumerate((.2, .44))]; lat(k, [(.38, 0), (.4, .26), (.28, .5), (.12, .62), (.11, .8)], [LEHM, tint(LEHM, 1.06), LEHM, STE2], 9, (.85, 0, -.75), cap=DU); bx(k, EMBER, (.85, .05, -.375), (.16, .16, .05), m='g'); k.mark('smoke', (.85, .88, -.75)); k.mark('fire', (.85, .2, -.32)); lt(k, (.2, 0, .95), .8, T, 'bauer', 1, HAUT2); fahne58(k, (1.3, 0, -.15), 1.5, .46, .34)
def fhome_58_1_c(k):                                                    # c: Weberei: Langhaus, zwei Webstühle, Wollkarren und Schafe
    bod(k, 2.9, 2.9, GND); haus(k, (.1, 0, -.7), 1.08, 2.15, .78, .96, -PI / 2, 4, (), 'schild', 'luke', pr=(.4,), fr=(-.75, -.2), fl_=(-.6, 0, .6), fv=(0,), fh=(0,), rauch=-.5); webstuhl(k, (-.95, 0, .45), .25, .85); karren(k, (.9, 0, .75), -.5, .75, 'wolle'); [schaf58(k, (x, 0, z), a) for x, z, a in ((-.1, 1.05, 1.), (-.5, 1.15, 2.6))]; lt(k, (-.65, 0, .85), 2.6, GRA, 'frau', 1, HAUT3); lt(k, (.35, 0, .55), .9, T, 'bar', 1, HAUT); fahne58(k, (-1.32, 0, 1.05), 1.5, .46, .34)
def schuppen(k, p, w, d, h, ry=0, first=T, brett=T):
    """Offenes Strohdach auf Pfosten, First entlang x"""
    with k.at(p, ry): [stange(k, EI2, (q * (w / 2 - .05), 0, e * (d / 2 - .05)), (q * (w / 2 - .05), h + .05, e * (d / 2 - .05)), .042, 5) for q in (1, -1) for e in (1, -1)]; [bx(k, EI2, (0, h, e * (d / 2 - .05)), (w, .06, .06), ohne=()) for e in (1, -1)]; k.st.append(k.st[-1] @ Matrix.Rotation(PI / 2, 4, 'Y')); stroh(k, d, w, h + .06, d * .5, .12, .08, 3, (), first, brett, None, dick=.08, bauch=.03, raut=False); [fl(k, EI3, [(-d / 2, h + .06, e * w / 2), (d / 2, h + .06, e * w / 2), (0, h + .06 + d * .5, e * w / 2)][::e]) for e in (1, -1)]; k.st.pop()
def fhome_58_2(k):                                                      # a: Haus des Thegns: zweigeschossig mit Außentreppe und Galerie
    bod(k, 2.95, 2.95, GND); B, L, h = 1.35, 2.0, 1.45
    with k.at((-.2, 0, -.3)):
        bx(k, STE2, (0, 0, 0), (B + .1, .12, L + .1)); [bohlen(k, (0, .1, e * L / 2), B, h - .1, 0 if e > 0 else PI) for e in (1, -1)]; [bohlen(k, (e * B / 2, .1, 0), L, h - .1, e * PI / 2) for e in (1, -1)]; [stange(k, EI2, (a * B / 2, 0, b * L / 2), (a * B / 2, h, b * L / 2), .06, 6) for a in (1, -1) for b in (1, -1)]; bx(k, EI2, (0, .74, 0), (B + .1, .07, L + .1), ohne=()); giebel(k, B, h, 1.1, L / 2, 1, (EI3, EI), 'drache'); giebel(k, B, h, 1.1, -L / 2, -1, (EI3, EI), 'schild'); stroh(k, B, L, h, 1.1, .22, .22, 4, (), T, T, 'eber', .26); ulenloch(k, (0, h + 1.16, -.45))
        tuer58(k, (0, 0, L / 2 + .02), .36, .56, reich=True); [fenst(k, (q * .42, .95, L / 2 + .012), .17, .24) for q in (1, -1)]; [fenst(k, (q * .3, y, -L / 2 - .012), .17, .22, PI) for q in (1, -1) for y in (.3, .95)]; [fenst(k, (-B / 2 - .012, y, z), .16, .2, -PI / 2) for y in (.3, .9) for z in (-.55, .1, .7)]; [fenst(k, (B / 2 + .012, .9, z), .16, .2, PI / 2) for z in (-.6,)]
        x = B / 2 + .24; bx(k, EI2, (x, .76, .1), (.5, .05, .95), ohne=()); [stange(k, EI2, (x + .2, 0, z), (x + .2, 1.12, z), .035, 5, ende=True) for z in (-.33, .52)]; bx(k, EI3, (x + .2, 1.06, .1), (.05, .05, .9), ohne=()); tuer58(k, (B / 2 + .02, .8, .15), .28, .48, PI / 2, stufe=False); [bx(k, EI, (x, .1 + i * .13, 1.12 - i * .115), (.42, .05, .16), ohne=()) for i in range(6)]; k.beam(EI2, (x + .2, .05, 1.2), (x + .2, .78, .56), .05, .1, 0)
    lt(k, (.35, 0, 1.15), .5, T, 'krieger'); lt(k, (-.75, 0, 1.1), .3, GRA, 'frau', 1, HAUT3); fahne58(k, (-1.3, 0, 1.15), 1.6, .48, .36); garten(k, (1.05, 0, -.85), .7, .5)
def fhome_58_2_b(k):                                                    # b: Goldschmied: zwei Hallen im Winkel, Schmuckstand unter dem Vordach
    bod(k, 2.95, 2.95, GND); haus(k, (.05, 0, -.75), 1.15, 2.3, .92, 1.08, -PI / 2, 4, (), 'eber', 'eber', fr=(.0, .8), fl_=(-.7, 0, .7), fv=(0,), fh=(0,), rauch=.55, reich=True); haus(k, (-.68, 0, .35), .98, 1.45, .8, .9, 0, 4, (), 'drache', None, tv=0, fl_=(-.3, .3), fr=(), ov=.18, reich=True, stuetz=False); stand58(k, (.75, 0, .55), 0, 2, .85); lt(k, (.2, 0, .95), 1., T, 'bar', 1, HAUT2); lt(k, (.85, 0, 1.2), PI - .3, GRA, 'frau', 1, HAUT3); fahne58(k, (1.32, 0, 1.15), 1.55, .48, .36)
def fhome_58_2_c(k):                                                    # c: Methaus: Halle mit offener Giebellaube, Fässer, Tafel, Riesentrinkhorn als Schild
    bod(k, 2.95, 2.95, GND); haus(k, (-.3, 0, -.55), 1.3, 1.6, .95, 1.15, 0, 4, (), 'eber', 'schild', tv=-.25, fv=(.32,), fr=(-.4, .3), fl_=(-.4, .3), fh=(0,), rauch=-.3, reich=True, oz=.42); [bx(k, EI2, (-.3 + q * .62, 0, .62), (.09, .95, .09)) for q in (1, -1)]; [flechtband(k, (-.3 + q * .62, y, .67), .1, .08, n=1) for q in (1, -1) for y in (.3, .65)]; hallentisch(k, (.75, 0, .85), .1, .85); [metfass(k, (1.15, 0, z), 1.05, True, PI / 2) for z in (-.75, -.35)]; metfass(k, (1.15, .29, -.55), 1.0, True, PI / 2); metfass(k, (1.1, 0, .1), .95)
    k.rod(EI2, (-1.2, 0, .95), (-1.2, 1.15, .95), .03, 5); k.rod(EI2, (-1.25, 1.1, .95), (-.78, 1.1, .95), .02, 4); schlauch(k, [CR, CR, GO], [(-.82, .98, .95), (-.95, .82, .95), (-1.08, .86, .95), (-1.12, .98, .95)][::-1], [.012, .035, .055, .068], 6, ende=True); k.rod(ROPE, (-.86, 1.1, .95), (-.86, .95, .95), .008, 3); lt(k, (.75, 0, .5), .1, T, 'bar', 1, HAUT); lt(k, (.95, 0, 1.28), PI, GRA, 'kappe', 1, HAUT4); lt(k, (-.35, 0, 1.0), .2, 0xe8dcc0, 'frau', 1, HAUT3); fahne58(k, (.35, 0, 1.3), 1.45, .46, .34)
# ====================================================================== Volksbau: Burh
def uniq_58(k):                                                         # Burh nach dem Plan König Alfreds: quadratischer Erdwall mit Palisade und Wehrgang, Torhaus nach vorn, darin Halle, Häuser, Brunnen, Marktstand
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, .55), 1.0, 2.7); platz(k, (0, 0, -.1), 2.5, .8, .068); A, h, w = 1.86, .5, .66
    for a, b in (((-A, -A), (A, -A)), ((A, -A), (A, A)), ((A, A), (.52, A)), ((-.52, A), (-A, A)), ((-A, A), (-A, -A))): wall(k, a, b, h, w, .4, True)
    for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):                    # Eckbastionen
        with k.at((a * A, 0, b * A)): lat(k, [(.44, 0), (.34, h + .02)], [WAL2], 8, cap=WEG, ph=PI / 8); P = [(math.sin(t) * .3, math.cos(t) * .3) for t in [math.atan2(a, b) + (i - 2.5) * .5 for i in range(6)]]; [pfahl(k, (EI, EI3)[i % 2], x, z, .46, .15, h) for i, (x, z) in enumerate(P)]; fahne58(k, (0, h, 0), 1.05, .4, .3, d=-a) if b < 0 else rundschild(k, (a * .27, h + .26, b * .27), .13, math.atan2(a, b))
    O = A + .13; [palisade(k, a, b, .44, h - .02, .15) for a, b in (((-A + .28, -O), (A - .28, -O)), ((O, -A + .28), (O, A - .28)), ((A - .28, O), (.55, O)), ((-.55, O), (-A + .28, O)), ((-O, A - .28), (-O, -A + .28)))]
    [[rundschild(k, p_, .12, r, c_, d_, n=8) for p_, r, c_, d_ in (((q * (.8 + .36 * i), h + .24, O + .085), 0, (T, GRA)[i], (CR, GO)[i]) for i in range(2))] for q in (1, -1)]
    with k.at((0, 0, A)):                                                # Torhaus
        [bx(k, EI2, (a * .5, 0, b * .28), (.13, 1.25, .13)) for a in (1, -1) for b in (1, -1)]; [bohlen(k, (q * .5, 0, 0), .56, .86, -q * PI / 2) for q in (1, -1)]; [bohlen(k, (q * .56, 0, 0), .56, .86, q * PI / 2) for q in (1, -1)]; bx(k, EI2, (0, .84, 0), (1.22, .08, .82), ohne=()); bohlen(k, (0, .9, .3), 1.0, .42); bohlen(k, (0, .9, -.3), 1.0, .42, PI); [bohlen(k, (q * .5, .9, 0), .6, .42, q * PI / 2) for q in (1, -1)]; [fenst(k, (x, 1.0, .312), .13, .2, 0, None) for x in (-.28, .28)]; [fenst(k, (x, 1.0, -.312), .13, .2, PI, None) for x in (0,)]; flechtband(k, (0, .885, .415), 1.18, .08); rundschild(k, (0, 1.12, .32), .13)
        k.st.append(k.st[-1] @ Matrix.Rotation(PI / 2, 4, 'Y')); stroh(k, .64, 1.04, 1.32, .72, .16, .14, 3, (), T, T, 'eber', .2, dick=.09, bauch=.03); [giebel(k, .64, 1.32, .72, e * .52, e, (EI3, EI), None, .12) for e in (1, -1)]; k.st.pop()
        for q in (1, -1):
            with k.at((q * .44, 0, .34), -q * 1.15): bx(k, T, (-q * .2, .02, 0), (.4, .78, .05), ohne=()); [bx(k, GO, (-q * .2, y, 0), (.4, .05, .06), ohne=()) for y in (.18, .58)]
    haus(k, (0, 0, -1.05), .92, 2.0, .72, .88, -PI / 2, 4, (), 'drache', 'eber', pr=(0,), fr=(-.6, .6), fl_=(-.6, 0, .6), fv=(0,), fh=(0,), rauch=.6, ov=.17, oz=.16, stuetz=False, reich=True); haus(k, (1.05, 0, .55), .72, 1.15, .56, .7, 0, 3, (), 'schild', 'luke', tv=0, ov=.15, oz=.12, stuetz=False, kopf='ross', rauch=-.2); haus(k, (-1.05, 0, .65), .72, .95, .56, .7, 0, 3, (), 'eber', 'luke', tv=0, ov=.15, oz=.12, stuetz=False, kopf='ross')
    brunnen58(k, (-.32, 0, .3), .5, .2); lt(k, (.2, 0, .55), .2, T, 'krieger', .9); lt(k, (-.18, 0, 1.0), -.4, GRA, 'frau', .9, HAUT3); lt(k, (A - .02, h, .2), PI / 2, T, 'krieger', .85, HAUT2); lt(k, (-A + .02, h, -.3), -PI / 2, T, 'krieger', .85, HAUT4); k.mark('spots', (0, 0, 1.2), PI)
# ====================================================================== Militär
def puppe58(k, p, ry=0):
    with k.at(p, ry): k.rod(EI2, (0, 0, 0), (0, .55, 0), .035, 5); k.blob(STR3, (0, .4, 0), (.1, .15, .08), 0, .1); k.ball(STR3, (0, .62, 0), .07, 0); k.rod(EI2, (-.22, .48, 0), (.22, .48, 0), .024, 4); lat(k, [(.075, .64), (.06, .71), (0, .75)], [0xaab2ba, 0xc4ccd2], 7); rundschild(k, (.17, .4, .06), .13, 0, T, CR, n=8)
def n58_barracks_0(k):                                                  # Halle der Gefolgsleute mit Übungsplatz, Schildgestell, Strohpuppen
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, .85), 2.8, 2.2); haus(k, (0, 0, -1.25), 1.35, 3.3, .88, 1.12, -PI / 2, 4, (), 'schild', 'schild', pr=(0,), fr=(-1.2, -.7, .7, 1.2), fl_=(-1.1, 0, 1.1), fv=(0,), fh=(0,), rauch=.9, reich=True); [puppe58(k, (x, 0, .75), a) for x, a in ((-1.2, .3), (-.45, -.1))]; schildwand(k, (1.35, 0, .25), 3, -.2); speerst(k, (1.75, 0, 1.15), -.7); lt(k, (-.95, 0, 1.35), PI, T, 'krieger'); lt(k, (-.2, 0, 1.45), PI + .4, T, 'krieger', 1, HAUT2); lt(k, (.55, 0, 1.0), -.8, BLA, 'bar', 1, HAUT3); [fahne58(k, (q * 2.0, 0, 2.0), 1.6) for q in (1, -1)]; k.mark('spots', (.1, 0, 1.9), PI)
def n58_barracks_1(k):                                                  # Königshalle der Leibwache: große Halle, zwei Quartiere im Winkel, Wachturm, Palisade
    bod(k, 4.45, 4.45, GND); platz(k, (.1, 0, .9), 1.9, 2.2); haus(k, (.15, 0, -1.3), 1.55, 3.6, 1.1, 1.3, -PI / 2, 5, (), 'drache', 'drache', pr=(0,), fr=(-1.3, -.75, .75, 1.3), fl_=(-1.2, -.4, .4, 1.2), fv=(-.33, .33), fh=(-.33, .33), rauch=1.0, reich=True); haus(k, (1.5, 0, .75), .98, 1.85, .78, .92, 0, 4, (), 'eber', None, tv=0, fr=(-.5, .5), fl_=(-.5, .5), ov=.2, reich=True); turmholz(k, (-1.62, 0, .25), .72, 1.55, .85, 0, .45); palisade(k, (-.75, 2.02), (-2.05, 2.02), .5); palisade(k, (-2.05, 2.02), (-2.05, 1.1), .5); schildwand(k, (-1.35, 0, 1.65), 3, .1); puppe58(k, (-.25, 0, .85), .2); lt(k, (-.15, 0, 1.4), PI, T, 'krieger'); lt(k, (.45, 0, .7), .4, T, 'krieger', 1, HAUT4); lt(k, (.55, 0, 1.55), -.5, GRA, 'bar', 1, HAUT2); [fahne58(k, (x, 0, 2.08), 1.65) for x in (-.6, 2.08)]; k.mark('spots', (.15, 0, 1.95), PI)
def ziel(k, p, ry=0): target(k, p, ry)
def n58_range_0(k):                                                     # Schießplatz der Bogner
    bod(k, 4.45, 4.45, GND); platz(k, (.5, 0, .3), 2.6, 3.0); haus(k, (-1.4, 0, -.6), 1.05, 2.3, .78, .95, 0, 4, (), 'eber', 'luke', tv=0, fr=(-.7, 0, .7), fl_=(-.7, 0, .7), rauch=-.5); [ziel(k, (x, 0, -1.55), 0) for x in (.05, .85, 1.65)]; stand_(k, (-.1, 0, 1.5), .3, .8, 'bow', 3); [lt(k, (x, 0, .95), PI, c, a, 1, h) for x, c, a, h in ((.35, T, 'kappe', HAUT), (1.1, 0xe8dcc0, 'bauer', HAUT2))]; ballen(k, (1.7, 0, 1.4)); flecht(k, ((-.35, -2.08), (2.1, -2.08)), .42); [fahne58(k, (2.02 if q > 0 else -.35, 0, 2.02), 1.55) for q in (1, -1)]; k.mark('spots', (.35, 0, 1.9), PI)
def n58_range_1(k):                                                     # Schützenhof: Halle, Wachturm, überdachte Schießbahn, Brustwehr aus Flechtwerk
    bod(k, 4.45, 4.45, GND); platz(k, (.55, 0, .5), 2.6, 2.8); haus(k, (-1.42, 0, .55), 1.12, 2.5, .88, 1.05, 0, 4, (), 'eber', None, tv=0, fr=(-.8, 0, .8), fl_=(-.8, 0, .8), rauch=.3, reich=True); turmholz(k, (-1.4, 0, -1.55), .78, 1.6, .9, 0, .45, False); schuppen(k, (.85, 0, -1.6), 2.3, .72, .86); [ziel(k, (x, 0, -1.5), 0) for x in (.1, .85, 1.6)]; palisade(k, (1.65, .85), (-.35, .85), .24, 0, .17); [lt(k, (x, 0, 1.15), PI, c, a, 1, h) for x, c, a, h in ((-.05, T, 'kappe', HAUT), (.6, GRU, 'bauer', HAUT3), (1.2, T, 'krieger', HAUT4))]; stand_(k, (1.8, 0, 1.45), -.5, .8, 'bow', 3); ballen(k, (.2, 0, 1.75)); [fahne58(k, (2.02 if q > 0 else -.45, 0, 2.02), 1.65) for q in (1, -1)]; k.mark('spots', (.6, 0, 1.9), PI)
def stallh(k, p, L, B=1.1, h=.86, dh=1.0, n=4, cs=RO, ry=0, **kw):
    """Pferdestall: rechte Langseite (+x) mit offenen Boxen, darin Ponyköpfe"""
    with k.at(p, ry):
        haus(k, (0, 0, 0), B, L, h, dh, 0, 4, (), 'eber', 'schild', fl_=[(i + .5) / n * L - L / 2 for i in range(n)], fv=(0,), fh=(0,), ov=.12, stuetz=False, **kw)
        for i in range(n):
            z = (i + .5) / n * L - L / 2; w = L / n - .16
            with k.at((B / 2 + .02, .06, z), PI / 2): qd(k, DU, (0, 0, 0), (w, h - .16)); bx(k, T, (0, 0, .02), (w, .26, .03), ohne=(0, 3)); qd(k, GO, (0, .19, .037), (w * .95, .035)); [bx(k, EI2, (q * (w / 2 + .035), 0, .012), (.07, h - .1, .04), ohne=(0, 3)) for q in (1, -1)]; c = cs[i % len(cs)]; c and roskopf(k, (0, .3, -.02), c, .78)
def n58_stable_0(k):                                                    # Ponystall mit Koppel aus Flechtwerk
    bod(k, 4.45, 4.45, GND); stallh(k, (0, 0, -1.25), 3.4, 1.15, 1.05, 1.0, 5, (RO[0], None, RO[1], RO[3], RO[2]), -PI / 2, rauch=None); flecht(k, ((.35, .25), (2.0, .25), (2.0, 1.75), (.35, 1.75), (.35, .25)), .4); nag(k, (1.2, 0, 1.0), 1.9, RO[3], .75, False, 0x2a1d16, 'pony'); trough(k, (-.55, 0, .3), 0, .8); schober58(k, (-1.7, 0, .25), .95); lt(k, (-.6, 0, .85), PI, T, 'bauer', 1, HAUT2); [fahne58(k, (q * 2.02, 0, 2.05), 1.55) for q in (1, -1)]; k.mark('spots', (-.2, 0, 1.85), PI)
def n58_stable_1(k):                                                    # Marstall: Reithalle quer, zwei Ställe, Reitplatz mit Eberpfählen
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, .75), 1.8, 2.4); haus(k, (0, 0, -1.45), 1.4, 3.7, 1.05, 1.2, -PI / 2, 5, (), 'drache', 'drache', pr=(0,), fr=(-1.4, -.85, .85, 1.4), fl_=(-1.3, -.45, .45, 1.3), fv=(0,), fh=(0,), rauch=1.0, reich=True)
    for q in (1, -1): stallh(k, (q * 1.6, 0, .72), 2.0, .85, .92, .84, 3, ((RO[0], RO[1], None), (RO[3], None, RO[2]))[q > 0], 0 if q < 0 else PI)
    [eberpfahl(k, (q * .7, 0, 2.02), 1.1) for q in (1, -1)]; nag(k, (-.2, 0, .55), .5, RO[1], .78, True, 0x8a7a64, 'pony'); lt(k, (.35, 0, .95), -1.2, T, 'krieger'); lt(k, (-.5, 0, 1.4), .6, 0x9a7a4e, 'bauer', 1, HAUT2); [fahne58(k, (q * 2.1, 0, 2.1), 1.65) for q in (1, -1)]; k.mark('spots', (0, 0, 1.7), PI)
def n58_market_0(k):                                                    # Wic, Markt am Ufer: Halle, drei Stände, Brunnen
    bod(k, 4.45, 4.45, GND); platz(k, (0, 0, .7), 3.6, 2.7); haus(k, (0, 0, -1.4), 1.2, 3.0, .84, 1.02, -PI / 2, 4, (), 'eber', 'schild', pr=(0,), fr=(-1.05, -.65, .65, 1.05), fl_=(-.9, 0, .9), fv=(0,), fh=(0,), rauch=.9); stand58(k, (-1.66, 0, .2), PI / 2, 0); stand58(k, (1.6, 0, .25), -PI / 2, 1); stand58(k, (-1.66, 0, 1.38), PI / 2, 4); brunnen58(k, (1.45, 0, 1.5), .8, -.4); lt(k, (-.5, 0, .75), -.9, T, 'frau', 1, HAUT3); lt(k, (.55, 0, .7), .9, GRA, 'kappe', 1, HAUT2); lt(k, (-.35, 0, 1.6), -.9, BLA, 'bauer', 1, HAUT4); [gans58(k, (x, 0, z), a) for x, z, a in ((.35, 1.35, .3), (.55, 1.55, 1.2))]; [fahne58(k, (q * 2.05, 0, 2.05), 1.5) for q in (1, -1)]; k.mark('spots', (.1, 0, 1.95), PI)
def n58_market_1(k):                                                    # Markt der Stadt: hohe offene Pfeilerhalle mit Obergeschoss, vier Stände, Wollkarren
    bod(k, 4.45, 4.45, GND); pfl(k, (0, 0, .6), 3.8, 3.0, EI3, EI, .32); W, D = 3.4, 1.2
    with k.at((0, 0, -1.4)):
        bx(k, STE2, (0, 0, 0), (W + .1, .08, D + .1)); [bx(k, EI2, (x, .08, e * (D / 2 - .06)), (.12, .78, .12)) for x in (-1.62, -.81, 0, .81, 1.62) for e in (1, -1)]; [k.beam(EI2, (x + q * .05, .62, D / 2 - .06), (x + q * .24, .86, D / 2 - .06), .05, .06, 0) for x in (-1.62, -.81, 0, .81, 1.62) for q in (1, -1) if abs(x + q * .2) < 1.7]; bx(k, EI2, (0, .84, 0), (W + .14, .09, D + .16), ohne=()); flechtband(k, (0, .885, D / 2 + .086), W, .08)
        [bohlen(k, (0, .93, e * D / 2), W, .52, 0 if e > 0 else PI) for e in (1, -1)]; [bohlen(k, (e * W / 2, .93, 0), D, .52, e * PI / 2) for e in (1, -1)]; [fenst(k, (x, 1.04, D / 2 + .012), .16, .24) for x in (-1.35, -.68, 0, .68, 1.35)]; [fenst(k, (x, 1.04, -D / 2 - .012), .16, .24, PI) for x in (-1.1, 0, 1.1)]; [fenst(k, (e * (W / 2 + .012), 1.04, 0), .16, .24, e * PI / 2) for e in (1, -1)]; [[bar(k, (x, .08, z), .85, EI) for x in (-1.2, -.95)] for z in (-.2,)]; [sck(k, (x, .08, -.1), 1., CR) for x in (.35, .6)]; bx(k, EI, (1.2, .08, -.15), (.4, .28, .4))
        k.st.append(k.st[-1] @ Matrix.Rotation(-PI / 2, 4, 'Y')); stroh(k, D, W, 1.45, 1.05, .22, .2, 4, (), T, T, 'eber', .26); [giebel(k, D, 1.45, 1.05, e * W / 2, e, (EI3, EI), 'drache') for e in (1, -1)]; ulenloch(k, (0, 2.56, .9)); k.st.pop()
    [stand58(k, p, a, i) for p, a, i in (((-1.66, 0, .25), PI / 2, 2), ((1.66, 0, .25), -PI / 2, 1), ((-1.66, 0, 1.4), PI / 2, 0), ((1.66, 0, 1.4), -PI / 2, 3))]; karren(k, (.1, 0, .35), PI / 2 - .3, .75, 'wolle'); lt(k, (-.7, 0, .85), -1.2, T, 'frau', 1, HAUT3); lt(k, (.7, 0, 1.25), .9, GRA, 'bar', 1, HAUT2); lt(k, (.05, 0, 1.55), .3, T, 'kappe', 1, HAUT4); [fahne58(k, (q * 2.08, 0, 2.05), 1.6) for q in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def n58_temple_0(k):                                                    # Heilerhof: Halle der Kräuterfrau, Beete mit Heilpflanzen, Kessel unter Stroh
    bod(k, 4.45, 4.45, GND); haus(k, (-.55, 0, -.95), 1.3, 2.4, .88, 1.08, 0, 4, (), None, 'schild', tv=0, fv=(-.42, .42), fr=(-.8, 0, .8), fl_=(-.8, 0, .8), rauch=-.5, reich=True); heil(k, (-.55, 1.3, .27), .15); garten(k, (-1.25, 0, 1.2), 1.2, .5, 0, (0x8e6bd8, GRU, GO2)); garten(k, (1.4, 0, -1.1), 1.1, .55, PI / 2, (GRU, 0xe8e0f0, 0x8e6bd8)); schuppen(k, (1.35, 0, .7), 1.2, .9, .8); kessel(k, (1.35, 0, .7), .8); k.mark('fire', (1.35, .15, .7)); [k.cone(c, (.95 + i * .2, .78, 1.12), .05, -.2, 5) for i, c in enumerate((GRU, 0x8e6bd8, GRU, 0x7a9a55, GRU))]; lt(k, (.7, 0, 1.05), 1., 0xe8dcc0, 'frau', 1, HAUT3); lt(k, (.1, 0, 1.2), .2, T, 'frau', 1, HAUT4); bienenk(k, (-1.75, 0, .35), 2, PI / 2); [fahne58(k, (q * 2.0, 0, 2.0), 1.5) for q in (1, -1)]; k.mark('spots', (.1, 0, 1.8), PI)
def n58_temple_1(k):                                                    # Heilerhaus der Stadt: Steinhalle im Streifenmuster mit Turm und Rautenhelm, Kräutergarten, Heilbrunnen
    bod(k, 4.45, 4.45, GND); pfl(k, (0, 0, 1.0), 1.3, 2.0, STE3, STE2, .36); B, L, h, dh = 1.35, 2.35, 1.15, 1.1
    with k.at((.78, 0, -.95), PI / 2):
        stein(k, (0, 0, 0), B, h, L, 0, 3, 5); [giebel(k, B, h + .07, dh - .07, e * L / 2, e, (LIS, STE3), None) for e in (1, -1)]; stroh(k, B, L, h + .07, dh, .18, .12, 4, (), T, T, 'eber', .24); [bogenf(k, (s * (B / 2 + .012), .38, (i + .5) / 5 * L - L / 2), .2, .42, s * PI / 2) for s in (1, -1) for i in range(5) if not (s < 0 and i == 1)]; [bogenf(k, (0, .5, e * (L / 2 + .012)), .26, .48, 0 if e > 0 else PI, True) for e in (1, -1)]
    steinturm(k, (-1.15, 0, -.75), 1.0, 2.1, .6, 1.45, T, True, 3); heil(k, (-1.15, .98, -.2), .15); haus(k, (1.55, 0, .75), .85, 1.6, .7, .8, 0, 3, (), 'schild', None, tv=0, fr=(-.4, .4), fl_=(-.4, .4), ov=.17, stuetz=False, kopf='ross')
    garten(k, (-1.45, 0, 1.45), 1.1, .5, 0, (0x8e6bd8, GRU, GO2)); lat(k, [(.36, 0), (.34, .2), (.27, .2), (.27, .12)], [STE2, LIS, 0x6fc0c8], 8, (.15, 0, .95), cap=0x7fd0d4); [k.ball(0xe8f4f2, (.15 + x, .36 + y, .95 + z), r, 0) for x, y, z, r in ((0, 0, 0, .06), (.08, .1, .04, .05))]; lt(k, (.6, 0, 1.4), -.6, 0xe8dcc0, 'frau', 1, HAUT3); lt(k, (-.5, 0, .75), .9, T, 'frau', 1, HAUT2); [fahne58(k, (q * .72, 0, 2.05), 1.6) for q in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n58_tower_0(k):                                                     # Wachturm: Bohlenturm auf Erdhügel mit Signalfeuer
    bod(k, 2.85, 2.85, GND); lat(k, [(1.12, 0), (.82, .38)], [WAL2], 12, (0, 0, -.2), cap=WAL); [bx(k, STE3, (0, .028 + i * .1, .92 - i * .1), (.42, .06, .14), ohne=()) for i in range(4)]; turmholz(k, (0, .38, -.2), .82, 1.35, 1.0, 0, .5); lt(k, (.12, 1.8, -.1), .3, T, 'krieger', .85); [pfahl(k, (EI, EI3)[i % 2], math.sin(a) * 1.02, -.2 + math.cos(a) * 1.02, .62, .16) for i, a in enumerate([.62 + j * .16 for j in range(32)]) if a < TAU - .55]; feuerstelle(k, (-.95, 0, 1.0), .7); k.mark('fire', (-.95, .18, 1.0)); fahne58(k, (1.18, 0, 1.0), 1.4, .44, .34); k.mark('spots', (0, 0, 1.2), PI)
def n58_tower_1(k):                                                     # Turm der Stadt: Steinsockel im Langwerk, Wehrgeschoss aus Eiche, hohes Strohdach
    bod(k, 2.85, 2.85, GND)
    with k.at((0, 0, -.2)):
        stein(k, (0, 0, 0), 1.2, 1.35, 1.2, 0, 3, 3); steintor(k, (0, 0, .61), .4, .66)
        for r in (0, PI / 2, PI, -PI / 2):
            with k.at((0, 0, 0), r): bogenf(k, (0, .82, .612), .16, .32); bohlen(k, (0, 1.5, .68), 1.36, .5); [fenst(k, (x, 1.6, .692), .13, .22, 0, None) for x in (-.36, .36)]; rundschild(k, (0, 1.72, .7), .15); [k.beam(EI2, (x, 1.2, .6), (x, 1.44, .76), .06, .06, 0) for x in (-.55, .55)]; flechtband(k, (0, 1.46, .765), 1.46, .08)
        bx(k, EI2, (0, 1.42, 0), (1.52, .09, 1.52), ohne=()); [giebel(k, 1.36, 2.0, 1.15, e * .68, e, (EI3, EI), 'drache') for e in (1, -1)]; stroh(k, 1.36, 1.36, 2.0, 1.15, .2, .18, 4, (), T, T, 'eber', .26)
    speerst(k, (.95, 0, .85), -.4); lt(k, (.4, 0, 1.0), .2, T, 'krieger'); lt(k, (-.5, 0, .95), -.2, T, 'krieger', 1, HAUT4); fahne58(k, (-1.2, 0, 1.05), 1.5, .46, .34); k.mark('spots', (0, 0, 1.25), PI)
# ====================================================================== Schmiede, Schule, Belagerung, Burg, Lager
def n58_arms_0(k):                                                      # Schwertschmiede: Halle, offene Esse unter Stroh, Schilde und Klingen
    bod(k, 2.85, 2.85, GND); haus(k, (-.6, 0, -.5), 1.02, 1.6, .8, .95, 0, 4, (), 'schild', 'luke', tv=0, fl_=(-.4, .4), fh=(), ov=.2); schuppen(k, (.75, 0, -.35), 1.0, 1.15, .84); lat(k, [(.27, 0), (.25, .4), (.13, .58), (.11, 1.72)], [STE2, STE, STE2], 7, (.95, 0, -1.1), cap=DU); bx(k, EMBER, (.95, .14, -.86), (.2, .15, .05), m='g'); k.mark('smoke', (.95, 1.8, -1.1)); k.mark('fire', (.95, .28, -.75)); k.cyl(EI2, (.68, 0, -.1), .12, .22, 7); bx(k, EIS, (.68, .22, -.1), (.13, .1, .26)); k.cone(EIS, (.68, .27, .02), .045, .12, 5, (PI / 2, 0, 0)); schildwand(k, (-.55, 0, .95), 3, .05, .14); lat(k, [(.15, 0), (.16, .28)], EI, 8, (1.15, 0, .25), cap=0x5f9fb8); lt(k, (.4, 0, .1), 1.2, 0x9a7a4e, 'bar', 1, HAUT2); lt(k, (.35, 0, .95), -.7, T, 'krieger')
    fahne58(k, (1.22, 0, 1.05), 1.4, .44, .34); k.mark('spots', (.1, 0, 1.22), PI)
def n58_know_0(k):                                                      # Schreibstube: Halle mit Schreibpulten, Pergament zum Trocknen, kleine Glocke im Giebelturm
    bod(k, 2.85, 2.85, GND); haus(k, (-.05, 0, -.55), 1.15, 2.1, .9, 1.05, -PI / 2, 4, (), 'drache', 'eber', pr=(0,), fr=(-.7, .7), fl_=(-.6, 0, .6), fv=(0,), fh=(0,), reich=True, rauch=None)
    with k.at((.35, 1.72, -.55)): [bx(k, EI2, (a * .15, 0, b * .15), (.05, .62, .05)) for a in (1, -1) for b in (1, -1)]; bx(k, EI2, (0, .22, 0), (.4, .04, .4), ohne=()); lat(k, [(.1, .3), (.085, .36), (.05, .46), (0, .5)], [GO, GO2, GO], 8, cap=GRA2); [stumpf(k, c, (0, y, 0), a, a, b, b, h, unten=y == .6) for c, y, a, b, h in ((STR, .6, .54, .3, .2), (T, .79, .32, .004, .22))]
    for x, c in ((-.8, GRA), (.75, BLA)): bx(k, EI, (x, .28, .65), (.5, .04, .3), (.16, 0, 0), ohne=()); [bx(k, EI2, (x + q * .19, 0, .65), (.05, .28, .22)) for q in (1, -1)]; book(k, (x, .33, .65), .42, 0, .2, c)
    for x, c in ((.15, 0xf4e6c4), (.55, 0xf4e6c4)): [k.rod(EI2, (x + q * .16, 0, 1.12), (x + q * .16, .5, 1.12), .018, 4) for q in (1, -1)]; bx(k, EI2, (x, .48, 1.12), (.36, .03, .03), ohne=()); two_(k, c, [(x - .12, .14, 1.12), (x + .12, .14, 1.12), (x + .12, .46, 1.12), (x - .12, .46, 1.12)])
    lt(k, (-.8, 0, .4), 0, T, 'bar', 1, HAUT3); lt(k, (.75, 0, .4), 0, 0x9a7a4e, 'kappe', 1, HAUT4); fahne58(k, (-1.22, 0, 1.1), 1.4, .44, .34); k.mark('spots', (.0, 0, 1.25), PI)
def schleuder(k, p, ry=0, s=1.):
    """Zugblide: Bock aus zwei Dreiecken, Wurfarm mit Schlinge, Zugseile"""
    with k.at(p, ry, s):
        [bx(k, EI2, (q * .34, 0, 0), (.1, .1, 1.3)) for q in (1, -1)]; [bx(k, EI2, (0, .03, z), (.78, .08, .1)) for z in (-.55, .55)]; [k.beam(EI, (q * .34, .08, e * .5), (q * .3, 1.12, 0), .08, .08, 0) for q in (1, -1) for e in (1, -1)]; k.rod(EI2, (-.42, 1.12, 0), (.42, 1.12, 0), .045, 6, m='v'); k.beam(EI3, (0, 1.45, .5), (0, .28, -1.1), .075, .09, 0); bx(k, T, (0, 1.32, .36), (.12, .14, .14), (.4, 0, 0)); [k.rod(ROPE, (x * .4, 1.42, .48), (x, .55, .62), .011, 3) for x in (-.18, -.06, .06, .18)]; k.rod(ROPE, (0, .3, -1.08), (0, .1, -.72), .012, 3); k.rock(STE2, (0, .06, -.66), .09, 9); flechtband(k, (0, .08, .612), .74, .07)
def n58_siege_0(k):                                                     # Zimmerhof: Halle, Zugblide, zweite in Arbeit, Steinkugeln und Balken
    bod(k, 4.45, 4.45, GND); platz(k, (.4, 0, .6), 3.2, 2.5); haus(k, (-.85, 0, -1.35), 1.3, 2.4, .95, 1.1, -PI / 2, 4, (), 'eber', 'schild', pr=(0,), fr=(-.85, .85), fl_=(-.7, 0, .7), fv=(0,), fh=(0,), rauch=.7); schuppen(k, (1.43, 0, -1.3), 1.3, 1.3, 1.0); schleuder(k, (.95, 0, .75), .15, 1.05)
    with k.at((1.4, 0, -1.25), .15): [bx(k, EI3, (q * .3, 0, 0), (.1, .1, 1.1)) for q in (1, -1)]; [bx(k, EI3, (0, .03, z), (.7, .08, .1)) for z in (-.4, .4)]; [k.beam(EI, (q * .3, .08, .4), (q * .26, .78, 0), .07, .07, 0) for q in (1, -1)]
    [k.rock(STE, (x, y, z), .11, 9) for x, y, z in ((-.35, .06, .5), (-.12, .06, .55), (-.25, .06, .75), (-.24, .22, .6))]; stp(k, (-1.75, 0, .25), 3, 4, 1.0, .08, PI / 2, 0x7a5a3c, EI3); [k.beam(EI2, (-1.35 + q * .32, 0, 1.4 + e * .14), (-1.35 + q * .32, .5, 1.4 - e * .14), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; bx(k, EI3, (-1.35, .45, 1.4), (1.15, .13, .13), ohne=()); lt(k, (-1.35, 0, 1.75), PI, T, 'bar', 1, HAUT2); lt(k, (.2, 0, 1.3), .9, 0x9a7a4e, 'bauer', 1, HAUT); lt(k, (.45, 0, -.55), .9, T, 'kappe', 1, HAUT4); [fahne58(k, (q * 2.05, 0, 2.02), 1.55) for q in (1, -1)]; k.mark('spots', (-.1, 0, 1.9), PI)
def steinmauer(k, a, b, h=1.0, t=.3):
    """Burgmauer mit Lisenen, darüber hölzerner Wehrgang"""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); ry = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry):
        bx(k, STE2, (0, 0, 0), (L, .16, t + .12)); bx(k, STE, (0, .16, 0), (L, h - .16, t)); m = max(2, round(L / .42)); [[qd(k, LIS, ((i + .5) / m * L - L / 2, .16, t / 2 + .005), (.06, h - .16)) for i in range(m)]]; k.st.append(k.st[-1] @ Matrix.Rotation(PI, 4, 'Y')); [qd(k, LIS, ((i + .5) / m * L - L / 2, .16, t / 2 + .005), (.06, h - .16)) for i in range(m)]; k.st.pop(); bx(k, EI2, (0, h, 0), (L, .06, t + .16), ohne=())
    palisade(k, a, b, .3, h + .04, .16)
def n58_castle_0(k):                                                    # Königsburg: Steinmauer im Streifenmuster auf Erdwall, vier Ecktürme mit Rautenhelm, Torturm, Königshalle, hoher Turm
    bod(k, 6.0, 6.0, GND); A = 2.32; platz(k, (0, 0, 1.0), 1.4, 3.4); platz(k, (0, 0, -.1), 3.4, 1.0, .068)
    for a, b in (((-A, -A), (A, -A)), ((A, -A), (A, A)), ((A, A), (.7, A)), ((-.7, A), (-A, A)), ((-A, A), (-A, -A))): wall(k, a, b, .3, .95, .5); steinmauer(k, a, b, .95, .28)
    [steinturm(k, (q * A, 0, z), .84, 1.6 if z > 0 else 1.9, .46, 1.12, T, False, 2, (0, 1, 2, 3)) for q in (1, -1) for z in (A, -A)]
    with k.at((0, 0, A)):                                                # Torturm
        [stein(k, (q * .56, 0, 0), .42, 1.0, .9, 0, 1, 2, False, traufe=False) for q in (1, -1)]; bx(k, STE2, (0, .98, 0), (1.6, .09, .98), ohne=()); stein(k, (0, 1.06, 0), 1.44, .72, .84, 0, 4, 2); [bogenf(k, (q * .36, 1.3, e * .432), .17, .32, 0 if e > 0 else PI, True) for q in (1, -1) for e in (1, -1)]; bx(k, EI2, (0, .9, .0), (.72, .09, .5), ohne=()); [bx(k, EIS, (-.28 + i * .14, .4, .1), (.03, .55, .03)) for i in range(5)]; [bx(k, EIS, (0, y, .1), (.7, .03, .03), ohne=()) for y in (.55, .75)]; flechtband(k, (0, 1.02, .5), 1.4, .08)
        k.st.append(k.st[-1] @ Matrix.Rotation(PI / 2, 4, 'Y')); stroh(k, .84, 1.44, 1.85, .85, .15, .16, 3, (), T, T, 'eber', .26); [giebel(k, .84, 1.85, .85, e * .72, e, (LIS, STE3), 'eber', .14) for e in (1, -1)]; k.st.pop()
    haus(k, (-.45, 0, -1.2), 1.3, 2.6, 1.05, 1.2, -PI / 2, 4, (), 'drache', 'drache', pr=(0,), fr=(-.9, .9), fl_=(-.8, 0, .8), fv=(0,), fh=(0,), rauch=.8, reich=True, ov=.2); steinturm(k, (1.35, 0, -1.15), 1.1, 2.7, .66, 1.6, T, True, 3); haus(k, (-1.4, 0, .75), .85, 1.35, .68, .8, 0, 3, (), 'schild', 'luke', tv=0, ov=.16, stuetz=False, kopf='ross'); brunnen58(k, (.8, 0, .55), .75, -.3); schildwand(k, (1.45, 0, 1.35), 3, -.1)
    lt(k, (.0, 0, .55), .1, T, 'krieger'); lt(k, (-.4, 0, 1.4), 1., T, 'krieger', 1, HAUT4); lt(k, (.4, 0, .1), -.6, GRA, 'frau', 1, HAUT3); [hang(k, (q * 1.42, .92, A + .3), .34, .62) for q in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def pfahlspeicher(k, p, B=.85, L=1.2, ry=0):
    """Kornspeicher auf Pfosten mit Steintellern gegen Mäuse"""
    with k.at(p, ry): [(k.rod(EI2, (a * (B / 2 - .08), 0, b * (L / 2 - .1)), (a * (B / 2 - .08), .3, b * (L / 2 - .1)), .05, 6), k.cyl(STE2, (a * (B / 2 - .08), .29, b * (L / 2 - .1)), .11, .04, 7)) for a in (1, -1) for b in (1, -1)]; k.st.append(k.st[-1] @ Matrix.Translation((0, .33, 0))); haus(k, (0, 0, 0), B, L, .58, .78, 0, 3, (), 'schild', 'luke', stuetz=False, kopf='ross', ov=.16, oz=.13, fr=(0,), fl_=(0,)); tuer58(k, (0, .06, L / 2 + .02), .26, .42, 0, T, False); k.st.pop(); [bx(k, EI3, (q * .09, .0, L / 2 + .2), (.03, .42, .03), (-.35, 0, 0)) for q in (1, -1)]; [bx(k, EI3, (0, .08 + i * .1, L / 2 + .17 - i * .036), (.2, .025, .03), ohne=()) for i in range(3)]
def n58_store_0(k):                                                     # Speicherhof: Kornscheune, Pfahlspeicher, Metfässer, Wollkarren
    bod(k, 4.4, 2.9, GND); haus(k, (-1.1, 0, -.4), 1.2, 1.9, .84, 1.05, -PI / 2, 4, (), 'eber', 'schild', pr=(0,), fr=(-.6, .6), fl_=(-.55, .55), fv=(0,), fh=(0,)); pfahlspeicher(k, (.75, 0, -.55)); schober58(k, (1.8, 0, -.75), .95); karren(k, (1.15, 0, .85), -PI / 2 + .2, .85, 'saecke'); [metfass(k, (x, 0, .85), 1., True, 0) for x in (-1.75, -1.4)]; metfass(k, (-1.575, .29, .85), .95, True, 0); [sck(k, (x, 0, z), 1., c) for x, z, c in ((-.35, .75, CR), (-.12, .9, T), (-.5, .98, CR))]; lt(k, (.3, 0, .95), .8, T, 'bauer', 1, HAUT2); fahne58(k, (2.0, 0, 1.15), 1.35, .44, .34); k.mark('spots', (0, 0, 1.25), PI)
def n58_wood_0(k):                                                      # Holzplatz: Bohlen spalten, Stapel, geschnitzter Eberpfahl in Arbeit
    bod(k, 4.4, 2.9, GND); schuppen(k, (-1.25, 0, -.6), 1.6, 1.15, .95); brt(k, (-1.25, 0, -.6), 5, .7, 1.2, 0, EI3, EI); stp(k, (.55, 0, -.85), 4, 5, 1.35, .1, 0, 0x7a5a3c, EI3); [bx(k, EI2, (x, 0, .4), (.12, .16, .4)) for x in (.15, 1.05)]; k.rod(0x8a6844, (-.15, .26, .4), (1.4, .26, .4), .12, 7); [k.cone(EIS, (x, .36, .4), .03, .14, 4) for x in (.35, .7)]; lt(k, (.62, 0, .85), PI, T, 'bar', 1, HAUT2); lt(k, (.62, 0, -.1), 0, GRA, 'kappe'); axe(k, (1.6, 0, .75), .4, .3); k.cyl(0x8a6844, (1.6, 0, .72), .16, .25, 8)
    [stange(k, EI2, (x, 0, .75), (x, .25, .75), .05, 5) for x in (-1.75, -.85)]; k.st.append(k.st[-1] @ Matrix.Translation((-.62, .32, .75)) @ Matrix.Rotation(PI / 2, 4, 'Z')); eberpfahl(k, (0, 0, 0), 1.05); k.st.pop(); lt(k, (-1.2, 0, 1.15), PI, 0xe8dcc0, 'bauer', 1, HAUT4); eiche(k, (1.85, 0, -.95), 1.25); fahne58(k, (2.0, 0, 1.15), 1.35, .44, .34); k.mark('spots', (0, 0, 1.25), PI)
def n58_stone_0(k):                                                     # Steinbruch: Kalksteinbank, Dreibein mit Rolle, behauene Quader, Ochsenkarren
    bod(k, 4.4, 2.9, GND); [k.rock(c, p, d, 13) for c, p, d in ((STE2, (-1.15, .34, -.75), (1.0, .85, .55)), (STE, (-.1, .24, -.95), (.75, .6, .4)), (tint(STE2, .92), (-1.8, .18, -.2), (.42, .5, .4)))]
    with k.at((1.0, 0, -.45)): [k.beam(EI2, (math.sin(a) * .5, 0, math.cos(a) * .5), (0, 1.6, 0), .075, .075, 0) for a in (.5, 2.6, 4.7)]; k.ball(EIS, (0, 1.5, 0), .08, 0); k.rod(ROPE, (0, 1.5, 0), (0, .72, 0), .012, 3); bx(k, STE3, (0, .45, 0), (.32, .27, .26), ohne=()); bx(k, T, (0, 1.52, 0), (.17, .15, .17), ohne=())
    [bx(k, STE3 if i % 2 else LIS, (1.45 + (i % 3) * .24, .2 * (i // 3), .15), (.22, .19, .24), ohne=(0,)) for i in range(5)]; karren(k, (-.85, 0, .75), PI / 2, .85, None); [bx(k, STE3, (-.85 + x, .25, .75), (.24, .18, .2), (0, .1, 0)) for x in (-.18, .12)]; ochs(k, (.42, 0, .75), PI / 2, 0xb0724a, .75); lt(k, (-.2, 0, .3), PI, T, 'bauer', 1, HAUT2); lt(k, (1.25, 0, .85), 1.2, 0x9a7a4e, 'bar', 1, HAUT4); [k.rock(GO, p, .09, 9) for p in ((-.55, .06, .2), (.2, .06, -.35))]; fahne58(k, (2.05, 0, 1.15), 1.35, .44, .34); k.mark('spots', (.2, 0, 1.25), PI)
def boot58(k, p, ry=0, s=1., c=EI):
    """Klinkerboot mit drei Plankengängen und zwei Riemen"""
    with k.at(p, ry, s):
        S = [(-.82, .02, .24), (-.55, .19, .1), (0, .26, .03), (.55, .19, .1), (.86, .015, .3)]
        for g, (a, b, o) in enumerate(((.45, .72, 0.), (.72, .9, .012), (.9, 1.0, .024))):
            for q in (1, -1): V = [(q * (w * a + o), -.1 + (.32 + y) * (g / 3) + y * .3, z) for z, w, y in S] + [(q * (w * b + o + .012), -.1 + (.32 + y) * ((g + 1) / 3) + y * .3, z) for z, w, y in S]; n = len(S); F = [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]; k.add(V, F + [f[::-1] for f in F], tint(c, (.85, 1, 1.1)[g]), jit=.04)
        fl(k, EI2, [(w * .6, .0, z) for z, w, y in S[::-1]] + [(-w * .6, .0, z) for z, w, y in S]); [k.tube(T, [(q * (w + .035), .22 + y * 1.3, z) for z, w, y in S], .024, 4, 't') for q in (1, -1)]; [bx(k, EI3, (0, .12, z), (.42, .03, .1), ohne=()) for z in (-.3, .2)]; [k.rod(EI3, (q * .1, .17, -.35), (q * .16, .2, .5), .014, 4) for q in (1, -1)]
def n58_harbor_0(k):                                                    # Hafen am Themse-Ufer: Speicherhalle, Bootshaus, Drehkran, Bohlenstege, Klinkerboote
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, EI2, (0, -.45, -.25), (4.35, .62, 1.05)); [bx(k, mix(EI3, EI, k.R()), (-2.05 + i * .273, .17, -.25), (.262, .03, 1.07), ohne=(0,)) for i in range(16)]; [stange(k, EI2, (-2.05 + i * .58, -1.4, .28), (-2.05 + i * .58, .34, .28), .06, 6, ende=True) for i in range(8) if abs(abs(-2.05 + i * .58) - 1.35) > .36]
    haus(k, (-.8, 0, -1.75), 1.25, 2.5, .92, 1.1, -PI / 2, 4, (), 'drache', 'eber', pr=(0,), fr=(-.85, .85), fl_=(-.8, 0, .8), fv=(0,), fh=(0,), rauch=.7, reich=True, ov=.22); haus(k, (1.45, 0, -1.65), .98, 1.6, .74, .9, 0, 3, (), 'schild', 'luke', tv=0, fr=(0,), fl_=(0,), kopf='ross', ov=.17, stuetz=False); [steg(k, x, .62, .25, 2.1, (EI, EI3), EI2) for x in (-1.35, 1.35)]; boot58(k, (.05, -.1, 1.15), .06, 1.1); boot58(k, (-2.0, -.1, 1.25), -.03, .72, EI3)
    with k.at((.55, .2, -.05)): k.beam(EI2, (0, 0, 0), (0, 1.25, 0), .09, .09, 0); k.beam(EI, (0, 1.15, -.3), (0, 1.5, .72), .06, .06, 0); k.rod(ROPE, (0, 1.48, .68), (0, .82, .68), .01, 3); ballen(k, (0, .62, .68), .8, 0xf4ecdc); bx(k, T, (0, .85, 0), (.12, .16, .12), ohne=())
    net(k, (1.5, .205, -.5), .7, .5, .1); [metfass(k, p, .9) for p in ((-2.0, .205, -.5), (-1.78, .205, -.35))]; ballen(k, (-.3, .205, -.45), 1., 0xf4ecdc); sck(k, (-.02, .205, -.5), 1., CR); lt(k, (-1.35, .22, .9), 0, T, 'bauer', 1, HAUT2); lt(k, (1.35, .22, 1.2), .2, GRA, 'kappe', 1, HAUT4); lt(k, (.22, .205, -.35), .6, 0xe8dcc0, 'frau', 1, HAUT3)
    for x, z in ((2.05, .75), (-.65, 2.0), (.75, 1.95)): [k.rod((0x7a9a45, 0x93ac54)[i % 2], (x + math.sin(i * 2.4) * .1, -.4, z + math.cos(i * 2.4) * .1), (x + math.sin(i * 2.4) * .17, .4 + .1 * (i % 3), z + math.cos(i * 2.4) * .17), .014, 3) for i in range(8)]; k.rod(0x7a5230, (x, .5, z), (x, .64, z), .026, 5)
    fahne58(k, (2.02, .19, .1), 1.5, .5, .38); fahne58(k, (-2.02, .19, .1), 1.5, .5, .38); k.mark('spots', (.1, .2, .1), 0)
# ====================================================================== Mauern: Erdwall mit Palisade
def n58_walls_c(k):                                                     # Eckbastion: Erdhügel, Pfahlkranz, kleines Wachdach
    k.ao = .6; k.aos = .45; lat(k, [(.54, 0), (.4, .5)], [WAL2], 8, cap=WEG, ph=PI / 8); [pfahl(k, (EI, EI3, EI2)[i % 3], math.sin(a) * .345, math.cos(a) * .345, .5 + .03 * (i % 2), .19, .44) for i, a in enumerate([j * TAU / 11 for j in range(11)])]
    for r in (0, PI / 2, PI, -PI / 2): rundschild(k, (math.sin(r) * .42, .74, math.cos(r) * .42), .115, r, T, CR, n=8)
    [stange(k, EI2, (a * .2, .5, b * .2), (a * .2, 1.42, b * .2), .035, 4) for a in (1, -1) for b in (1, -1)]; [stumpf(k, c, (0, y, 0), a, a, b, b, h, unten=y < 1.4) for c, y, a, b, h in ((STR, 1.36, .84, .5, .2), (STR3, 1.53, .56, .26, .2), (T, 1.7, .32, .004, .24))]
def n58_walls_a(k):                                                     # Mauerstück: Rasenwall mit Palisade
    k.ao = .6; k.aos = .3; h = .44; [fl(k, tint(WAL if e > 0 else WAL2, 1), [(0, 0, e * .29), (.75, 0, e * .29), (.75, h, e * .13), (0, h, e * .13)][::e]) for e in (1, -1)]; fl(k, WEG, [(0, h, .13), (.75, h, .13), (.75, h, -.13), (0, h, -.13)]); [pfahl(k, (EI, EI3, EI, EI2, EI3)[i], .075 + i * .15, 0, .5 + (.0, .04, .015, .05, .02)[i], .15, h - .02) for i in range(5)]; [fl(k, c, [(0, y, e * .068), (.75, y, e * .068), (.75, y + .06, e * .068), (0, y + .06, e * .068)][::e]) for y, c in ((.56, EI2), (.78, GO)) for e in (1, -1)]; [fl(k, tint(GO, .7), [(0, .84, 0), (.75, .84, 0), (.75, .84, e * .068), (0, .84, e * .068)][::-e]) for e in (1, -1)]
def n58_gates(k):                                                       # Torhaus der Burh: zwei Bohlentürme am Erdwall, darüber Wehrhalle mit gekreuzten Balken
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for q in (1, -1):
        with k.at((q * 1.95 - .27, 0, 0)): h = .44; [fl(k, WAL, [(0, 0, e * .29), (.54, 0, e * .29), (.54, h, e * .13), (0, h, e * .13)][::e]) for e in (1, -1)]; fl(k, WEG, [(0, h, .13), (.54, h, .13), (.54, h, -.13), (0, h, -.13)]); [pfahl(k, (EI, EI3, EI)[i], .09 + i * .18, 0, .5, .18, h - .02) for i in range(3)]
        with k.at((q * 1.2, 0, 0)):
            stumpf(k, WAL2, (0, 0, 0), .98, 1.36, .84, 1.06, .34); [bohlen(k, (0, .3, e * .46), .78, .98, 0 if e > 0 else PI) for e in (1, -1)]; [bohlen(k, (e * .39, .3, 0), .92, .98, e * PI / 2) for e in (1, -1)]; [stange(k, EI2, (a * .39, .3, b * .46), (a * .39, 1.3, b * .46), .05, 5) for a in (1, -1) for b in (1, -1)]; bx(k, EI2, (0, 1.26, 0), (.92, .07, 1.08), ohne=()); [fenst(k, (0, .72, e * .472), .14, .24, 0 if e > 0 else PI, None) for e in (1, -1)]
            for r, W, D in ((0, .9, .53), (PI, .9, .53), (PI / 2, 1.06, .45), (-PI / 2, 1.06, .45)):
                with k.at((0, 0, 0), r): bx(k, EI, (0, 1.33, D - .02), (W, .2, .035), ohne=(0,)); [rundschild(k, (x * W, 1.43, D + .002), .09, 0, T, (CR, GO)[i % 2], n=8) for i, x in enumerate((-.28, .28))]
            [stange(k, EI2, (a * .36, 1.3, b * .43), (a * .36, 1.86, b * .43), .035, 5) for a in (1, -1) for b in (1, -1)]; stroh(k, .78, .92, 1.8, .8, .14, .14, 3, (), T, T, 'eber', .2, dick=.09, bauch=.03); [fl(k, EI3, [(-.39, 1.8, e * .44), (.39, 1.8, e * .44), (0, 2.58, e * .44)][::e]) for e in (1, -1)]
    [bx(k, EI2, (q * .7, 0, 0), (.16, 1.26, .3)) for q in (1, -1)]; bx(k, EI2, (0, 1.22, 0), (1.56, .1, .62), ohne=()); [bohlen(k, (0, 1.32, e * .24), 1.5, .3, 0 if e > 0 else PI) for e in (1, -1)]; [flechtband(k, (0, 1.27, e * .316), 1.5, .08, 0 if e > 0 else PI) for e in (1, -1)]; [drache(k, (0, 1.465, e * .262), .13, T, 0 if e > 0 else PI) for e in (1, -1)]; [bx(k, T, (0, 1.6, e * .24), (1.5, .06, .05), ohne=()) for e in (1, -1)]; [flechtband(k, (q * .7, y, e * .156), .14, .09, 0 if e > 0 else PI, 1) for q in (1, -1) for y in (.4, .85) for e in (1, -1)]
    with k.part('door', (0, 0, 0)):
        for i in range(6): x = -.515 + i * .206; bx(k, (EI, EI3)[i % 2], (x, .03, 0), (.198, 1.12, .07), ohne=())
        for e in (1, -1): [bx(k, T, (0, y, e * .045), (1.22, .1, .02), ohne=()) for y in (.25, .85)]; [k.ball(GO2, (x, y, e * .06), .024, 0) for x in (-.5, -.17, .17, .5) for y in (.3, .9)]
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_58|fhome_58_\d(_[bc])?|uniq_58|n58_\w+)$', n)}
