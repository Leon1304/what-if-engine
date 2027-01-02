"""Zusatzteile für die Völker des Alten Orients und Nordafrikas (Ägypter 18, Nubier 65, Assyrer 35, Babylonier 63, Perser 23, Berber 43). Setzt auf stilbaukit.py auf, ändert dort nichts.
Zeichen (k, r) für wappen und banner: z_lotos z_sonne
Bauteile: wanne (Dachrand mit vertiefter Fläche) · hohlkehle · fries · zackenfries · figur (gemaltes Relief) · aussentreppe · dachlaube · windfang · speicherkuppel · schaduf · obelisk · pylon · pylontor · sphinx · sitzbild · pyramide · gartenteich · hofmauer"""
import sys, os, contextlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilbaukit import *
WEISS, KALK, KALK2, OCKER, GRUENT, ROTB, DUNKEL_ = 0xf8f1df, 0xf3e7cc, 0xe3d2ae, 0xe0a63a, 0x3f9a7c, 0xb9452f, 0x2c2018
# ---------- Zeichen ----------
def beidseitig(k, V, F, C, m='v', d=.003):
    """Dünnes Blatt, von beiden Seiten sichtbar: F = [vorn, hinten] über dieselben Punkte. Jede Seite bekommt eigene Punkte, sonst fällt beim Packen eine weg"""
    for f, c in zip(F, C):
        a, b, e = (V[j] for j in f[:3]); u = [q - p for p, q in zip(a, b)]; v = [q - p for p, q in zip(a, e)]; n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]); L = math.sqrt(sum(x * x for x in n)) or 1
        faces(k, [tuple(x + y / L * d for x, y in zip(V[j], n)) for j in f], [tuple(range(len(f)))], [c], m)
def _f(k, P, c, z=.045, m='v'):
    """Flaches konvexes Vieleck auf Wappen, Banner und Wand; die Richtung wird selbst bestimmt"""
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])); I = tuple(range(len(P))); faces(k, [(x, y, z) for x, y in P], [I if a > 0 else tuple(reversed(I))], [rgb(c)], m)
def _teile(k, P, r, c, z=.045, m='v'):
    """Vieleck mit Einbuchtungen, in Dreiecke zerlegt"""
    P = [(x * r, y * r) for x, y in P]; a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])); P = P if a > 0 else P[::-1]; I = list(range(len(P))); F = []; kr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    while len(I) > 3:
        for j in range(len(I)):
            u, v, w = I[j - 1], I[j], I[(j + 1) % len(I)]
            if kr(P[u], P[v], P[w]) > 0 and not any(kr(P[u], P[v], P[q]) > 0 and kr(P[v], P[w], P[q]) > 0 and kr(P[w], P[u], P[q]) > 0 for q in I if q not in (u, v, w)): F.append((u, v, w)); I.pop(j); break
        else: break
    F.append(tuple(I)); faces(k, [(x, y, z) for x, y in P], F, [rgb(c)] * len(F), m)
def z_lotos(k, r, c=GOLD):
    """Lotosblüte: drei große und zwei kleine Blätter über einem Stiel"""
    for a, l, w in ((-1.0, .85, .2), (1.0, .85, .2), (-.5, 1.0, .22), (.5, 1.0, .22), (0, 1.1, .24)): s, o = math.sin(a), math.cos(a); y = -r * .35; _f(k, [(0, y), (s * r * l * .55 + o * r * w, y + o * r * l * .55 - s * r * w), (s * r * l, y + o * r * l), (s * r * l * .55 - o * r * w, y + o * r * l * .55 + s * r * w)], tint(c, 1.1 if a == 0 else .95 if abs(a) > .8 else 1.), .045 + .004 * (1 - abs(a)))
    _f(k, [(-r * .07, -r * .95), (r * .07, -r * .95), (r * .16, -r * .3), (-r * .16, -r * .3)], c)
def z_sonne(k, r, c=GOLD, n=12):
    for i in range(n): a = i / n * TAU; w = .16; _f(k, [(math.sin(a - w) * r * .5, math.cos(a - w) * r * .5), (math.sin(a) * r * .98, math.cos(a) * r * .98), (math.sin(a + w) * r * .5, math.cos(a + w) * r * .5)], c)
    _f(k, [(math.sin(i / 10 * TAU) * r * .45, math.cos(i / 10 * TAU) * r * .45) for i in range(10)], c, .05)
def dicht(z, tief=.034):
    """Zeichen für Schilde von Truppen und Geräten: näher an der Fläche als auf Hauswappen"""
    def f(k, r, *a):
        with k.at((0, 0, -tief)): z(k, r, *a)
    return f
# ---------- Dachrand, Friese, Wandbilder ----------
def wanne(k, w, d, y, c=KALK, innen=None, h=.13, t=.1, p=(0, 0)):
    """Umlaufende Brüstung mit vertiefter Dachfläche. Gibt die Höhe der Dachfläche zurück"""
    with k.at((p[0], y, p[1])): [k.box(tint(c, 1.04), (x, 0, z), (a, h, b), b=0) for x, z, a, b in ((0, d / 2 - t / 2, w, t), (0, -d / 2 + t / 2, w, t), (w / 2 - t / 2, 0, t, d - 2 * t), (-w / 2 + t / 2, 0, t, d - 2 * t))]; flach_oben_r(k, innen or tint(c, .84), .03, w - 2 * t + .01, d - 2 * t + .01)
    return y + .03
def hohlkehle(k, w, d, y, c=KALK, p=(0, 0), s=1., rund=None):
    """Ägyptisches Gesims: Rundstab, dann in drei Stufen ausladend. Gibt die Oberkante zurück"""
    for i, (a, h) in enumerate(((.03, .05), (.13, .07), (.24, .07))): k.box(rund if rund and i == 0 else tint(c, (.86, .97, 1.05)[i]), (p[0], y, p[1]), (w + a * s, h * s, d + a * s), b=0); y += h * s
    return y
def fries(k, w, d, y, h=.12, C=(ROTB, OCKER, GRUENT, WEISS), p=(0, 0), b=.13, seiten=(0, 1, 3), zu=0.):
    """Bunte Felder in einer Reihe rund um den Bau (Flächen, 2 Dreiecke je Feld); zu = Böschung der Wand, w und d gelten auf Höhe y"""
    for i, (L, q) in enumerate(((w, d), (d, w), (w, d), (d, w))):
        if i not in seiten: continue
        with k.at((p[0], y, p[1]), i * PI / 2), k.at((0, 0, q / 2 + .014), 0, 1, -math.atan(zu)):
            n = max(2, round(L / b)); [flach(k, C[j % len(C)], (-L / 2 + L * (j + .5) / n, 0, 0), L / n + .002, h, m='t' if C[j % len(C)] == T else 'v') for j in range(n)]
def zackenfries(k, w, d, y, h=.16, grund=WEISS, c=ROTB, p=(0, 0), b=.18, seiten=(0, 1, 3), zu=0., m=None):
    """Band mit Zackenreihe"""
    for i, (L, q) in enumerate(((w, d), (d, w), (w, d), (d, w))):
        if i not in seiten: continue
        with k.at((p[0], y, p[1]), i * PI / 2), k.at((0, 0, q / 2 + .014), 0, 1, -math.atan(zu)): flach(k, grund, (0, 0, 0), L, h, m='t' if grund == T else 'v'); n = max(2, round(L / b)); [_f(k, [(-L / 2 + L * j / n, .01), (-L / 2 + L * (j + 1) / n, .01), (-L / 2 + L * (j + .5) / n, h - .01)], c, .008, 't' if c == T else 'v') for j in range(n)]
def figur(k, x, y, h=.7, c=0xa8502e, r=WEISS, e=1, stab=True, z=.03):
    """Gemalte schreitende Gestalt im Wandbild, Blick nach e"""
    u = h / 8; P = lambda *q: [(x + e * a * u, y + b * u) for a, b in q]; _f(k, P((-1.3, 0), (-.7, 0), (.1, 3.4), (-.7, 3.4)), c, z); _f(k, P((.9, 0), (1.5, 0), (.6, 3.4), (-.1, 3.4)), c, z); _f(k, P((-.9, 2.2), (1.1, 2.0), (.6, 4.2), (-.6, 4.2)), r, z + .004); _f(k, P((-.6, 4.1), (.6, 4.1), (1.1, 6.1), (-1.1, 6.1)), c, z + .002); _f(k, P((-.3, 5.9), (.4, 5.9), (.75, 6.9), (.5, 7.7), (-.4, 7.7)), c, z + .004); _f(k, P((-1.0, 5.9), (-.15, 5.9), (-.1, 7.2), (.6, 7.4), (.4, 8.1), (-.6, 8.1), (-1.0, 7.5)), 0x2c2622, z + .008); _f(k, P((.8, 5.9), (1.0, 5.4), (2.5, 4.6), (2.6, 5.0)), c, z)
    stab and _f(k, P((2.4, 0), (2.7, 0), (2.7, 7.6), (2.4, 7.6)), OCKER, z + .002)
# ---------- Bauteile ----------
def flacher(k, f): return k.at((0, 0, 0), 0, (1, f, 1))      # alles darin in der Höhe stauchen: die neuen Häuser dürfen höchstens 1,4-mal so hoch sein wie die alten
def schleifstein(k, p, s=.36):
    """Drehender Schleifstein (bewegliches Teil grind), p = Achse"""
    with k.at((p[0], 0, p[2])): [k.beam(EICHE2, (e * .2, 0, z), (e * .03, p[1], z), .05, .05, 0) for e in (1, -1) for z in (.1, -.1)]; k.box(EICHE, (0, .04, 0), (.34, .09, .14), b=0)
    with k.part('grind', p, [0, 0, -5]), k.at(p): dreh(k, [0xb9bcc4, 0xa3a7b0, 0xb9bcc4, 0xa3a7b0], [(.0, -.05), (s * .55, -.05), (s * .55, .05), (0, .05)], 12, r=(PI / 2, 0, 0)); k.rod(EISEN, (0, 0, -.13), (0, 0, .15), .02, 5); k.beam(EISEN, (0, 0, .14), (.0, .1, .14), .025, .025, 0)
def aussentreppe(k, p, L=1.2, h=1.1, b=.36, ry=0, c=KALK2, n=None):
    """Gemauerte Treppe an einer Wand: steigt entlang +x von 0 auf h, p = Fuß in der Mitte des Anfangs"""
    n = n or max(4, round(h / .15))
    with k.at(p, ry): [k.box(tint(c, 1.05 if i % 2 else .96), (L * (i + .5) / n, 0, 0), (L / n + .004, h * (i + 1) / n, b), b=0) for i in range(n)]
def dachlaube(k, p, w=1.1, d=.8, h=.42, ry=0, deck=D_TUCH, stange=0xa8743c, neig=.1, saeulen=False):
    """Sonnendach auf vier Stützen, auf dem Flachdach oder im Hof; saeulen = bemalte Papyrussäulchen"""
    with k.at(p, ry):
        for x in (1, -1):
            for z in (1, -1): hh = h - z * neig / 2; saeule(k, (x * w * .44, 0, z * d * .42), hh, .055, 'aegypt', WEISS, GRUENT) if saeulen else k.rod(stange, (x * w * .44, 0, z * d * .42), (x * w * .44, hh, z * d * .42), .032, 5)
        pultdach(k, (0, h + neig / 2, -d / 2), w, d, neig, 0, deck, .05, rand=None)
def windfang(k, p, w=.5, d=.5, h=.5, ry=0, c=KALK):
    """Windfang (Malqaf): schräger Schacht auf dem Dach, Öffnung nach +z"""
    with k.at(p, ry): a, b = w / 2, d / 2; koerper(k, [(-a, 0, b), (a, 0, b), (a, h, b), (-a, h, b), (-a, 0, -b), (a, 0, -b), (a, h * .15, -b), (-a, h * .15, -b)], [(0, 1, 2, 3), (4, 5, 6, 7), (3, 2, 6, 7), (0, 3, 7, 4), (1, 2, 6, 5)], [tint(c, q) for q in (1, .9, 1.08, .95, .95)]); flach(k, DUNKEL_, (0, h * .2, b + .012), w * .72, h * .62); rel(k, tint(c, 1.1), (0, h * .9, b), w + .06, .07, .05, b=0)
def speicherkuppel(k, p, r=.4, h=.85, c=KALK, band=None):
    """Kornspeicher als geweißte Kuppel mit Luke"""
    with k.at(p): dreh(k, [tint(c, .88), c, tint(c, 1.04), c, c], [(r, 0), (r * 1.02, h * .22), (r * .86, h * .6), (r * .48, h * .9), (0, h)], 11); band and dreh(k, band, [(r * 1.03, h * .2), (r * .99, h * .36)], 11, 't' if band == T else 'v'); rel(k, EICHE2, (0, h * .1, r * .97), r * .5, h * .3, .06); k.cyl(EICHE2, (0, h - .02, 0), r * .2, .05, 6)
def schaduf(k, p, ry=0, h=.95):
    """Hebebaum am Wasser: Gabelpfosten, langer Arm, Lehmklumpen, Eimer"""
    with k.at(p, ry): [k.beam(0x9a6a3c, (e * .16, 0, 0), (e * .1, h, 0), .07, .07, 0) for e in (1, -1)]; k.rod(0x9a6a3c, (-.2, h - .03, 0), (.2, h - .03, 0), .035, 5); k.beam(0xa9743f, (0, h * .62, -.6), (0, h * 1.42, .78), .055, .055, 0); k.rock(LEHM2, (0, h * .5, -.62), .16, 7); k.beam(ROPE, (0, h * 1.41, .76), (0, .36, .76), .022, .022, 0); dreh(k, [0x8a5230, 0xa86c40], [(.07, .18), (.1, .36), (.07, .33)], 7, p=(0, 0, .76))
def obelisk(k, p, h=2.2, b=.3, c=KALK, band=T, zeichen=True, spitze=GOLD):
    """Obelisk mit Goldspitze, Band in Spielerfarbe und Zeichenreihe"""
    with k.at(p):
        k.box(KALK2, (0, 0, 0), (b * 1.9, .16, b * 1.9), b=.02); k.box(tint(c, .95), (0, .16, 0), (b * 1.5, .12, b * 1.5), b=0); H = h * .86; zu = b * .16 / H
        with k.at((0, .28, 0)):
            kern(k, c, b, H - .28, b, zu=zu); t = b - 2 * zu * (H - .28); P = [(x * t / 2, H - .28, z * t / 2) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; koerper(k, P + [(0, h - .28, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], [tint(spitze, q) for q in (1.1, 1, .9, 1)])
            for i in range(4):
                with k.at((0, 0, 0), i * PI / 2), k.at((0, 0, b / 2 + .008), 0, 1, -math.atan(zu)):
                    band is not None and flach(k, band, (0, .06, 0), b * .96, .2, m='t' if band == T else 'v')
                    if zeichen and i != 2:
                        for j in range(max(3, int((H - .7) / .17))): y = .36 + j * .17; _f(k, [(-b * .16, y), (b * .16, y), (b * .16, y + .07), (-b * .16, y + .07)], ROTB if j % 2 else OCKER, .002) if j % 3 else _f(k, [(0, y - .02), (b * .2, y + .04), (0, y + .1), (-b * .2, y + .04)], GRUENT, .002)
def pylon(k, p, w=1.3, h=1.9, d=.7, c=KALK, zu=.09, bild=1, masten=2, fahnen=True, ry=0, streif=True):
    """Torturm mit schrägen Wänden, Wandbild, Hohlkehle und Fahnenmasten. Gibt die Oberkante zurück"""
    with k.at(p, ry):
        k.box(tint(KALK2, .95), (0, 0, 0), (w + .1, .14, d + .1), b=.02); kern(k, c, w, h, d, zu=zu)
        for x in (1, -1): k.beam(tint(c, .9), (x * w / 2, .1, d / 2), (x * (w / 2 - zu * h), h, d / 2 - zu * h), .07, .07, 0)
        with k.at((0, 0, d / 2 + .008), 0, 1, -math.atan(zu)):
            if streif: yo = h - .34; [flach(k, q, (0, y, 0), w - 2 * zu * y - .06, hh, m='t' if q == T else 'v') for q, y, hh in ((ROTB, .15, .05), (T, .2, .12), (ROTB, .32, .05), (OCKER, yo, .05), (ROTB, yo + .24, .05))]; W = w - 2 * zu * yo - .08; n = max(3, round(W / .16)); [flach(k, (GRUENT, WEISS, OCKER)[j % 3], (-W / 2 + W * (j + .5) / n, yo + .05, 0), W / n * .8, .19) for j in range(n)]
            if bild: hb = (h - .34 - .46) * .92; m = 1 if w < 1.0 else 2; [figur(k, (j - (m - 1) / 2) * w * .36 - bild * .08, .42, hb, e=bild, c=(0xa8502e, 0x8a4a2c)[j % 2]) for j in range(m)]
        for e in (1, -1)[:masten]:      # Fahnenmasten vor der Wand
            x = e * w * (.43 if masten > 1 else 0); z = d / 2 + .07; k.box(EICHE2, (x, 0, z), (.13, .2, .13), b=0); k.rod(0x9a5a30, (x, .1, z), (x, h + .62, z), .035, 6); [k.box(GOLD, (x, yy, z - .05), (.1, .05, .24), b=0) for yy in (h * .45, h * .8)]; fahnen and wimpel(k, (x + .02, h + .6, z), .46, .22)
        y = hohlkehle(k, w - 2 * zu * h, d - 2 * zu * h, h, c, rund=ROTB); wanne(k, w - 2 * zu * h + .22, d - 2 * zu * h + .22, y - .02, c, h=.07, t=.07)
    return p[1] + y + .05
def sonnenscheibe(k, p, r=.14, w=.5):
    """Goldene Sonnenscheibe mit Schwingen über Toren"""
    with k.at(p): dreh(k, GOLD, [(r, 0), (r * .8, .05), (0, .07)], 10, r=(PI / 2, 0, 0)); [(_f(k, [(e * r * .8, r * .55), (e * w, r * .5), (e * w * .8, 0), (e * w * .5, -r * .3), (e * r * .8, -r * .5)], GRUENT, .03), _f(k, [(e * r * .8, r * .55), (e * w, r * .5), (e * w * .92, r * .2), (e * r * .8, r * .1)], ROTB, .036)) for e in (1, -1)]
def pylontor(k, p, b=1.3, h=1.9, d=.7, luecke=.8, th=1.25, c=KALK, offen=True, **kw):
    """Zwei Pylone mit niedrigerem Tor dazwischen. Gibt die Oberkante der Türme zurück"""
    with k.at(p):
        for e in (1, -1): y = pylon(k, (e * (luecke / 2 + b / 2 - .04), 0, 0), b, h, d, c, bild=-e, **kw)
        [k.box(tint(c, .97), (e * (luecke / 2 + .06), 0, 0), (.28, th, d * .72), b=0) for e in (1, -1)]; k.box(c, (0, th, 0), (luecke + .34, .2, d * .74), b=0); hohlkehle(k, luecke + .2, d * .72, th + .2, c, s=.8, rund=ROTB); flach(k, T, (0, th + .02, d * .37 + .012), luecke + .1, .16, m='t'); sonnenscheibe(k, (0, th + .1, d * .37 + .02), .1, .34)
        if not offen: flach(k, 0x6b3a22, (0, 0, .02), luecke, th); [rel(k, 0x8a4a2a, (e * luecke * .22, .03, .02), luecke * .42, th - .05, .05) for e in (1, -1)]; [knauf(k, GOLD, (e * .07, th * .5, .09), .035) for e in (1, -1)]
    return p[1] + y
def _kopftuch(k, V, tuch): koerper(k, V, [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], [tint(ZIEGEL, .62) if tuch == T else tuch] * 6, 't' if tuch == T else 'v')
def sphinx(k, p, ry=0, s=1., c=KALK, tuch=T):
    """Liegender Sphinx mit Kopftuch auf Sockel (Länge 1,2 · s)"""
    with k.at(p, ry, s):
        k.box(KALK2, (0, 0, 0), (.5, .2, 1.24), b=.02); k.box(tint(c, .97), (0, .2, 0), (.42, .04, 1.14), b=0); rohr(k, c, [(0, .38, -.5, .13, .15), (0, .41, -.35, .18, .19), (0, .4, 0, .15, .16), (0, .43, .22, .17, .2), (0, .46, .3, .12, .16)], 8, 1, up=(0, 1, 0)); [(k.beam(c, (e * .12, .28, .1), (e * .12, .28, .56), .1, .1, 0), kugel(k, c, (e * .17, .33, -.34), (.09, .13, .17), 7)) for e in (1, -1)]
        _kopftuch(k, [(-.2, .42, .2), (.2, .42, .2), (.2, .42, .38), (-.2, .42, .38), (-.14, .8, .22), (.14, .8, .22), (.14, .8, .42), (-.14, .8, .42)], tuch); kugel(k, c, (0, .63, .42), (.1, .14, .08), 8); k.box(GOLD, (0, .74, .33), (.3, .045, .22), b=0); k.beam(c, (0, .3, -.58), (.2, .27, -.3), .05, .05, 0)
def sitzbild(k, p, h=1.3, ry=0, c=KALK2, tuch=T):
    """Sitzender Koloss auf dem Thron"""
    with k.at(p, ry, h / 1.3): k.box(KALK2, (0, 0, 0), (.56, .16, .72), b=.02); k.box(c, (0, .16, -.1), (.42, .38, .42), b=.02); k.box(c, (0, .5, -.27), (.42, .24, .1), b=0); [k.box(c, (e * .1, .16, .2), (.14, .4, .14), b=0) for e in (1, -1)]; k.box(c, (0, .5, .04), (.38, .12, .46), b=0); _kopftuch(k, [(-.13, .58, -.2), (.13, .58, -.2), (.13, .58, .0), (-.13, .58, .0), (-.21, .92, -.2), (.21, .92, -.2), (.21, .92, .02), (-.21, .92, .02)], c); [k.beam(c, (e * .22, .88, -.08), (e * .16, .64, .2), .08, .08, 0) for e in (1, -1)]; _kopftuch(k, [(-.17, .9, -.16), (.17, .9, -.16), (.17, .9, -.0), (-.17, .9, -.0), (-.13, 1.22, -.16), (.13, 1.22, -.16), (.13, 1.22, .02), (-.13, 1.22, .02)], tuch); kugel(k, c, (0, 1.06, .02), (.1, .13, .09), 8); k.cyl(GOLD, (0, 1.2, -.06), .1, .14, 7, .7)
def pyramide(k, p, b=2.6, h=2.4, n=8, c=KALK, c2=KALK2, spitze=GOLD, lage=.03, ab=.87, stein=.42):
    """Pyramide aus n Lagen mit Goldspitze (ab dem Anteil ab der Höhe)"""
    with k.at(p):
        H = h * ab
        for i in range(n):
            y0, y1 = H * i / n, H * (i + 1) / n; w0, w1 = b * (1 - y0 / h) + lage, b * (1 - y1 / h) + lage; m = max(1, round(w0 / stein)); q = mix(c, c2, (.0, .3, .12, .42)[i % 4])
            for j in range(4):      # jede Seite in Quader geteilt, versetzte Fugen
                with k.at((0, 0, 0), j * PI / 2): X = [-1] + [-1 + 2 * (v + (.5 if i % 2 else 1)) / m for v in range(m) if -1 + 2 * (v + (.5 if i % 2 else 1)) / m < .99] + [1]; [faces(k, [(u * w0 / 2, y0, w0 / 2), (v * w0 / 2, y0, w0 / 2), (v * w1 / 2, y1, w1 / 2), (u * w1 / 2, y1, w1 / 2)], [(0, 1, 2, 3)], [tint(q, k.R(.93, 1.05) * (1, .98, .92, .98)[j])]) for u, v in zip(X, X[1:])]
            flach_oben_r(k, tint(q, 1.04), y1, w1, w1)
        w = b * (1 - H / h); koerper(k, [(x * w / 2, H, z * w / 2) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))] + [(0, h, 0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], [tint(spitze, q) for q in (1.15, 1, .9, 1)])
def gartenteich(k, p, w=1.0, d=.6, ry=0, rand=KALK, lotos=3):
    """Rechteckiges Becken mit Steinrand und Seerosen"""
    with k.at(p, ry): [k.box(rand, q, s, b=0) for q, s in (((0, 0, d / 2), (w + .14, .12, .12)), ((0, 0, -d / 2), (w + .14, .12, .12)), ((w / 2, 0, 0), (.12, .12, d)), ((-w / 2, 0, 0), (.12, .12, d)))]; flach_oben_r(k, WASSER, .07, w, d); [(flach_oben(k, 0x5f9440, (x, .078, z), .09, 6), k.cone((0xf3c3d2, 0xf8f1df)[i % 2], (x, .08, z), .05, .09, 5)) for i, (x, z) in enumerate([(k.R(-.36, .36) * w, k.R(-.3, .3) * d) for _ in range(lotos)])]
def hofmauer(k, a, b, h=.45, c=KALK, t=.15, deckel=None, band=None):
    """Niedrige Gartenmauer, weiß gekalkt, mit Deckplatte"""
    L = math.dist(a, b)
    with k.at(((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), math.atan2(-(b[1] - a[1]), b[0] - a[0])): kern(k, c, L, h, t, .7, zu=.04, oben=False); k.box(deckel or tint(c, 1.05), (0, h, 0), (L + .04, .06, t + .05), b=0); band and [flach(k, band, (0, h - .14, e * (t / 2 - .01)), L, .07, 0 if e > 0 else PI, 't' if band == T else 'v') for e in (1, -1)]
# ---------- Lehmbau am Nil und in der Wüste ----------
def tonne(k, p, w, d, h, ry=0, c=KALK, stirn=None, rand=None, n=9, luken=True):
    """Gewölbe aus Lehmziegeln (Halbtonne entlang z), Stirn vorn und hinten geschlossen; rand = Farbe des Bogenrandes, luken = Lüftungslöcher in der Stirn"""
    with k.at(p, ry):
        P = [(-math.cos(i / n * PI) * w / 2, max(0, math.sin(i / n * PI)) ** .88 * h) for i in range(n + 1)]; N = n + 1; Z = [d / 2, d / 2 - .1, d / 6, -d / 6, .1 - d / 2, -d / 2]; V = [(x, y, z) for z in Z for x, y in P]; L = len(Z) - 1
        faces(k, V, [(j * N + i + 1, (j + 1) * N + i + 1, (j + 1) * N + i, j * N + i) for j in range(L) for i in range(n)] + [tuple(range(N))[::-1], tuple(range(L * N, (L + 1) * N))], [tint(c, .98 + .05 * ((i + j) % 2)) for j in range(L) for i in range(n)] + [rgb(stirn or tint(c, .95))] * 2)
        for s in (1, -1):
            if rand is not None: Q = [(x * 1.05, y * 1.05 + (.0 if 0 < i < n else 0)) for i, (x, y) in enumerate(P)]; Q2 = [(x * .86, y * .86) for x, y in P]; z = s * (d / 2 + .045); V = [(x, y, z) for x, y in Q + Q2] + [(x, y, s * (d / 2 - .05)) for x, y in Q]; F = [((i, i + 1, N + i + 1, N + i) if s < 0 else (N + i, N + i + 1, i + 1, i)) for i in range(n)] + [((i, 2 * N + i, 2 * N + i + 1, i + 1) if s < 0 else (i + 1, 2 * N + i + 1, 2 * N + i, i)) for i in range(n)]; faces(k, V, F, [rgb(rand) if rand != T else rgb(T)] * len(F), 't' if rand == T else 'v')
            if luken and s > 0: [flach(k, DUNKEL_, (x * w, y * h, d / 2 + .012), w * .075, h * .2) for x, y in ((-.14, .34), (0, .34), (.14, .34), (0, .62))]
def hornzinne(k, p, h=.28, r=.09, c=KALK, spitze=WEISS): dreh(k, [c, c, spitze], [(r, 0), (r * .82, h * .4), (r * .36, h * .82), (0, h)], 7, p=p)
def rundband(k, r0, r1, y, h, C=(WEISS, ROTB), n=12, a0=-1.9, a1=1.9, zacken=True):
    """Gemalter Zackenstreifen um einen runden Bau: r0, r1 = Halbmesser unten und oben am Band"""
    m = lambda c: 't' if c == T else 'v'; dreh(k, C[0], [(r0 + .008, y), (r1 + .008, y + h)], 16, m(C[0])); b = (a1 - a0) / n
    for i in range(n): a = a0 + b * (i + .5); V = [(math.sin(a + q) * r, yy, math.cos(a + q) * r) for q, r, yy in ((-b * .48, r0 + .03, y + .01), (b * .48, r0 + .03, y + .01), (0, r1 + .024, y + h - .01))]; zacken and faces(k, V, [(0, 1, 2)], [rgb(C[1])], m(C[1]))
def lehmturm(k, p, r=.6, h=2., c=KALK, zug=.8, band=T, hoerner=6, kopf=WEISS, schlitze=3, n=14, dach=True):
    """Runder, nach oben schmalerer Lehmturm mit gemaltem Band und Hornzinnen; gibt die Höhe der Plattform zurück"""
    with k.at(p):
        R = lambda f: r * (1 - (1 - zug) * f); dreh(k, [tint(c, .84), c, tint(c, 1.03), c, kopf, kopf, tint(c, .8), tint(c, .8)], [(r * 1.05, 0), (R(.1), h * .1), (R(.5), h * .5), (R(.94), h * .94), (R(1) * 1.1, h), (R(1) * 1.1, h + .16), (R(1) * .84, h + .16), (R(1) * .84, h + .05)][:8] + [(0, h + .05)], n)
        rundband(k, R(.7), R(.8), h * .7, h * .13, (WEISS, band)); [hornzinne(k, (math.sin(a) * R(1) * .97, h + .14, math.cos(a) * R(1) * .97), .26, .085, c) for a in [j / hoerner * TAU for j in range(hoerner)]]
        for j in range(schlitze): a = (j - (schlitze - 1) / 2) * 1.0; V = [(math.sin(a + q) * (R(yy / h) + .014), yy, math.cos(a + q) * (R(yy / h) + .014)) for q, yy in ((-.07, h * .5), (.07, h * .5), (.05, h * .5 + .26), (-.05, h * .5 + .26))]; faces(k, V, [(0, 1, 2, 3)], [rgb(DUNKEL_)])
    return p[1] + h + .05
def akazie(k, p, s=1.):
    """Schirmakazie der Savanne: gegabelter Stamm, flache Kronen in zwei Höhen"""
    with k.at(p, k.R(0, 6), s):
        for x, z, y, r in ((.32, .05, 1.05, .46), (-.26, -.12, 1.28, .4), (.02, .26, 1.18, .3)): k.beam(0x7a5a3c, (0, .35, 0), (x * .8, y, z * .8), .07, .07, 0); dreh(k, [0x56742e, 0x688a38, 0x7c9c44], [(0, -.06), (r, .0), (r * .72, .13), (0, .2)], 8, p=(x, y, z), defo=lambda a, q, yy: (q * (1 + .1 * math.sin(a * 3 + x * 9)), yy)) if 'defo' in dreh.__code__.co_varnames else dreh(k, [0x56742e, 0x688a38, 0x7c9c44], [(0, -.06), (r, .0), (r * .72, .13), (0, .2)], 8, p=(x, y, z))
        k.beam(0x6a4c32, (0, 0, 0), (0, .4, 0), .11, .11, 0)
# ---------- Einpassen ----------
def passend(volk, ALLE, ohne=('gates', 'walls', 'arms')):
    """Alle Modelle auf das erlaubte Maß bringen (höchstens 1,38-mal so hoch wie das alte, höchstens 0,2 darüber hinaus): letzte Feinheit nach dem Bauen, meldet starke Eingriffe"""
    from stilbau import altmass
    A = altmass(volk)
    def huelle(n, b):
        def bau(k):
            b(k); a = A.get(n)
            if not a or any(q in n for q in ohne): return
            P = [p for v, *_ in k.L.values() for p in v]; lo, hi = [min(p[i] for p in P) for i in range(3)], [max(p[i] for p in P) for i in range(3)]; y0 = .25 if 'harbor' in n else 0; f = min(1, (a[1][1] * 1.38 - y0) / (hi[1] - y0)) if a[1][1] > .5 else 1
            g = [1, f, 1] if 'harbor' in n else [min(1, (a[1][i] + .2) / hi[i], (a[0][i] - .2) / lo[i]) if i != 1 else f for i in range(3)]; S = lambda p: [(p[0]) * g[0], (p[1] if p[1] < y0 else y0 + (p[1] - y0) * g[1]), p[2] * g[2], *p[3:]]
            if min(g) > .999: return
            min(g) < .84 and print('STAUCHT stark', n, [round(x, 2) for x in g], flush=True)
            for v, *_ in k.L.values(): v[:] = [tuple(S(p)) for p in v]
            for L in (k.smoke, k.fire, k.spots): L[:] = [S(p) for p in L]
            k.anker[:] = [(q[0], tuple(S(q[1])) if len(q[1]) == 3 else q[1], *q[2:-1], [tuple(S(r)) for r in q[-1]] if q[0] == 'leiste' else [[tuple(S(r)) for r in L] for L in q[-1]] if q[0] == 'rohr' else q[-1]) for q in k.anker]
        return bau
    return {n: huelle(n, b) for n, b in ALLE.items()}
# ---------- Wagen und Mannschaft (übernommen aus stilextra_antike.py, damit sich die Gruppen nicht in die Quere kommen) ----------
def verschmelzen(k, z, m=0, n0={}, weg=0):
    """Punkte jedes Stücks ab Nummer m auf ein Raster der Weite z zusammenziehen; dünne Stücke, geschützte Zeichen und Beine bleiben. weg = kleinere Stücke ganz weglassen"""
    neu, k.stuecke[m:] = k.stuecke[m:], []
    for cur in {s[0] for s in neu}:
        v, f, col, mat = k.L[cur]; v0, f0 = n0.get(cur, (0, 0)); D = 2 if cur.startswith(('leg', 'wheel')) else 0; NV, NF, NC, NM, G, W = [], [], [], [], {}, {}
        for c, a, n, gr, d, fest in neu:
            if c != cur or not n: continue
            U = sorted({i for g in f[a:a + n] for i in g}); e = sorted(max(v[i][j] for i in U) - min(v[i][j] for i in U) for j in range(3)); duenn = D or e[1] < z * 1.3 or fest and z < .04 or fest == 2; b = len(NF); seen = set()
            if e[2] < weg and not D and not (fest and z < .04 or fest == 2): continue
            for i in U:
                key = ('einzeln', i) if duenn else tuple(round(x / z) for x in v[i])
                if key not in G: G[key] = [len(G), [0, 0, 0], 0]
                g = G[key]; W[i] = g[0]; g[1] = [x + y for x, y in zip(g[1], v[i])]; g[2] += 1
            for g, cc, mm in zip(f[a:a + n], col[a:a + n], mat[a:a + n]):
                q_ = [W[i] for i in g]; q_ = [x for i, x in enumerate(q_) if x != q_[i - 1]]
                if len(set(q_)) < 3 or len(set(q_)) < len(q_): continue
                j = q_.index(min(q_)); t = tuple(q_[j:] + q_[:j])
                if t in seen: continue
                seen.add(t); NF.append([v0 + x for x in q_]); NC.append(cc); NM.append(mm)
            k.stuecke.append((cur, f0 + b, len(NF) - b, gr, sum(len(x) - 2 for x in NF[b:]), fest))
        v[v0:] = [tuple(x / g[2] for x in g[1]) for g in G.values()]; f[f0:], col[f0:], mat[f0:] = NF, NC, NM
@contextlib.contextmanager
def grob(k, nah=0, fern=.045, fein=None):
    """with grob(k, .03, .05): … – Mannschaft, zweites Pferd und anderes, was nur mitfährt: Punkte im Abstand der Zelle verschmelzen (0 = gar nicht). Dünne Stücke (Lanzen, Riemen) und Beine bleiben, wie sie sind. fein=False baut auch nah in der einfachen Fassung"""
    from stil import FEIN
    alt = FEIN[0]; z = nah if alt else fern; n0 = {c: (len(x[0]), len(x[1])) for c, x in k.L.items()}; m = len(vars(k).setdefault('stuecke', []))
    if fein is False: FEIN[0] = False
    vor = getattr(k, '_grob', 0); k._grob = vor or (2 if alt else 1)
    try: yield k
    finally: FEIN[0] = alt; k._grob = vor
    z and verschmelzen(k, z, m, n0, 0 if alt else .075)
def leute(k, p, ry, koerper, haltung, r=None, l=None, s=.9, hoch=.22, lebend='', **kw):
    """Feste Figur ohne bewegliche Teile (Turm, Wagenkasten): koerper(k) zeichnet Rumpf und Kopf, r und l die Hände. lebend='RL', 'R' oder 'L': dieser Arm wird der bewegliche Teil armR/armL des Modells, er holt beim Angriff aus"""
    import stilkit as K
    P0 = (p[0], p[1] - hoch * s, p[2]); A = list(zip('RL', (1, -1), K.HALTUNG[haltung], (r, l)))
    with grob(k, 0, .05, False), k.at(P0, ry, s):
        koerper(k)
        for n, q_, (E, H), f in A:
            if n in lebend: continue
            with k.at((q_ * K.SX, K.SHO, 0)): h = K.arm(k, q_, E, H, **kw); f and f(k, h)
    for n, q_, (E, H), f in A:
        if n not in lebend: continue
        with grob(k, 0, .05, False), k.part('arm' + n, (P0[0] + q_ * K.SX * s * math.cos(ry), P0[1] + K.SHO * s, P0[2] - q_ * K.SX * s * math.sin(ry))), k.at((0, 0, 0), ry, s):
            if k._grob == 1: k._grob = 0      # fern: der bewegliche Arm behält Unterarm und Waffe (fern_fest)
            h = K.arm(k, q_, E, H, **kw); f and f(k, h)
def ohren_fest(k):
    """Nach elefant(k, …): die Ohren (dort armR/armL) an den Kopf hängen, damit armR/armL für die Mannschaft frei sind (Drehpunkte wie beim alten Modell)"""
    v, f, c, m = k.L['head']; h = k.parts['head']['p']
    for n in ('armR', 'armL'):
        V, F, C, MM = k.L.pop(n); p = k.parts.pop(n)['p']; b, fb = len(v), len(f); v += [tuple(a + x - y for a, x, y in zip(q_, p, h)) for q_ in V]; f += [[i + b for i in g] for g in F]; c += C; m += MM
        if hasattr(k, 'stuecke'): k.stuecke = [('head', s_[1] + fb, *s_[2:]) if s_[0] == n else s_ for s_ in k.stuecke]
def festbeine(k, c, schuh=0x4a2f1e):
    """Unbewegte Beine für Leute auf dem Wagen"""
    import stilkit as K
    for s in (1, -1): K.rohr(k, c, [(s * .056, .3, 0, .054, .058), (s * .058, .15, .006, .05, .052), (s * .058, .05, 0, .036, .04)], 9, 1, K.mt(c)); K.rohr(k, schuh, [(s * .058, .03, -.04, .03, .03), (s * .06, .025, .03, .038, .028), (s * .06, .018, .09, .02, .014)], 7, 1, up=(0, 1, 0))
def wagenrad(k, i, p, r=.25, n=6, c=0x8a5a34, reif=None, w=.05, nabe=None):
    """Speichenrad mit Eisenreif als Teil wheel<i>, Achse x"""
    import stilkit as K; reif = reif or 0x6f7888; nabe = nabe or K.M_BRONZE; m = 16 if K.FEIN[0] else 9; s = 1 if p[0] > 0 else -1
    with k.part(f'wheel{i}', p):
        ring = lambda q, x: [(x, math.sin(a / m * TAU) * q, math.cos(a / m * TAU) * q) for a in range(m)]; V = ring(r * .8, w / 2) + ring(r * .94, w / 2) + ring(r * .94, -w / 2) + ring(r * .8, -w / 2); F = [(j * m + a, j * m + (a + 1) % m, (j + 1) % 4 * m + (a + 1) % m, (j + 1) % 4 * m + a) for j in range(4) for a in range(m)]; K.faces(k, V, F, [rgb(tint(c, 1.05 if (a // 2) % 2 else .92)) for j in range(4) for a in range(m)])
        V = ring(r * .94, w * .6) + ring(r, w * .6) + ring(r, -w * .6) + ring(r * .94, -w * .6); K.FEIN[0] and K.faces(k, V, F, [rgb(tint(reif, 1.1 if j == 1 else .95)) for j in range(4) for a in range(m)]); [k.beam(tint(c, 1.1), (0, 0, 0) if K.FEIN[0] or n % 2 else (0, -math.sin(a) * r * .86, -math.cos(a) * r * .86), (0, math.sin(a) * r * .86, math.cos(a) * r * .86), .034, .03, 0) for a in [j / n * TAU for j in range(n if K.FEIN[0] or n % 2 else n // 2)]]; K.dreh(k, [nabe, nabe, tint(nabe, 1.2)], [(r * .19, -.03), (r * .19, .035), (r * .1, .06), (0, .065)], 9, r=(0, 0, -s * PI / 2))
def gespann(k, L, z, zier=None, deichsel=None, c=0x8a5a34):
    """Zwei Pferde nebeneinander, L = ((x, Fell, Mähne), …), Schulter bei z. Jedes Teil leg0…3 enthält dasselbe Bein beider Pferde; zier(k, x) zieht jedes Pferd an"""
    import stilkit as K; echt = k.part; XM = max(abs(l[0]) for l in L)
    for x, fell, maehne in L:
        @contextlib.contextmanager
        def teil(name, p, *a, **kw):
            fein = K.FEIN[0]; K.FEIN[0] = fein and not (x < 0 and name.startswith('leg'))      # Beine des zweiten Pferdes in der einfachen Fassung
            with echt(name, (XM - x + p[0], p[1], p[2])), k.at((x - XM, 0, 0)): yield k
            K.FEIN[0] = fein
        with k.at((x, 0, z)):
            k.part = teil if k else None
            try: K.pferd(k, fell, maehne)
            finally: k.part = echt
            zier and zier(k, x)
    if deichsel: z0, y0 = deichsel; X = max(abs(l[0]) for l in L); k.beam(c, (0, y0, z0), (0, .58, z + .16), .05, .05, 0); k.beam(c, (-X - .1, .6, z + .14), (X + .1, .6, z + .14), .05, .05, 0); [K.kugel(k, K.M_BRONZE, (s * (X + .11), .6, z + .14), .03, 7) for s in (1, -1)]
# ---------- Kamel, Wasserachsen (Perser, Berber) ----------
def kamel_s(k, p, ry=0, c=0xd9b076, s=1., deck=True, liegt=False):
    """Stehendes oder ruhendes Dromedar mit Satteldecke in Spielerfarbe"""
    d = tint(c, .8); y = -.34 if liegt else 0
    with k.at((p[0], p[1], p[2]), ry, s):
        rohr(k, c, [(0, .62 + y, -.36, .08, .1), (0, .66 + y, -.24, .14, .16), (0, .74 + y, -.05, .15, .2), (0, .66 + y, .16, .14, .16), (0, .58 + y, .32, .07, .1)], 8, 1, up=(0, 1, 0)); rohr(k, c, [(0, .6 + y, .26, .07, .08), (0, .6 + y, .42, .055, .06), (0, .8 + y, .54, .05, .05), (0, 1.0 + y, .56, .05, .055)], 6, 1, up=(0, 0, 1)); rohr(k, c, [(0, 1.04 + y, .5, .05, .055), (0, 1.03 + y, .62, .055, .06), (0, 1.0 + y, .7, .052, .046)], 6, 1, up=(0, 1, 0)); [k.beam(d, (e * .03, 1.06 + y, .52), (e * .05, 1.13 + y, .5), .03, .02, 0) for e in (1, -1)]; kugel(k, c, (0, .9 + y, -.06), (.09, .12, .13), 7)
        if liegt: [k.beam(d, (e * .12, .06, z), (e * .14, .06, z + .24), .1, .1, 0) for e in (1, -1) for z in (-.28, .12)]
        else: [(k.beam(d, (e * .09, .56, z), (e * .09, .02, z + .01), .065, .07, 0), k.box(d, (e * .09, 0, z + .02), (.09, .05, .12), b=0)) for e in (1, -1) for z in (-.24, .2)]
        k.beam(d, (0, .66 + y, -.38), (0, .4 + y, -.44), .03, .03, 0)
        if deck: rohr(k, T, [(0, .735 + y, -.2, .158, .17), (0, .8 + y, -.05, .165, .19), (0, .74 + y, .1, .158, .17)], 8, 1, 't', up=(0, 1, 0), ends=(False, False)); k.box(WEISS, (0, .7 + y, -.21), (.3, .12, .02), b=0)
