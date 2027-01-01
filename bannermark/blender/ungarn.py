# Volk 56 Ungarn, frei nach der Geschichte: Dörfer und Burgen zwischen Donau und Theiß. Lange weiß gekalkte Häuser mit steilem Schilfdach, der Giebel zur Straße mit bemaltem Sonnenstrahl-Muster und gekreuzten
# Pferdekopfbrettern, an der Seite der Laubengang (Tornác) mit Holzsäulen, darunter Bündel aus Paprika und Maiskolben; Ziehbrunnen mit langem Hebel, geschnitzte Dachtore, Holztürme mit vier Ecktürmchen,
# Burgen aus hellem Stein mit runden Ecktürmen und bunt gelegten Ziegelrauten. Zeichen: Pferdekopf, Tulpe, Kranich. Bewusst anders als Volk 41 (goldenes Walmdach, farbiger Sockel) und 61 (kaisergelber Barock).
# Die Spielerfarbe liegt in Giebelbrettern, Schilflagen, Firstpolster, Türen, Ziegeldächern und Fahnen. Haupthallen, Wohnhäuser (je Stufe drei Fassungen), Volksbau Gestüt, alle Bauten, Mauern, Tor.
from imm import *
from mathutils import Matrix
from nations import qz, roskopf
from schlank import kiste, stange, schlauch
from kosaken import kanone, kugeln, ochs, pappel, flecht
def bx(k, c, p, d, r=(0, 0, 0), m=None, ohne=(0,)): kiste(k, c, p, d, r, m or mt(c), None, ohne if not (r[0] or r[2]) else ())
KALK, KALK2, SOCK = 0xf8f4ea, 0xe8e0d0, 0xb3a68f                             # Kalkputz, Schatten, Lehmsockel
SCH, SCH2, SCH3 = 0xb6a37c, 0x97845f, 0xcdbd97                              # Schilf, graubraun
HO, HO2, HOD, HOH = 0x9a6d42, 0x6e4a2e, 0x453022, 0xc49a68
BUR, BUR2, BUR3 = 0xe0d8c4, 0xc9bfa8, 0xf0ead9                              # heller Burgstein
PAP, MAI, GRU, BLA, LEI, DU = 0xc0342a, 0xf0c04a, 0x4c7a45, 0x35507a, 0xf6eedb, 0x2a211c
SIN, SIN2 = 0x7d6a58, 0x64523f                                             # Holzschindeln
LEHM, GND, PFL, PFL2, WEG = 0xc7a676, 0xb9b06c, 0xd8ccb0, 0xc2b494, 0xcfb98a
HAUT, HAUT2, HAUT3 = 0xe0aa7c, 0xc98f62, 0xefc39c
RO = (0x7a4a2c, 0xb9b2a8, 0x3a2a22, 0xc08a52, 0xe2dccf)                      # Pferdefarben
def fl(k, c, P, m=None): k.add(P, [tuple(range(len(P)))], c, m or mt(c), jit=.03)      # eine Seite, Punkte gegen den Uhrzeigersinn
def two_(k, c, P): n = tuple(range(len(P))); k.add(P, [n, n[::-1]], c, mt(c), jit=.03)
# ---------- Zeichen (flach, Blick +z) ----------
KOPF = [(.75, -1), (.7, -.2), (.45, .4), (.02, .68), (-.12, .95), (-.3, .62), (-.85, .15), (-.95, -.12), (-.7, -.3), (-.2, -.1), (-.05, -.35), (-.15, -1)]
def rosszeichen(k, p, s=.15, c=LEI, ry=0, zaum=PAP):
    with k.at(p, ry): fl(k, c, [(x * s, y * s, 0) for x, y in KOPF]); zaum and fl(k, zaum, [(x * s, y * s, .004) for x, y in ((-.62, -.24), (-.5, -.19), (-.44, .44), (-.56, .33))])
def tulpe(k, p, s=.1, c=PAP, ry=0, blatt=GRU):
    with k.at(p, ry):
        fl(k, c, [(x * s, y * s, 0) for x, y in ((-.12, 0), (.12, 0), (.55, .35), (.6, 1.05), (.25, .65), (0, 1.1), (-.25, .65), (-.6, 1.05), (-.55, .35))]); blatt and [fl(k, blatt, [(x * s, y * s, 0) for x, y in ((0, 0), (0, -.9), (e * .75, -.2), (e * .8, .1))[::e]]) for e in (1, -1)]
def raute(k, p, s, c, ry=0):
    with k.at(p, ry): fl(k, c, [(-s, 0, 0), (0, -s, 0), (s, 0, 0), (0, s, 0)])
def stickband(k, p, w, n, s=.085, ry=0, grund=None):
    """Fries aus Tulpen und Rauten im Wechsel, wie auf Stickereien"""
    with k.at(p, ry):
        grund and qd(k, grund, (0, -s * 1.1, 0), (w, s * 2.4))
        for i in range(n): x = (i + .5) / n * w - w / 2; tulpe(k, (x, 0, .006), s, (PAP, T)[i % 2] if grund != T else (PAP, MAI)[i % 2]) if i % 2 == 0 else raute(k, (x, s * .1, .006), s * .5, MAI)
# ---------- Dach und Haus ----------
def dach(k, B, L, h, dh, lr=0., ll=0., n=4, band=(2,), ov=.15, oz=.13, c=(SCH, SCH2, SCH3), first=T, brett=T, knauf='ross', dick=.1):
    """Steiles Satteldach aus Schilf, First entlang z, Traufhöhe h, First dh höher; lr und ll = Tiefe des Laubengangs rechts und links (flacher Vorsprung). band = Schilflagen in Spielerfarbe"""
    Z = L / 2 + oz; H = h + dh
    for s, l in ((1, lr), (-1, ll)):
        P = [(B / 2 + l + .1, h - .3 * (l + .1)), (B / 2, h)] if l else [(B / 2 + ov, h - dh / (B / 2) * ov * .75), (B / 2, h)]
        P += [(B / 2 * (1 - i / n), h + dh * i / n) for i in range(1, n + 1)]
        def F(c, Q, m=None): fl(k, c, [(s * x, y, z) for x, y, z in (Q if s > 0 else Q[::-1])], m)
        for j, (a, b) in enumerate(zip(P, P[1:])):
            dx, dy = b[0] - a[0], b[1] - a[1]; q = math.hypot(dx, dy); u, v = dy / q, -dx / q; q1, q2 = dick * (1.15 if j == 0 else 1.), dick * .62; A, C = (a[0] + u * q1, a[1] + v * q1), (b[0] + u * q2, b[1] + v * q2); f = T if j - 1 in band else c[(j * 2 + 1) % 3]
            F(f, [(A[0], A[1], Z), (A[0], A[1], -Z), (C[0], C[1], -Z), (C[0], C[1], Z)]); F(tint(f, .72), [(a[0], a[1], Z), (a[0], a[1], -Z), (A[0], A[1], -Z), (A[0], A[1], Z)], mt(f)); g = tint(c[1], .92)
            F(g, [(a[0], a[1], Z), (A[0], A[1], Z), (C[0], C[1], Z), (b[0], b[1], Z)]); F(g, [(b[0], b[1], -Z), (C[0], C[1], -Z), (A[0], A[1], -Z), (a[0], a[1], -Z)])
        F(tint(c[1], .6), [(P[0][0], P[0][1], -Z), (P[0][0], P[0][1], Z), (P[1][0], P[1][1], Z), (P[1][0], P[1][1], -Z)])
        if brett:
            a, b = P[1], P[-1]; E = P[0]
            for e in (1, -1):
                z = e * (Z + .012); Q = [(E[0] + .02, E[1] - .03), (a[0] + .03, a[1] - .02), (0, H - .02), (0, H + .13), (a[0] + .05, a[1] + .13), (E[0] + .05, E[1] + .1)]; V = [(s * x, y, z) for x, y in Q]; W = [(x, y, z - e * .03) for x, y, _ in V]; V, W = (V, W) if e * s > 0 else (V[::-1], W[::-1]); k.add(V, [(0, 1, 4, 5), (1, 2, 3, 4)], brett, mt(brett), jit=.02); k.add([(x, y, z + e * .006) for x, y in [(s * (Q[1][0] * (1 - t) + .02), Q[1][1] + (Q[2][1] - Q[1][1]) * t + .075) for t in (.2, .45, .7)]] + [(x, y - .05, z + e * .006) for x, y in [(s * (Q[1][0] * (1 - t) + .02), Q[1][1] + (Q[2][1] - Q[1][1]) * t + .075) for t in (.32, .57, .82)]], [(0, 3, 1), (1, 4, 2)] if e * s < 0 else [(1, 3, 0), (2, 4, 1)], MAI, jit=0)
    stange(k, SCH2, (0, H + .03, -Z - .02), (0, H + .03, Z + .02), .085, 7, anfang=True, ende=True); first and stange(k, first, (0, H + .045, -Z * .8), (0, H + .045, Z * .8), .095, 7, m=mt(first), anfang=True, ende=True)
    m = max(2, round(L / .55)); [k.beam(HO2, (e * .16, H - .1, (i + .5) / m * L - L / 2), (-e * .06, H + .17, (i + .5) / m * L - L / 2 + e * .03), .03, .03, 0) for i in range(m) for e in (1, -1)]
    if knauf == 'ross':
        for e in (1, -1):
            for q in (1, -1): s = .2; P = [(q * (x * s * -1 + .04), y * s + H + .25) for x, y in KOPF]; z = e * (Z + .02 + .012 * q); two_(k, HOH if q > 0 else tint(HOH, .85), [(x, y, z) for x, y in P])
def sonne(k, B, h, dh, z, e=1, c=(T, LEI), kern=MAI, n=8, r=.86):
    """Giebelbretter als Sonnenstrahlen: Fächer aus der Mitte der Giebelbasis"""
    b, H = B / 2 * r, dh * r; y0 = h + .02; P = []
    for i in range(n + 1): a = i / n * PI; ca, sa = math.cos(a), math.sin(a); q = 1 / (abs(ca) / b + sa / H); P.append((ca * q, y0 + sa * q))
    for i in range(n): f = c[i % 2] if i < n / 2 else c[(n - 1 - i) % 2]; V = [(0, y0, z), (*P[i], z), (*P[i + 1], z)]; fl(k, f, V if e > 0 else V[::-1])
    R = min(b, H) * .3; V = [(math.cos(i / 6 * PI) * R, y0 + math.sin(i / 6 * PI) * R, z + e * .008) for i in range(7)]; fl(k, kern, V if e > 0 else V[::-1]); R *= .55; V = [(math.cos(i / 6 * PI) * R, y0 + math.sin(i / 6 * PI) * R, z + e * .014) for i in range(7)]; fl(k, PAP, V if e > 0 else V[::-1])
def fen(k, p, w=.2, h=.26, ry=0, laden=T, kasten=True):
    """Kleines Fenster mit weißem Kreuz, Läden und rotem Blumenkasten; p = Unterkante in der Wandfläche"""
    with k.at(p, ry):
        qd(k, HO2, (0, -.025, .005), (w + .06, h + .055)); qd(k, DU, (0, 0, .01), (w, h)); qd(k, LEI, (0, 0, .014), (.022, h)); qd(k, LEI, (0, h * .55, .015), (w, .022))
        if laden: [bx(k, laden, (q * (w * .5 + .065), -.01, .012), (.085, h + .02, .016), ohne=(0, 3)) for q in (1, -1)]; [raute(k, (q * (w * .5 + .065), h * .5, .022), .026, LEI) for q in (1, -1)]
        if kasten: bx(k, HO, (0, -.075, .035), (w + .05, .05, .06), ohne=(3,)); [bx(k, PAP if i % 2 == 0 else GRU, (-w * .4 + i * w * .27, -.028, .035), (w * .25, .035, .05), ohne=(0, 3)) for i in range(4)]
def tuer(k, p, w=.32, h=.58, ry=0, c=T, stufe=True):
    """Bemalte Tür: Holzrahmen, Blatt in Farbe, Tulpe und Rauten"""
    with k.at(p, ry): bx(k, HO2, (0, 0, .0), (w + .11, h + .06, .03), ohne=(0, 3)); bx(k, c, (0, 0, .015), (w, h, .02), ohne=(0, 3)); s = w * .27; tulpe(k, (0, h * .62, .029), s, LEI if c == T else MAI, 0, MAI); qd(k, LEI if c == T else PAP, (0, h * .1, .029), (w * .7, h * .2)); raute(k, (0, h * .2, .033), h * .07, PAP if c == T else MAI); k.ball(MAI, (w * .37, h * .46, .035), .016, 0); stufe and bx(k, SOCK, (0, 0, .1), (w + .2, .045, .2))
def tor(k, p, w=.62, h=.76, ry=0, c=T):
    """Zweiflügliges Scheunentor mit gelben Kreuzbrettern"""
    with k.at(p, ry): bx(k, HO2, (0, 0, 0), (w + .13, h + .08, .035), ohne=(0, 3)); [(bx(k, c, (q * w / 4, 0, .016), (w / 2 - .015, h, .022), ohne=(0, 3)), [k.beam(HOH, (q * (w / 4 - a * w * .19), .05, .043), (q * (w / 4 + a * w * .19), h - .05, .043), .035, .012, 0) for a in (1, -1)], bx(k, HOH, (q * w / 4, h * .47, .038), (w / 2 - .04, .045, .014), ohne=(3,))) for q in (1, -1)]
def paprika(k, p, s=1.): x, y, z = p; k.cone(PAP, (x, y - .02 * s, z), .05 * s, -.26 * s, 5); k.cyl(GRU, (x, y - .03 * s, z), .036 * s, .05 * s, 5, .5)
def mais(k, p, s=1.):
    x, y, z = p; [k.rod(c, (x + a * .025 * s, y - .03 * s, z), (x + a * .055 * s, y - .21 * s, z + .012 * a), .028 * s, 5, .5) for a, c in ((-1, MAI), (1, 0xe0a530))]; k.cyl(LEI, (x, y - .05 * s, z), .03 * s, .06 * s, 5, .5)
def saeule(k, p, h, c=HOH, kopf_=T):
    """Geschnitzte Holzsäule des Laubengangs"""
    x, y, z = p; stange(k, HO2, p, (x, y + .09, z), .06, 6, .9, ende=True); stange(k, c, (x, y + .08, z), (x, y + h * .5, z), .034, 6, 1.35); stange(k, c, (x, y + h * .5, z), (x, y + h, z), .046, 6, .75); stange(k, kopf_, (x, y + h * .47, z), (x, y + h * .53, z), .056, 6, m=mt(kopf_), anfang=True, ende=True)
def haus(k, p, B=1.2, L=2.0, h=.85, dh=.95, ry=0, lr=0., ll=0., n=4, band=(2,), vorn='sonne', hinten='brett', tv=None, fv=(), fh=(0,), tr=(), fr=(), tl=(), fl_=(), rauch=None, bund=True, bruest=True, sockel=SOCK, tc=T, ov=.15, knauf='ross', saul=None, boden_=True):
    """Langhaus, First entlang z, bemalter Giebel nach +z. lr/ll = Laubengang rechts/links. tv, fv = Tür und Fenster im Giebel (x) · fh = Fenster hinten · tr, fr, tl, fl_ = Türen und Fenster der Langseiten (z) · rauch = (x, z)"""
    with k.at(p, ry):
        bx(k, sockel, (0, 0, 0), (B + .06, .14, L + .06)); bx(k, KALK, (0, .14, 0), (B, h - .14, L), ohne=(0, 1)); [fl(k, KALK, [(-B / 2, h, e * L / 2), (B / 2, h, e * L / 2), (0, h + dh, e * L / 2)][::e]) for e in (1, -1)]; dach(k, B, L, h, dh, lr, ll, n, band, ov, knauf=knauf); zv = L / 2 + .004
        for e, art in ((1, vorn), (-1, hinten)):
            if art == 'sonne': sonne(k, B, h, dh, e * (zv + .006), e); k.beam(HO2, (-B / 2 - .02, h, e * (L / 2 + .015)), (B / 2 + .02, h, e * (L / 2 + .015)), .05, .03, 0)
            elif art == 'brett':
                m = 5; b = B * .84 / m; [fl(k, (HO, HOH)[i % 2], [(x0, h + .03, e * zv), (x1, h + .03, e * zv), (x1, h + dh * (1 - abs(x1) / (B / 2)) - .04, e * zv), (x0, h + dh * (1 - abs(x0) / (B / 2)) - .04, e * zv)][::e]) for i in range(m) for x0, x1 in ((-B * .42 + i * b, -B * .42 + (i + 1) * b),)]; k.beam(HO2, (-B / 2, h, e * (L / 2 + .015)), (B / 2, h, e * (L / 2 + .015)), .05, .03, 0)
        if tv is not None: tuer(k, (tv, 0 if not boden_ else .02, L / 2 + .03), .32, .58, 0, tc)
        [fen(k, (x, .34, L / 2), .19, .25) for x in fv]; [fen(k, (x, .34, -L / 2), .18, .24, PI, T, False) for x in fh]
        for s, l, tt, ff in ((1, lr, tr, fr), (-1, ll, tl, fl_)):
            [tuer(k, (s * (B / 2 + .012), .06 if l else .0, z), .3, .56, s * PI / 2, tc, not l) for z in tt]; [fen(k, (s * B / 2, .34, z), .18, .24, s * PI / 2, T, not l) for z in ff]
            if l:
                x = s * (B / 2 + l - .02); y = h - .3 * l - .07; bx(k, SOCK, (s * (B / 2 + l / 2), 0, 0), (l + .08, .07, L)); bx(k, HO2, (x, y, 0), (.07, .07, L + .06), ohne=()); m = saul or max(3, round(L / .62) + 1); Zs = [(-L / 2 + .06) + i * (L - .12) / (m - 1) for i in range(m)]; [saeule(k, (x, .06, z), y - .05) for z in Zs]
                for i in range(m - 1):
                    a, b_ = Zs[i], Zs[i + 1]; mi = (a + b_) / 2; frei = any(abs(z - mi) < (b_ - a) * .5 for z in tt)
                    if bruest and not frei: bx(k, HO, (x, .27, mi), (.035, .045, b_ - a - .08), ohne=()); [bx(k, HOH, (x, .07, mi + q * (b_ - a) * .24), (.02, .2, .06), ohne=(0, 1)) for q in (1, 0, -1)]
                    if bund: [(paprika if (i + j) % 2 == 0 else mais)(k, (x, y, mi + q * (b_ - a) * .24)) for j, q in enumerate((1, -1))]
        if rauch: x, z = rauch; y = h + dh * (1 - abs(x) / (B / 2)); bx(k, KALK, (x, y - .2, z), (.2, .62, .2)); bx(k, SOCK, (x, y + .4, z), (.26, .055, .26), ohne=()); bx(k, DU, (x, y + .455, z), (.12, .008, .12)); k.mark('smoke', (x, y + .52, z))
# ---------- Beiwerk ----------
def ziehbrunnen(k, p, ry=0, s=1., lang=1., eimer=True, trog=True):
    """Ziehbrunnen: gemauerter Ring, hoher Gabelbaum, langer Hebel mit Gegengewicht, Stange mit Eimer; der Hebel reicht hinter den Brunnen (−z)"""
    with k.at(p, ry, s):
        lat(k, [(.34, 0), (.33, .3), (.25, .3), (.25, .16)], [BUR2, BUR, 0x4f8fae], 9, cap=0x4f8fae); lat(k, [(.355, .26), (.355, .31), (.24, .312)], HO, 9, cap=False); z = -.95 * lang; Y = 1.45; [k.beam(HO2, (0, 0, z), (0, Y - .15, z), .11, .11, 0), k.beam(HO2, (0, Y - .3, z), (-.12, Y + .14, z), .065, .08, 0), k.beam(HO2, (0, Y - .3, z), (.12, Y + .14, z), .065, .08, 0)]; stange(k, EIS_, (-.13, Y, z), (.13, Y, z), .02, 5, anfang=True, ende=True)
        a = (0, Y + .62 * lang, 0); d = (0, -.62 * lang, z); t = 1. + min(1.5, (Y - .2) / (.62 * lang)); b = (0, a[1] + d[1] * t, d[2] * t); k.rod(HO, a, b, .038, 6, 1.55); k.beam(T, tuple(a[i] + (b[i] - a[i]) * .2 for i in range(3)), tuple(a[i] + (b[i] - a[i]) * .32 for i in range(3)), .1, .1, 0, m='t'); lat(k, [(.1, 0), (.15, .08), (.14, .2), (.07, .26)], [STONE2, STONE, STONE2], 7, (b[0], b[1] - .16, b[2] + .04)); k.rod(HOH, (0, a[1], 0), (0, .5, 0), .014, 4)
        if eimer: lat(k, [(.075, .3), (.1, .48)], HO, 7, cap=0x6fb0c8); lat(k, [(.094, .4), (.098, .43)], EIS_, 7, cap=False)
        if not trog: return
        bx(k, HO, (.62, .12, .05), (.34, .2, .8)); bx(k, 0x5fa9c0, (.62, .3, .05), (.24, .024, .7)); [bx(k, HO2, (.62, 0, .05 + q * .28), (.3, .13, .08)) for q in (1, -1)]
EIS_ = 0x5c6068
def schober(k, p, s=1.): lat(k, [(.3, 0), (.4, .26), (.34, .55), (.16, .82), (.03, .95)], [0xd2bb74, 0xbfa55e, 0xdcc884, 0xc9b26c], 9, p, jit=.1, s=s); x, y, z = p; k.rod(HO2, (x, y + .8 * s, z), (x, y + 1.15 * s, z), .022, 4)
def gans(k, p, ry=0, s=1.):
    with k.at(p, ry, s): k.blob(LEI, (0, .1, 0), (.055, .055, .1), 0, .02); k.rod(LEI, (0, .12, .07), (0, .24, .1), .02, 4, .8); k.ball(LEI, (0, .25, .105), .03, 0); k.cone(0xe88a2c, (0, .245, .12), .016, .055, 4, (PI / 2, 0, 0)); k.rod(0xe88a2c, (0, 0, 0), (0, .06, 0), .016, 3)
def schaf(k, p, ry=0, s=1.):
    """Zackelschaf mit langen gedrehten Hörnern"""
    with k.at(p, ry, s): [k.rod(0x5a4636, (x, 0, z), (x, .14, z), .02, 4) for x in (.05, -.05) for z in (.09, -.09)]; k.blob(0xeae0c8, (0, .2, 0), (.1, .09, .16), 0, .12); k.rod(0x5a4636, (0, .27, .14), (0, .22, .25), .045, 5, .6); [k.cone(0xcbb68c, (q * .03, .3, .15), .022, .2, 4, (-.25, 0, -q * .6)) for q in (1, -1)]
def rind(k, p, ry=0, s=1.): ochs(k, p, ry, 0xcfcac2, s)                      # graues Steppenrind
def weideross(k, p, ry=0, c=RO[0], mane=0x241812, s=1.):
    """Grasendes Pferd: Kopf am Boden"""
    with k.at(p, ry, s):
        for x, z, v in ((.085, .24, .05), (-.085, .24, -.03), (.085, -.25, -.04), (-.085, -.25, .03)): k.rod(c, (x, .5, z), (x, .24, z + v * .4), .058, 5, .66); k.rod(tint(c, .85), (x, .25, z + v * .4), (x, .04, z + v), .037, 5, .85); k.cyl(mane, (x, 0, z + v + .005), .045, .06, 5, .8)
        P = [(.06, -.42, .58), (.15, -.32, .58), (.145, -.05, .54), (.15, .22, .56), (.09, .38, .58)]; n = 8; V = [(math.sin(i / n * TAU) * r, y + math.cos(i / n * TAU) * r * 1.02, z) for r, z, y in P for i in range(n)]; k.add(V, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(4) for i in range(n)] + [tuple(range(n))[::-1], tuple(range(4 * n, 5 * n))], c, jit=.03)
        k.rod(c, (0, .6, .28), (0, .33, .6), .1, 6, .7); k.rod(c, (0, .36, .57), (0, .07, .66), .074, 6, .65); [k.cone(c, (q * .045, .37, .56), .024, .08, 4, (-.5, 0, 0)) for q in (1, -1)]; two_(k, mane, [(0, .72, .2), (0, .69, .34), (0, .46, .56), (0, .38, .62), (0, .34, .52), (0, .55, .3)]); k.tube(mane, [(0, .64, -.4), (.02, .5, -.5), (0, .2, -.48)], [.04, .055, .016], 5)
def koppel(k, P, h=.44, latten=2, spiel=2):
    """Koppelzaun aus runden Pfosten und Querlatten entlang der Punkte P (x, z)"""
    j = 0
    for (a, b), (c, d) in zip(P, P[1:]):
        L = math.hypot(c - a, d - b); m = max(1, round(L / .62))
        for i in range(m + 1): t = i / m; x, z = a + (c - a) * t, b + (d - b) * t; (i or (a, b) == P[0]) and stange(k, HO2, (x, 0, z), (x, h + .06, z), .036, 5, .85, ende=True); j += 1; j % spiel == 0 and stange(k, T, (x, h - .02, z), (x, h + .07, z), .045, 5, m='t', ende=True)
        [k.beam((HOH, HO)[i % 2], (a, h * (.4 + .45 * i), b), (c, h * (.4 + .45 * i), d), .03, .05, 0) for i in range(latten)]
def fahne56(k, p, h=1.6): mast(k, p, h, .6, .42)
def rossschweif(k, p, h=1.5):
    x, y, z = p; k.rod(HO2, p, (x, y + h, z), .026, 5); k.ball(MAI, (x, y + h + .04, z), .055, 0); [k.tube(c, [(x, y + h - .02, z), (x + math.sin(a) * .1, y + h - .1, z + math.cos(a) * .1), (x + math.sin(a) * .09, y + h - .42, z + math.cos(a) * .09)], [.03, .045, .006], 4, mt(c)) for a, c in ((.5, LEI), (2.6, T), (4.7, LEI))]
def lt(k, p, ry=0, c=T, art='kalpak', s=1., haut=HAUT):
    """Zierfigur: kalpak = hohe Pelzmütze mit Feder · hut = Hirtenhut · frau = Kopftuch und Schürze · bar = barhäuptig"""
    with k.at(p, ry, s):
        leute(k, (0, 0, 0), 0, c, haut); lat(k, [(.093, .185), (.09, .215)], PAP if c == T else T, 6, cap=False)
        if art == 'frau': lat(k, [(.062, .39), (.05, .45), (0, .47)], PAP if c == T else T, 6, (0, 0, -.012)); k.box(LEI, (0, .06, .078), (.07, .15, .012), (-.12, 0, 0), b=0)
        elif art == 'hut': lat(k, [(.115, .445), (.06, .432), (.055, .48), (0, .49)], [0x3a322e, T, 0x3a322e], 8)
        elif art == 'kalpak': lat(k, [(.062, .42), (.07, .53), (0, .55)], [0x4a3224, T], 7); k.add([(.03, .5, .06), (.055, .62, .04), (.05, .7, .0), (.03, .6, .04)], [(0, 1, 2, 3), (3, 2, 1, 0)], LEI)
        else: k.ball(0x3a261a, (0, .425, -.012), .055, 0)
def stand(k, p, ry=0, art=0, w=.95):
    """Marktstand mit Tuch in Spielerfarbe: 0 Paprika, 1 Krüge, 2 Tücher, 3 Brot und Käse"""
    with k.at(p, ry):
        bx(k, HO, (0, .28, .05), (w, .05, .5), ohne=()); [bx(k, HO2, (q * w * .42, 0, .05), (.06, .28, .4)) for q in (1, -1)]; stickband(k, (0, .2, .306), w * .96, 5, .05, 0, LEI); [k.rod(HO2, (q * w * .46, 0, z), (q * w * .46, .98 if z < 0 else .82, z), .022, 5) for q in (1, -1) for z in (-.28, .34)]; awn(k, (0, .98, .03), w + .14, .78, .17, 6)
        if art == 0: [korb(k, (x, .33, .08), .85, c) for x, c in ((-.3, PAP), (0, MAI), (.3, PAP))]; [paprika(k, (x, .86, .33), .9) for x in (-.32, 0, .32)]
        elif art == 1: [jug(k, (x, .33, z), .62, c, LEI) for x, z, c in ((-.34, .1, BLA), (-.12, .02, 0x8a4a2c), (.12, .12, GRU), (.33, .03, BLA))]
        elif art == 2: [bx(k, c, (x, .33, .06), (.2, .05 + .03 * (i % 2), .3)) for i, (x, c) in enumerate(((-.34, PAP), (-.11, LEI), (.12, BLA), (.35, T)))]; [two_(k, c, [(x - .1, .82, .345), (x + .1, .82, .345), (x + .1, .52, .35), (x - .1, .52, .35)]) for x, c in ((-.25, LEI), (.25, PAP))]
        else: [k.blob(0xc58a4a, (x, .37, .05), (.09, .05, .07), 0, .05) for x in (-.33, -.12)]; [k.cyl(0xf0d480, (x, .33, .06), .08, .07, 8) for x in (.12, .33)]
def turmdach(k, p, w, h, c=SIN, band=T, ecken=True, over=.12):
    """Steiler vierseitiger Helm mit vier kleinen Ecktürmchen"""
    with k.at(p):
        W = w / 2 + over; Q = [(W, 0), (W * .7, h * .1), (W * .42, h * .42), (W * .2, h * .74), (0, h)]; C = [band, T, T, band] if c == T else [c, band, tint(c, 1.12), band]; band = T; [stumpf(k, C[i], (0, Q[i][1], 0), Q[i][0] * 2, Q[i][0] * 2, max(.002, Q[i + 1][0] * 2), max(.002, Q[i + 1][0] * 2), Q[i + 1][1] - Q[i][1]) for i in range(4)]; bx(k, tint(c, .6), (0, -.03, 0), (2 * W, .03, 2 * W), ohne=()); k.rod(HO2, (0, h - .05, 0), (0, h + .16, 0), .018, 4); k.ball(MAI, (0, h + .17, 0), .045, 0)
        if ecken: [(bx(k, HOH, (a * (W - .09), 0, b * (W - .09)), (.17, .16, .17)), stumpf(k, band, (a * (W - .09), .16, b * (W - .09)), .25, .25, .004, .004, h * .42), k.ball(MAI, (a * (W - .09), .17 + h * .42, b * (W - .09)), .026, 0)) for a in (1, -1) for b in (1, -1)]
def holzturm(k, p, w=.8, h=1.3, hd=1.3, offen=.42, unten=KALK, ecken=True, tuer_=True):
    """Turm mit gekalktem Unterbau, offener Holzgalerie und steilem Helm"""
    with k.at(p):
        bx(k, SOCK, (0, 0, 0), (w + .1, .16, w + .1)); stumpf(k, unten, (0, .16, 0), w, w, w * .92, w * .92, h - .16); a = w * .46 + .004
        for r in (0, PI / 2, PI, -PI / 2):
            with k.at((0, 0, 0), r): fen(k, (0, h * .56, a + .012), .14, .22, 0, None, False)
        tuer_ and tuer(k, (0, 0, w / 2 + .01), .28, .5); W = w + .2; bx(k, HO2, (0, h, 0), (W, .06, W), ohne=()); [bx(k, HO, (0, h + .06, e * (W / 2 - .02)), (W, .17, .035), ohne=()) for e in (1, -1)]; [bx(k, HO, (e * (W / 2 - .02), h + .06, 0), (.035, .17, W - .06), ohne=()) for e in (1, -1)]; [bx(k, T, (0, h + .1, e * (W / 2 + .002)), (W * .92, .08, .012), ohne=(0,)) for e in (1, -1)]; [bx(k, T, (e * (W / 2 + .002), h + .1, 0), (.012, .08, W * .92), ohne=(0,)) for e in (1, -1)]
        [bx(k, HOH, (a_ * (W / 2 - .05), h + .06, b_ * (W / 2 - .05)), (.075, offen, .075)) for a_ in (1, -1) for b_ in (1, -1)]; bx(k, DU, (0, h + offen - .05, 0), (W * .8, .06, W * .8), ohne=()); turmdach(k, (0, h + .06 + offen, 0), W - .04, hd, ecken=ecken)
def rundturm(k, p, r=.5, h=1.5, hd=.9, c=BUR, dachc=T, zinne=True, fenster=(0,), n=12):
    """Runder Burgturm aus hellem Stein: Kragkranz, Kegeldach mit Zackenband"""
    with k.at(p):
        lat(k, [(r * 1.14, 0), (r * 1.04, .2), (r, .24), (r * .97, h)], [BUR2, BUR2, c], n, cap=False, jit=.04); lat(k, [(r * .97, h - .04), (r * 1.18, h + .1), (r * 1.18, h + .34)], [BUR2, BUR3], n, cap=False); [k.box(BUR2, (math.sin(a) * r * .97, h * q, math.cos(a) * r * .97), (.16, .09, .06), (0, a, 0), b=0) for a, q in ((.8, .35), (2.1, .6), (3.6, .3), (4.8, .68), (5.6, .45))]
        [(k.st.append(k.st[-1] @ Matrix.Rotation(a, 4, 'Y')), qd(k, DU, (0, h * .55, r * .985), (.07, .24)), qd(k, DU, (0, h + .14, r * 1.145), (.08, .12)), k.st.pop()) for a in fenster]
        R = r * 1.3; y = h + .33; lat(k, [(R * .9, y - .02), (R, y), (R * .52, y + hd * .46), (.02, y + hd)], [tint(SIN, .7), dachc, dachc], n, cap=False, m=mt(dachc))
        for i in range(n // 2): a, b_, m_ = [(2 * i + q) / n * TAU for q in (0, 2, 1)]; g = lambda a, t: (math.sin(a) * (R * (1 - .48 * t) + .012), y + hd * .46 * t + .012, math.cos(a) * (R * (1 - .48 * t) + .012)); k.add([g(a, .12), g(m_, .12), g(b_, .12), g(m_, .82)], [(0, 1, 3), (1, 2, 3)], (MAI, LEI)[i % 2], jit=.02)
        k.rod(HO2, (0, y + hd - .06, 0), (0, y + hd + .2, 0), .02, 4); k.ball(MAI, (0, y + hd + .2, 0), .05, 0)
def ziegel(k, p, w, d, h, ry=0, over=.12, m=5, c=T, walm=.0, giebel_=KALK, farben=(MAI, LEI, PAP)):
    """Steiles Ziegeldach, First entlang x, beide Flächen mit bunt gelegten Rauten; walm = Einzug des Firsts je Seite"""
    with k.at(p, ry):
        W, D = w / 2 + over, d / 2 + over; q = W - walm; V = [(-W, -.06, D), (W, -.06, D), (q, h, 0), (-q, h, 0), (-W, -.06, -D), (W, -.06, -D)]; k.add(V, [(0, 1, 2, 3), (5, 4, 3, 2)] + ([(1, 5, 2), (4, 0, 3)] if walm else []), c, mt(c), jit=.02); k.add(V, [(0, 4, 5, 1)], tint(SIN, .6)); k.add([(x, y - .07 if i < 2 else y, z) for i, (x, y, z) in enumerate((V[0], V[1], V[1], V[0]))], [(0, 1, 2, 3)], SIN2); k.add([(x, y - .07 if i < 2 else y, z) for i, (x, y, z) in enumerate((V[5], V[4], V[4], V[5]))], [(0, 1, 2, 3)], SIN2)
        if not walm: [k.add([(e * w / 2, 0, d / 2), (e * w / 2, 0, -d / 2), (e * w / 2, h * .98, 0)], [(0, 1, 2) if e > 0 else (1, 0, 2)], giebel_) for e in (1, -1)]
        L = math.hypot(D, h + .06); nx = (h + .06) / L; nz = D / L
        for e in (1, -1):
            G = lambda x, t, o=.012: (x * (1 - t * walm / W), -.06 + (h + .06) * t + o * nz, e * (D * (1 - t) + o * nx))
            for i in range(m): x = ((i + .5) / m * 2 - 1) * W * .9; b = W * .9 / m * .86; [fl(k, f, [G(x - b * s, .46), G(x, .46 - .32 * s), G(x + b * s, .46), G(x, .46 + .32 * s)][::e]) if s == 1 else fl(k, f, [G(x - b * s, .46, .02), G(x, .46 - .32 * s, .02), G(x + b * s, .46, .02), G(x, .46 + .32 * s, .02)][::e]) for s, f in ((1, farben[i % 2]), (.5, farben[2]))]
        stange(k, SIN, (-q - .03, h + .01, 0), (q + .03, h + .01, 0), .05, 6, anfang=True, ende=True); [(k.rod(HO2, (e * q, h, 0), (e * q, h + .24, 0), .018, 4), k.ball(MAI, (e * q, h + .25, 0), .045, 0)) for e in (1, -1)]
def bogen(k, p, w, h, ry=0, c=DU, rand=BUR3):
    """Rundbogenöffnung, flach in der Wand"""
    with k.at(p, ry): g = lambda r, y0: [(-r, 0), (r, 0)] + [(math.cos(i / 6 * PI) * r, y0 + math.sin(i / 6 * PI) * r) for i in range(7)]; fl(k, rand, [(x, y, .006) for x, y in g(w / 2 + .05, h - w / 2)]); fl(k, c, [(x, y, .012) for x, y in g(w / 2, h - w / 2)])
def arkade(k, p, L, h, n, ry=0, tief=.32, c=BUR3):
    """Steinerner Bogengang mit runden Säulen"""
    with k.at(p, ry):
        u = L / n; r = u / 2 - .055; ys = h - r - .1; sg = 6
        for i in range(n):
            x = -L / 2 + (i + .5) * u; A = [(math.cos(PI - j / sg * PI) * r + x, ys + math.sin(j / sg * PI) * r) for j in range(sg + 1)]; [k.add([(*A[j], 0), (*A[j + 1], 0), (A[j + 1][0], h, 0), (A[j][0], h, 0)], [(0, 1, 2, 3)], c) for j in range(sg)]; k.add([(x_, y_, z) for z in (0, -.1) for x_, y_ in A], [(j + 1, j, sg + 1 + j, sg + 2 + j) for j in range(sg)], tint(c, .85))
        for i in range(n + 1): x = -L / 2 + i * u; a, b = max(x - .055, -L / 2), min(x + .055, L / 2); fl(k, c, [(a, ys, 0), (b, ys, 0), (b, h, 0), (a, h, 0)]); x_ = min(max(x, -L / 2 + .05), L / 2 - .05); lat(k, [(.07, 0), (.045, .07), (.042, ys - .07), (.065, ys)], [BUR2, c, T], 7, (x_, 0, -.05), cap=False)
        bx(k, c, (0, h, -tief / 2), (L + .04, .06, tief + .04), ohne=())
# ---------- Gehöftteile ----------
def dachtor(k, p, ry=0, w=1.1, h=1.15, s=1., flug=None):
    """Szekler Tor: geschnitzte Pfosten, Bogen, kleines Schindeldach mit Taubenschlag"""
    with k.at(p, ry, s):
        for q in (1, -1): bx(k, HO, (q * w / 2, 0, 0), (.15, h, .16)); [(tulpe(k, (q * w / 2, y, .084), .055, PAP, 0, MAI), raute(k, (q * w / 2, y + .19, .084), .035, MAI)) for y in (.22, .66)]; [(k.st.append(k.st[-1] @ Matrix.Rotation(PI, 4, 'Y')), tulpe(k, (q * w / 2, y, .084), .055, PAP, 0, MAI), k.st.pop()) for y in (.22, .66)]; k.beam(HOH, (q * (w / 2 - .06), h - .3, 0), (q * (w / 2 - .32), h, 0), .06, .1, 0)
        bx(k, HO2, (0, h, 0), (w + .3, .09, .18), ohne=()); bx(k, HOH, (0, h + .09, 0), (w + .2, .2, .13), ohne=()); m = 5; [(qd(k, DU, ((i - 2) * w * .21, h + .13, .07), (.075, .1)), k.add([((i - 2) * w * .21 + a, h + .13 + b, -.07) for a, b in ((.037, 0), (-.037, 0), (-.037, .1), (.037, .1))], [(0, 1, 2, 3)], DU)) for i in range(m)]
        W = w / 2 + .2; y = h + .27; k.add([(-W, y, .2), (W, y, .2), (W - .06, y + .24, 0), (-W + .06, y + .24, 0), (-W, y, -.2), (W, y, -.2)], [(0, 1, 2, 3), (5, 4, 3, 2), (1, 5, 2), (4, 0, 3), (4, 5, 1, 0)], T, 't', jit=.03); stange(k, SIN, (-W + .03, y + .25, 0), (W - .03, y + .25, 0), .035, 5, anfang=True, ende=True); [k.ball(MAI, (e * (W - .06), y + .3, 0), .035, 0) for e in (1, -1)]; bx(k, T, (0, h + .015, .0), (w * .9, .055, .19), ohne=())
def jurte(k, p, r=.5, s=1., c=T):
    """Filzzelt der Landnahmezeit: helle Wand, Stickband, Kegeldach"""
    with k.at(p, 0, s):
        lat(k, [(r, 0), (r * 1.04, .36), (r * 1.08, .4), (r * .55, .68), (r * .16, .84)], [LEI, tint(LEI, .9), c, LEI], 12, cap=DU, jit=.03); lat(k, [(r * 1.035, .26), (r * 1.045, .33)], PAP, 12, cap=False); [raute(k, (math.sin(a) * r * 1.035, .16, math.cos(a) * r * 1.035), .06, c_, a) for a, c_ in ((.62, PAP), (1.2, T), (1.9, PAP), (3.1, T), (4.2, PAP), (5.1, T), (-.62, PAP))]; bx(k, HO2, (0, 0, r * .99), (.3, .36, .05)); bx(k, T, (0, 0, r * 1.02), (.22, .32, .02)); tulpe(k, (0, .16, r * 1.02 + .013), .06, MAI, 0, LEI)
def schirm(k, p, w, d, h, ry=0, c=T):
    """Offenes Schilfdach auf Pfosten, First entlang x"""
    with k.at(p, ry): [k.rod(HO2, (q * (w / 2 - .06), 0, e * (d / 2 - .06)), (q * (w / 2 - .06), h + .03, e * (d / 2 - .06)), .04, 5) for q in (1, -1) for e in (1, -1)]; k.st.append(k.st[-1] @ Matrix.Rotation(PI / 2, 4, 'Y')); dach(k, d, w, h, d * .52, n=3, band=(1,), ov=.1, oz=.08, knauf=None, brett=None, dick=.08); [fl(k, HO, [(-d / 2, h, e * w / 2), (d / 2, h, e * w / 2), (0, h + d * .52, e * w / 2)][::e]) for e in (1, -1)]; k.st.pop()
def wegplatz(k, p, w, d): sand(k, p, w, d, WEG)
def blumen(k, p, w=.6, n=4, ry=0):
    with k.at(p, ry): bx(k, 0x7a6040, (0, 0, 0), (w, .05, .2)); [(k.rod(GRU, ((i + .5) / n * w - w / 2, .04, 0), ((i + .5) / n * w - w / 2, .2, 0), .012, 3), k.ball((PAP, MAI, LEI)[i % 3], ((i + .5) / n * w - w / 2, .22, 0), .042, 0)) for i in range(n)]
def beete(k, p, w, d, ry=0):
    with k.at(p, ry):
        for j in range(3):
            z = (j + .5) / 3 * d - d / 2; bx(k, 0x7a5a3a, (0, 0, z), (w, .06, d * .24)); m = max(3, round(w / .2)); [(k.cone(GRU, ((i + .5) / m * w - w / 2, .05, z), .05, .15, 4), k.ball((PAP, MAI, PAP)[j], ((i + .5) / m * w - w / 2 + .03, .12, z + .035), .025, 0)) for i in range(m)]
def ladewagen(k, p, ry=0, s=1., ladung='heu'):
    """Leiterwagen mit vier Speichenrädern"""
    with k.at(p, ry, s):
        bx(k, HO, (0, .26, 0), (.42, .05, 1.0), ohne=()); [[k.beam(HO2, (q * .22, .28, z), (q * .32, .58, z), .03, .03, 0) for z in (-.44, -.15, .15, .44)] for q in (1, -1)]; [k.beam(HOH, (q * (.24 + .07 * i), .35 + .2 * i, -.5), (q * (.24 + .07 * i), .35 + .2 * i, .5), .03, .04, 0) for q in (1, -1) for i in (0, 1)]; [(lat(k, [(.0, -.03), (.2, -.03), (.2, .03), (0, .03)], [HOH, HO2, HOH], 9, (q * .31, .2, z), rz=PI / 2, cap=False), k.ball(EIS_, (q * .35, .2, z), .04, 0)) for q in (1, -1) for z in (-.33, .33)]; k.rod(HO2, (0, .22, .5), (0, .12, 1.0), .025, 4)
        if ladung == 'heu': k.blob(0xd2bb74, (0, .5, 0), (.3, .26, .52), 1, .14); bx(k, T, (0, .55, .0), (.66, .09, .1), ohne=())
        elif ladung == 'saecke': [sck(k, (x, .31, z), .95, c) for x, z, c in ((-.1, -.3, LEI), (.1, -.05, LEI), (-.1, .25, T))]
        elif ladung == 'faesser': [bar(k, (0, .31, z), .95, HO) for z in (-.28, .05, .34)]
# ====================================================================== Haupthallen
def hall_0_56(k):                                                       # Lager: Langhaus des Stammesführers mit Laubengang, zwei Filzzelte, Ziehbrunnen, Flechtzaun mit Dachtor
    bod(k, 5.85, 5.85, GND); wegplatz(k, (0, 0, 1.2), 1.7, 2.7)
    haus(k, (-.35, 0, -1.4), 1.5, 3.1, .95, 1.15, -PI / 2, lr=.42, vorn='sonne', hinten='sonne', tr=(0,), fr=(-.95, .95), fl_=(-1., 0, 1.), fv=(0,), fh=(0,), rauch=(-.25, .75), n=5, band=(2, 3))
    jurte(k, (-1.95, 0, .85), .62, 1.15); jurte(k, (2.05, 0, -.95), .52, 1.05); ziehbrunnen(k, (1.75, 0, 1.35), .35, .92, .72); dachtor(k, (0, 0, 2.6), 0, 1.15, 1.1)
    for P in (((-2.7, 1.9), (-2.7, 2.6), (-.72, 2.6)), ((.72, 2.6), (2.7, 2.6), (2.7, 1.9))): flecht(k, P, .4)
    rossschweif(k, (.62, 0, .55), 1.7); rossschweif(k, (-.72, 0, .55), 1.7); schober(k, (2.4, 0, .25), .8); [gans(k, (x, 0, z), a) for x, z, a in ((-.95, 1.95, 1.), (-1.2, 2.2, 2.2), (-.75, 2.25, .2))]; lt(k, (-.35, 0, .75), .3, T, 'kalpak'); lt(k, (.55, 0, 1.55), -.8, LEI, 'frau', 1, HAUT3); lt(k, (1.2, 0, 1.7), 1., BLA, 'hut', 1, HAUT2); nag(k, (-2.1, 0, -.35), 1.2, RO[0], .72); fahne56(k, (-2.6, 0, -2.4), 1.9); fahne56(k, (2.55, 0, -2.4), 1.9); feuerstelle(k, (-.95, 0, 1.25), .8); k.mark('fire', (-.95, .2, 1.25)); k.mark('spots', (0, 0, 2.1), PI)
def hall_1_56(k):                                                       # Marktflecken: Herrenhof aus zwei Langhäusern um einen Hof, Holzturm mit Ecktürmchen, Querhaus mit Laubengang
    bod(k, 5.88, 5.88, GND); pfl(k, (0, 0, .95), 2.3, 3.1, PFL, PFL2, .42)
    haus(k, (0, 0, -1.75), 1.55, 3.9, 1.15, 1.25, -PI / 2, lr=.42, vorn='sonne', hinten='sonne', tr=(-1.0, 1.0), fr=(-1.6, 1.6), fl_=(-1.4, -.5, .5, 1.4), fv=(0,), fh=(0,), rauch=(-.3, 1.3), n=5, band=(2, 3))
    for q in (1, -1): haus(k, (q * 1.98, 0, .72), 1.25, 2.3, .95, 1.05, 0, lr=.36 if q < 0 else 0, ll=.36 if q > 0 else 0, tr=(.0,) if q < 0 else (), tl=(.0,) if q > 0 else (), fr=(-.6, .6), fl_=(-.6, .6), fv=(-.3, .3), fh=(), n=4, band=(2,), rauch=(-q * .25, -.55))
    holzturm(k, (0, 0, -.8), .95, 2.0, 1.45); ziehbrunnen(k, (.42, 0, 1.55), 2.6, .72, .62); [blumen(k, (q * .95, 0, 2.4), .5, 3) for q in (1, -1)]; [fahne56(k, (q * .82, 0, 2.62), 1.8) for q in (1, -1)]; rosszeichen(k, (0, 1.72, -.8 + .455), .17, LEI, 0)
    lt(k, (-.35, 0, 1.0), .4, T, 'kalpak'); lt(k, (-.75, 0, 2.0), 1.4, LEI, 'frau', 1, HAUT3); lt(k, (.72, 0, .35), -.4, PAP, 'hut', 1, HAUT2); [gans(k, (x, 0, z), a) for x, z, a in ((-.35, 2.1, .4), (-.1, 2.35, 1.2))]; k.mark('spots', (0, 0, 2.3), PI)
def palast(k, p, w, d, h, dh, n=6, ry=0, tief=.36):
    """Steinerner Palas: unten Bogengang, oben Fensterreihe mit Tulpenfries, buntes Ziegeldach"""
    with k.at(p, ry):
        bx(k, BUR2, (0, 0, 0), (w + .1, .18, d + .1)); bx(k, BUR, (0, .18, 0), (w, h * .5 - .18, d)); z = d / 2 + tief; bx(k, BUR2, (0, 0, d / 2 + tief / 2), (w + .06, .1, tief + .06)); arkade(k, (0, .1, z), w, h * .5 - .1, n, 0, tief); bx(k, KALK, (0, h * .5, tief / 2), (w, h * .5, d + tief)); D = d + tief; [bogen(k, ((i + .5) / n * w - w / 2, h * .6, z + .0), .2, .34) for i in range(n)]; [fen(k, ((i + .5) / (n - 1) * w - w / 2, y, -d / 2), .18, .26, PI, T, False) for i in range(n - 1) for y in (h * .16 + .1, h * .62)]
        [fen(k, (q * w / 2, y, z_), .18, .26, q * PI / 2, T, False) for q in (1, -1) for y in (h * .16 + .1, h * .62) for z_ in (-d * .22, d * .22)]; stickband(k, (0, h - .1, z + .004), w * .98, n * 2 - 1, .06, 0, None); ziegel(k, (0, h, tief / 2), w, D, dh, 0, .13, n)
def hall_2_56(k):                                                       # Königsstadt: Palast aus hellem Stein mit Bogengang und Rautendach, hoher Turm mit Ecktürmchen, zwei Langhausflügel, Rundtürme, Brunnenhof
    bod(k, 5.9, 5.9, GND); pfl(k, (0, 0, 1.15), 2.6, 3.2, PFL, PFL2, .42); palast(k, (0, 0, -1.75), 3.7, 1.2, 1.7, 1.15, 7)
    bx(k, BUR2, (0, 0, -.78), (1.12, .2, 1.0)); bx(k, BUR, (0, .2, -.78), (1.0, 2.1, .9)); [bx(k, T, (0, 1.05, e), (1.03, .1, .93), ohne=()) for e in (-.78,)]; tuer(k, (0, .2, -.32), .42, .74, 0, T, False); stu(k, (0, 0, -.13), .8, 2, .15, .1, BUR2); rosszeichen(k, (0, 1.42, -.32), .24, T); [bogen(k, (q * .25, 1.8, -.33), .2, .34) for q in (1, -1)]; [(k.st.append(k.st[-1] @ Matrix.Translation((q * .5, 0, -.78)) @ Matrix.Rotation(q * PI / 2, 4, 'Y')), bogen(k, (0, 1.75, .001), .2, .36), k.st.pop()) for q in (1, -1)]
    with k.at((0, 2.3, -.78)): W = 1.2; bx(k, BUR3, (0, 0, 0), (W, .1, W - .1), ohne=()); [bx(k, HOH, (a * .5, .1, b * .45), (.09, .42, .09)) for a in (1, -1) for b in (1, -1)]; bx(k, DU, (0, .42, 0), (.9, .1, .85), ohne=()); [bx(k, HO, (0, .1, e * .5), (1.1, .17, .035), ohne=()) for e in (1, -1)]; [bx(k, HO, (e * .55, .1, 0), (.035, .17, .95), ohne=()) for e in (1, -1)]; turmdach(k, (0, .52, 0), W - .08, 1.75, T, MAI)
    for q in (1, -1): haus(k, (q * 2.12, 0, .55), 1.15, 2.1, .95, 1.05, 0, lr=.34 if q < 0 else 0, ll=.34 if q > 0 else 0, tr=(0,) if q < 0 else (), tl=(0,) if q > 0 else (), fr=(-.6, .6), fl_=(-.6, .6), fv=(-.28, .28), fh=(), n=4, band=(1, 2), rauch=(q * -.2, -.6)); rundturm(k, (q * 2.35, 0, 2.3), .36, 1.15, .8, fenster=(0, PI / 2, -PI / 2, PI), n=10); rundturm(k, (q * 2.4, 0, -2.3), .4, 1.75, .95, fenster=(PI, q * PI / 2), n=10)
    [(bx(k, BUR, (q * 1.45, 0, 2.42), (1.05, .5, .2)), bx(k, T, (q * 1.45, .5, 2.42), (1.05, .08, .26), ohne=())) for q in (1, -1)]
    lat(k, [(.5, 0), (.48, .2), (.4, .2), (.4, .12)], [BUR2, BUR3, 0x5fa9c8], 10, (0, 0, 1.35), cap=0x5fa9c8); lat(k, [(.12, .1), (.07, .3), (.09, .5), (.03, .6)], BUR3, 7, (0, 0, 1.35)); kranich(k, (0, .6, 1.35), .8); [fahne56(k, (q * .78, 0, 2.62), 1.9) for q in (1, -1)]; lt(k, (-.6, 0, 2.05), .5, T, 'kalpak'); lt(k, (.65, 0, .75), -.7, LEI, 'frau', 1, HAUT3); lt(k, (.75, 0, 1.9), 2.4, PAP, 'kalpak', 1, HAUT2); k.mark('spots', (0, 0, 2.3), PI)
def kranich(k, p, s=1., c=MAI):
    """Kranich mit erhobenem Bein und halb geöffneten Flügeln (Brunnenfigur, Wetterzeichen)"""
    with k.at(p, 0, s): k.rod(c, (.02, 0, 0), (.02, .22, 0), .014, 4); k.rod(c, (-.03, .1, .04), (-.02, .22, 0), .012, 4); k.blob(c, (0, .28, -.01), (.06, .06, .12), 0, .02); k.tube(c, [(0, .31, .08), (0, .42, .14), (0, .55, .1)], [.03, .02, .02], 5); k.ball(c, (0, .57, .11), .032, 0); k.cone(PAP, (0, .565, .13), .014, .12, 4, (PI / 2, 0, 0)); [two_(k, T, [(q * .05, .3, .05), (q * .22, .46, -.02), (q * .24, .4, -.14), (q * .05, .28, -.09)]) for q in (1, -1)]
# ====================================================================== Wohnhäuser
def fhome_56_0(k):                                                      # a: kleines Bauernhaus, Giebel zur Straße, Laubengang, Gänse
    bod(k, 2.85, 2.85, GND); haus(k, (-.3, 0, -.25), 1.0, 1.6, .74, .85, 0, lr=.34, tr=(.05,), fr=(-.5,), fv=(0,), fl_=(-.3, .35), rauch=(-.18, -.45), n=4); flecht(k, ((-1.3, 1.28), (-.1, 1.28)), .3); [gans(k, (x, 0, z), a) for x, z, a in ((.85, 1.0, -.5), (1.05, .8, .6), (.62, 1.2, .1))]; lt(k, (.95, 0, .1), 1.2, LEI, 'frau', 1, HAUT3); schober(k, (1.05, 0, -.85), .7); fahne56(k, (1.22, 0, 1.0), 1.35)
def fhome_56_0_b(k):                                                    # b: Hirtenhütte: Schilfkegel, offener Unterstand, Zackelschafe im Pferch
    bod(k, 2.85, 2.85, GND); lat(k, [(.7, 0), (.66, .62)], KALK, 12, (-.5, 0, -.45), cap=False)
    for j, (r0, y0, r1, y1, c) in enumerate(((.86, .54, .6, .88, SCH2), (.63, .84, .42, 1.18, T), (.45, 1.14, .22, 1.5, SCH), (.25, 1.46, .04, 1.86, SCH3))): lat(k, [(r0 * .86, y0 + .01), (r0, y0), (r1, y1)], [tint(c, .65), c], 12, (-.5, 0, -.45), cap=False, m=mt(c))
    k.rod(HO2, (-.5, 1.8, -.45), (-.5, 2.08, -.45), .025, 4); k.ball(MAI, (-.5, 2.08, -.45), .05, 0); tuer(k, (-.5, 0, .245), .32, .5); [fen(k, (-.5 + math.sin(a) * .69, .26, -.45 + math.cos(a) * .69), .16, .2, a, T, False) for a in (PI / 2, PI, -PI / 2)]; schirm(k, (.8, 0, -.75), .95, .75, .62); hayb(k, (.75, 0, -.8), .2, .6); koppel(k, ((.15, .25), (1.3, .25), (1.3, 1.25), (.15, 1.25)), .3, 2); [schaf(k, (x, 0, z), a) for x, z, a in ((.5, .6, .8), (.95, .8, 2.6))]; lt(k, (-.35, 0, .85), .3, LEI, 'hut', 1, HAUT2); fahne56(k, (-1.2, 0, .75), 1.35); feuerstelle(k, (-.85, 0, .95), .6); k.mark('fire', (-.85, .15, .95))
def fhome_56_0_c(k):                                                    # c: Haus quer mit Laube, Maisspeicher auf Pfosten, Paprikabeet
    bod(k, 2.85, 2.85, GND); haus(k, (-.25, 0, -.65), .95, 1.7, .72, .82, -PI / 2, lr=.32, vorn='sonne', hinten='sonne', tr=(.0,), fr=(-.55, .55), fl_=(-.4, .4), fv=(), fh=(), rauch=(-.15, .5)); beete(k, (-.6, 0, .85), 1.05, .65); maisspeicher(k, (1.05, 0, .1), .62, .55); lt(k, (.35, 0, .75), -.6, T, 'hut', 1, HAUT2); fahne56(k, (1.2, 0, 1.1), 1.3); [gans(k, (x, 0, z), a) for x, z, a in ((.65, 1.15, .3), (.4, 1.2, 1.5))]
def maisspeicher(k, p, L=.9, h=.6, ry=0):
    """Schmaler Maisspeicher aus Latten auf Pfosten, voll gelber Kolben"""
    with k.at(p, ry):
        [k.rod(HO2, (a * .17, 0, b * (L / 2 - .06)), (a * .17, .28, b * (L / 2 - .06)), .035, 5) for a in (1, -1) for b in (1, -1)]; bx(k, HO2, (0, .26, 0), (.46, .05, L), ohne=()); bx(k, MAI, (0, .31, 0), (.38, h - .03, L - .06)); m = max(3, round(L / .16)); [bx(k, HO, (q * .2, .31, (i + .5) / m * L - L / 2), (.025, h, .05), ohne=(0, 1)) for i in range(m) for q in (1, -1)]; [bx(k, HO, (x, .31, e * L / 2), (.05, h, .025), ohne=(0, 1)) for x in (-.16, 0, .16) for e in (1, -1)]; dach(k, .44, L, .31 + h, .32, n=2, band=(0,), ov=.09, oz=.06, knauf=None, brett=None, dick=.06); [fl(k, HO, [(-.22, .31 + h, e * L / 2), (.22, .31 + h, e * L / 2), (0, .63 + h, e * L / 2)][::e]) for e in (1, -1)]
def fhome_56_1(k):                                                      # a: großer Bauernhof mit Dachtor und Ziehbrunnen
    bod(k, 2.9, 2.9, GND); haus(k, (-.55, 0, -.2), 1.12, 2.0, .86, 1.0, 0, lr=.36, tr=(.1,), fr=(-.6, .7), fv=(-.26, .26), fl_=(-.55, .25), rauch=(-.2, -.6), n=4, band=(1, 2)); dachtor(k, (.72, 0, 1.2), 0, .82, .82, .9); flecht(k, ((-1.35, 1.3), (.2, 1.3)), .3); ziehbrunnen(k, (.95, 0, .35), .1, .58, .75); lt(k, (.55, 0, .7), .2, LEI, 'frau', 1, HAUT3); fahne56(k, (1.32, 0, -.35), 1.7); beete(k, (.95, 0, -1.05), .7, .45)
def fhome_56_1_b(k):                                                    # b: Haus der Stickerin: Leinen auf der Leine, buntes Tuch, Blumen
    bod(k, 2.9, 2.9, GND); haus(k, (-.1, 0, -.6), 1.08, 2.1, .84, .98, -PI / 2, lr=.36, vorn='sonne', hinten='sonne', tr=(-.35,), fr=(.35, .8), fl_=(-.6, .1, .7), fv=(0,), fh=(0,), rauch=(-.2, .65), band=(1, 2)); [k.rod(HO2, (x, 0, .85), (x, .82, .85), .024, 5) for x in (-1.2, .15)]; k.rod(ROPE, (-1.2, .8, .85), (.15, .8, .85), .008, 3)
    for x, c, w in ((-.95, LEI, .34), (-.52, T, .36), (-.1, LEI, .34)): two_(k, c, [(x - w / 2, .79, .85), (x + w / 2, .79, .85), (x + w / 2, .32, .87), (x - w / 2, .32, .87)]); [(tulpe(k, (x, .52, .866), .1, PAP if c != T else MAI, 0, GRU if c != T else LEI), k.st.append(k.st[-1] @ Matrix.Translation((x, .52, .852)) @ Matrix.Rotation(PI, 4, 'Y')), tulpe(k, (0, 0, .002), .1, PAP if c != T else MAI, 0, GRU if c != T else LEI), k.st.pop())]
    lt(k, (.5, 0, .75), -.6, T, 'frau', 1, HAUT3); korb(k, (.75, 0, .95), .9, PAP); blumen(k, (1.0, 0, .35), .55, 4); maisspeicher(k, (1.04, 0, .95), .5, .42, .2); fahne56(k, (-1.3, 0, .2), 1.45)
def fhome_56_1_c(k):                                                    # c: Töpferhof: Langhaus und Brennofen, Krüge auf Brettern
    bod(k, 2.9, 2.9, GND); haus(k, (-.65, 0, -.3), 1.0, 1.8, .82, .95, 0, lr=.32, tr=(.35,), fr=(-.35,), fv=(0,), fl_=(-.4, .4), rauch=None, band=(1, 2)); lat(k, [(.42, 0), (.44, .3), (.3, .58), (.13, .72), (.12, 1.0)], [LEHM, tint(LEHM, 1.1), LEHM, SOCK], 9, (.85, 0, -.75), cap=DU); bx(k, EMBER, (.85, .06, -.34), (.18, .18, .05), m='g'); k.mark('smoke', (.85, 1.08, -.75)); k.mark('fire', (.85, .2, -.3)); schirm(k, (.85, 0, .55), .95, .7, .66); [bx(k, HO, (.85, y, .45), (.8, .035, .24), ohne=()) for y in (.18, .42)]; [jug(k, (.55 + i * .2, y + .035, .45), .55, (BLA, 0x9a5230, GRU, 0x9a5230)[(i + j) % 4], LEI) for i in range(4) for j, y in enumerate((.18, .42))]; lt(k, (.25, 0, .95), .5, T, 'hut', 1, HAUT2); jug(k, (-.55, 0, 1.0), 1., BLA, LEI); jug(k, (-.8, 0, .95), .8, 0x9a5230, LEI); fahne56(k, (1.32, 0, -.75), 1.7)
def fhome_56_2(k):                                                      # a: Bürgerhaus: Obergeschoss mit Holzgalerie, Rautendach
    bod(k, 2.95, 2.95, GND)
    with k.at((0, 0, -.35)):
        W, D = 1.9, 1.25; bx(k, SOCK, (0, 0, 0), (W + .07, .15, D + .07)); bx(k, KALK, (0, .15, 0), (W, .65, D)); bx(k, HO2, (0, .8, .16), (W + .16, .07, D + .42), ohne=()); bx(k, KALK, (0, .87, 0), (W, .68, D)); tuer(k, (0, 0, D / 2 + .03), .34, .6); [fen(k, (q * .62, .36, D / 2)) for q in (1, -1)]; [fen(k, (x, 1.1, D / 2), .19, .26, 0, T, False) for x in (-.62, 0, .62)]; [fen(k, (x, y, -D / 2), .19, .26, PI, T, False) for x in (-.5, .5) for y in (.36, 1.1)]; [fen(k, (q * W / 2, y, 0), .19, .26, q * PI / 2, T, False) for q in (1, -1) for y in (.36, 1.1)]
        z = D / 2 + .32; [saeule(k, (x, 0, z), .8) for x in (-.95, -.36, .36, .95)]; [saeule(k, (x, .87, z), .66) for x in (-.95, -.36, .36, .95)]; bx(k, HO, (0, 1.1, z), (1.95, .045, .05), ohne=()); [bx(k, (T, HOH)[i % 2], (x, .87, z), (.09, .23, .025)) for i, x in enumerate([(-1 + i / 6.5) * .93 for i in range(14)])]; [(paprika if i % 2 else mais)(k, (x, .79, z), .95) for i, x in enumerate((-.8, -.52, .52, .8))]; ziegel(k, (0, 1.57, .16), W, D + .32, 1.0, 0, .12, 5); bx(k, KALK, (.55, 2.0, -.2), (.2, .62, .2)); bx(k, SOCK, (.55, 2.62, -.2), (.27, .06, .27), ohne=()); k.mark('smoke', (.55, 2.76, -.2))
    blumen(k, (-1.0, 0, .95), .6, 4); lt(k, (.45, 0, 1.0), .5, T, 'kalpak'); lt(k, (-.3, 0, 1.15), -.7, LEI, 'frau', 1, HAUT3); fahne56(k, (1.28, 0, .95), 1.55)
def fhome_56_2_b(k):                                                    # b: Hof eines Husarenhauptmanns: Langhaus, Eckturm mit Helm, Pferd am Pfosten
    bod(k, 2.95, 2.95, GND); haus(k, (.1, 0, -.6), 1.15, 2.2, .95, 1.08, -PI / 2, lr=.36, vorn='sonne', hinten='sonne', tr=(-.2,), fr=(-.7, .3), fl_=(-.7, 0, .7), fv=(0,), fh=(0,), rauch=(-.2, -.6), n=5, band=(2, 3)); holzturm(k, (-.92, 0, .28), .62, 1.35, .95, .34); nag(k, (.55, 0, .8), 1.3, RO[0], .72); [k.rod(HO2, (x, 0, 1.08), (x, .5, 1.08), .03, 5) for x in (.2, .95)]; k.rod(HO, (.15, .45, 1.08), (1.0, .45, 1.08), .025, 5); lt(k, (-.15, 0, .95), .6, T, 'kalpak'); fahne56(k, (1.28, 0, .75), 1.6); blumen(k, (-.95, 0, .98), .5, 3)
def fhome_56_2_c(k):                                                    # c: Csárda, Gasthof an der Landstraße: zwei Giebel, Weinfässer, Tische
    bod(k, 2.95, 2.95, GND); haus(k, (-.65, 0, -.3), 1.1, 1.8, .92, 1.05, 0, lr=0, tv=None, fv=(-.27, .27), fl_=(-.4, .4), fh=(0,), rauch=(-.2, -.5), band=(1, 2)); haus(k, (.68, 0, -.55), 1.1, 1.3, .92, 1.05, 0, tv=0, fv=(), fr=(-.3, .3), fh=(0,), band=(1, 2)); [k.rod(HO2, (.68 + q * .62, 0, .62), (.68 + q * .62, .85, .62), .032, 5) for q in (1, -1)]; k.beam(HO, (.0, .85, .62), (1.36, .85, .62), .06, .06, 0); [(paprika, mais)[i % 2](k, (.2 + i * .24, .84, .62)) for i in range(5)]
    for x in (.2, 1.0): bx(k, HO, (x, .25, 1.05), (.52, .045, .3), ohne=()); [bx(k, HO2, (x + q * .18, 0, 1.05), (.05, .25, .22)) for q in (1, -1)]; jug(k, (x + .1, .295, 1.05), .5, BLA, LEI); k.cyl(HO2, (x - .1, .295, 1.08), .035, .06, 6)
    [bar(k, p, .95, HO) for p in ((-1.0, 0, .95), (-.72, 0, 1.05), (-.86, 0, 1.25))]; lt(k, (.2, 0, .78), .1, T, 'kalpak'); lt(k, (1.02, 0, 1.32), PI, PAP, 'hut', 1, HAUT2); fahne56(k, (1.32, 0, .05), 1.8)
# ====================================================================== Volksbau: Gestüt der Puszta
def stall(k, p, ry, B, L, h, dh, n, cs, lade='heu'):
    """Langer Pferdestall: offene Boxen zur rechten Langseite (+x), Giebel bemalt"""
    with k.at(p, ry):
        haus(k, (0, 0, 0), B, L, h, dh, 0, lr=.36, vorn='sonne', hinten='sonne', fv=(0,), fh=(0,), fl_=[(i + .5) / n * L - L / 2 for i in range(n)], n=5, band=(2, 3), bruest=False, saul=n + 1)
        for i in range(n):
            z = (i + .5) / n * L - L / 2; w = L / n - .16; x = B / 2 + .006; k.st.append(k.st[-1] @ Matrix.Translation((x, .07, z)) @ Matrix.Rotation(PI / 2, 4, 'Y')); qd(k, DU, (0, 0, 0), (w, h - .3)); bx(k, T, (0, 0, .02), (w, .28, .03), ohne=(0, 3)); [k.beam(LEI, (-w * .4 * q, .04, .04), (w * .4 * q, .25, .04), .03, .01, 0) for q in (1, -1)]; [bx(k, HO2, (q * (w / 2 + .03), 0, .012), (.06, h - .26, .03), ohne=(0, 3)) for q in (1, -1)]; c = cs[i % len(cs)]
            if c: roskopf(k, (0, .33, -.02), c, .82)
            k.st.pop()
def uniq_56(k):                                                         # Gestüt: zwei lange Ställe im Winkel, Koppel mit zwei grasenden Pferden, Ziehbrunnen mit drei Meter langem Hebel
    bod(k, 4.45, 4.45, GND)
    stall(k, (.12, 0, -1.55), -PI / 2, .95, 3.3, .84, .95, 5, (RO[0], RO[1], None, RO[3], RO[2])); stall(k, (-1.62, 0, .35), 0, .85, 2.35, .78, .85, 4, (RO[4], RO[0], RO[2], RO[3]))
    koppel(k, ((-.6, .05), (2.05, .05), (2.05, 1.42), (.2, 1.42)), .42); koppel(k, ((-.55, 1.42), (-.6, 1.42), (-.6, .05)), .42); [stange(k, HO2, (x, 0, 1.42), (x, .85, 1.42), .05, 6, ende=True) for x in (-.52, .2)]; bx(k, HOH, (-.16, .82, 1.42), (.98, .13, .07), ohne=()); [rosszeichen(k, (-.16, 1.05, 1.42 + e * .004), .17, T, 0 if e > 0 else PI) for e in (1, -1)]
    weideross(k, (.35, 0, .72), 1.9, RO[0], 0x2a1a12, .82); weideross(k, (1.6, 0, .8), -1.1, RO[4], 0xa89c8a, .8); ziehbrunnen(k, (-.85, 0, 1.8), -PI / 2, .72, 1.38, trog=False); bx(k, HO, (.5, 0, .2), (.8, .2, .24)); bx(k, 0x5fa9c0, (.5, .18, .2), (.7, .024, .15))
    schober(k, (1.95, 0, -.72), .72); lt(k, (.95, 0, 1.75), .2, T, 'hut', 1, HAUT2); lt(k, (-.85, 0, .75), .9, BLA, 'hut'); [k.blob(GRU, (x, .02, z), (.12, .05, .1), 0, .2) for x, z in ((.95, .5), (.0, 1.1), (1.75, .4), (1.2, 1.15))]; fahne56(k, (-2.12, 0, -2.12), 2.6); fahne56(k, (2.08, 0, 1.6), 1.7); k.mark('spots', (.1, 0, 2.1), PI)
# ====================================================================== Militär
def puppe(k, p, ry=0):
    with k.at(p, ry): k.rod(HO2, (0, 0, 0), (0, .55, 0), .035, 5); k.blob(0xd2bb74, (0, .4, 0), (.1, .15, .08), 0, .1); k.ball(0xd2bb74, (0, .62, 0), .07, 0); k.rod(HO2, (-.22, .48, 0), (.22, .48, 0), .024, 4); k.cyl(T, (0, .34, 0), .108, .06, 7, m='t'); lat(k, [(.075, .65), (.08, .75), (0, .77)], [0x4a3224, T], 7)
def saebelstand(k, p, ry=0, n=4):
    with k.at(p, ry): [k.rod(HO2, (q * .42, 0, 0), (q * .42, .6, 0), .028, 5) for q in (1, -1)]; [k.beam(HO, (-.46, y, 0), (.46, y, 0), .04, .06, 0) for y in (.2, .56)]; [two_(k, STEEL, [(x + a, y, .045 + abs(a) * .3) for a, y in ((-.012, .1), (.02, .1), (.05, .3), (.045, .52), (.08, .68), (.02, .52), (.015, .3))]) for x in [(i + .5) / n * .8 - .4 for i in range(n)]]; [k.beam(MAI, (x - .04, .13, .05), (x + .05, .13, .05), .02, .03, 0) for x in [(i + .5) / n * .8 - .4 for i in range(n)]]
def schildtafel(k, p, ry=0, s=1.):
    """Husarentartsche als Wandschmuck"""
    with k.at(p, ry, s): O_ = [(-.95, .72), (-1, -.55), (-.55, -1), (.45, -1), (.95, -.62), (1, .5), (.72, 1.75), (.3, 1.02), (-.35, .8)]; fl(k, MAI, [(x * .17, y * .17, .01) for x, y in O_]); fl(k, T, [(x * .145, y * .145, .018) for x, y in O_]); rosszeichen(k, (0, -.01, .024), .095)
def n56_barracks_0(k):                                                  # Exerzierhof: Wachhaus, Strohpuppen, Säbelständer
    bod(k, 4.45, 4.45, GND); wegplatz(k, (0, 0, .8), 2.6, 2.2); haus(k, (0, 0, -1.25), 1.3, 3.1, .92, 1.05, -PI / 2, lr=.4, vorn='sonne', hinten='sonne', tr=(0,), fr=(-1., 1.), fl_=(-1., 0, 1.), fv=(0,), fh=(0,), rauch=(-.25, .9), band=(2, 3), n=5)
    [puppe(k, (x, 0, .85), a) for x, a in ((-1.25, .3), (-.55, -.1))]; saebelstand(k, (1.3, 0, .35), -.4); stand_(k, (1.55, 0, 1.15), -.7, .9, 'spear', 4); lt(k, (-.95, 0, 1.45), PI, T, 'kalpak'); lt(k, (-.2, 0, 1.55), PI + .4, T, 'kalpak', 1, HAUT2); lt(k, (.55, 0, 1.0), -.8, BLA, 'kalpak', 1, HAUT3); [fahne56(k, (q * 2.0, 0, 2.0), 1.6) for q in (1, -1)]; ziehbrunnen(k, (-1.8, 0, .25), .1, .55, .7); k.mark('spots', (.1, 0, 1.9), PI)
def n56_barracks_1(k):                                                  # Husarenkaserne: zweistöckiger Bau mit Galerie, Holzturm, Langhausflügel
    bod(k, 4.45, 4.45, GND); pfl(k, (.15, 0, .85), 2.4, 2.3, PFL, PFL2, .4); W, D = 3.0, 1.1
    with k.at((.35, 0, -1.4)):
        bx(k, SOCK, (0, 0, 0), (W + .08, .16, D + .08)); bx(k, KALK, (0, .16, 0), (W, .66, D)); bx(k, HO2, (0, .82, .16), (W + .1, .07, D + .42), ohne=()); bx(k, KALK, (0, .89, 0), (W, .68, D)); tuer(k, (0, 0, D / 2 + .03), .42, .64); [fen(k, (x, .36, D / 2)) for x in (-1.15, -.6, .6, 1.15)]; [fen(k, (x, 1.12, D / 2), .19, .26, 0, T, False) for x in (-1.15, -.4, .4, 1.15)]; [fen(k, (x, y, -D / 2), .19, .26, PI, T, False) for x in (-1.1, -.35, .35, 1.1) for y in (.36, 1.12)]; [fen(k, (W / 2, y, 0), .19, .26, PI / 2, T, False) for y in (.36, 1.12)]; z = D / 2 + .32; [(saeule(k, (x, 0, z), .82), saeule(k, (x, .89, z), .64)) for x in (-1.46, -.88, -.3, .3, .88, 1.46)]; bx(k, HO, (0, 1.12, z), (W, .045, .05), ohne=()); m = 20; [bx(k, (T, HOH)[i % 2], ((i + .5) / m * W - W / 2, .89, z), (.09, .23, .025)) for i in range(m)]; ziegel(k, (0, 1.59, .16), W, D + .32, 1.0, 0, .12, 7)
    holzturm(k, (-1.52, 0, -1.35), .82, 1.95, 1.35); haus(k, (-1.62, 0, .7), .95, 1.9, .8, .92, 0, lr=0, fv=(0,), fr=(-.5, .5), fl_=(-.5, .5), fh=(), band=(1, 2))
    puppe(k, (.0, 0, 1.0), .2); puppe(k, (.7, 0, 1.1), -.2); saebelstand(k, (1.75, 0, .3), -.6); nag(k, (1.55, 0, 1.25), -.5, RO[1], .75); lt(k, (.0, 0, 1.55), PI, T, 'kalpak'); lt(k, (.72, 0, 1.62), PI, T, 'kalpak', 1, HAUT2); lt(k, (.95, 0, .1), .4, PAP, 'kalpak', 1, HAUT3); [fahne56(k, (x, 0, 2.05), 1.65) for x in (-.85, 2.0)]; k.mark('spots', (.35, 0, 1.95), PI)
def ziel(k, p, ry=0): target(k, p, ry)
def n56_range_0(k):                                                     # Schießplatz der Bogenschützen
    bod(k, 4.45, 4.45, GND); wegplatz(k, (.45, 0, .3), 2.7, 3.0); haus(k, (-1.45, 0, -.7), 1.05, 2.2, .82, .95, 0, lr=.36, tr=(0,), fr=(-.7, .7), fv=(0,), fl_=(-.6, .1, .7), rauch=(-.2, -.6), band=(2,), bund=False); [ziel(k, (x, 0, -1.55), 0) for x in (.05, .85, 1.65)]; stand_(k, (-.1, 0, 1.5), .3, .8, 'bow', 3); [lt(k, (x, 0, .95), PI, c, a, 1, h) for x, c, a, h in ((.35, T, 'kalpak', HAUT), (1.1, LEI, 'hut', HAUT2))]; ballen(k, (1.6, 0, 1.4)); flecht(k, ((-.35, -2.05), (2.1, -2.05)), .42); [fahne56(k, (2.02 if q > 0 else -.35, 0, 2.02), 1.55) for q in (1, -1)]; k.mark('spots', (.35, 0, 1.9), PI)
def n56_range_1(k):                                                     # Schützenhof: Langhaus mit Wachturm, Reiterziele, Galerie für Büchsenschützen
    bod(k, 4.45, 4.45, GND); wegplatz(k, (.5, 0, .5), 2.7, 2.8); haus(k, (-1.5, 0, .1), 1.1, 2.6, .9, 1.02, 0, lr=.36, tr=(-.1,), fr=(-.8, .7), fv=(-.26, .26), fl_=(-.8, 0, .8), fh=(), rauch=(-.2, .6), band=(2, 3), n=5); holzturm(k, (-1.4, 0, -1.65), .85, 1.75, 1.25)
    schirm(k, (.8, 0, -1.6), 2.35, .75, .85); [ziel(k, (x, 0, -1.55), 0) for x in (.05, .8, 1.55)]; bx(k, KALK, (.55, 0, .75), (1.9, .32, .16)); bx(k, T, (.55, .32, .75), (1.94, .06, .22), ohne=()); [lt(k, (x, 0, 1.05), PI, c, a, 1, h) for x, c, a, h in ((-.05, T, 'kalpak', HAUT), (.6, GRU, 'hut', HAUT3), (1.2, T, 'kalpak', HAUT2))]; k.rod(HO2, (1.95, 0, .0), (1.95, 1.7, .0), .035, 5); k.rod(HO, (1.55, 1.5, .0), (2.12, 1.5, .0), .025, 4); lat(k, [(.13, 0), (.13, .03)], MAI, 9, (1.62, 1.22, .0), rx=PI / 2, cap=PAP); k.rod(ROPE, (1.62, 1.35, 0), (1.62, 1.5, 0), .01, 3); stand_(k, (1.75, 0, 1.45), -.5, .8, 'bow', 3); [fahne56(k, (2.02 if q > 0 else -.35, 0, 2.02), 1.65) for q in (1, -1)]; k.mark('spots', (.4, 0, 1.9), PI)
def n56_stable_0(k):                                                    # Pferdestall mit Koppel
    bod(k, 4.45, 4.45, GND); stall(k, (0, 0, -1.3), -PI / 2, 1.1, 3.4, .88, 1.0, 5, (RO[0], None, RO[1], RO[3], RO[2])); koppel(k, ((.35, .3), (2.0, .3), (2.0, 1.8), (.35, 1.8), (.35, .3)), .42); nag(k, (1.2, 0, 1.05), 1.9, RO[3], .8, False); trough(k, (-.55, 0, .35), 0, .8); hayb(k, (-1.75, 0, .2), .3, .9); lt(k, (-.6, 0, .85), PI, T, 'hut', 1, HAUT2); ziehbrunnen(k, (-1.2, 0, 1.35), -.9, .6, .7, False); [fahne56(k, (q * 2.02, 0, 2.05), 1.55) for q in (1, -1)]; k.mark('spots', (-.2, 0, 1.85), PI)
def n56_stable_1(k):                                                    # Marstall: Reithalle quer, zwei Stallflügel, Reitplatz
    bod(k, 4.45, 4.45, GND); wegplatz(k, (0, 0, .75), 1.9, 2.4); haus(k, (0, 0, -1.4), 1.35, 3.6, 1.1, 1.15, -PI / 2, vorn='sonne', hinten='sonne', fr=(-1.45, -.95, .95, 1.45), fl_=(-1.3, -.45, .45, 1.3), fv=(0,), fh=(0,), band=(2, 3), n=5); tor(k, (0, 0, -.7), .8, .85)
    for q in (1, -1): stall(k, (q * 1.6, 0, .55), 0 if q < 0 else PI, .8, 2.0, .78, .85, 3, ((RO[0], RO[1], None), (RO[3], None, RO[2]))[q > 0])
    koppelbogen(k, (0, 0, 2.0)); nag(k, (-.2, 0, .55), .5, RO[4], .85); lt(k, (.35, 0, .95), -1.2, T, 'kalpak'); lt(k, (-.55, 0, 1.5), .6, BLA, 'hut', 1, HAUT2); trough(k, (.62, 0, -.45), 0, .5); [fahne56(k, (q * .85, 0, 2.05), 1.75) for q in (1, -1)]; k.mark('spots', (0, 0, 1.7), PI)
def koppelbogen(k, p):
    with k.at(p): [stange(k, HO2, (q * .62, 0, 0), (q * .62, 1.0, 0), .05, 6, ende=True) for q in (1, -1)]; bx(k, HOH, (0, .95, 0), (1.5, .13, .08), ohne=()); [rosszeichen(k, (q * .3, 1.24, e * .004), .17, T if q > 0 else LEI, 0 if e > 0 else PI) for q in (1, -1) for e in (1, -1)]
def n56_market_0(k):                                                    # Dorfmarkt: Halle auf Säulen, drei Stände, Ziehbrunnen
    bod(k, 4.45, 4.45, GND); wegplatz(k, (0, 0, .7), 3.6, 2.7); haus(k, (0, 0, -1.4), 1.15, 2.9, .88, 1.0, -PI / 2, lr=.42, vorn='sonne', hinten='sonne', tr=(-.6, .6), fr=(0,), fl_=(-.9, 0, .9), fv=(0,), fh=(0,), rauch=(-.2, 1.0), band=(1, 2)); stand(k, (-1.66, 0, .2), PI / 2, 0); stand(k, (1.6, 0, .25), -PI / 2, 1); stand(k, (-1.66, 0, 1.38), PI / 2, 2); ziehbrunnen(k, (1.55, 0, 1.6), 1.5, .55, .7); lt(k, (-.5, 0, .75), -.9, T, 'frau', 1, HAUT3); lt(k, (.55, 0, .7), .9, PAP, 'hut', 1, HAUT2); lt(k, (-.35, 0, 1.6), -.9, BLA, 'kalpak'); [gans(k, (x, 0, z), a) for x, z, a in ((.35, 1.35, .3), (.55, 1.55, 1.2))]; [fahne56(k, (q * 2.05, 0, 2.05), 1.5) for q in (1, -1)]; k.mark('spots', (.1, 0, 1.95), PI)
def n56_market_1(k):                                                    # Markthalle der Stadt: Steinhalle mit Bogengang und Rautendach, vier Stände, Kranichbrunnen
    bod(k, 4.45, 4.45, GND); pfl(k, (0, 0, .7), 3.7, 2.8, PFL, PFL2, .42); palast(k, (0, 0, -1.55), 3.2, .95, 1.5, .95, 6, 0, .34); [stand(k, p, a, i) for i, (p, a) in enumerate((((-1.66, 0, .2), PI / 2), ((1.66, 0, .2), -PI / 2), ((-1.66, 0, 1.38), PI / 2), ((1.66, 0, 1.38), -PI / 2)))]; lat(k, [(.36, 0), (.35, .2), (.28, .2), (.28, .12)], [BUR2, BUR3, 0x5fa9c8], 9, (0, 0, .75), cap=0x5fa9c8); lat(k, [(.09, .1), (.05, .42)], BUR3, 7, (0, 0, .75)); kranich(k, (0, .42, .75), .75); lt(k, (-.7, 0, .75), -1.2, T, 'frau', 1, HAUT3); lt(k, (.7, 0, 1.25), .9, PAP, 'kalpak', 1, HAUT2); lt(k, (.05, 0, 1.55), .3, T, 'hut'); [fahne56(k, (q * 2.08, 0, 2.05), 1.6) for q in (1, -1)]; k.mark('spots', (0, 0, 1.95), PI)
def kraeuter(k, p, w, d, ry=0): beet(k, p, w, d, max(3, round(w / .25)), ry, (0x8e6bd8, GRU, MAI, 0x7a9a55))
def n56_temple_0(k):                                                    # Heilerhof: Haus der Kräuterfrau, Beete, Kessel, Kräuterbündel
    bod(k, 4.45, 4.45, GND); haus(k, (-.55, 0, -1.0), 1.25, 2.3, .92, 1.05, 0, lr=.4, tr=(.1,), fr=(-.7, .8), fv=(-.28, .28), fl_=(-.7, .1, .8), rauch=(-.2, -.7), band=(1, 2), n=4); heil(k, (-.55, .74, .2), .13); kraeuter(k, (-1.25, 0, 1.2), 1.2, .5); kraeuter(k, (1.35, 0, -.95), 1.1, .55, PI / 2); schirm(k, (1.35, 0, .7), 1.2, .9, .8); kessel(k, (1.35, 0, .7), .8); k.mark('fire', (1.35, .15, .7)); [k.cone(c, (.95 + i * .2, .74, 1.08), .05, -.2, 5) for i, c in enumerate((GRU, 0x8e6bd8, GRU, 0x7a9a55, GRU))]; lt(k, (.75, 0, 1.05), 1., LEI, 'frau', 1, HAUT3); lt(k, (.1, 0, 1.2), .2, T, 'frau', 1, HAUT2); [fahne56(k, (q * 2.0, 0, 2.0), 1.5) for q in (1, -1)]; [pappel(k, (q * 1.9, 0, -1.85), .75) for q in (1, -1)]; k.mark('spots', (.1, 0, 1.8), PI)
def n56_temple_1(k):                                                    # Spital mit Heilquelle: Kuppelbad aus hellem Stein, Langhausflügel, Kräutergarten
    bod(k, 4.45, 4.45, GND); pfl(k, (0, 0, .75), 1.5, 2.3, PFL, PFL2, .4)
    with k.at((0, 0, -1.08), 0, .9):
        lat(k, [(1.12, 0), (1.08, .16), (1.02, .18), (1.02, 1.05), (1.1, 1.1), (1.1, 1.2)], [BUR2, BUR2, KALK, BUR3, BUR3], 8, ph=PI / 8, cap=False); lat(k, [(1.12, 1.18), (.98, 1.52), (.62, 1.86), (.3, 2.0)], [T, T, T], 8, ph=PI / 8, cap=False, m='t'); lat(k, [(.3, 1.95), (.3, 2.25), (.38, 2.3)], [KALK, KALK], 8, ph=PI / 8, cap=False); lat(k, [(.4, 2.28), (.26, 2.55), (0, 2.85)], [MAI, MAI], 8, ph=PI / 8, cap=False); k.ball(MAI, (0, 2.88, 0), .05, 0)
        for i in range(8):
            a = i * TAU / 8; ap = 1.02 * math.cos(PI / 8)
            with k.at((0, 0, 0), a): (tuer(k, (0, 0, ap + .02), .44, .7) if i == 0 else fen(k, (0, .42, ap), .2, .36, 0, T, False)); qd(k, DU, (0, 2.02, .3 * math.cos(PI / 8) + .004), (.1, .16)); tulpe(k, (0, .96, ap + .006), .055, PAP) if i in (0, 1, 7) else None
    heil(k, (0, 1.28, -.02), .16)
    for q in (1, -1): haus(k, (q * 1.6, 0, -.5), .85, 2.0, .82, .9, 0, fv=(0,), fr=(-.5, .4) if q > 0 else (), fl_=(-.5, .4) if q < 0 else (), fh=(0,), band=(1, 2))
    lat(k, [(.42, 0), (.4, .18), (.33, .18), (.33, .1)], [BUR2, BUR3, 0x6fc0c8], 10, (0, 0, .85), cap=0x7fd0d4); [k.ball(0xe8f4f2, (x, .42 + y, .85 + z), r, 0) for x, y, z, r in ((0, 0, 0, .07), (.1, .1, .04, .055), (-.08, .16, -.05, .05))]; kraeuter(k, (-1.35, 0, 1.45), 1.1, .5); kraeuter(k, (1.35, 0, 1.45), 1.1, .5); lt(k, (.55, 0, 1.3), -.6, LEI, 'frau', 1, HAUT3); lt(k, (-.6, 0, .9), .9, T, 'frau', 1, HAUT2); [fahne56(k, (q * .8, 0, 2.05), 1.6) for q in (1, -1)]; k.mark('spots', (0, 0, 1.8), PI)
def n56_tower_0(k):                                                     # Wachturm: hohes Holzgerüst mit Schilfdach und Signalkorb
    bod(k, 2.85, 2.85, GND)
    with k.at((0, 0, -.2)):
        h = 1.75; [k.beam(HO2, (a * .55, 0, b * .55), (a * .36, h, b * .36), .1, .1, 0) for a in (1, -1) for b in (1, -1)]; [[k.beam(HO, (q * .5, .15, 0 + e * .5), (-q * .4, 1.2, e * .42), .05, .05, 0) for q in (1, -1)] for e in (1, -1)]; [[k.beam(HO, (e * .5, .15, q * .5), (e * .42, 1.2, -q * .42), .05, .05, 0) for q in (1, -1)] for e in (1, -1)]; bx(k, HO, (0, h, 0), (1.1, .07, 1.1), ohne=())
        for r in (0, PI / 2, PI, -PI / 2):
            with k.at((0, 0, 0), r): bx(k, T, (0, h + .07, .53), (1.08, .24, .035), ohne=()); [tulpe(k, (x, h + .16, .552), .07, LEI, 0, MAI) for x in (-.3, 0, .3)]
        [k.rod(HO2, (a * .48, h + .05, b * .48), (a * .48, h + .72, b * .48), .035, 5) for a in (1, -1) for b in (1, -1)]
        for w0, w1, y0, y1, c in ((1.5, 1.05, .66, .98, SCH2), (1.12, .68, .94, 1.3, T), (.74, .3, 1.26, 1.64, SCH), (.36, .03, 1.6, 1.98, SCH3)): stumpf(k, c, (0, h + y0, 0), w0, w0, w1, w1, y1 - y0, unten=True)
        k.rod(HO2, (0, h + 1.9, 0), (0, h + 2.2, 0), .02, 4); k.ball(MAI, (0, h + 2.2, 0), .05, 0); [k.beam(HOH, (.18 * q, 0, .72), (.18 * q, h, .52), .04, .04, 0) for q in (1, -1)]; [k.beam(HOH, (-.18, .2 + i * .24, .72 - .0274 * (i + .8)), (.18, .2 + i * .24, .72 - .0274 * (i + .8)), .03, .03, 0) for i in range(7)]; lt(k, (0, h + .07, 0), .2, T, 'kalpak')
    flecht(k, ((-1.3, .9), (-.5, 1.28)), .36); ballen(k, (.95, 0, -.85)); feuerstelle(k, (-.95, 0, .35), .7); k.mark('fire', (-.95, .18, .35)); fahne56(k, (1.2, 0, .9), 1.4); k.mark('spots', (0, 0, 1.2), PI)
def n56_tower_1(k):                                                     # Steinerner Rundturm mit Vorwerk
    bod(k, 2.85, 2.85, GND); rundturm(k, (0, 0, -.25), .72, 2.0, 1.25, fenster=(.5, PI / 2, PI, -PI / 2, -.5), n=14); tuer(k, (0, 0, .5), .36, .6); schildtafel(k, (0, 1.15, .465), 0, 1.15); [(bx(k, BUR, (q * .95, 0, .75), (.62, .55, .2)), bx(k, T, (q * .95, .55, .75), (.66, .07, .26), ohne=())) for q in (1, -1)]; kugeln(k, (.7, 0, 1.15), 1.1); kanone(k, (-.62, 0, .98), .2, .72); lt(k, (.3, 0, 1.0), .2, T, 'kalpak'); fahne56(k, (1.25, 0, 1.1), 1.5); k.mark('spots', (0, 0, 1.25), PI)
# ====================================================================== Schmiede, Schule, Geschützhof, Burg, Lager
def n56_arms_0(k):                                                      # Säbelschmiede mit Vordach und Esse
    bod(k, 2.85, 2.85, GND); haus(k, (-.5, 0, -.45), 1.05, 1.6, .85, .95, 0, fv=(0,), fl_=(-.35, .35), fh=(0,), band=(1, 2)); tuer(k, (.058, 0, -.4), .32, .56, PI / 2, T, False); schirm(k, (.78, 0, -.35), .95, 1.2, .82); lat(k, [(.3, 0), (.28, .4), (.15, .6), (.13, 1.75)], [BUR2, BUR, KALK], 8, (.95, 0, -1.05), cap=DU); bx(k, EMBER, (.95, .14, -.78), (.22, .15, .05), m='g'); k.mark('smoke', (.95, 1.85, -1.05)); k.mark('fire', (.95, .28, -.7)); k.cyl(HO2, (.72, 0, -.1), .12, .22, 7); bx(k, EIS_, (.72, .22, -.1), (.13, .1, .26)); k.cone(EIS_, (.72, .27, .02), .045, .12, 5, (PI / 2, 0, 0)); saebelstand(k, (-.6, 0, .85), 0, 5); lat(k, [(.15, 0), (.16, .28)], HO, 8, (1.15, 0, .25), cap=0x5f9fb8); lt(k, (.45, 0, .1), 1.2, LEI, 'bar', 1, HAUT2); lt(k, (.3, 0, .95), -.7, T, 'kalpak'); schildtafel(k, (.032, .6, .15), PI / 2, .7); fahne56(k, (1.22, 0, 1.05), 1.4); k.mark('spots', (.1, 0, 1.22), PI)
def n56_know_0(k):                                                      # Bibliothek mit Sternwarte: kleiner Steinbau, Rautendach, runder Beobachtungsturm mit Messingkugel
    bod(k, 2.85, 2.85, GND)
    with k.at((-.25, 0, -.45)): W, D = 1.6, 1.0; bx(k, BUR2, (0, 0, 0), (W + .08, .16, D + .08)); bx(k, KALK, (0, .16, 0), (W, .92, D)); tuer(k, (-.1, 0, D / 2 + .03), .34, .62); [bogen(k, (x, .4, D / 2 + .001), .2, .42) for x in (-.55, .32)]; [fen(k, (x, .42, -D / 2), .2, .32, PI, T, False) for x in (-.4, .3)]; fen(k, (-W / 2, .42, 0), .2, .32, -PI / 2, T, False); stickband(k, (0, .98, D / 2 + .004), W * .96, 7, .055); ziegel(k, (0, 1.08, 0), W, D, .85, 0, .12, 4)
    with k.at((.85, 0, -.35)): lat(k, [(.46, 0), (.42, .2), (.4, 1.6), (.5, 1.68), (.5, 1.76)], [BUR2, BUR, BUR2, BUR3], 10, cap=BUR2); [(k.st.append(k.st[-1] @ Matrix.Rotation(a, 4, 'Y')), bogen(k, (0, .95, .405), .15, .34), k.st.pop()) for a in (0, PI / 2, PI)]; [k.rod(HO2, (math.sin(a) * .44, 1.76, math.cos(a) * .44), (math.sin(a) * .44, 1.96, math.cos(a) * .44), .018, 4) for a in [i * TAU / 8 for i in range(8)]]; [k.beam(T, (math.sin(a) * .44, 1.96, math.cos(a) * .44), (math.sin(b) * .44, 1.96, math.cos(b) * .44), .05, .05, 0, m='t') for a, b in [(i * TAU / 8, (i + 1) * TAU / 8) for i in range(8)]]; k.cyl(HO2, (0, 1.76, 0), .05, .22, 6); k.ball(T, (0, 2.12, 0), .12, 1, m='t'); [k.tube(MAI, [(math.cos(i / 10 * TAU) * .2 * math.cos(q), 2.12 + math.sin(i / 10 * TAU) * .2, math.cos(i / 10 * TAU) * .2 * math.sin(q)) for i in range(11)], .014, 3) for q in (.3, 1.87)]
    bx(k, HO, (-.75, .26, .75), (.6, .045, .32), ohne=()); [bx(k, HO2, (-.75 + q * .22, 0, .75), (.05, .26, .24)) for q in (1, -1)]; book(k, (-.88, .305, .75), .42, 0, .2, PAP); book(k, (-.62, .305, .75), .4, .3, .2, BLA); lt(k, (-.75, 0, .48), 0, T, 'bar', 1, HAUT3); lt(k, (.3, 0, .85), -.6, BLA, 'kalpak', 1, HAUT2); fahne56(k, (1.22, 0, 1.05), 1.4); k.mark('spots', (.1, 0, 1.2), PI)
def schanzkorb(k, p, s=1.): lat(k, [(.17, 0), (.185, .38)], LEHM, 9, p, cap=0x7a5a3a, s=s); lat(k, [(.186, .1), (.19, .15)], HO2, 9, p, cap=False, s=s); lat(k, [(.189, .25), (.194, .3)], HO2, 9, p, cap=False, s=s)
def n56_siege_0(k):                                                     # Geschützgießerei: Gießhaus, Schmelzofen, Kanonen hinter Schanzkörben
    bod(k, 4.45, 4.45, GND); haus(k, (-1.0, 0, -1.35), 1.25, 2.1, .98, 1.05, -PI / 2, vorn='sonne', hinten='sonne', fr=(-.75, .75), fl_=(-.6, .1, .7), fv=(0,), fh=(0,), band=(1, 2)); tor(k, (-1.0, 0, -.7), .62, .76); schirm(k, (1.2, 0, -1.2), 1.7, 1.15, .95); kanone(k, (1.25, 0, -1.15), 0, 1.05); lat(k, [(.42, 0), (.4, .42), (.24, .72), (.17, .85), (.15, 1.95)], [BUR2, LEHM, BUR2, KALK], 9, (.12, 0, -1.75), cap=DU); bx(k, DU, (.27, .05, -1.375), (.3, .27, .08)); bx(k, EMBER, (.27, .09, -1.36), (.2, .17, .06), m='g'); k.mark('smoke', (.12, 2.05, -1.75)); k.mark('fire', (.27, .22, -1.26))
    kanone(k, (-1.15, 0, .85), .15, 1.05); kanone(k, (.35, 0, 1.0), -.1, 1.05); [schanzkorb(k, (x, 0, 1.85)) for x in (-1.75, -1.35, -.55, 1.05, 1.45)]; [bar(k, p, 1., HO) for p in ((1.6, 0, .25), (1.88, 0, .3), (1.74, 0, .55))]; kugeln(k, (-.4, 0, 1.0), 1.2); stp(k, (-1.9, 0, .1), 3, 4, .8, .07, PI / 2, HO2, HOH); lt(k, (-.55, 0, .5), -1.2, T, 'kalpak'); lt(k, (.95, 0, .45), .7, LEI, 'bar', 1, HAUT2); lt(k, (.55, 0, -.5), .9, BLA, 'hut'); [fahne56(k, (q * 2.05, 0, 2.02), 1.55) for q in (1, -1)]; k.mark('spots', (-.1, 0, 1.9), PI)
def ringmauer(k, a, b, h=1.05, t=.24, y=.0):
    """Burgmauer von a nach b (x, z) mit Zinnen und Wehrgang"""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); ry = -math.atan2(b[1] - a[1], b[0] - a[0])
    with k.at(((a[0] + b[0]) / 2, y, (a[1] + b[1]) / 2), ry): bx(k, BUR2, (0, 0, 0), (L, .16, t + .1)); bx(k, BUR, (0, .16, 0), (L, h - .16, t)); bx(k, BUR2, (0, h, 0), (L, .05, t + .08), ohne=()); m = max(2, round(L / .36)); [bx(k, BUR3, ((i + .5) / m * L - L / 2, h + .05, t / 2 - .02), (L / m * .56, .19, .1)) for i in range(m)]; [bx(k, BUR3, ((i + .5) / m * L - L / 2, h + .05, -t / 2 + .02), (L / m * .56, .19, .1)) for i in range(m)]; [k.box(BUR2 if i % 2 else BUR3, ((i + .5) / 5 * L - L / 2, h * (.3 + .4 * (i % 2)), e * (t / 2)), (.18, .1, .03), b=0) for i in range(5) for e in (1, -1)]
def n56_castle_0(k):                                                    # Burg aus hellem Stein: vier Rundtürme, Torbau mit Fallgitter, Palas mit Rautendach, hoher Bergfried mit Ecktürmchen
    bod(k, 6.0, 6.0, GND); A = 2.28; wegplatz(k, (0, 0, 1.1), 1.5, 3.4); [rundturm(k, (q * A, 0, z), .52, 1.55 if z > 0 else 1.9, .95, fenster=((0, q * PI / 2) if z > 0 else (PI, q * PI / 2)), n=12) for q in (1, -1) for z in (A, -A)]
    ringmauer(k, (A - .45, -A), (-A + .45, -A)); ringmauer(k, (A, A - .45), (A, -A + .45)); ringmauer(k, (-A, -A + .45), (-A, A - .45)); ringmauer(k, (-A + .45, A), (-.75, A)); ringmauer(k, (.75, A), (A - .45, A))
    with k.at((0, 0, A)):                                                # Torbau
        [bx(k, BUR, (q * .58, 0, 0), (.42, 1.55, .78)) for q in (1, -1)]; bx(k, BUR, (0, 1.0, 0), (.76, .55, .78), ohne=()); [bx(k, BUR3, (0, 1.0, e * .4), (.8, .08, .04), ohne=()) for e in (1, -1)]; [bx(k, EIS_, (-.28 + i * .14, .42, .1), (.03, .6, .03)) for i in range(5)]; [bx(k, EIS_, (0, y, .1), (.74, .03, .03), ohne=()) for y in (.6, .82)]; schildtafel(k, (0, 1.27, .39), 0, 1.0); [bogen(k, (q * .58, .85, .391), .12, .34) for q in (1, -1)]; ziegel(k, (0, 1.55, 0), 1.6, .8, .75, 0, .1, 4); [bogen(k, (q * .58, .85, -.391), .12, .34, PI) for q in (1, -1)]
    with k.at((-.35, 0, -1.25)):
        W, D, h = 2.5, 1.05, 1.55; bx(k, BUR2, (0, 0, 0), (W + .1, .2, D + .1)); bx(k, BUR, (0, .2, 0), (W, h - .2, D)); tuer(k, (.4, 0, D / 2 + .03), .4, .66); [bogen(k, (x, .4, D / 2 + .001), .2, .36) for x in (-.9, -.35)]; [bogen(k, (x, .98, D / 2 + .001), .2, .4) for x in (-.9, -.35, .3, .9)]; [bogen(k, (x, .95, -D / 2 - .001), .2, .4, PI) for x in (-.9, -.3, .3, .9)]; bogen(k, (-W / 2 - .001, .95, 0), .22, .4, -PI / 2); stickband(k, (0, h - .09, D / 2 + .004), W * .97, 11, .055); ziegel(k, (0, h, 0), W, D, 1.05, 0, .12, 6)
    with k.at((1.35, 0, -1.2)):
        bx(k, BUR2, (0, 0, 0), (1.08, .22, 1.08)); bx(k, BUR, (0, .22, 0), (.96, 2.3, .96)); [(k.st.append(k.st[-1] @ Matrix.Rotation(r, 4, 'Y')), bogen(k, (0, 1.8, .482), .22, .42), qd(k, DU, (0, 1.0, .484), (.08, .28)), k.st.pop()) for r in (0, PI / 2, PI, -PI / 2)]; bx(k, T, (0, 1.55, 0), (.99, .1, .99), ohne=()); W = 1.2; bx(k, BUR3, (0, 2.52, 0), (W, .1, W), ohne=()); [bx(k, BUR3, (a * (W / 2 - .06), 2.62, b * (W / 2 - .06)), (.12, .3, .12)) for a in (1, -1) for b in (1, -1)]; [bx(k, BUR3, (0, 2.62, e * (W / 2 - .05)), (W * .8, .14, .09)) for e in (1, -1)]; [bx(k, BUR3, (e * (W / 2 - .05), 2.62, 0), (.09, .14, W * .8)) for e in (1, -1)]; bx(k, DU, (0, 2.84, 0), (W * .85, .08, W * .85), ohne=()); turmdach(k, (0, 2.92, 0), W - .1, 1.45, T, MAI)
    haus(k, (-1.45, 0, .75), .85, 1.5, .72, .8, 0, lr=.3, tr=(0,), fr=(), fv=(0,), fh=(0,), fl_=(), band=(1,)); ziehbrunnen(k, (.95, 0, .75), .2, .62, .72); kanone(k, (1.5, 0, 1.45), 0, .85); kugeln(k, (1.15, 0, 1.5)); lt(k, (.0, 0, .55), .1, T, 'kalpak'); lt(k, (-.55, 0, 1.45), 1., T, 'kalpak', 1, HAUT2); lt(k, (.55, 0, .1), -.6, LEI, 'frau', 1, HAUT3); [hang(k, (q * 1.42, .95, A + .15), .34, .62) for q in (1, -1)]; k.mark('spots', (0, 0, 2.85), PI)
def n56_store_0(k):                                                     # Speicherhof: Kornscheune, Maisspeicher, Leiterwagen
    bod(k, 4.4, 2.9, GND); haus(k, (-1.0, 0, -.45), 1.2, 1.8, .88, 1.0, -PI / 2, vorn='sonne', hinten='sonne', fl_=(-.5, .5), fv=(), fh=(), fr=(), band=(1, 2)); tor(k, (-1.0, 0, .175), .66, .7); maisspeicher(k, (.75, 0, -.55), 1.15, .62, PI / 2); schober(k, (1.85, 0, -.65), .95); ladewagen(k, (1.0, 0, .5), PI / 2, .8, 'saecke'); [sck(k, (x, 0, z), 1., c) for x, z, c in ((-.15, .55, LEI), (.05, .75, T), (-.35, .8, LEI))]; lt(k, (.3, 0, .95), .8, T, 'hut', 1, HAUT2); korb(k, (-1.75, 0, .6), 1., PAP); korb(k, (-1.5, 0, .75), 1., MAI); fahne56(k, (2.0, 0, 1.15), 1.35); k.mark('spots', (0, 0, 1.25), PI)
def n56_wood_0(k):                                                      # Holzplatz: Sägebock, Stapel, Säulenschnitzer
    bod(k, 4.4, 2.9, GND); schirm(k, (-1.2, 0, -.55), 1.6, 1.1, .92); brt(k, (-1.2, 0, -.55), 5, .7, 1.2, 0, HOH, HO); stp(k, (.6, 0, -.8), 4, 5, 1.35, .1, 0, 0x7a5c40, HOH); [k.beam(HO2, (.6 + q * .38, 0, .4 + e * .16), (.6 + q * .38, .55, .4 - e * .16), .05, .05, 0) for q in (1, -1) for e in (1, -1)]; k.rod(0x8a6844, (-.05, .52, .4), (1.3, .52, .4), .11, 7); bx(k, STEEL, (.62, .48, .4), (.02, .28, .9), (.25, 0, 0), ohne=()); lt(k, (.62, 0, .95), PI, T, 'bar', 1, HAUT2); lt(k, (.62, 0, -.1), 0, PAP, 'hut')
    [saeule(k, (-1.9 + i * .26, 0, .55), .8) for i in range(3)]; k.rod(HOH, (-1.2, .2, .95), (-.3, .2, .95), .07, 7); [bx(k, HO2, (x, 0, .95), (.1, .15, .26)) for x in (-1.1, -.4)]; stange(k, T, (-.85, .2, .95), (-.7, .2, .95), .08, 7, m='t', anfang=True, ende=True); lt(k, (-.75, 0, .62), 0, LEI, 'bar', 1, HAUT3); axe(k, (1.6, 0, .75), .4, .3); k.cyl(0x8a6844, (1.6, 0, .72), .16, .25, 8); pappel(k, (1.9, 0, -.95), .8); fahne56(k, (2.0, 0, 1.1), 1.35); k.mark('spots', (0, 0, 1.25), PI)
def n56_stone_0(k):                                                     # Steinbruch: heller Fels, Kran mit Tretrad, behauene Quader
    bod(k, 4.4, 2.9, GND); [k.rock(c, p, d, 13) for c, p, d in ((BUR2, (-1.15, .34, -.75), (1.0, .85, .55)), (BUR, (-.1, .24, -.95), (.75, .6, .4)), (tint(BUR2, .92), (-1.8, .18, -.2), (.42, .5, .4)))]
    with k.at((1.0, 0, -.45)): [k.beam(HO2, (q * .32, 0, e * .32), (0, 1.55, 0), .07, .07, 0) for q in (1, -1) for e in (1, -1)]; k.beam(HO, (0, 1.5, 0), (-.95, 1.85, .25), .07, .07, 0); k.rod(ROPE, (-.93, 1.83, .25), (-.93, .72, .25), .012, 3); bx(k, BUR3, (-.93, .45, .25), (.3, .26, .24), ohne=()); lat(k, [(.36, -.09), (.36, .09)], HO, 12, (.42, .4, .0), rz=PI / 2, cap=False); lat(k, [(.3, .09), (.3, -.09)], HO2, 12, (.42, .4, .0), rz=PI / 2, cap=False); [k.beam(HOH, (.42, .4 - math.cos(a) * .34, -math.sin(a) * .34), (.42, .4 + math.cos(a) * .34, math.sin(a) * .34), .03, .04, 0) for a in (0, PI / 3, 2 * PI / 3)]; bx(k, T, (0, 1.42, 0), (.16, .16, .16), ohne=())
    [bx(k, BUR3 if i % 2 else BUR, (1.35 + (i % 3) * .28 - (i // 3) * -.14, .2 * (i // 3), .72), (.26, .19, .24), ohne=(0,)) for i in range(5)]; ladewagen(k, (-1.0, 0, .72), PI / 2, .7, None); [bx(k, BUR3, (-1.0 + x, .23, .72), (.24, .18, .2), (0, .1, 0)) for x in (-.18, .14)]; lt(k, (-.2, 0, .35), PI, T, 'hut', 1, HAUT2); lt(k, (.6, 0, .85), 1.2, LEI, 'bar'); [k.rock(GOLD, p, .09, 9) for p in ((-.55, .06, .2), (.2, .06, -.35))]; fahne56(k, (2.05, 0, 1.15), 1.35); k.mark('spots', (.2, 0, 1.25), PI)
def kahn(k, p, ry=0, s=1., mast_=False):
    """Schmaler Donaukahn mit hochgezogenem Bug"""
    with k.at(p, ry, s):
        S = [(-.78, .02, .2), (-.6, .17, .1), (-.2, .23, .04), (.25, .23, .04), (.62, .15, .14), (.88, .01, .36)]; V = []; [V.extend([(-w, .22 + y, z), (-w * .6, -.08 + y * .4, z), (w * .6, -.08 + y * .4, z), (w, .22 + y, z)]) for z, w, y in S]; n = len(S); F = [(j * 4 + i, j * 4 + i + 1, j * 4 + i + 5, j * 4 + i + 4) for j in range(n - 1) for i in range(3)]; k.add(V, F + [f[::-1] for f in F], HO, jit=.06); [k.tube(T, [(q * w, .23 + y, z) for z, w, y in S], .024, 4, 't') for q in (1, -1)]; [bx(k, HOH, (0, .12, z), (.4, .03, .1), ohne=()) for z in (-.3, .15)]; k.rod(HOH, (.05, .2, -.3), (.3, .3, .5), .014, 4)
def n56_harbor_0(k):                                                    # Donauhafen: Speicher mit Bogengang, Kran, Stege, zwei Kähne, Netze
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, GND)
    see(k); bx(k, BUR2, (0, -.45, -.25), (4.35, .62, 1.05)); [bx(k, mix(BUR2, PFL2, k.R()), (-2.05 + i * .273, .17, -.25), (.262, .03, 1.07), ohne=(0,)) for i in range(16)]; haus(k, (-.75, 0, -1.75), 1.15, 2.4, .95, 1.05, -PI / 2, lr=.36, vorn='sonne', hinten='sonne', tr=(0,), fr=(-.8, .8), fl_=(-.8, 0, .8), fv=(0,), fh=(0,), rauch=(-.2, .7), band=(1, 2)); holzturm(k, (1.45, 0, -1.8), .72, 1.35, 1.0, .36); [steg(k, x, .62, .25, 2.1, (HO, HOH), HO2) for x in (-1.35, 1.35)]; kahn(k, (.05, -.1, 1.15), .06, 1.05); kahn(k, (-2.0, -.1, 1.25), -.03, .8)
    with k.at((.55, .2, -.05)): k.beam(HO2, (0, 0, 0), (0, 1.25, 0), .09, .09, 0); k.beam(HO, (0, 1.15, -.3), (0, 1.5, .72), .06, .06, 0); k.rod(ROPE, (0, 1.48, .68), (0, .82, .68), .01, 3); ballen(k, (0, .62, .68), .8); bx(k, T, (0, .85, 0), (.12, .16, .12), ohne=())
    net(k, (1.5, .205, -.5), .7, .5, .1); [bar(k, p, .9, HO) for p in ((-2.0, .205, -.5), (-1.78, .205, -.35))]; ballen(k, (-.35, .205, -.45)); sck(k, (-.1, .205, -.5), 1., LEI); lt(k, (-1.35, .22, .9), 0, T, 'hut', 1, HAUT2); lt(k, (1.35, .22, 1.2), .2, PAP, 'kalpak'); lt(k, (.15, .205, -.35), .6, LEI, 'frau', 1, HAUT3)
    for x, z in ((2.05, .75), (-.65, 2.0), (.75, 1.95)): [k.rod((0x7a9a45, 0x93ac54)[i % 2], (x + math.sin(i * 2.4) * .1, -.4, z + math.cos(i * 2.4) * .1), (x + math.sin(i * 2.4) * .17, .4 + .1 * (i % 3), z + math.cos(i * 2.4) * .17), .014, 3) for i in range(8)]; k.rod(0x7a5230, (x, .5, z), (x, .64, z), .026, 5)
    mast(k, (2.02, .19, .1), 1.5, .6, .42); mast(k, (-2.02, .19, .1), 1.5, .6, .42); k.mark('spots', (.1, .2, .1), 0)
# ====================================================================== Mauern
def n56_walls_c(k):                                                     # Eckturm: Lehmsockel, Holzaufsatz, Schilfhaube
    k.ao = .6; k.aos = .5; bx(k, SOCK, (0, 0, 0), (.8, .12, .8)); stumpf(k, KALK, (0, .12, 0), .68, .68, .6, .6, .62); bx(k, HO2, (0, .74, 0), (.76, .06, .76), ohne=()); bx(k, HO, (0, .8, 0), (.68, .22, .68), ohne=(0, 1))
    for r in (0, PI / 2, PI, -PI / 2):
        with k.at((0, 0, 0), r): qd(k, T, (0, .82, .346), (.6, .17)); raute(k, (0, .905, .35), .055, MAI); tulpe(k, (0, .42, .328), .1, PAP)
    for w0, w1, y0, y1, c in ((.96, .56, .98, 1.18, SCH2), (.62, .26, 1.15, 1.38, T), (.32, .02, 1.35, 1.6, SCH3)): stumpf(k, c, (0, y0, 0), w0, w0, w1, w1, y1 - y0, unten=True)
def n56_walls_a(k):                                                     # Mauerstück: Flechtwerk mit Lehm beworfen, Schilfkappe, Pfosten
    k.ao = .6; k.aos = .35; k.add([(0, 0, .13), (.75, 0, .13), (.75, .72, .09), (0, .72, .09), (0, 0, -.13), (.75, 0, -.13), (.75, .72, -.09), (0, .72, -.09)], [(0, 1, 2, 3), (5, 4, 7, 6)], LEHM, jit=.06)
    for e in (1, -1):
        for i in range(3): y = .4 + i * .1; z = lambda y: e * (.13 - .04 * y / .72 + .006 + .01 * (i % 2)); V = [(.08, y, z(y)), (.67, y, z(y)), (.67, y + .075, z(y)), (.08, y + .075, z(y))]; fl(k, (HO, HOH)[i % 2], V[::e])
        V = [(0, .68, e * .2), (.75, .68, e * .2), (.75, .92, 0), (0, .92, 0)]; fl(k, SCH if e > 0 else SCH2, V[::e]); V = [(0, .64, e * .17), (.75, .64, e * .17), (.75, .68, e * .2), (0, .68, e * .2)]; fl(k, SCH2, V[::e]); V = [(0, .74, e * .163), (.75, .74, e * .163), (.75, .82, e * .096), (0, .82, e * .096)]; fl(k, T, V[::e])
    [stange(k, HO2, (x, 0, 0), (x, 1.02, 0), .05, 5, .9, ende=True) for x in (.19, .56)]
def n56_gates(k):                                                       # Tor: zwei Holztürme mit Schilfhaube, dazwischen das geschnitzte Dachtor
    bod(k, 4.4, 1.5, GND, 18); k.ao = .9; k.aos = .5
    for q in (1, -1):
        with k.at((q * 1.95, 0, 0)): k.add([(x, y, z) for z, w in ((1, .13), (-1, -.13)) for x, y, z in ((-.27, 0, w), (.27, 0, w), (.27, .72, w * .7), (-.27, .72, w * .7))], [(0, 1, 2, 3), (5, 4, 7, 6)], LEHM, jit=.05); [fl(k, SCH, [(-.27, .68, e * .2), (.27, .68, e * .2), (.27, .92, 0), (-.27, .92, 0)][::e]) for e in (1, -1)]
        with k.at((q * 1.22, 0, 0)):
            bx(k, SOCK, (0, 0, 0), (.9, .14, 1.02)); stumpf(k, KALK, (0, .14, 0), .82, .94, .76, .88, 1.1); bx(k, HO2, (0, 1.24, 0), (.94, .07, 1.08), ohne=()); [bx(k, HO, (0, 1.31, e * .5), (.9, .22, .04), ohne=()) for e in (1, -1)]; [bx(k, HO, (e * .43, 1.31, 0), (.04, .22, .96), ohne=()) for e in (1, -1)]; [k.rod(HO2, (a * .38, 1.31, b * .45), (a * .38, 1.84, b * .45), .035, 5) for a in (1, -1) for b in (1, -1)]
            for w0, w1, y0, y1, c in ((1.22, .84, 1.8, 2.06, SCH2), (.9, .5, 2.03, 2.32, T), (.56, .2, 2.29, 2.6, SCH), (.25, .02, 2.57, 2.86, SCH3)): stumpf(k, c, (0, y0, 0), w0, w0 * 1.1, w1, w1 * 1.1, y1 - y0, unten=True)
            for e in (0, PI):
                with k.at((0, 0, 0), e): stickband(k, (0, 1.42, .522), .84, 5, .06, 0, T); fen(k, (0, .82, .448), .15, .22, 0, None, False); tulpe(k, (0, .42, .464), .13, PAP)
    [bx(k, HO, (q * .73, 0, 0), (.16, 1.3, .24)) for q in (1, -1)]; bx(k, HO2, (0, 1.24, 0), (1.62, .1, .3), ohne=()); bx(k, HOH, (0, 1.34, 0), (1.5, .24, .2), ohne=())
    for e in (0, PI):
        with k.at((0, 0, 0), e): [qd(k, DU, ((i - 3) * .2, 1.39, .104), (.09, .12)) for i in range(7)]; [tulpe(k, (q * .73, y, .124), .06, PAP, 0, MAI) for q in (1, -1) for y in (.3, .7)]; bx(k, T, (0, 1.255, .154), (1.45, .07, .012), ohne=(0,))
    W = .86; y = 1.55; k.add([(-W, y, .3), (W, y, .3), (W - .08, y + .32, 0), (-W + .08, y + .32, 0), (-W, y, -.3), (W, y, -.3)], [(0, 1, 2, 3), (5, 4, 3, 2), (1, 5, 2), (4, 0, 3), (4, 5, 1, 0)], T, 't', jit=.03); stange(k, SIN, (-W + .04, y + .33, 0), (W - .04, y + .33, 0), .045, 6, anfang=True, ende=True); [rosszeichen(k, (0, y + .52, e * .004), .17, HOH, 0 if e > 0 else PI, PAP) for e in (1, -1)]
    with k.part('door', (0, 0, 0)):
        for i in range(6): x = -.525 + i * .21; bx(k, (HO, HOH)[i % 2], (x, .03, 0), (.2, 1.12 if i in (2, 3) else 1.06, .07), ohne=())
        [bx(k, HO2, (0, y, 0), (1.27, .075, .11), ohne=()) for y in (.18, .86)]
        for e in (0, PI):
            with k.at((0, 0, 0), e): [bx(k, T, (q * .31, .3, .036), (.5, .5, .012), ohne=(3,)) for q in (1, -1)]; [tulpe(k, (q * .31, .52, .05), .15, LEI, 0, MAI) for q in (1, -1)]
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_56|fhome_56_\d(_[bc])?|uniq_56|n56_\w+)$', n)}
