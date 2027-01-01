# Volk 64 Seldschuken, frei nach der Geschichte: Anatolien im 12. und 13. Jahrhundert. Heller Haustein in glatten Lagen, achteckige Grabturm-Formen (Kümbet) mit spitzem türkisem Kegeldach auf abgeschrägtem Würfelsockel,
# hohe Torbauten mit tiefer Muqarnas-Nische, Bänder aus achtstrahligen Sternen, Rauten und Flechtmustern, Mauern mit halbrunden Strebetürmen. Filzjurten nur als Beiwerk (Lager, Stall, Schießplatz, Hirtenhof).
# Zeichen: Bogen und Pfeil. Keine Schrift, keine Mondsichel, keine Minarette. Bewusst anders als 12 (flache Bleikuppeln), 36 (Ziegel, gerippte Kuppeln), 23 (Lehm, Säulenhallen) und 15 (Jurtenlager).
# Die Spielerfarbe liegt im unteren Ring der Kegeldächer, in Dachbrüstungen, Torrahmen, Türen, Teppichen, Sonnensegeln und Fahnen. Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Karawanserei, alle Bauten, Mauern, Tor.
from imm import *
from mathutils import Matrix, Vector
from nations import qz, roskopf
from schlank import kiste, stange, schlauch
from kosaken import kanone, kugeln, pappel
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
HS, HS2, HS3, HS4 = 0xecdcba, 0xd2be96, 0xb09a74, 0xf8efd8                  # Haustein: Wand, Lage, Sockel, Gesims
TK, TK2, TK3 = 0x23a6a6, 0x14757c, 0x86d6cc                                 # türkise Kacheln: Dach, dunkel, hell
KO, WE, GO = 0x274a8c, 0xf7f1e2, 0xe0ac3c                                   # Kobalt, Fayenceweiß, Messing
HO, HO2, HOH, DU = 0x94673c, 0x64432b, 0xc09560, 0x2b211c                   # Holz, Innenschatten
FZ, FZ2, FZ3 = 0xf0e6d0, 0xd9c9a8, 0x8a6a4c                                 # Filz hell, Schatten, braun
LE, GND, PFL, PFL2, WEG = 0xd8c49a, 0xbfb27a, 0xe0d0aa, 0xcbb88e, 0xd3bd8a      # Lehmestrich, Steppe, Pflaster, Weg
KR, GRU, WAS = 0xa8352c, 0x5c8a48, 0x58b4c4                                 # Krapprot, Laub, Wasser
KAM, KAM2 = 0xc69a62, 0x8a6238
HAUT, HAUT2, HAUT3 = 0xdba67a, 0xbd8257, 0xecc09a
RO = (0x9a6236, 0xcfc6b8, 0x3c2a22, 0xc99a5c, 0x74452a)                      # Steppenpferde
def fl(k, c, P, m=None): k.add(P, [tuple(range(len(P)))], c, m or mt(c), jit=.02)      # eine Seite, Punkte gegen den Uhrzeigersinn
def two_(k, c, P): n = tuple(range(len(P))); k.add(P, [n, n[::-1]], c, mt(c), jit=.02)
class dreh:
    """with dreh(k, a): um die y-Achse gedreht weiterbauen"""
    def __init__(s, k, a, p=(0, 0, 0)): s.k = k; s.m = Matrix.Translation(p) @ Matrix.Rotation(a, 4, 'Y')
    def __enter__(s): s.k.st.append(s.k.st[-1] @ s.m)
    def __exit__(s, *a): s.k.st.pop()
VIER = (0, PI / 2, PI, -PI / 2)
# ---------- Muster (flach, Blick +z) ----------
def spitzP(w, h): r = w / 2; return [(-r, 0), (r, 0), (r, h - w * .72), (r * .66, h - w * .3), (0, h), (-r * .66, h - w * .3), (-r, h - w * .72)]
def bild(k, c, P, z=0.): fl(k, c, [(x, y, z) for x, y in P])
def raute(k, p, a, c, b=None): x, y, z = p; b = b or a; fl(k, c, [(x - a, y, z), (x, y - b, z), (x + a, y, z), (x, y + b, z)])
def stern(k, p, r, c=TK, c2=None):
    """Achtstrahliger Stern aus zwei verdrehten Quadraten, c2 = Kern"""
    x, y, z = p; q = r * .7071; fl(k, c, [(x - r, y, z), (x, y - r, z), (x + r, y, z), (x, y + r, z)]); fl(k, c, [(x - q, y - q, z + .003), (x + q, y - q, z + .003), (x + q, y + q, z + .003), (x - q, y + q, z + .003)]); c2 and raute(k, (x, y, z + .007), r * .46, c2)
def sternband(k, p, w, h=.14, n=None, grund=TK2, C=(WE, T), ry=0):
    """Kachelband: Sterne und Rauten im Wechsel; p = Mitte unten"""
    with k.at(p, ry):
        grund and qd(k, grund, (0, 0, 0), (w, h)); n = n or max(2, round(w / (h * 1.5)))
        q = min(h * .4, w / n * .46)
        for i in range(n): x = (i + .5) / n * w - w / 2; stern(k, (x, h / 2, .005), q, C[i % len(C)]) if i % 2 == 0 or n < 4 else raute(k, (x, h / 2, .005), q * .75, C[1 if C[0] == WE else 0], q * .9)
def flechtband(k, p, w, h=.13, n=None, c=HS4, c2=TK, grund=HS3, ry=0):
    """Zwei verschlungene Zickzackbänder"""
    with k.at(p, ry):
        grund and qd(k, grund, (0, 0, 0), (w, h)); n = n or max(2, round(w / (h * 1.5))); t = h * .2; u = w / n
        for e, col in ((0, c), (1, c2)):
            Y = lambda i: t * .9 if (i + e) % 2 == 0 else h - t * .9
            for i in range(n): x = i * u - w / 2; a, b = Y(i), Y(i + 1); z = .005 + .003 * ((i + e) % 2); fl(k, col, [(x, a - t * .7, z), (x + u, b - t * .7, z), (x + u, b + t * .7, z), (x, a + t * .7, z)])
def bogenzeichen(k, p, s=.2, c=WE, c2=GO, ry=0):
    """Wappen: gespannter Reflexbogen mit aufgelegtem Pfeil, Pfeil nach +x"""
    with k.at(p, ry, s):
        B = [(-.38, -.98), (-.22, -.86), (.2, -.62), (.34, -.3), (.2, 0), (.34, .3), (.2, .62), (-.22, .86), (-.38, .98)]; d = .095; R = [(x + d * (1 if i not in (0, 8) else .4), y) for i, (x, y) in enumerate(B)]; L = [(x - d * (1 if i not in (0, 8) else .4), y) for i, (x, y) in enumerate(B)]; [fl(k, c, [(*L[i], 0), (*R[i], 0), (*R[i + 1], 0), (*L[i + 1], 0)]) for i in range(8)]
        for a, b in (((-.38, -.95), (-.62, 0)), ((-.62, 0), (-.38, .95))): fl(k, c, [(a[0] - .025, a[1], .01), (a[0] + .03, a[1], .01), (b[0] + .03, b[1], .01), (b[0] - .025, b[1], .01)])
        qd(k, c2, (.06, -.05, .02), (1.4, .1)); fl(k, c2, [(.72, -.17, .02), (1.06, 0, .02), (.72, .17, .02)]); [fl(k, c2, [(-.66, y * .02, .02), (-.42, y * .02, .02), (-.52, y * .19, .02), (-.78, y * .19, .02)][::y]) for y in (1, -1)]
# ---------- Öffnungen ----------
def fen(k, p, w=.16, h=.3, ry=0, c=TK, gitter=True):
    """Spitzbogenfenster mit Steinrahmen, Kachelfeld im Bogen und Holzgitter"""
    with k.at(p, ry): bild(k, HS4, [(x, y - .03) for x, y in spitzP(w + .09, h + .1)], .005); bild(k, DU, spitzP(w, h), .01); s = h - w * .72; fl(k, c, [(-w / 2, s, .014), (w / 2, s, .014), (w * .33, h - w * .3, .014), (0, h, .014), (-w * .33, h - w * .3, .014)]); gitter and [qd(k, HOH, (x, 0, .015), (.016, s)) for x in (-w * .17, w * .17)]
def schlitz(k, p, ry=0, h=.24):
    with k.at(p, ry): qd(k, HS4, (0, -.03, .005), (.13, h + .06)); qd(k, DU, (0, 0, .01), (.06, h))
def tuer(k, p, w=.32, h=.62, ry=0, c=T, stufe=True):
    """Tür im Spitzbogen: Steinrahmen, Sternfeld, Blatt in Spielerfarbe mit Messingstern"""
    with k.at(p, ry):
        bx(k, HS4, (0, 0, .0), (w + .16, h + .14, .05), ohne=(0, 3)); s = h - w * .55; bild(k, TK2, spitzP(w + .05, h + .05), .03); bild(k, c, [(-w / 2, 0), (w / 2, 0), (w / 2, s), (-w / 2, s)], .035); qd(k, HO2, (0, 0, .039), (.018, s)); [stern(k, (q * w * .25, s * .62, .04), w * .15, GO) for q in (1, -1)]; [qd(k, HOH, (q * w * .25, .05, .04), (w * .32, s * .28)) for q in (1, -1)]; stern(k, (0, s + w * .2, .035), w * .17, WE); stufe and bx(k, HS3, (0, 0, .13), (w + .22, .05, .22))
def nische(k, p, w=.26, h=.5, ry=0, c=HS2, rand=HS4, st=None):
    """Blendnische"""
    with k.at(p, ry): rand and bild(k, rand, [(x, y - .0) for x, y in spitzP(w + .07, h + .05)], .005); bild(k, c, spitzP(w, h), .01); st and stern(k, (0, h * .5, .015), w * .27, st)
def portal(k, p, w=1.2, h=1.8, d=.5, ow=.62, oh=1.3, ry=0, m=4, tief=.8, hinten=False, durch=False, zeichen=False):
    """Hoher Torbau mit Muqarnas-Nische: gestufte Reihen kleiner Zellen schließen den Bogen; Rahmen aus Spielerfarbe und Sternen. p = Mitte unten, Front bei z + d/2; durch = keine Tür (freier Durchgang bis zur Rückwand)"""
    with k.at(p, ry):
        z0, W, a, dn, ys = d / 2, w / 2, ow / 2, d * tief, oh * .58; kiste(k, HS, (0, 0, 0), (w, h, d), ohne=(0, 1, 2)); Q = lambda x0, x1, y0, y1, c=HS, z=0.: fl(k, c, [(x0, y0, z0 + z), (x1, y0, z0 + z), (x1, y1, z0 + z), (x0, y1, z0 + z)])
        Q(-W, -a, 0, oh); Q(a, W, 0, oh); Q(-W, W, oh, h); S = lambda s: [(a * s, z0), (a * s, z0 - dn * .45 * s), (a * .5 * s, z0 - dn * s), (-a * .5 * s, z0 - dn * s), (-a * s, z0 - dn * .45 * s), (-a * s, z0)]; Y = [ys + (oh - ys) * (j / m) ** .85 for j in range(m + 1)]; sc = [1.] + [1 - ((j + .75) / (m + .35)) ** 1.25 for j in range(m)]
        for j in range(m + 1):
            P = S(sc[j]); y0, y1 = (0, Y[0]) if j == 0 else (Y[j - 1], Y[j])
            for i in range(5): (xa, za), (xb, zb) = P[i], P[i + 1]; c = HS2 if j == 0 else ((TK, WE), (WE, TK2), (T, WE), (WE, TK))[(j - 1) % 4][i % 2]; fl(k, c, [(xb, y0, zb), (xa, y0, za), (xa, y1, za), (xb, y1, zb)])
            if j:
                V = S(sc[j - 1]); [fl(k, HS3, [(V[i][0], y0, V[i][1]), (V[i + 1][0], y0, V[i + 1][1]), (P[i + 1][0], y0, P[i + 1][1]), (P[i][0], y0, P[i][1])]) for i in range(5)]
                for i in range(5): (xa, za), (xb, zb) = P[i], P[i + 1]; g = .03 if i in (0, 4) else 0; two_(k, GO if j == 1 else HS4, [(xa, y0 + .002, za), (xb, y0 + .002, zb), ((xa + xb) / 2 * (1 - g), y0 - (oh - ys) / m * .42, (za + zb) / 2 + .012)])
                [Q(min(e * a * sc[j], e * a), max(e * a * sc[j], e * a), y0, y1, HS4) for e in (1, -1)]
        P = S(sc[m]); fl(k, HS3, [(x, oh, z) for x, z in P])
        if not durch: tuer(k, (0, 0, z0 - dn + .012), min(ow * .5, .4), min(.68, ys - .15), 0, T, False)
        r = (W - a); f = min(.09, r * .3); [Q(e * (W - f * .75) - f / 2, e * (W - f * .75) + f / 2, .06, h - f * .3, T, .008) for e in (1, -1)]; Q(-W + f * 1.25, W - f * 1.25, h - f * 1.3, h - f * .3, T, .008); u = r - f * 1.7; n = max(4, round(oh / (u * 1.1)))
        if u > .06:
            for e in (1, -1):
                x = e * (a + u * .55); Q(x - u * .4, x + u * .4, .12, oh, TK2, .006)
                for i in range(n): y = .12 + (i + .5) / n * (oh - .12); stern(k, (x, y, z0 + .011), u * .32, (WE, T)[i % 2]) if i % 2 == 0 else raute(k, (x, y, z0 + .011), u * .26, TK3)
        b = h - f * 1.5 - oh
        if zeichen and b > .3: Q(-W + f * 1.6, W - f * 1.6, oh + .05, h - f * 1.6, TK2, .006); bogenzeichen(k, (0, oh + .05 + (b - .05) / 2, z0 + .012), b * .4); [stern(k, (e * (W - f * 1.6 - .13), oh + .05 + (b - .05) / 2, z0 + .012), .09, WE, T) for e in (1, -1)]
        elif b > .1: sternband(k, (0, oh + .04, z0 + .006), w - f * 3.2, b - .06, 3, TK2, (WE, T))
        for e in (1, -1): lat(k, [(.05, 0), (.036, .06), (.034, h - .12), (.055, h - .02), (.055, h)], [HS3, HS4, HS4, HS4], 6, (e * W, 0, z0), cap=False)
        bx(k, HS4, (0, h, 0), (w + .16, .08, d + .14), ohne=()); bx(k, T, (0, h + .08, 0), (w + .04, .05, d + .04)); n = max(3, round(w / .24))
        for i in range(n): x = ((i + .5) / n - .5) * w; two_(k, TK, [(x - w / n * .46, h + .13, z0 - .03), (x + w / n * .46, h + .13, z0 - .03), (x + w / n * .3, h + .25, z0 - .03), (x, h + .33, z0 - .03), (x - w / n * .3, h + .25, z0 - .03)])
        if hinten: [nische(k, (x, h * .3, -z0), w * .22, h * .4, PI, HS2, HS4, TK) for x in (-w * .24, w * .24)]
# ---------- Kegeldach und Kümbet ----------
def kegeldach(k, p, r, h, n=8, c=TK, ring=T, ph=None, knauf=True, zack=True, anteil=.27):
    """Spitzes Kegeldach: unten Ring in Spielerfarbe, heller Grat, darüber türkise Kacheln, Kugelspitze aus Messing"""
    ph = PI / n if ph is None else ph; q = lambda t: (r * (1 - t) ** 1.0 + .012, h * t); a = anteil
    with k.at(p):
        lat(k, [(r * .8, -.03), (r + .012, -.01), q(0)], [HS3, HS4], n, ph=ph, cap=False); lat(k, [q(0), q(a)], ring, n, ph=ph, cap=False, m=mt(ring)); lat(k, [(q(a)[0] + .014, q(a)[1] - .012), (q(a)[0] + .008, q(a)[1] + .022 * h + .012)], WE, n, ph=ph, cap=False); lat(k, [q(a), q(.68), (.012, h)], [c, tint(c, 1.1)], n, ph=ph, cap=False)
        if zack:
            for i in range(n):
                with dreh(k, (i + .5) * TAU / n + ph): ap = math.cos(PI / n); f = lambda t, x: (x * math.tan(PI / n) * ap * (r * (1 - t)), h * t + .008, ap * r * (1 - t) + .02); fl(k, WE, [f(.05, -.5), f(.05, .5), f(a * .8, 0)])
        if knauf: k.rod(GO, (0, h - .04, 0), (0, h + .2, 0), .016, 4); k.ball(GO, (0, h + .05, 0), .045, 0); k.ball(GO, (0, h + .15, 0), .032, 0)
def achteck(k, p, r, h, sock=.34, n=8, c=HS, wuerfel=True):
    """Würfelsockel mit abgeschrägten Ecken, darauf achteckiger Körper"""
    with k.at(p):
        ap = r * math.cos(PI / 8); o = r * math.sin(PI / 8)
        if wuerfel:
            u = .12 if sock > .2 else 0; u and bx(k, HS3, (0, 0, 0), (2 * ap + .16, .12, 2 * ap + .16)); s = ap + .02; bx(k, HS2, (0, u, 0), (2 * s, sock - u, 2 * s), ohne=(0, 1)); y1 = sock + (s - o) * .75
            for a in VIER:
                with dreh(k, a): fl(k, HS2, [(-s, sock, s), (s, sock, s), (o, y1, ap), (-o, y1, ap)]); fl(k, HS, [(s, sock, s), (ap, y1, o), (o, y1, ap)])
        else: lat(k, [(r * 1.08, 0), (r * 1.08, .14), (r, .17)], HS3, 8, ph=PI / 8, cap=False); y1 = .1
        lat(k, [(r, y1 - .02), (r, h)], c, 8, ph=PI / 8, cap=False, jit=.02); return y1
def kuembet(k, p, r=.6, h=1.3, hd=1.0, sock=.34, tuer_=True, fenster=(2, 4, 6), wuerfel=True, zeichen=False, band=True, ry=0, zack=True, nische_=True):
    """Achteckiger Turmbau mit Blendnischen, Sternband, ausladendem Gesims und Kegeldach. Seiten zählen ab +z gegen den Uhrzeigersinn"""
    with k.at(p, ry):
        y1 = achteck(k, (0, 0, 0), r, h, sock, 8, HS, wuerfel); ap = r * math.cos(PI / 8); b = 2 * r * math.sin(PI / 8); bh = min(.16, b * .34); yb = h - bh - .05
        for i in range(8):
            with dreh(k, i * TAU / 8):
                if tuer_ and i == 0: tw = min(.34, b * .62); wuerfel and bx(k, HS, (0, 0, ap * .9), (tw + .2, max(.8, y1 + .06), ap * .2 + .12)); tuer(k, (0, .0, ap + .062 if wuerfel else ap + .004), tw, .62)
                elif i in fenster: fen(k, (0, max(y1 + .1, (y1 + yb) / 2 - .16), ap), min(.2, b * .36), min(.36, yb - y1 - .16))
                elif nische_ and yb - y1 > .3: nische(k, (0, y1 + .06, ap), b * .52, yb - y1 - .14, 0, HS2, HS4, (TK, T)[i // 2 % 2] if b > .4 else None)
                if band: sternband(k, (0, yb, ap + .004), b * .99, bh, 2 if b < .36 else 3, TK2, (WE, T))
        lat(k, [(r, h - .04), (r * 1.13, h + .05), (r * 1.13, h + .11)], [HS4, HS4], 8, ph=PI / 8, cap=False); kegeldach(k, (0, h + .11, 0), r * 1.17, hd, 8, zack=zack)
        if zeichen:
            with k.at((0, h * .72, ap + .01)): bogenzeichen(k, (0, 0, 0), b * .34, TK2)
# ---------- Haus, Mauer, Strebeturm ----------
def lagen(k, w, h, d, y0=.16, n=8, c=(HS2, HS4), frei=((), (), (), ())):
    """Einzelne vorstehende Quader an allen vier Seiten, weichen Fenstern und Türen aus (frei je Seite: Mitte, halbe Breite)"""
    for i in range(n):
        s = i % 4; L = w if s % 2 == 0 else d; q = k.R(.16, .26); u = k.R(-.44, .44) * (L - q); y = k.R(y0, h - .32)
        for _ in range(12):
            if all(abs(u - a) > b + q / 2 + .02 for a, b in frei[s]): break
            u = k.R(-.44, .44) * (L - q)
        else: continue
        with dreh(k, s * PI / 2): kiste(k, c[i % 2], (u, y, (d if s % 2 == 0 else w) / 2), (q, .1, .022 + .007 * (i // 4)), ohne=(0, 3))
def flachdach(k, w, d, h, hoch=.13, farbe=T):
    """Flaches Erddach, umlaufende Brüstung in Spielerfarbe auf hellem Gesims"""
    bx(k, HS4, (0, h, 0), (w + .12, .06, d + .12), ohne=()); bx(k, LE, (0, h + .06, 0), (w - .1, .012, d - .1)); y = h + .06; t = .1; [bx(k, farbe, (0, y, e * (d / 2 - t / 2 + .02)), (w + .04, hoch, t)) for e in (1, -1)]; [bx(k, farbe, (e * (w / 2 - t / 2 + .02), y, 0), (t, hoch, d - 2 * t + .04)) for e in (1, -1)]
def tonne(k, w, L, h, dh, c=HS2, ry=0, n=6, band=T):
    """Steinernes Tonnendach, Achse entlang z, mit farbigem Gurtband"""
    with dreh(k, ry):
        P = [(-math.cos(i / n * PI) * (w / 2 + .07), h + math.sin(i / n * PI) * dh) for i in range(n + 1)]; Z = [-L / 2 - .07, -L * .3, -L * .12, L * .12, L * .3, L / 2 + .07]
        for i in range(n):
            (x0, y0), (x1, y1) = P[i], P[i + 1]
            for j in range(5): fl(k, band if j % 2 else c, [(x0, y0, Z[j]), (x0, y0, Z[j + 1]), (x1, y1, Z[j + 1]), (x1, y1, Z[j])])
        for e in (1, -1): V = [(x, y, e * (L / 2 + .07)) for x, y in P]; fl(k, HS, V[::-1] if e > 0 else V)
        bx(k, HS4, (0, h - .05, 0), (w + .16, .055, L + .16), ohne=())
def haus(k, p, w=1.4, h=.95, d=1.0, ry=0, tv=0, fv=(), fh=(0,), fr=(), fl_=(), dach='flach', band=True, fy=.36, tc=T, rauch=None, hd=.7, steine=8, offen=None):
    """Bau aus glattem Haustein; tv = Lage der Tür, fv, fh, fr, fl_ = Fenster vorn, hinten, rechts, links; dach = flach | tonne | tonnez | zelt | None"""
    with k.at(p, ry):
        bx(k, HS3, (0, 0, 0), (w + .08, .13, d + .08)); bx(k, HS, (0, .13, 0), (w, h - .13, d), ohne=(0, 1)); steine and lagen(k, w, h, d, .16, steine, frei=[f + (offen or {}).get(j, []) for j, f in enumerate(([(x, .14) for x in fv] + ([(tv, .28)] if tv is not None else []), [(-q, .13) for q in fr], [(-x, .13) for x in fh], [(q, .13) for q in fl_]))]); z = d / 2 + .004
        if tv is not None: tuer(k, (tv, 0, d / 2 + .02), min(.34, w * .4), min(.64, h - .2), 0, tc)
        [fen(k, (x, fy, d / 2)) for x in fv]; [fen(k, (x, fy, -d / 2), .15, .27, PI) for x in fh]; [fen(k, (w / 2, fy, q), .15, .27, PI / 2) for q in fr]; [fen(k, (-w / 2, fy, q), .15, .27, -PI / 2) for q in fl_]
        if band and h > .85: sternband(k, (0, h - .15, z), w * .99, .12)
        if dach == 'flach': flachdach(k, w, d, h)
        elif dach == 'tonne': tonne(k, w, d, h, min(w * .36, .5))
        elif dach == 'tonnez': tonne(k, d, w, h, min(d * .36, .5), ry=PI / 2)
        elif dach == 'zelt': zeltdach(k, (0, h, 0), w, d, hd)
        if rauch: x, q = rauch; bx(k, HS2, (x, h, q), (.18, .42, .18)); bx(k, HS4, (x, h + .42, q), (.24, .05, .24), ohne=()); bx(k, DU, (x, h + .47, q), (.1, .008, .1)); k.mark('smoke', (x, h + .52, q))
def zeltdach(k, p, w, d, h, over=.1, knauf=True):
    """Vierseitiges Steildach, unten Spielerfarbe, oben türkise Kacheln"""
    with k.at(p):
        W, D = w + 2 * over, d + 2 * over; g = .3; bx(k, HS4, (0, -.03, 0), (W, .05, D), ohne=()); stumpf(k, T, (0, .02, 0), W, D, W * (1 - g), D * (1 - g), h * g); stumpf(k, WE, (0, h * g - .005, 0), W * (1 - g) + .03, D * (1 - g) + .03, W * (1 - g) - .02, D * (1 - g) - .02, .035); stumpf(k, TK, (0, .02 + h * g, 0), W * (1 - g), D * (1 - g), .02, .02, h * (1 - g))
        if knauf: k.rod(GO, (0, h, 0), (0, h + .19, 0), .015, 4); k.ball(GO, (0, h + .06, 0), .042, 0); k.ball(GO, (0, h + .15, 0), .03, 0)
def strebe(k, p, r=.2, h=1.0, n=10, hut=.32):
    """Runder Strebeturm vor der Mauer, kleiner Kegelhut in Spielerfarbe"""
    lat(k, [(r * 1.14, 0), (r * 1.1, .14), (r, .17), (r, h - .06), (r * 1.14, h), (r * 1.14, h + .06)], [HS3, HS3, HS, HS4, HS4], n, p, cap=False); lat(k, [(r * 1.2, h + .06), (.02, h + .06 + hut)], T, n, p, cap=False); x, y, z = p; k.ball(GO, (x, y + h + .08 + hut, z), .028, 0)
def mauer(k, a, b, h=1.0, t=.22, zinnen=True, band=False):
    """Hofmauer von a nach b (x, z), Außenseite rechts der Laufrichtung (+z bei Lauf nach +x)"""
    L = math.dist(a, b); ry = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), ry):
        bx(k, HS3, (0, 0, 0), (L, .14, t + .07)); bx(k, HS, (0, .14, 0), (L, h - .14, t), ohne=(0, 1)); bx(k, HS4, (0, h, 0), (L, .05, t + .06), ohne=()); band and [sternband(k, (0, h - .17, t / 2 + .004), L, .13), sternband(k, (0, h - .17, -t / 2 - .004), L, .13, ry=PI)]
        for i in range(max(2, round(L / .4))): q = k.R(.15, .24); e = (1, -1)[i % 2]; kiste(k, (HS2, HS4)[i % 3 == 0], (k.R(-.45, .45) * (L - q), k.R(.18, h - .3), e * t / 2), (q, .09, .022 + .006 * (i % 5)))
        if zinnen:
            m = max(1, round(L / .3)); u = L / m
            for i in range(m): x = (i + .5) * u - L / 2; w = u * .3; V = [(x - w, h + .05), (x + w, h + .05), (x + w, h + .16), (x, h + .27), (x - w, h + .16)]; z = t / 2; k.add([(a_, b_, e) for e in (z, z - .09) for a_, b_ in V], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (1, 6, 7, 2), (0, 4, 9, 5), (2, 7, 8, 3), (4, 3, 8, 9)], (HS4, T)[i % 3 == 1], mt((HS4, T)[i % 3 == 1]), jit=.02)
def spitzbogen(a, ys, n=3): return [(-a, ys)] + [(-a * math.cos(i / n * PI / 2) ** 1.2, ys + a * 1.25 * math.sin(i / n * PI / 2)) for i in range(1, n)] + [(0, ys + a * 1.3)] + [(a * math.cos(i / n * PI / 2) ** 1.2, ys + a * 1.25 * math.sin(i / n * PI / 2)) for i in range(n - 1, 0, -1)] + [(a, ys)]
def arkade(k, p, L, h, n, ry=0, tief=.42, dach=True, rueck=True, c=HS):
    """Bogengang: n Spitzbögen auf achteckigen Pfeilern, Rückwand im Schatten; p = Mitte vorn unten, Gang reicht nach hinten (−z)"""
    with k.at(p, ry):
        u = L / n; a = u / 2 - .06; ys = h - a * 1.3 - .1
        for i in range(n):
            x = -L / 2 + (i + .5) * u; A = [(x + X, y) for X, y in spitzbogen(a, ys)]; m = len(A) - 1; [fl(k, c, [(*A[j], 0), (*A[j + 1], 0), (A[j + 1][0], h, 0), (A[j][0], h, 0)]) for j in range(m)]; k.add([(X, y, z) for z in (0, -.12) for X, y in A], [(j + 1, j, m + 1 + j, m + 2 + j) for j in range(m)], HS2, jit=.02)
        for i in range(n + 1): x = -L / 2 + i * u; b, e = max(x - .06, -L / 2), min(x + .06, L / 2); fl(k, c, [(b, ys, 0), (e, ys, 0), (e, h, 0), (b, h, 0)]); q = min(max(x, -L / 2 + .055), L / 2 - .055); lat(k, [(.075, 0), (.05, .07), (.048, ys - .07), (.072, ys)], [HS3, HS4, T], 6, (q, 0, -.055), cap=False)
        rueck and qd(k, DU, (0, .05, -tief + .015), (L, h - .06)); dach and (bx(k, HS4, (0, h, -tief / 2), (L + .06, .06, tief + .06), ohne=()), bx(k, T, (0, h + .06, -.02), (L, .1, .09)))
# ---------- Beiwerk ----------
def fahne64(k, p, h=1.6): mast(k, p, h, .6, .42)
def behang(k, p, w=.36, h=.62, ry=0, s=None):
    """Wandbehang in Spielerfarbe mit Bogen und Pfeil"""
    with k.at(p, ry): hang(k, (0, 0, 0), w, h, tail=1); bogenzeichen(k, (-.01, -h * .46, .05), s or w * .3)
def jurte(k, p, r=.55, ry=0, s=1., c=T):
    """Filzjurte: helle Wand mit Webband, flaches Kuppeldach mit farbigem Filz, Rauchkranz, bemalte Holztür"""
    with k.at(p, ry, s):
        h = r * .72; lat(k, [(r, 0), (r * 1.02, h)], FZ, 12, cap=False); lat(k, [(r * 1.03, h * .62), (r * 1.04, h * .84)], KR, 12, cap=False); lat(k, [(r * 1.1, h * .95), (r * .98, h + r * .2), (r * .66, h + r * .46), (r * .28, h + r * .6)], [FZ2, c, FZ], 12, cap=False, m=None) if False else [lat(k, [A, B], q, 12, cap=False, m=mt(q)) for A, B, q in (((r * 1.1, h * .94), (r * 1.0, h + r * .16), FZ2), ((r * 1.0, h + r * .16), (r * .68, h + r * .45), c), ((r * .68, h + r * .45), (r * .28, h + r * .6), FZ))]
        lat(k, [(r * .3, h + r * .58), (r * .3, h + r * .68), (r * .18, h + r * .68)], HO, 8, cap=DU); [raute(k, (math.sin(a) * 0, h * .3, r * 1.02), .001, KR) for a in ()]
        for i in range(12):
            if i in (0, 11): continue
            with dreh(k, (i + .5) * TAU / 12): raute(k, (0, h * .73, r * 1.035 * math.cos(PI / 12) + .014), r * .09, WE)
        for i in range(4):
            a = i * PI / 2 + PI / 4; P = lambda q, y: (math.sin(a) * q * r, y, math.cos(a) * q * r); k.rod(ROPE, P(.3, h + r * .66), P(1.03, h + r * .17), .012, 3); k.rod(ROPE, P(1.1, h * .95), P(1.42, .0), .012, 3)
        w = r * .5; bx(k, HO2, (0, 0, r * .97), (w + .1, h * 1.02, .08)); bx(k, c, (0, .02, r * .985), (w, h * .92, .08)); stern(k, (0, h * .5, r * .985 + .046), w * .3, GO)
def teppich(k, p, w=.8, d=.5, ry=0, c=T, y=.062):
    """Anatolischer Knüpfteppich: Rand, Stern und Rauten"""
    with k.at((p[0], p[1] + y, p[2]), ry): qz(k, KR if c == T else T, (0, 0, 0), (w, d)) if False else flach(k, KR, [(-w / 2, d / 2), (w / 2, d / 2), (w / 2, -d / 2), (-w / 2, -d / 2)], 0); a, b = w / 2 - .05, d / 2 - .05; flach(k, c, [(-a, b), (a, b), (a, -b), (-a, -b)], .006); [flach(k, WE, [(x - q, 0), (x, q), (x + q, 0), (x, -q)], .012) for x, q in ((0, b * .8), (-w * .3, b * .5), (w * .3, b * .5))]
def lt(k, p, ry=0, c=T, art='fell', s=1., haut=HAUT):
    """Zierfigur: fell = Pelzmütze · spitz = hoher Filzhut · tuch = Turbantuch · frau = Schleier mit Stirnband · bar"""
    with k.at(p, ry, s):
        leute(k, (0, 0, 0), 0, c, haut); lat(k, [(.093, .185), (.09, .215)], KR if c == T else T, 6, cap=False)
        if art == 'fell': lat(k, [(.07, .415), (.088, .455), (.07, .505), (0, .52)], [0x6a4a32, 0x7a583c, T], 7)
        elif art == 'spitz': lat(k, [(.075, .42), (.078, .45), (.02, .6), (0, .62)], [0x6a4a32, WE, WE], 7)
        elif art == 'tuch': lat(k, [(.066, .415), (.085, .45), (.05, .49), (0, .5)], WE if c != WE else T, 7)
        elif art == 'frau': lat(k, [(.07, .33), (.064, .42), (.05, .46), (0, .475)], TK3 if c == T else T, 7, (0, 0, -.014)); lat(k, [(.066, .435), (.063, .452)], GO, 7, (0, 0, -.01), cap=False)
        else: k.ball(0x2e2018, (0, .425, -.012), .055, 0)
def kamel(k, p, ry=0, s=1., last=True, c=KAM):
    """Ruhendes Kamel mit untergeschlagenen Beinen, gewebter Decke und zwei Warenballen"""
    with k.at(p, ry, s):
        k.blob(c, (0, .2, 0), (.17, .17, .36), 1, .03); k.blob(tint(c, 1.06), (0, .39, -.04), (.09, .12, .14), 0, .03); [k.box(tint(c, .86), (x * .15, 0, z), (.08, .1, .26), b=.02) for x in (1, -1) for z in (.2, -.2)]
        k.tube(c, [(0, .2, .28), (0, .2, .45), (0, .34, .56), (0, .58, .56)], [.095, .075, .058, .05], 6); k.blob(c, (0, .62, .64), (.055, .058, .115), 0, 0); k.ball(tint(c, .8), (0, .6, .74), (.04, .036, .03), 0); [k.cone(c, (q * .04, .66, .56), .018, .055, 4) for q in (1, -1)]; k.tube(tint(c, .7), [(0, .24, -.34), (.04, .12, -.42), (.06, .03, -.36)], [.02, .018, .03], 4); lat(k, [(.066, 0), (.066, .02)], KR, 6, (0, .615, .67), rx=PI / 2, cap=False)
        q = .19; V = [(x, y, z) for z in (-.17, .13) for x, y in ((-q - .02, .1), (-q, .3), (-.07, .47), (.07, .47), (q, .3), (q + .02, .1))]; k.add(V, [(i, i + 6, i + 7, i + 1) for i in range(5)], T, 't', jit=.02); [two_(k, GO, [(e * (q + .023), .1, -.17), (e * (q + .023), .1, .13), (e * (q + .02), .135, .13), (e * (q + .02), .135, -.17)]) for e in (1, -1)]
        if last: [(k.box(cc, (e * .27, .1, -.02), (.16, .2, .3), (0, 0, -e * .08), b=.03), k.box(ROPE, (e * .27, .095, -.02), (.17, .215, .03), (0, 0, -e * .08), b=0)) for e, cc in ((1, 0xe6d6b2), (-1, 0xb5583c))]
def lastkamel(k, p, ry=0, s=1.):
    nag(k, p, ry, KAM, s, True, KAM2, 'camel')
    with k.at(p, ry, s): [k.box(cc, (e * .23, .46, -.02), (.13, .18, .28), b=.02) for e, cc in ((1, 0xe6d6b2), (-1, 0xb5583c))]
def ross(k, p, ry=0, c=RO[0], s=.8, decke_=True): nag(k, p, ry, c, s, decke_, 0x2a1d16, 'pony')
def krug(k, p, s=1., c=TK): topf(k, p, s, c, WE, 1)
def becken(k, p, r=.42, strahl=True):
    """Achteckiges Becken mit Kachelrand"""
    lat(k, [(r * 1.06, 0), (r * 1.02, .2), (r * .8, .2), (r * .8, .13)], [TK2, WE, HS2], 8, p, PI / 8, cap=WAS); x, y, z = p
    for i in range(8):
        with dreh(k, i * TAU / 8, p): raute(k, (0, .1, r * 1.04 * math.cos(PI / 8) + .012), .05, (WE, T)[i % 2])
    if strahl: lat(k, [(.05, 0), (.03, .28), (.1, .33), (.09, .35)], HS4, 7, (x, y + .1, z), cap=WAS); k.ball(0xd8f2f2, (x, y + .5, z), (.035, .07, .035), 0)
def brunnenhaus(k, p, w=.86, h=1.35, hd=.85, ry=0, wasser_=True):
    """Pavillon des Innenhofs: vier Pfeiler mit Spitzbögen, darin ein Brunnen, oben Sternband und spitzes Pyramidendach"""
    with k.at(p, ry):
        a = w / 2; t = .17; ys = h * .45; bx(k, HS3, (0, 0, 0), (w + .2, .1, w + .2)); [bx(k, HS, (x * (a - t / 2), .1, z * (a - t / 2)), (t, ys - .1, t)) for x in (1, -1) for z in (1, -1)]
        for r in VIER:
            with dreh(k, r):
                A = spitzbogen(a - t, ys, 3); m = len(A) - 1; yt = h - .16; [fl(k, HS, [(*A[j], a), (*A[j + 1], a), (A[j + 1][0], yt, a), (A[j][0], yt, a)]) for j in range(m)]; k.add([(X, y, z) for z in (a, a - .14) for X, y in A], [(j + 1, j, m + 1 + j, m + 2 + j) for j in range(m)], TK3, jit=.02); [fl(k, HS, [(e * a - (t if e > 0 else 0), ys, a), (e * a + (t if e < 0 else 0), ys, a), (e * a + (t if e < 0 else 0), yt, a), (e * a - (t if e > 0 else 0), yt, a)]) for e in (1, -1)]; sternband(k, (0, yt, a + .001), w, .16, 5)
        bx(k, DU, (0, h - .2, 0), (w - .06, .03, w - .06), ohne=()); zeltdach(k, (0, h + .03, 0), w, w, hd, .09)
        if wasser_: lat(k, [(.2, .1), (.19, .32), (.13, .32), (.13, .27)], [TK2, WE, HS2], 8, ph=PI / 8, cap=WAS)
def segel(k, p, w=1., d=.8, h=.9, ry=0, n=5):
    """Sonnensegel auf vier Stangen"""
    with k.at(p, ry): [k.rod(HO2, (q * w * .47, 0, z), (q * w * .47, h if z < 0 else h - .16, z), .022, 5) for q in (1, -1) for z in (-d / 2 + .04, d / 2 - .04)]; awn(k, (0, h + .02, -d / 2), w, d, .18, n, c2=WE)
def stand(k, p, ry=0, art=0, w=.95):
    """Basarstand: 0 Gewürze, 1 Fayence, 2 Teppiche, 3 Granatäpfel und Trauben"""
    with k.at(p, ry):
        bx(k, HO, (0, .27, .05), (w, .05, .5), ohne=()); bx(k, HO2, (0, 0, .05), (w * .9, .27, .4)); flechtband(k, (0, .06, .256), w * .88, .15, 6, WE, T, TK2); segel(k, (0, 0, .03), w + .12, .8, .98)
        if art == 0: [(k.cyl(HO2, (x, .32, .08), .1, .05, 7), k.cone(c, (x, .37, .08), .09, .13, 7)) for x, c in ((-.33, 0xd8902c), (-.11, KR), (.11, 0x8a7a34), (.33, 0xe2b83c))]
        elif art == 1: [krug(k, (x, .32, z), .62, c) for x, z, c in ((-.34, .1, TK), (-.12, .02, KO), (.12, .12, WE), (.33, .03, TK))]
        elif art == 2: [k.rod(c, (x, .37 + y, -.12), (x, .37 + y, .26), .055, 6, m=mt(c)) for x, y, c in ((-.34, 0, KR), (-.21, 0, T), (-.08, 0, KO), (-.27, .09, T), (.12, 0, KR))]; two_(k, T, [(.2, .8, .33), (.44, .8, .33), (.44, .34, .335), (.2, .34, .335)]); stern(k, (.32, .57, .345), .08, WE, KR)
        else: [korb(k, (x, .32, .08), .85, c) for x, c in ((-.3, KR), (0, 0x6a3a78), (.3, 0xe2b83c))]
def feld_(k, p, w, d): sand(k, p, w, d, WEG)
def garten(k, p, w=1., d=.5, ry=0): beet(k, p, w, d, max(3, round(w / .25)), ry, (KR, GRU, 0xe2b83c, 0x7a9a55), HS2)
def zaun(k, P, h=.42):
    for a, b in zip(P, P[1:]): rail(k, a, b, HO2, h)
def treppe(k, p, w, n=3, ry=0, d=.13, h=.08): stu(k, p, w, n, d, h, HS2, ry)
# ====================================================================== Haupthallen
def hall_0_64(k):                                                       # Lager: kleiner Steinbau mit Portal und Kümbet, davor zwei Jurten der Sippe, niedrige Mauer
    bod(k, 5.85, 5.85, GND); feld_(k, (0, 0, 1.0), 1.7, 3.0)
    haus(k, (.1, 0, -1.55), 3.3, 1.15, 1.3, 0, None, (-1.1, 1.1), (-1.1, 0, 1.1), (0,), (0,), 'flach', rauch=(1.2, -.3)); portal(k, (.1, 0, -.73), 1.15, 1.65, .42, .6, 1.15, zeichen=True); kuembet(k, (-1.85, 0, -1.45), .72, 1.7, 1.3, .4, False, (0, 2, 4, 6))
    jurte(k, (-1.95, 0, .75), .72, .55); jurte(k, (2.0, 0, .35), .6, -.6)
    for a, b in (((-2.62, 2.45), (-.75, 2.45)), ((.75, 2.45), (2.62, 2.45))): mauer(k, a, b, .5, .2)
    [(lat(k, [(.17, 0), (.15, .1), (.15, .85), (.19, .92), (.19, .98)], [HS3, HS, HS4, HS4], 8, (q * .75, 0, 2.45), PI / 8, cap=False), kegeldach(k, (q * .75, .98, 2.45), .22, .4, 8, zack=False)) for q in (1, -1)]; feuerstelle(k, (.95, 0, 1.35), .9); teppich(k, (-.95, 0, 1.75), .8, .5, .3); kamel(k, (1.95, 0, 1.6), -2.3, .9)
    lt(k, (-.55, 0, .45), .4, T, 'fell'); lt(k, (.6, 0, 1.6), .9, WE, 'frau', 1, HAUT3); lt(k, (.35, 0, .3), -.5, KO, 'spitz', 1, HAUT2); fahne64(k, (-2.62, 0, 1.9), 1.7); fahne64(k, (2.62, 0, -2.3), 2.0); k.mark('spots', (0, 0, 2.0), PI)
def hall_1_64(k):                                                       # Marktort: Hof mit hohem Portal, zwei Flügel mit Bogengängen, großer Kümbet über der Halle, Brunnenbecken
    bod(k, 5.88, 5.88, GND); pfl(k, (0, 0, .95), 2.6, 3.2, PFL, PFL2, .42)
    haus(k, (0, 0, -1.75), 4.4, 1.35, 1.35, 0, None, (-1.7, 1.7), (-1.6, -.55, .55, 1.6), (0,), (0,), 'flach', steine=14); portal(k, (0, 0, -.88), 1.35, 2.05, .5, .72, 1.45, zeichen=True); kuembet(k, (0, 1.3, -1.75), .66, 1.4, 1.25, .16, False, (0, 2, 4, 6))
    for q in (1, -1): haus(k, (q * 2.15, 0, .55), 1.15, 1.05, 2.5, 0, None, (0,), (), (-.7, .0, .7) if q > 0 else (), (-.7, 0, .7) if q < 0 else (), 'tonne'); arkade(k, (q * 1.28, 0, .55), 2.3, .84, 4, -q * PI / 2, .32); 
    [kuembet(k, (q * 2.25, 0, -1.9), .5, 1.75, 1.0, .35, False, (3, 5), zack=False) for q in (1, -1)]; becken(k, (0, 0, .95), .48); [fahne64(k, (q * .95, 0, 2.6), 1.85) for q in (1, -1)]; teppich(k, (-.62, 0, 1.95), .62, .42, .2)
    lt(k, (-.55, 0, .25), .5, T, 'fell'); lt(k, (.7, 0, 1.6), -.9, WE, 'frau', 1, HAUT3); lt(k, (.55, 0, .1), -.4, KO, 'tuch', 1, HAUT2); kamel(k, (2.25, 0, 2.35), -PI / 2, .72); k.mark('spots', (0, 0, 2.3), PI)
def hall_2_64(k):                                                       # Sultanssitz: hohes Prunkportal zwischen zwei Türmen, dahinter die große achteckige Halle mit Kegeldach, Flügel mit Bogengängen, Hofmauer mit Strebetürmen
    bod(k, 5.9, 5.9, GND); pfl(k, (0, 0, 1.1), 2.7, 3.3, PFL, PFL2, .42)
    haus(k, (0, 0, -1.78), 4.6, 1.75, 1.85, 0, None, (-1.75, 1.75), (-1.75, -.6, .6, 1.75), (-.3, .4), (-.3, .4), 'flach', fy=.95, steine=16, offen={0: [(1.75, .2), (-1.75, .2)], 2: [(-1.2, .14), (0, .14), (1.2, .14)]}); [nische(k, (q * 1.75, .2, -.855), .3, .55, 0, HS2, HS4, TK) for q in (1, -1)]; [fen(k, (x, .3, -2.705), .15, .27, PI) for x in (-1.2, 0, 1.2)]
    treppe(k, (0, 0, -.29), 1.3, 2); portal(k, (0, 0, -.62), 1.7, 2.65, .62, .95, 1.95, m=5, zeichen=True); kuembet(k, (0, 1.72, -1.78), .91, 1.35, 1.65, .15, False, (0, 1, 2, 3, 4, 5, 6, 7)); [kuembet(k, (q * 1.3, 0, -.82), .36, 2.35, .95, .3, False, (0,), zack=False, nische_=True) for q in (1, -1)]
    for q in (1, -1):
        haus(k, (q * 2.2, 0, .55), 1.05, 1.1, 2.0, 0, None, (), (), (-.6, 0, .6) if q > 0 else (), (-.6, 0, .6) if q < 0 else (), 'tonne'); arkade(k, (q * 1.4, 0, .55), 1.95, .88, 3, -q * PI / 2, .3); kuembet(k, (q * 2.3, 0, 2.2), .46, 1.35, 1.0, .35, False, (0, q * 2 % 8), zack=False); kuembet(k, (q * 2.4, 0, -2.3), .5, 2.05, 1.1, .35, False, (4, (q * 2) % 8), zack=False)
        mauer(k, (-1.85, 2.42) if q < 0 else (.8, 2.42), (-.8, 2.42) if q < 0 else (1.85, 2.42), .5, .2); behang(k, (q * .72 * 0 + q * 1.86, 1.55, -.84), .34, .6)
    becken(k, (0, 0, 1.2), .55); [fahne64(k, (q * .8, 0, 2.62), 2.0) for q in (1, -1)]; lt(k, (-.75, 0, 1.75), .5, T, 'fell'); lt(k, (.85, 0, .45), -.7, WE, 'frau', 1, HAUT3); lt(k, (.7, 0, 1.95), 2.4, KO, 'tuch', 1, HAUT2); lt(k, (-.85, 0, .4), .3, T, 'spitz', 1, HAUT); k.mark('spots', (0, 0, 2.3), PI)
# ====================================================================== Wohnhäuser
def fhome_64_0(k):                                                      # a: Steinhaus mit Kegelturm, Dachterrasse, Krüge
    bod(k, 2.85, 2.85, GND); haus(k, (.2, 0, -.45), 1.45, .82, 1.05, 0, -.1, (.45,), (0,), (0,), (), 'flach', band=False); kuembet(k, (-.75, 0, -.6), .4, 1.1, .8, .25, False, (0, 6, 4), zack=False); krug(k, (.75, 0, .4), 1.); krug(k, (.95, 0, .28), .85, KO); segel(k, (.75, .9, -.5), .6, .7, .5); lt(k, (.1, 0, .75), .4, WE, 'frau', 1, HAUT3); teppich(k, (-.6, 0, .65), .62, .4, .2); pappel(k, (1.1, 0, -1.1), .75); fahne64(k, (1.2, 0, .85), 1.3)
def fhome_64_0_b(k):                                                    # b: Winterhaus der Hirten, Jurte im Hof, Schafe
    bod(k, 2.85, 2.85, GND); haus(k, (-.35, 0, -.75), 1.3, .78, .85, 0, .1, (-.4,), (0,), (), (0,), 'zelt', band=False, hd=.72); jurte(k, (.7, 0, .45), .5, -.35); [schaf(k, (x, 0, z), a) for x, z, a in ((-.75, .55, .8), (-.4, .9, 2.4))]; lt(k, (-.05, 0, .3), .5, T, 'fell', 1, HAUT2); fahne64(k, (-1.2, 0, .3), 1.3); hayb(k, (.75, 0, -.85), .3, .8)
def schaf(k, p, ry=0, s=1.):
    with k.at(p, ry, s): [k.rod(0x4a3a2e, (x, 0, z), (x, .13, z), .018, 4) for x in (.05, -.05) for z in (.08, -.08)]; k.blob(0xeee6d4, (0, .2, 0), (.1, .095, .15), 0, .1); k.blob(0x4a3a2e, (0, .25, .17), (.04, .045, .07), 0, 0); k.blob(0xeee6d4, (0, .17, -.15), (.06, .06, .04), 0, 0)
def fhome_64_0_c(k):                                                    # c: Haus des Webers: Tonnendach, Webstuhl unter dem Segel
    bod(k, 2.85, 2.85, GND); haus(k, (-.3, 0, -.5), 1.2, .78, 1.25, 0, .15, (-.33,), (0,), (0,), (0,), 'tonne', band=False); segel(k, (.85, 0, .0), .8, 1.0, .85); webstuhl(k, (.85, 0, -.05), 0); [k.rod(c, (.62 + i * .13, .06, .42), (.62 + i * .13, .06, .72), .05, 6, m=mt(c)) for i, c in enumerate((KR, T, KO))]; lt(k, (.85, 0, .3), PI, WE, 'frau', 1, HAUT3); lt(k, (-.35, 0, .75), .3, T, 'spitz', 1, HAUT2); fahne64(k, (-1.2, 0, .75), 1.3)
def webstuhl(k, p, ry=0):
    with k.at(p, ry): [k.rod(HO2, (q * .3, 0, 0), (q * .3, .74, 0), .025, 5) for q in (1, -1)]; [k.rod(HO, (-.34, y, 0), (.34, y, 0), .022, 5) for y in (.1, .7)]; two_(k, T, [(-.24, .12, .01), (.24, .12, .01), (.24, .42, .01), (-.24, .42, .01)]); two_(k, WE, [(-.24, .42, .01), (.24, .42, .01), (.24, .69, .01), (-.24, .69, .01)]); stern(k, (0, .27, .018), .1, WE, KR); [raute(k, (q * .17, .27, .018), .05, KR) for q in (1, -1)]
def fhome_64_1(k):                                                      # a: Händlerhaus: zwei Trakte um den Hof, Kümbet am Eck
    bod(k, 2.9, 2.9, GND); haus(k, (.15, 0, -.75), 2.0, 1.0, .95, 0, .1, (-.4, .7), (-.5, .4), (0,), (), 'flach', rauch=(.75, -.2)); haus(k, (.95, 0, .3), .72, .82, 1.1, 0, None, (0,), (), (-.2, .25), (0,), 'tonne', band=False); kuembet(k, (-.88, 0, -.67), .47, 1.4, 1.0, .3, False, (0, 6, 4)); mauer(k, (-1.3, 1.2), (-.1, 1.2), .3, .14, False); lt(k, (.2, 0, .35), .3, T, 'tuch', 1, HAUT2); teppich(k, (-.55, 0, .45), .7, .45, 0); krug(k, (-1.05, 0, .85), 1.); ballen(k, (-.1, 0, .85)); fahne64(k, (-1.25, 0, .5), 1.6)
def fhome_64_1_b(k):                                                    # b: Gehöft mit Taubenturm und Weinlaube
    bod(k, 2.9, 2.9, GND); haus(k, (-.35, 0, -.6), 1.55, .98, 1.2, 0, .2, (-.4,), (-.4, .3), (0,), (0,), 'zelt', hd=.95); taubenturm(k, (.95, 0, -.75), 1.2); laube(k, (.75, 0, .55), 1.0, .85); lt(k, (.65, 0, .55), -.6, WE, 'frau', 1, HAUT3); garten(k, (-.7, 0, .75), .95, .42); fahne64(k, (-1.28, 0, .3), 1.5); krug(k, (.2, 0, .4), .9)
def taubenturm(k, p, h=1.2):
    """Runder Taubenturm mit Einfluglöchern"""
    lat(k, [(.36, 0), (.33, .14), (.29, h), (.37, h + .06), (.37, h + .11)], [HS3, HS, HS4, HS4], 10, p, cap=False); kegeldach(k, (p[0], h + .11, p[2]), .4, .6, 10, zack=False)
    for j in range(2):
        for i in range(5):
            a = (i + .5 * j) * TAU / 5
            with dreh(k, a, p): raute(k, (0, h * (.52 + .24 * j), .315 - .02 * j), .05, DU)
    k.ball(WE, (p[0] + .3, h + .17, p[2] + .2), (.035, .04, .06), 0)
def laube(k, p, w=1., d=.8, h=.8):
    with k.at(p): [k.rod(HO2, (q * w / 2, 0, e * d / 2), (q * w / 2, h, e * d / 2), .03, 5) for q in (1, -1) for e in (1, -1)]; [k.rod(HO, (-w / 2 - .08, h + .02, z), (w / 2 + .08, h + .02, z), .022, 4) for z in (-d / 2, 0, d / 2)]; [k.blob(mix(GRU, 0x7aa850, k.R()), (x, h + .07, z), (.24, .08, .2), 0, .15) for x in (-w * .3, w * .3) for z in (-d * .28, d * .28)]; [k.cone(0x6a3a78, (x, h, z), .05, -.14, 5) for x, z in ((-.25, .2), (.1, .3), (.28, -.1))]
def fhome_64_1_c(k):                                                    # c: Fayence-Werkstatt: Brennofen, Kachelstapel
    bod(k, 2.9, 2.9, GND); haus(k, (-.5, 0, -.55), 1.45, .98, 1.2, 0, .1, (-.4,), (-.3, .3), (), (0,), 'tonne'); ofen(k, (.88, 0, -.6)); [krug(k, (.55 + i * .22, 0, .35 + .12 * (i % 2)), .9, (TK, KO, WE)[i]) for i in range(3)]; bx(k, HO, (-.85, .22, .75), (.75, .04, .32), ohne=()); [bx(k, HO2, (-.85 + q * .3, 0, .75), (.05, .22, .26)) for q in (1, -1)]
    for i, c in enumerate((TK, WE, T)): bx(k, c, (-1.08 + i * .23, .26, .75), (.17, .05 + .03 * i, .17))
    lt(k, (-.85, 0, .45), .1, T, 'spitz', 1, HAUT2); lt(k, (.35, 0, .85), .9, KR, 'tuch', 1, HAUT); fahne64(k, (1.25, 0, .8), 1.5)
def ofen(k, p, s=1.):
    with k.at(p, 0, s): lat(k, [(.4, 0), (.41, .3), (.3, .58), (.15, .74), (.13, 1.05)], [HS3, HS2, LE, HS3], 9, cap=DU); bx(k, HS3, (0, 0, .36), (.32, .32, .12)); bx(k, EMBER, (0, .04, .425), (.18, .2, .012), m='g'); k.mark('smoke', (0, 1.12, 0)); k.mark('fire', (0, .15, .46))
def fhome_64_2(k):                                                      # a: Stadthaus eines Emirs: Portal, Obergeschoss, Kümbet auf dem Dach
    bod(k, 2.95, 2.95, GND); haus(k, (0, 0, -.45), 2.15, 1.45, 1.35, 0, None, (-.8, .8), (-.6, 0, .6), (-.3, .3), (-.3, .3), 'flach', fy=.85, steine=10); [nische(k, (q * .8, .18, .225), .26, .48, 0, HS2, HS4, TK) for q in (1, -1)]; [fen(k, (x, .28, -1.125), .15, .27, PI) for x in (-.6, .6)]; portal(k, (0, 0, .39), .95, 1.7, .4, .5, 1.2); kuembet(k, (.55, 1.4, -.55), .43, .75, .85, .1, False, (0, 2, 4, 6), zack=False); segel(k, (-.55, 1.5, -.5), .8, .7, .5); lt(k, (-.45, 0, .85), .4, T, 'fell'); lt(k, (.6, 0, 1.0), -.6, WE, 'frau', 1, HAUT3); fahne64(k, (1.28, 0, .85), 1.7); krug(k, (-1.05, 0, .55), 1.)
def fhome_64_2_b(k):                                                    # b: Haus des Karawanenführers: Stalltor, Turm, Lastkamel
    bod(k, 2.95, 2.95, GND); haus(k, (-.15, 0, -.7), 1.9, 1.15, 1.1, 0, .35, (-.1,), (-.5, .2), (0,), (), 'flach'); kuembet(k, (-.9, 0, -.5), .52, 1.75, 1.15, .35, False, (0, 6, 4)); lastkamel(k, (.55, 0, .55), 1.35, .85); ballen(k, (-.05, 0, .95)); ballen(k, (-.35, 0, .75), .9, KR); haus(k, (1.05, 0, -.2), .6, .72, .9, 0, None, (0,), (), (0,), (), 'tonne', band=False); lt(k, (.05, 0, .55), .8, T, 'tuch', 1, HAUT2); fahne64(k, (-1.28, 0, .75), 1.7)
def fhome_64_2_c(k):                                                    # c: Haus am Wasserhof: Bogenhalle, Becken, Zeltdach
    bod(k, 2.95, 2.95, GND); haus(k, (0, 0, -.75), 2.2, 1.2, 1.0, 0, None, (), (-.7, 0, .7), (0,), (0,), 'zelt', hd=1.15, fy=.45); arkade(k, (0, 0, .12), 1.9, .86, 4, 0, .36); [kuembet(k, (q * 1.08, 0, .08), .29, 1.2, .72, .22, False, (0,), zack=False) for q in (1, -1)]; becken(k, (0, 0, .85), .38); lt(k, (-.65, 0, .75), .6, T, 'fell'); lt(k, (.65, 0, .65), -.6, WE, 'frau', 1, HAUT3); fahne64(k, (1.28, 0, .95), 1.6)
# ====================================================================== Volksbau: Karawanserei
def uniq_64(k):                                                         # Karawanserei: hohe Mauern mit halbrunden Strebetürmen, Prunkportal mit Muqarnas, Hof mit Brunnenhaus, zwei ruhende Kamele, hinten die Winterhalle mit Laternenturm
    bod(k, 4.45, 4.45, GND); X, Z0, Z1, h = 1.95, -1.98, 1.55, .98; pfl(k, (0, 0, .1), 3.2, 2.5, PFL, PFL2, .42); feld_(k, (0, 0, 2.0), 1.1, .36)
    haus(k, (0, 0, -1.56), 3.8, 1.15, .84, 0, None, (), (), (), (), 'tonnez', False, steine=0); [schlitz(k, (x, .6, -1.98), PI) for x in (-1.35, -.45, .45, 1.35)]; [nische(k, (x, .05, -1.14), .42, .8, 0, DU, HS4) for x in (-1.42, -.85, .85, 1.42)]; portal(k, (0, 0, -1.0), .85, 1.42, .3, .44, .98, m=3)
    kuembet(k, (0, 1.2, -1.48), .5, 1.0, 1.0, .1, False, (0, 2, 4, 6))
    for q in (1, -1):
        mauer(k, *(((X, Z1), (X, -1.14)) if q > 0 else ((-X, -1.14), (-X, Z1))), h, .2); mauer(k, *(((.65, Z1), (X, Z1)) if q > 0 else ((-X, Z1), (-.65, Z1))), h, .2, True, True); arkade(k, (q * 1.56, 0, .15), 2.55, .76, 5, -q * PI / 2, .26)
        [strebe(k, (q * (X + .06), 0, z), .19, h + .12) for z in (-.75, .4)]; strebe(k, (q * X, 0, Z1), .27, h + .28, 10, .5); strebe(k, (q * X, 0, Z0), .25, h + .28, 10, .46); strebe(k, (q * 1.28, 0, Z1 + .08), .15, h + .02, 8, .26); strebe(k, (q * .62, 0, Z0 - .0), .17, h + .05, 8, .28)
    portal(k, (0, 0, 1.62), 1.4, 2.1, .56, .8, 1.54, m=5, hinten=True, zeichen=True); brunnenhaus(k, (0, 0, -.05), .74, 1.3, .8); kamel(k, (-.95, 0, -.42), .5, .85); kamel(k, (1.0, 0, -.4), -.5, .85); ballen(k, (-1.15, 0, .42)); ballen(k, (-.9, 0, .3), .9, KR); ballen(k, (-1.03, .17, .36), .85, 0xe6d6b2); ballen(k, (1.15, 0, .8), .9, KR); ballen(k, (.92, 0, .95), .9)
    lt(k, (-.5, 0, .85), .6, T, 'tuch', 1, HAUT2); lt(k, (.5, 0, .65), -.6, KO, 'fell', 1, HAUT); lt(k, (-.6, 0, 2.06), .3, T, 'spitz', 1, HAUT2); [fahne64(k, (q * .97, 0, 2.02), 1.75) for q in (1, -1)]; k.mark('spots', (0, 0, 2.12), PI)
# ====================================================================== Militär
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .55, 0), .035, 5); k.blob(0xd2bb74, (0, .4, 0), (.1, .15, .08), 0, .1); k.ball(0xd2bb74, (0, .62, 0), .07, 0); k.rod(HO2, (-.22, .48, 0), (.22, .48, 0), .024, 4); k.cyl(T, (0, .34, 0), .108, .06, 7, m='t'); lat(k, [(.075, .64), (.08, .68), (0, .82)], [0x6a4a32, STEEL], 7)
def saebelstand(k, p, ry=0, n=4):
    with k.at(p, ry): [k.rod(HO2, (q * .42, 0, 0), (q * .42, .6, 0), .028, 5) for q in (1, -1)]; [k.beam(HO, (-.46, y, 0), (.46, y, 0), .04, .06, 0) for y in (.2, .56)]; [two_(k, STEEL, [(x + a, y, .045 + abs(a) * .3) for a, y in ((-.012, .1), (.02, .1), (.05, .3), (.06, .5), (.09, .68), (.015, .52), (.012, .3))]) for x in [(i + .5) / n * .8 - .4 for i in range(n)]]; [k.beam(GO, (x - .04, .13, .05), (x + .05, .13, .05), .02, .03, 0) for x in [(i + .5) / n * .8 - .4 for i in range(n)]]
def bogenstand(k, p, ry=0, n=3):
    """Gestell mit Reflexbögen und Köcher"""
    with k.at(p, ry): [k.rod(HO2, (q * .42, 0, 0), (q * .42, .66, 0), .028, 5) for q in (1, -1)]; k.beam(HO, (-.46, .6, 0), (.46, .6, 0), .04, .05, 0); [(k.tube(KR, [(x - .05, .1, .05), (x + .03, .2, .05), (x + .05, .33, .05), (x + .01, .4, .05), (x + .05, .47, .05), (x + .03, .6, .05), (x - .05, .7, .05)], .015, 4), k.rod(WE, (x - .05, .1, .05), (x - .05, .7, .05), .004, 3)) for x in [(i + .5) / n * .72 - .36 for i in range(n)]]
def schildr(k, p, r=.17, ry=0, rx=-.12): schild_(k, p, r, ry, rx)
def schild_(k, p, r, ry, rx):
    with k.at(p, ry, 1, rx): lat(k, [(r * 1.08, 0), (r, .03)], GO, 10, rx=PI / 2, cap=T); lat(k, [(r * .3, .03), (.0, .07)], GO, 6, rx=PI / 2, cap=False)
def n64_barracks_0(k):                                                  # Übungshof der Speerträger: Wachhaus mit Kümbet, Puppen, Waffenständer
    bod(k, 4.45, 4.45, GND); feld_(k, (.2, 0, .8), 2.7, 2.2); haus(k, (.25, 0, -1.3), 2.8, 1.05, 1.1, 0, 0, (-.75, .8), (-.8, 0, .8), (0,), (), 'flach', rauch=(1.0, -.2)); kuembet(k, (-1.5, 0, -1.25), .58, 1.5, 1.15, .35, False, (0, 6, 4)); mauer(k, (-2.0, -.55), (-2.0, 1.5), .5, .18)
    [puppe(k, (x, 0, .75), a) for x, a in ((-.75, .3), (-.05, -.1))]; saebelstand(k, (1.7, 0, .1), -PI / 2); stand_(k, (1.7, 0, 1.15), -PI / 2, .9, 'spear', 4); lt(k, (-.6, 0, 1.35), PI, T, 'fell'); lt(k, (.05, 0, 1.4), PI + .3, T, 'fell', 1, HAUT2); lt(k, (.85, 0, .6), -.8, KO, 'tuch', 1, HAUT3); [fahne64(k, (q * 2.0, 0, 2.0), 1.6) for q in (1, -1)]; k.mark('spots', (.1, 0, 1.9), PI)
def n64_barracks_1(k):                                                  # Kaserne der Leibwache: Hof mit Portal vorn in der Halle, zwei Türme, Bogengang
    bod(k, 4.45, 4.45, GND); pfl(k, (.1, 0, .85), 2.6, 2.2, PFL, PFL2, .42); haus(k, (0, 0, -1.4), 3.4, 1.5, 1.15, 0, None, (-1.1, 1.1), (-1.1, -.4, .4, 1.1), (0,), (0,), 'flach', fy=.85, steine=12); portal(k, (0, 0, -.65), 1.15, 1.95, .42, .6, 1.35, zeichen=True); [nische(k, (q * 1.1, .18, -.825), .3, .5, 0, HS2, HS4, TK) for q in (1, -1)]; [kuembet(k, (q * 1.7, 0, -1.4), .55, 2.05, 1.2, .35, False, (0, (q * 2) % 8, 4)) for q in (1, -1)]
    haus(k, (-1.72, 0, .55), .82, .92, 1.75, 0, None, (0,), (), (), (-.5, 0, .5), 'tonne', band=False); arkade(k, (-1.1, 0, .55), 1.7, .72, 3, PI / 2, .22); puppe(k, (.0, 0, .8), .2); puppe(k, (.7, 0, .9), -.2); saebelstand(k, (1.75, 0, .2), -PI / 2); ross(k, (1.55, 0, 1.25), -.6, RO[1]); lt(k, (.0, 0, 1.4), PI, T, 'fell'); lt(k, (.72, 0, 1.45), PI, T, 'fell', 1, HAUT2); lt(k, (.95, 0, .1), .4, KO, 'tuch', 1, HAUT3); [fahne64(k, (x, 0, 2.05), 1.65) for x in (-.85, 2.0)]; k.mark('spots', (.35, 0, 1.95), PI)
def n64_range_0(k):                                                     # Schießplatz: Jurte, Schützenhaus, Scheiben, Kürbismast für das Reiterschießen
    bod(k, 4.45, 4.45, GND); feld_(k, (.45, 0, .3), 2.8, 3.0); haus(k, (-1.4, 0, -1.2), 1.2, .92, 1.1, 0, .1, (-.35,), (0,), (0,), (0,), 'zelt', hd=.9, band=False); jurte(k, (-1.45, 0, .55), .6, .9); [target(k, (x, 0, -1.6), 0) for x in (.05, .85, 1.65)]; kuerbismast(k, (1.9, 0, .1)); bogenstand(k, (-.35, 0, 1.6), .5); lt(k, (.35, 0, .75), PI, T, 'fell'); lt(k, (1.1, 0, .8), PI, KO, 'spitz', 1, HAUT2); mauer(k, (-.45, -2.05), (2.1, -2.05), .42, .16, False); [fahne64(k, (2.02 if q > 0 else -2.0, 0, 2.02 if q > 0 else 1.6), 1.55) for q in (1, -1)]; k.mark('spots', (.35, 0, 1.9), PI)
def kuerbismast(k, p, h=2.1):
    """Hoher Mast mit goldenem Kürbis: Ziel beim Reiterschießen"""
    x, y, z = p; lat(k, [(.13, 0), (.1, .14)], HS3, 7, p, cap=HS2); k.rod(HO, (x, .1, z), (x, h, z), .035, 6, .7); k.rod(T, (x, h * .55, z), (x, h * .68, z), .042, 6, m='t'); lat(k, [(.03, 0), (.12, .06), (.13, .14), (.07, .22), (.02, .27)], [GO, 0xf0c050, GO, HO2], 8, (x, h - .02, z), cap=False)
def n64_range_1(k):                                                     # Schützenhof: Bogenhalle, Wachturm, überdachte Scheiben, Kürbismast
    bod(k, 4.45, 4.45, GND); feld_(k, (.5, 0, .5), 2.7, 2.8); haus(k, (-1.55, 0, .15), 1.0, 1.1, 2.4, 0, None, (0,), (0,), (), (-.7, 0, .7), 'tonne'); arkade(k, (-.84, 0, .15), 2.2, .85, 4, PI / 2, .22); kuembet(k, (-1.5, 0, -1.6), .6, 1.95, 1.25, .35, False, (0, 2, 4, 6)); arkade(k, (.85, 0, -1.4), 2.4, .95, 4, 0, .62); [target(k, (x, 0, -1.1), 0) for x in (.05, .85, 1.65)]; [schlitz(k, (x, .45, -2.012), PI) for x in ()]; bx(k, HS, (.85, 0, -2.0), (2.4, 1.0, .06))
    [nische(k, (x, .2, -2.03), .4, .6, PI, HS2, HS4, TK) for x in (.1, .85, 1.6)]; kuerbismast(k, (1.95, 0, .2), 2.2); bx(k, HS, (.6, 0, .85), (1.7, .3, .16)); bx(k, T, (.6, .3, .85), (1.74, .06, .22), ohne=()); [lt(k, (x, 0, 1.15), PI, c, a, 1, h) for x, c, a, h in ((.05, T, 'fell', HAUT), (.65, KO, 'spitz', HAUT3), (1.2, T, 'fell', HAUT2))]; bogenstand(k, (1.8, 0, 1.45), -.6); [fahne64(k, (2.02 if q > 0 else -.6, 0, 2.02), 1.65) for q in (1, -1)]; k.mark('spots', (.4, 0, 1.9), PI)
def stall(k, p, L, n, cs, ry=0, d=.95, h=.95):
    """Stall mit Tonnendach und offenen Spitzbogenboxen nach +z"""
    with k.at(p, ry):
        haus(k, (0, 0, -.12), L, h, d, 0, None, (), [(i + .5) / n * L - L / 2 for i in range(n)], (0,), (0,), 'tonnez', False, steine=6, offen={0: [(0, 9)]})
        for i in range(n):
            x = (i + .5) / n * L - L / 2; w = L / n - .16; z = d / 2 - .12
            with k.at((x, 0, z)):
                bild(k, HS4, spitzP(w + .1, h - .1), .006); bild(k, DU, spitzP(w, h - .17), .012); bx(k, T, (0, 0, .025), (w, .28, .035), ohne=(0, 3)); raute(k, (0, .14, .046), .09, WE, .07); c = cs[i % len(cs)]; c and roskopf(k, (0, .33, .0), c, .8)
def n64_stable_0(k):                                                    # Pferdestall mit Koppel und Hirtenjurte
    bod(k, 4.45, 4.45, GND); stall(k, (.1, 0, -1.35), 3.4, 5, (RO[0], RO[1], None, RO[3], RO[2])); jurte(k, (-1.5, 0, .5), .56, .8); zaun(k, ((.35, .2), (2.05, .2), (2.05, 1.75), (.35, 1.75), (.35, .2))); ross(k, (1.25, 0, 1.0), 1.9, RO[3], .85, False); trough(k, (-.5, 0, -.2), 0, .7, HS3); hayb(k, (-.55, 0, 1.45), .3, .9); lt(k, (-.35, 0, .75), .9, T, 'fell', 1, HAUT2); [fahne64(k, (q * 2.02, 0, 2.05), 1.55) for q in (1, -1)]; k.mark('spots', (-.2, 0, 1.85), PI)
def n64_stable_1(k):                                                    # Marstall: zwei Stallflügel um den Reithof, Portal hinten, Kümbet der Sattelkammer
    bod(k, 4.45, 4.45, GND); feld_(k, (0, 0, .7), 1.9, 2.5); haus(k, (0, 0, -1.5), 3.5, 1.15, 1.0, 0, None, (-1.3, 1.3), (-1.2, -.4, .4, 1.2), (0,), (0,), 'flach', steine=10); portal(k, (0, 0, -.83), 1.05, 1.65, .4, .56, 1.15); kuembet(k, (0, 1.12, -1.5), .5, .95, 1.05, .1, False, (0, 2, 4, 6))
    [stall(k, (q * 1.62, 0, .5), 2.1, 3, ((RO[0], RO[1], None), (RO[3], None, RO[2]))[q > 0], -q * PI / 2, .85, .85) for q in (1, -1)]; ross(k, (-.25, 0, .6), .5, RO[1], .9); lt(k, (.4, 0, .9), -1.2, T, 'fell'); lt(k, (-.55, 0, 1.45), .6, KO, 'tuch', 1, HAUT2); trough(k, (.68, 0, -.3), 0, .45, HS3); [fahne64(k, (q * .9, 0, 2.05), 1.75) for q in (1, -1)]; k.mark('spots', (0, 0, 1.75), PI)
def n64_market_0(k):                                                    # Basarplatz: kleine Bogenhalle, vier Stände, Lastkamel
    bod(k, 4.45, 4.45, GND); feld_(k, (0, 0, .7), 3.6, 2.7); haus(k, (0, 0, -1.55), 2.9, 1.0, .85, 0, None, (), (-.9, 0, .9), (0,), (0,), 'flach', fy=.4); arkade(k, (0, 0, -.72), 2.7, .85, 5, 0, .4); kuembet(k, (-1.72, 0, -1.4), .48, 1.45, 1.0, .3, False, (0, 6, 4)); [stand(k, p, a, i) for i, (p, a) in enumerate((((-1.66, 0, .2), PI / 2), ((1.66, 0, .05), -PI / 2), ((-1.66, 0, 1.38), PI / 2)))]; kamel(k, (1.55, 0, 1.4), -2.2, .85); lt(k, (-.5, 0, .5), -.9, T, 'frau', 1, HAUT3); lt(k, (.55, 0, .4), .9, KR, 'tuch', 1, HAUT2); lt(k, (-.35, 0, 1.5), -.9, KO, 'fell'); ballen(k, (.75, 0, 1.45)); [fahne64(k, (q * 2.05, 0, 2.05), 1.5) for q in (1, -1)]; k.mark('spots', (.1, 0, 1.95), PI)
def n64_market_1(k):                                                    # Basar der Stadt (Bedesten): Steinhalle mit Portal, drei Kegeldächern und vier Ständen
    bod(k, 4.45, 4.45, GND); pfl(k, (0, 0, .7), 3.7, 2.8, PFL, PFL2, .42); haus(k, (0, 0, -1.5), 3.6, 1.2, 1.1, 0, None, (-1.25, 1.25), (-1.2, -.4, .4, 1.2), (0,), (0,), 'flach', steine=12); portal(k, (0, 0, -.78), 1.1, 1.75, .4, .58, 1.22); [kuembet(k, (x, 1.15, -1.5), r, h, d, .1, False, (0, 2, 4, 6), zack=x == 0) for x, r, h, d in ((-1.2, .42, .62, .8), (0, .54, .98, 1.1), (1.2, .42, .62, .8))]
    [stand(k, p, a, i) for i, (p, a) in enumerate((((-1.66, 0, .2), PI / 2), ((1.66, 0, .2), -PI / 2), ((-1.66, 0, 1.38), PI / 2), ((1.66, 0, 1.38), -PI / 2)))]; becken(k, (0, 0, .75), .36); lt(k, (-.7, 0, .75), -1.2, T, 'frau', 1, HAUT3); lt(k, (.7, 0, 1.2), .9, KR, 'tuch', 1, HAUT2); lt(k, (.05, 0, 1.55), .3, T, 'fell'); [fahne64(k, (q * 2.08, 0, 2.05), 1.6) for q in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def n64_temple_0(k):                                                    # Heilerhof: Kümbet der Ärzte, Kräuterbeete, Kessel unter dem Segel
    bod(k, 4.45, 4.45, GND); feld_(k, (0, 0, .9), 1.3, 2.0); kuembet(k, (-.35, 0, -.85), .95, 1.35, 1.35, .4, True, (2, 4, 6)); haus(k, (1.25, 0, -1.2), 1.3, .85, .95, 0, -.15, (.35,), (0,), (0,), (), 'tonnez', band=False); heil(k, (1.1, .74, -.7), .11); garten(k, (-1.45, 0, .95), 1.0, .5, PI / 2); garten(k, (-.75, 0, 1.6), .8, .4) if False else garten(k, (-1.0, 0, 1.75), .9, .4); segel(k, (1.4, 0, .75), 1.1, .9, .95); kessel(k, (1.4, 0, .75), .8); k.mark('fire', (1.4, .15, .75)); [krug(k, (1.05 + i * .2, 0, 1.4), .8, (TK, KO, WE)[i]) for i in range(3)]; lt(k, (.75, 0, .9), 1., WE, 'frau', 1, HAUT3); lt(k, (.0, 0, 1.1), .2, T, 'tuch', 1, HAUT2); [fahne64(k, (q * 2.0, 0, 2.0), 1.5) for q in (1, -1)]; [pappel(k, (q * 1.95, 0, -1.9), .8) for q in (1, -1)]; k.mark('spots', (.1, 0, 1.8), PI)
def n64_temple_1(k):                                                    # Darüschifa, das Spital: Prunkportal, großer Kümbet, zwei Krankenflügel, Heilwasserbecken
    bod(k, 4.45, 4.45, GND); pfl(k, (0, 0, .75), 1.7, 2.4, PFL, PFL2, .4); haus(k, (0, 0, -1.35), 2.7, 1.25, 1.35, 0, None, (-1.0, 1.0), (-.8, 0, .8), (0,), (0,), 'flach', steine=10); portal(k, (0, 0, -.5), 1.1, 1.85, .42, .58, 1.3); kuembet(k, (0, 1.2, -1.35), .68, 1.0, 1.3, .1, False, (0, 2, 4, 6)); heil(k, (0, 1.52, -.39), .11)
    for q in (1, -1): haus(k, (q * 1.62, 0, -.15), .9, .95, 2.2, 0, None, (0,), (0,), (-.65, 0, .65) if q > 0 else (), (-.65, 0, .65) if q < 0 else (), 'tonne', band=False); arkade(k, (q * 1.0, 0, .1), 1.6, .74, 3, -q * PI / 2, .18)
    becken(k, (0, 0, .75), .42); garten(k, (-1.45, 0, 1.5), 1.0, .42); garten(k, (1.45, 0, 1.5), 1.0, .42); lt(k, (.6, 0, 1.25), -.6, WE, 'frau', 1, HAUT3); lt(k, (-.6, 0, .9), .9, T, 'tuch', 1, HAUT2); [fahne64(k, (q * .8, 0, 2.05), 1.6) for q in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n64_tower_0(k):                                                     # Wachturm: schlanker Achteckturm mit offener Wächterlaterne
    bod(k, 2.85, 2.85, GND); wachturm(k, (0, 0, -.2), .52, 1.75, .95); feuerstelle(k, (-.95, 0, .35), .7); k.mark('fire', (-.95, .18, .35)); mauer(k, (.35, 1.05), (1.25, 1.05), .4, .16, False); ballen(k, (.95, 0, -.75)); lt(k, (.35, 0, .75), .2, T, 'fell'); fahne64(k, (1.2, 0, .6), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def wachturm(k, p, r=.5, h=1.7, hd=1., lat_h=.55):
    """Achteckiger Turm, oben offene Laterne auf acht Pfosten"""
    with k.at(p):
        y1 = achteck(k, (0, 0, 0), r, h, .4); ap = r * math.cos(PI / 8); b = 2 * r * math.sin(PI / 8)
        for i in range(8):
            with dreh(k, i * TAU / 8):
                if i == 0: bx(k, HS, (0, 0, ap * .9), (.46, .82, ap * .2 + .12)); tuer(k, (0, 0, ap + .062), .26, .6)
                elif i % 2 == 0: schlitz(k, (0, h * .62, ap), 0, .26)
                else: nische(k, (0, y1 + .08, ap), b * .5, h - y1 - .4, 0, HS2, HS4, TK)
                sternband(k, (0, h - .2, ap + .004), b * .99, .14, 3)
        lat(k, [(r, h - .04), (r * 1.25, h + .06), (r * 1.25, h + .12)], [HS4, HS4], 8, ph=PI / 8, cap=LE); q = r * 1.12
        for i in range(8):
            a = i * TAU / 8 + PI / 8; x, z = math.sin(a) * q, math.cos(a) * q; stange(k, HS4, (x, h + .1, z), (x, h + .12 + lat_h, z), .045, 5)
            with dreh(k, i * TAU / 8): bx(k, T, (0, h + .12, q * math.cos(PI / 8)), (2 * q * math.sin(PI / 8) - .06, .17, .05))
        lt(k, (0, h + .12, 0), .2, T, 'spitz'); kegeldach(k, (0, h + .12 + lat_h, 0), r * 1.32, hd, 8)
def n64_tower_1(k):                                                     # Festungsturm: breiter Kümbet mit Vorwerk und Geschütz
    bod(k, 2.85, 2.85, GND); wachturm(k, (0, 0, -.3), .72, 2.0, 1.35, .5); [mauer(k, a, b, .52, .18) for a, b in (((-1.25, .8), (-.45, .8)), ((.45, .8), (1.25, .8)))]; kanone(k, (-.75, 0, 1.12), .15, .62); kugeln(k, (.7, 0, 1.12), 1.); lt(k, (.25, 0, .95), .2, T, 'fell'); fahne64(k, (1.27, 0, 1.12), 1.5); behang(k, (0, 1.62, .39), .32, .56); k.mark('spots', (0, 0, 1.25), PI)
# ====================================================================== Schmiede, Schule, Belagerung, Burg, Lager
def n64_arms_0(k):                                                      # Säbelschmiede: Werkhalle mit Tonnendach, Esse, Ambossplatz unter dem Segel
    bod(k, 2.85, 2.85, GND); haus(k, (-.45, 0, -.55), 1.25, .95, 1.15, 0, .15, (-.35,), (0,), (), (0,), 'tonne'); lat(k, [(.32, 0), (.3, .45), (.17, .66), (.14, 1.55), (.18, 1.6), (.18, 1.66)], [HS3, HS2, HS2, HS, HS4], 8, (.85, 0, -.95), PI / 8, cap=DU); bx(k, EMBER, (.85, .14, -.665), (.22, .16, .05), m='g'); k.mark('smoke', (.85, 1.75, -.95)); k.mark('fire', (.85, .28, -.6)); segel(k, (.8, 0, -.05), .95, .95, .95); k.cyl(HO2, (.68, 0, .0), .12, .22, 7); bx(k, 0x5c6068, (.68, .22, .0), (.13, .1, .26)); k.cone(0x5c6068, (.68, .27, .12), .045, .12, 5, (PI / 2, 0, 0)); saebelstand(k, (-.6, 0, .85), 0, 5); lat(k, [(.15, 0), (.16, .28)], HO, 8, (1.15, 0, .25), cap=WAS); lt(k, (.4, 0, .2), 1.2, WE, 'bar', 1, HAUT2); lt(k, (.25, 0, .95), -.7, T, 'fell'); fahne64(k, (1.22, 0, 1.05), 1.4); k.mark('spots', (.1, 0, 1.22), PI)
def n64_know_0(k):                                                      # Medrese: Hofschule mit Portal, Kümbet als Sternwarte mit Messingkugel
    bod(k, 2.85, 2.85, GND); haus(k, (.2, 0, -.5), 1.9, 1.05, 1.2, 0, None, (.68,), (-.4, .4), (0,), (), 'flach'); portal(k, (.1, 0, .24), .82, 1.45, .32, .44, 1.0, m=4); kuembet(k, (-.85, 0, -.55), .48, 1.5, 1.05, .3, False, (0, 6, 4)); himmelskugel(k, (.72, 1.12, -.6)); bx(k, HO, (-.75, .26, .75), (.6, .045, .32), ohne=()); [bx(k, HO2, (-.75 + q * .22, 0, .75), (.05, .26, .24)) for q in (1, -1)]; book(k, (-.88, .305, .75), .42, 0, .2, KR); book(k, (-.62, .305, .75), .4, .3, .2, KO); lt(k, (-.75, 0, .42), 0, T, 'tuch', 1, HAUT3); lt(k, (.45, 0, .85), -.6, KO, 'tuch', 1, HAUT2); fahne64(k, (1.25, 0, .95), 1.4); k.mark('spots', (.1, 0, 1.2), PI)
def himmelskugel(k, p, s=1.):
    with k.at(p, 0, s): lat(k, [(.14, 0), (.05, .06), (.04, .26)], HO2, 7, cap=False); k.ball(KO, (0, .44, 0), .13, 1); [k.tube(GO, [(math.cos(i / 10 * TAU) * .2 * math.cos(q), .44 + math.sin(i / 10 * TAU) * .2, math.cos(i / 10 * TAU) * .2 * math.sin(q)) for i in range(11)], .013, 3) for q in (.3, 1.87)]
def wurfmaschine(k, p, ry=0, s=1.):
    """Zugblide: Dreibeinböcke, langer Wurfarm, Zugseile und Schlinge"""
    with k.at(p, ry, s):
        [k.beam(HO2, (q * .34, 0, e * .42), (q * .17, 1.0, 0), .07, .07, 0) for q in (1, -1) for e in (1, -1)]; [k.beam(HO, (q * .34, .05, -.46), (q * .34, .05, .46), .08, .07, 0) for q in (1, -1)]; k.beam(HO, (-.36, .1, .3), (.36, .1, .3), .06, .06, 0); k.rod(0x5c6068, (-.22, 1.0, 0), (.22, 1.0, 0), .03, 6); a, b = Vector((0, .78, .52)), Vector((0, 1.55, -1.25)); k.rod(HO, a, b, .05, 6, .6); k.beam(T, a.lerp(b, .3), a.lerp(b, .42), .11, .11, 0, m='t'); [k.rod(ROPE, tuple(a), (x, .1, .62), .011, 3) for x in (-.15, 0, .15)]; k.rod(ROPE, tuple(b), (0, .75, -1.12), .011, 3); k.ball(HS3, (0, .68, -1.12), .085, 0)
def n64_siege_0(k):                                                     # Zeughaus: Halle, Zugblide in Arbeit, Naphthakrüge, Geschütz
    bod(k, 4.45, 4.45, GND); haus(k, (-1.05, 0, -1.35), 2.0, 1.1, 1.2, 0, None, (-.75, .75), (-.6, .1, .7), (0,), (0,), 'tonnez', False); tor(k, (-1.05, 0, -.715), .7, .8); kuembet(k, (.35, 0, -1.55), .44, 1.45, .95, .3, False, (0, 2, 4), zack=False); wurfmaschine(k, (1.45, 0, -.35), 0, 1.0); ofen(k, (1.55, 0, -1.75), .85); kanone(k, (-1.15, 0, .85), .15, 1.05); kugeln(k, (-.7, 0, 1.0), 1.2)
    [krug(k, (x, 0, z), 1.05, c) for x, z, c in ((.35, .7, 0xb5673a), (.55, .85, 0xb5673a), (.3, .95, TK), (.6, 1.1, 0xb5673a))]; [bar(k, p, 1., HO) for p in ((1.7, 0, 1.2), (1.45, 0, 1.35))]; stp(k, (-1.95, 0, .3), 3, 4, .8, .07, PI / 2, HO2, HOH); lt(k, (-.5, 0, .4), -1.2, T, 'fell'); lt(k, (.85, 0, .35), .7, WE, 'tuch', 1, HAUT2); lt(k, (.05, 0, 1.0), .9, KO, 'spitz'); [fahne64(k, (q * 2.05, 0, 2.02), 1.55) for q in (1, -1)]; k.mark('spots', (-.1, 0, 1.9), PI)
def tor(k, p, w=.62, h=.76, ry=0, c=T):
    """Zweiflügliges Tor mit Messingbeschlag im Steinrahmen"""
    with k.at(p, ry): bx(k, HS4, (0, 0, 0), (w + .18, h + .12, .05), ohne=(0, 3)); [(bx(k, c, (q * w / 4, 0, .02), (w / 2 - .015, h, .02), ohne=(0, 3)), [bx(k, GO, (q * w / 4, y, .034), (w / 2 - .04, .035, .01), ohne=(0, 3)) for y in (h * .2, h * .75)], stern(k, (q * w / 4, h * .5, .036), w * .1, GO)) for q in (1, -1)]
def eckturm(k, p, r, h, hd, n=8, kegel=True, fenster=(0, 2, 4, 6)):
    """Achteckiger Festungsturm mit Zinnenkranz, wahlweise Kegeldach"""
    with k.at(p):
        lat(k, [(r * 1.12, 0), (r * 1.08, .2), (r, .24), (r, h - .06), (r * 1.15, h + .06), (r * 1.15, h + .14)], [HS3, HS3, HS, HS4, HS4], 8, ph=PI / 8, cap=LE); ap = r * math.cos(PI / 8); b = 2 * r * math.sin(PI / 8)
        for i in range(8):
            with dreh(k, i * TAU / 8):
                sternband(k, (0, h - .24, ap + .004), b * .99, .15, 3)
                if i in fenster: schlitz(k, (0, h * .5, ap), 0, .26)
                w = b * .25; z = ap * 1.15 - .05; bx(k, (HS4, T)[i % 2], (0, h + .14, z), (b * .56, .2, .1))
        if kegel: lat(k, [(r * .84, h + .13), (r * .84, h + .42)], HS, 8, ph=PI / 8, cap=False); kegeldach(k, (0, h + .42, 0), r * .98, hd, 8)
def n64_castle_0(k):                                                    # Burg: achteckige Ecktürme, Zinnenmauer mit Strebetürmen, Prunktor, Palas mit Bogengang, großer achteckiger Bergfried
    bod(k, 6.0, 6.0, GND); A = 2.28; feld_(k, (0, 0, 1.1), 1.6, 3.4); [eckturm(k, (q * A, 0, z), .54, 1.55 if z > 0 else 1.85, .95, kegel=True) for q in (1, -1) for z in (A, -A)]
    mauer(k, (A - .45, -A), (-A + .45, -A), 1.1, .26); mauer(k, (A, A - .45), (A, -A + .45), 1.1, .26); mauer(k, (-A, -A + .45), (-A, A - .45), 1.1, .26); mauer(k, (-A + .45, A), (-.75, A), 1.1, .26); mauer(k, (.75, A), (A - .45, A), 1.1, .26); [strebe(k, (q * (A + .08), 0, z), .2, 1.15) for q in (1, -1) for z in (-.7, .7)]; [strebe(k, (x, 0, -A - .08), .2, 1.15) for x in (-.75, .75)]
    with k.at((0, 0, A)):                                                # Torbau mit offener Durchfahrt
        [bx(k, HS, (q * .6, 0, 0), (.44, 1.0, .8), ohne=(0, 1)) for q in (1, -1)]; A_ = spitzbogen(.38, .55, 4); m = len(A_) - 1
        for e in (1, -1): [fl(k, HS, [(*A_[j], e * .4), (*A_[j + 1], e * .4), (A_[j + 1][0], 1.1, e * .4), (A_[j][0], 1.1, e * .4)][::e]) for j in range(m)]
        k.add([(X, y, z) for z in (.4, -.4) for X, y in A_], [(j + 1, j, m + 1 + j, m + 2 + j) for j in range(m)], HS2, jit=.02); bx(k, HS, (0, 1.0, 0), (1.64, .95, .8), ohne=(0,)) if False else [bx(k, HS, (q * .6, 1.0, 0), (.44, .1, .8), ohne=(0, 1)) for q in (1, -1)]; bx(k, HS, (0, 1.1, 0), (1.64, .75, .8), ohne=(0,)); bx(k, TK2, (0, 1.16, .4), (1.3, .5, .012), ohne=(3,)); bogenzeichen(k, (0, 1.41, .415), .19); [stern(k, (q * .47, 1.41, .412), .12, WE, T) for q in (1, -1)]; [sternband(k, (0, 1.68, e * .404), 1.6, .13, ry=0 if e > 0 else PI) for e in (1, -1)]; [qd(k, T, (q * .6, .2, .404), (.12, .85)) for q in (1, -1)]; [qd(k, 0x4a5058, (-.3 + i * .15, .72, .12), (.03, .45)) for i in range(5)]; bx(k, HS4, (0, 1.85, 0), (1.8, .07, .96), ohne=()); [bx(k, (HS4, T)[i % 2], (-.72 + i * .36, 1.92, e * .4), (.2, .2, .1)) for i in range(5) for e in (1, -1)]
    haus(k, (-.65, 0, -1.4), 2.1, 1.45, 1.05, 0, None, (-.7, 0, .7), (-.7, 0, .7), (), (0,), 'tonnez', fy=.92, steine=10); arkade(k, (-.65, 0, -.5), 2.0, .72, 4, 0, .36)
    with k.at((1.1, 0, -1.2)):
        r = .74; h = 2.6; y1 = achteck(k, (0, 0, 0), r, h, .5); ap = r * math.cos(PI / 8); b = 2 * r * math.sin(PI / 8)
        for i in range(8):
            with dreh(k, i * TAU / 8): (bx(k, HS, (0, 0, ap * .9), (.56, .95, ap * .2 + .12)), tuer(k, (0, 0, ap + .062), .32, .7)) if i == 0 else nische(k, (0, y1 + .08, ap), b * .5, .44, 0, HS2, HS4, (TK, T)[i % 2]); fen(k, (0, 1.72, ap), .18, .38); sternband(k, (0, 1.42, ap + .004), b * .99, .17, 3); flechtband(k, (0, h - .22, ap + .004), b * .99, .15, 4)
        lat(k, [(r, h - .04), (r * 1.14, h + .07), (r * 1.14, h + .14)], [HS4, HS4], 8, ph=PI / 8, cap=False); kegeldach(k, (0, h + .14, 0), r * 1.18, 1.5, 8)
    haus(k, (-1.5, 0, .8), .85, .8, 1.5, 0, None, (0,), (0,), (0,), (), 'tonne', band=False); jurte(k, (1.35, 0, .55), .48, -.5); becken(k, (.35, 0, .2), .3, False); kanone(k, (1.45, 0, 1.5), 0, .8); kugeln(k, (1.12, 0, 1.5)); lt(k, (-.2, 0, .55), .1, T, 'fell'); lt(k, (-.6, 0, 1.5), 1., T, 'fell', 1, HAUT2); lt(k, (.6, 0, .85), -.6, WE, 'frau', 1, HAUT3); [fahne64(k, (q * .74, 1.9, A - .32), 1.1) for q in (1, -1)]; [behang(k, (q * 1.28, .98, A + .16), .32, .58) for q in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def n64_store_0(k):                                                     # Warenlager der Karawanen: Tonnenhalle, Ballen, Lastkamel
    bod(k, 4.4, 2.9, GND); haus(k, (-1.0, 0, -.5), 2.0, .95, 1.2, 0, None, (-.75, .75), (-.5, .5), (0,), (0,), 'tonnez', False); tor(k, (-1.0, 0, .13), .66, .72); kuembet(k, (.55, 0, -.65), .48, 1.05, .85, .3, True, (4,), zack=False); segel(k, (1.55, 0, -.55), .95, .95, .9); [ballen(k, p, 1., c) for p, c in (((1.35, 0, -.6), 0xe6d6b2), ((1.7, 0, -.55), KR), ((1.5, .18, -.58), 0xe6d6b2))]; lastkamel(k, (.85, 0, .65), PI / 2 + .2, .85); [sck(k, (x, 0, z), 1., c) for x, z, c in ((-.3, .6, 0xe6d6b2), (-.12, .82, T), (-.5, .85, 0xe6d6b2))]; krug(k, (-1.75, 0, .55), 1.2); krug(k, (-1.55, 0, .7), 1., KO); lt(k, (.2, 0, .85), .8, T, 'tuch', 1, HAUT2); fahne64(k, (2.0, 0, 1.15), 1.35); k.mark('spots', (0, 0, 1.25), PI)
def n64_wood_0(k):                                                      # Holzplatz: Zimmermannshütte, Stapel, Sägebock, geschnitzte Türflügel
    bod(k, 4.4, 2.9, GND); haus(k, (-1.25, 0, -.6), 1.35, .82, .95, 0, .15, (-.4,), (0,), (0,), (0,), 'zelt', band=False, hd=.75); stp(k, (.75, 0, -.8), 4, 5, 1.35, .1, 0, 0x7a5c40, HOH); [k.beam(HO2, (.6 + q * .38, 0, .4 + e * .16), (.6 + q * .38, .55, .4 - e * .16), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; k.rod(0x8a6844, (-.05, .52, .4), (1.3, .52, .4), .11, 7); bx(k, STEEL, (.62, .48, .4), (.02, .13, .8), (.2, 0, 0), ohne=()); lt(k, (.62, 0, .95), PI, T, 'fell', 1, HAUT2); lt(k, (.62, 0, -.1), 0, KR, 'spitz')
    with k.at((-1.0, 0, .55), .25, 1, -.12): [bx(k, HO, (q * .24, 0, 0), (.44, .78, .05), ohne=()) for q in (1, -1)]; [(stern(k, (q * .24, .53, .03), .15, HOH, T), stern(k, (q * .24, .2, .03), .13, HOH, KR)) for q in (1, -1)]
    lt(k, (-.55, 0, .95), PI + .4, WE, 'tuch', 1, HAUT3); axe(k, (1.6, 0, .75), .4, .3); k.cyl(0x8a6844, (1.6, 0, .72), .16, .25, 8); pappel(k, (1.95, 0, -.95), .8); pappel(k, (1.7, 0, -.2), .6); fahne64(k, (2.0, 0, 1.1), 1.35); k.mark('spots', (0, 0, 1.25), PI)
def n64_stone_0(k):                                                     # Steinbruch: heller Tuff, Dreibaum mit Quader, Steinmetz am Sternfeld
    bod(k, 4.4, 2.9, GND); [k.rock(c, p, d, 13) for c, p, d in ((HS2, (-1.15, .34, -.75), (1.0, .85, .55)), (HS, (-.1, .24, -.95), (.75, .6, .4)), (tint(HS2, .92), (-1.8, .18, -.2), (.42, .5, .4)))]
    with k.at((.85, 0, -.45)): [k.beam(HO2, (math.sin(a) * .5, 0, math.cos(a) * .5), (0, 1.5, 0), .07, .07, 0) for a in (.5, 2.6, 4.7)]; bx(k, T, (0, 1.38, 0), (.17, .18, .17), ohne=()); k.rod(ROPE, (0, 1.4, 0), (0, .66, 0), .012, 3); bx(k, HS4, (0, .4, 0), (.32, .26, .26), ohne=()); bx(k, HO2, (0, .39, 0), (.06, .29, .29), ohne=())
    segel(k, (1.65, 0, -.55), .8, .85, .85); [bx(k, (HS, HS4)[i % 2], (1.45 + (i % 2) * .32, .2 * (i // 2), -.65), (.28, .19, .24), ohne=(0,)) for i in range(4)]
    with k.at((-.55, 0, .55), .2, 1, -.16): bx(k, HS4, (0, 0, 0), (.62, .62, .1), ohne=()); stern(k, (0, .32, .055), .23, TK, WE); [raute(k, (a * .24, .32 + b * .24, .055), .05, T) for a in (1, -1) for b in (1, -1)]
    lt(k, (-.5, 0, 1.0), PI, T, 'tuch', 1, HAUT2); lt(k, (.45, 0, .65), 1.2, WE, 'bar'); [bx(k, HS2, (1.2 + i * .3, 0, .72), (.26, .2, .24)) for i in range(3)]; bx(k, HS, (1.35, .2, .72), (.26, .2, .24)); [k.rock(GOLD, p, .09, 9) for p in ((-1.35, .06, .2), (.2, .06, -.35))]; fahne64(k, (2.05, 0, 1.15), 1.35); k.mark('spots', (.2, 0, 1.25), PI)
def kahn(k, p, ry=0, s=1., segel_=False):
    """Küstenkahn mit rotem Dollbord"""
    with k.at(p, ry, s):
        S = [(-.78, .05, .16), (-.6, .19, .08), (-.2, .26, .02), (.25, .26, .02), (.62, .16, .1), (.88, .01, .28)]; V = []; [V.extend([(-w, .22 + y, z), (-w * .6, -.08 + y * .4, z), (w * .6, -.08 + y * .4, z), (w, .22 + y, z)]) for z, w, y in S]; n = len(S); F = [(j * 4 + i, j * 4 + i + 1, j * 4 + i + 5, j * 4 + i + 4) for j in range(n - 1) for i in range(3)]; k.add(V, F + [f[::-1] for f in F], KR, jit=.06); [k.tube(T, [(q * w, .23 + y, z) for z, w, y in S], .024, 4, 't') for q in (1, -1)]; [bx(k, HOH, (0, .12, z), (.44, .03, .1), ohne=()) for z in (-.3, .15)]; k.rod(HOH, (.05, .2, -.3), (.3, .3, .5), .014, 4)
def n64_harbor_0(k):                                                    # Hafen mit Werft (Tersane): Bootshalle aus Spitzbögen, achteckiger roter Turm, zwei Stege, Kahn
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, HS2, (0, -.45, -.25), (4.35, .62, 1.05)); [bx(k, mix(HS2, PFL, k.R()), (-2.05 + i * .273, .17, -.25), (.262, .03, 1.07), ohne=(0,)) for i in range(16)]; bx(k, HS4, (0, .06, .27), (4.35, .1, .03), ohne=(3,))
    haus(k, (-.7, 0, -1.85), 2.6, 1.0, 1.1, 0, None, (), (-.9, 0, .9), (), (0,), 'tonnez', False); arkade(k, (-.7, .0, -1.0), 2.5, .92, 4, 0, .3, False, False); [bx(k, T, (-.7, .97, -1.05), (2.56, .12, .14), ohne=())]; [nische(k, (-1.6 + i * .6, .02, -1.292), .42, .74, 0, DU, None) for i in range(4)]
    with k.at((1.4, 0, -1.7)):
        r = .62; h = 1.7; lat(k, [(r * 1.1, 0), (r * 1.06, .3), (r, .34)], [HS3, HS2], 8, ph=PI / 8, cap=False); lat(k, [(r, .3), (r, h)], 0xb0573e, 8, ph=PI / 8, cap=False); ap = r * math.cos(PI / 8); b = 2 * r * math.sin(PI / 8)
        for i in range(8):
            with dreh(k, i * TAU / 8): (tuer(k, (0, 0, ap + .05), .28, .6) if i == 0 else fen(k, (0, .78, ap), .16, .32) if i % 2 == 0 else schlitz(k, (0, .8, ap))); sternband(k, (0, h - .24, ap + .004), b * .99, .17, 3)
        lat(k, [(r, h - .05), (r * 1.14, h + .06), (r * 1.14, h + .13)], [HS4, HS4], 8, ph=PI / 8, cap=False); kegeldach(k, (0, h + .13, 0), r * 1.18, 1.05, 8)
    [steg(k, x, .62, .25, 2.1, (HO, HOH), HO2) for x in (-1.35, 1.35)]; kahn(k, (.05, -.1, 1.15), .06, 1.05); kahn(k, (-2.0, -.1, 1.25), -.03, .8)
    with k.at((.55, .2, -.05)): k.beam(HO2, (0, 0, 0), (0, 1.25, 0), .09, .09, 0); k.beam(HO, (0, 1.15, -.3), (0, 1.5, .72), .06, .06, 0); k.rod(ROPE, (0, 1.48, .68), (0, .82, .68), .01, 3); ballen(k, (0, .62, .68), .8); bx(k, T, (0, .85, 0), (.12, .16, .12), ohne=())
    net(k, (1.5, .205, -.45), .7, .5, .1); ballen(k, (-.35, .205, -.45)); ballen(k, (-.05, .205, -.4), .9, KR); krug(k, (-2.0, .205, -.45), 1.); krug(k, (-1.8, .205, -.3), .9, KO); lt(k, (-1.35, .22, .9), 0, T, 'tuch', 1, HAUT2); lt(k, (1.35, .22, 1.2), .2, KR, 'fell'); lt(k, (.15, .205, -.3), .6, WE, 'frau', 1, HAUT3)
    mast(k, (2.02, .19, .1), 1.5, .6, .42); mast(k, (-2.02, .19, .1), 1.5, .6, .42); k.mark('spots', (.1, .2, .1), 0)
# ====================================================================== Mauern
def n64_walls_c(k):                                                     # Eckturm: Achteck mit Sternband und Kegelhut
    k.ao = .6; k.aos = .5; r = .4; lat(k, [(r * 1.12, 0), (r * 1.08, .13), (r, .16), (r, .92), (r * 1.16, 1.0), (r * 1.16, 1.06)], [HS3, HS3, HS, HS4, HS4], 8, ph=PI / 8, cap=False); ap = r * math.cos(PI / 8); b = 2 * r * math.sin(PI / 8)
    for i in range(8):
        with dreh(k, i * TAU / 8): qd(k, TK2, (0, .74, ap + .004), (b * .99, .14)); raute(k, (0, .81, ap + .009), .055, (WE, T)[i % 2]); i % 2 == 0 and schlitz(k, (0, .36, ap), 0, .22)
    lat(k, [(r * 1.2, 1.05), (r * .76, 1.29)], T, 8, ph=PI / 8, cap=False); lat(k, [(r * .76, 1.29), (.015, 1.7)], TK, 8, ph=PI / 8, cap=False); k.ball(GO, (0, 1.72, 0), .035, 0)
def n64_walls_a(k):                                                     # Mauerstück: glatter Haustein, helle Deckplatte, Spitzzinnen
    k.ao = .6; k.aos = .35; k.add([(0, 0, .15), (.75, 0, .15), (.75, .14, .15), (0, .14, .15), (0, 0, -.15), (.75, 0, -.15), (.75, .14, -.15), (0, .14, -.15)], [(0, 1, 2, 3), (5, 4, 7, 6), (3, 2, 6, 7)], HS3, jit=.02); k.add([(0, .14, .12), (.75, .14, .12), (.75, .72, .12), (0, .72, .12), (0, .14, -.12), (.75, .14, -.12), (.75, .72, -.12), (0, .72, -.12)], [(0, 1, 2, 3), (5, 4, 7, 6)], HS, jit=.02)
    k.add([(0, .72, .15), (.75, .72, .15), (.75, .77, .15), (0, .77, .15), (0, .72, -.15), (.75, .72, -.15), (.75, .77, -.15), (0, .77, -.15)], [(0, 1, 2, 3), (5, 4, 7, 6), (3, 2, 6, 7)], HS4, jit=.02); [kiste(k, c, (x, y, e * .12), (w, .1, .024), ohne=(0, 3 if e > 0 else 2)) for x, y, w, c, e in ((.2, .28, .22, HS2, 1), (.52, .48, .2, HS4, 1), (.55, .25, .2, HS2, -1), (.22, .46, .22, HS4, -1))]
    for x in (.1875, .5625): V = [(x - .11, .77), (x + .11, .77), (x + .11, .88), (x, 1.0), (x - .11, .88)]; k.add([(a, b, z) for z in (.05, -.05) for a, b in V], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5), (1, 6, 7, 2), (0, 4, 9, 5), (2, 7, 8, 3), (4, 3, 8, 9)], HS4 if x < .3 else T, mt(HS4 if x < .3 else T), jit=.02)
def n64_gates(k):                                                       # Tor: zwei achteckige Kegeltürme, dazwischen der Torbau mit Muqarnas-Bogen auf beiden Seiten
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for q in (1, -1):
        with k.at((q * 1.95, 0, 0)): bx(k, HS3, (0, 0, 0), (.54, .14, .3)); bx(k, HS, (0, .14, 0), (.54, .58, .24), ohne=(0, 1)); bx(k, HS4, (0, .72, 0), (.54, .05, .3), ohne=())
        with k.at((q * 1.22, 0, 0)):
            r = .5; h = 1.6; lat(k, [(r * 1.1, 0), (r * 1.07, .16), (r, .2), (r, h - .05), (r * 1.14, h + .05), (r * 1.14, h + .11)], [HS3, HS3, HS, HS4, HS4], 8, ph=PI / 8, cap=False); ap = r * math.cos(PI / 8); b = 2 * r * math.sin(PI / 8)
            for i in range(8):
                with dreh(k, i * TAU / 8): sternband(k, (0, h - .23, ap + .004), b * .99, .16, 3); nische(k, (0, .3, ap), b * .54, .85, 0, HS2, HS4, (TK, T)[i // 2 % 2]) if i % 2 else fen(k, (0, .62, ap), .15, .36)
            kegeldach(k, (0, h + .11, 0), r * 1.18, 1.1, 8)
    ys, a, yt = 1.02, .64, 1.94; Y = [ys, 1.18, 1.32, 1.45]; Q = [.64, .5, .32]
    [bx(k, HS2, (q * .7, 0, 0), (.12, 1.45, .56), ohne=(0, 1)) for q in (1, -1)]; bx(k, HS, (0, 1.45, 0), (1.52, yt - 1.45, .56), ohne=())
    for j in range(2):                                                   # gestufte Zellen schließen den Bogen
        w = (Q[j + 1]); [bx(k, (HS4, TK3)[j], (q * (w + (.66 - w) / 2), Y[j] + .08, 0), (.66 - w, 1.46 - Y[j] - .08, .5 - .06 * j), ohne=()) for q in (1, -1)]
        for q in (1, -1):
            for e in (1, -1): [k.cone((GO, T)[j], (q * (w + .05 + i * .1), Y[j] + .085, e * (.2 - .05 * j)), .045, -.09, 4, m=mt((GO, T)[j])) for i in range(2 if j else 1)]
    bx(k, HS4, (0, yt, 0), (1.56, .07, .68), ohne=()); [bx(k, (T, HS4)[i % 2], (-.6 + i * .3, yt + .07, e * .26), (.19, .19, .09)) for i in range(5) for e in (1, -1)]
    for e in (0, PI):
        with dreh(k, e): qd(k, TK2, (0, 1.5, .285), (1.4, .38)); bogenzeichen(k, (0, 1.69, .292), .155); [stern(k, (q * .45, 1.69, .292), .12, WE, T) for q in (1, -1)]; [qd(k, T, (q * .7, .1, .285), (.08, 1.3)) for q in (1, -1)]
    with k.part('door', (0, 0, 0)):
        for i in range(6): x = -.525 + i * .21; bx(k, (HO, HO2)[i % 2], (x, .03, 0), (.2, 1.0 if i in (0, 1, 4, 5) else 1.03, .07), ohne=())
        [bx(k, GO, (0, y, 0), (1.27, .055, .1), ohne=()) for y in (.16, .86)]
        for e in (0, PI):
            with dreh(k, e): [bx(k, T, (q * .31, .26, .036), (.5, .54, .014), ohne=(3,)) for q in (1, -1)]; [stern(k, (q * .31, .53, .055), .2, WE, TK) for q in (1, -1)]
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_64|fhome_64_\d(_[bc])?|uniq_64|n64_\w+)$', n)}
