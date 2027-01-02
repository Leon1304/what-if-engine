"""Zusatzteile für die Völker des Nordwestens (Nordmänner 14, Angelsachsen 58, Schotten 25, Engländer 29, Franzosen 28, Schweizer 27). Setzt auf stilbaukit.py auf, ändert dort nichts.
Zeichen (k, r)   z_rabe z_knoten z_lilie z_loewe z_andreas z_distel z_rose z_georg z_schweiz z_eber z_drache z_wirbel
Tuch             tuchgitter karo borte lilien flammen · haengetuch(k, p, w, h, muster) · bahn_auf(k, S, x, b, muster) Stoffbahn über ein Dach · segel(k, p, w, d)
Dach und Haus    halle_ (gebogenes Hallendach fast bis zum Boden) · satteldach_ (wie dach, mit Stoffbahnen) · staffeln (Treppengiebel) · rundturm · eckturm · lukarne · schlotgruppe
Zier             drache giebeldrachen runenstein schildkranz glocke_ holzstapel_ steine_ blumen_ leiter_ bogenstein
Höfe             exerzierhof schuetzenhof koppelhof werkhof holzhof lagerhof hafenhof bruchhof standplatz · tor_holz tor_kern"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilbaukit import *
WEISS, CREME = 0xf6efdd, 0xf1e6cc
# ---------- Flächen ----------
def _teile(k, P, r, c, z=.03, m='v'):
    """Vieleck mit Einbuchtungen, in Dreiecke zerlegt"""
    P = [(x * r, y * r) for x, y in P]; a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])); P = P if a > 0 else P[::-1]; I = list(range(len(P))); F = []; kr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    while len(I) > 3:
        for j in range(len(I)):
            u, v, w = I[j - 1], I[j], I[(j + 1) % len(I)]
            if kr(P[u], P[v], P[w]) > 0 and not any(kr(P[u], P[v], P[q]) >= 0 and kr(P[v], P[w], P[q]) >= 0 and kr(P[w], P[u], P[q]) >= 0 for q in I if q not in (u, v, w)): F.append((u, v, w)); I.pop(j); break
        else: break
    F.append(tuple(I)); faces(k, [(x, y, z) for x, y in P], F, [rgb(c)] * len(F), m)
def _kreis(x, y, r, n=8): return [(x + math.cos(i / n * TAU) * r, y + math.sin(i / n * TAU) * r) for i in range(n)]
def _balken(a, b, w): dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); u, v = -dy / L * w / 2, dx / L * w / 2; return [(a[0] + u, a[1] + v), (a[0] - u, a[1] - v), (b[0] - u, b[1] - v), (b[0] + u, b[1] + v)]
RABE = [(-1, .1), (-.62, .34), (-.3, .3), (-.12, .1), (.2, .8), (.52, .98), (.5, .55), (.72, .5), (.6, .12), (1, -.3), (.55, -.34), (.1, -.42), (-.3, -.22), (-.5, .04)]
LOEWE = [(-.55, .3), (-.8, .48), (-.78, .74), (-.56, .74), (-.5, .98), (-.84, 1.02), (-1.06, .74), (-1.02, .3), (-.78, .02), (-.8, -.3), (-1.0, -.86), (-.66, -.9), (-.5, -.42), (-.42, -.9), (-.12, -.9), (-.2, -.3), (.16, -.28), (.1, -.9), (.44, -.9), (.5, -.3), (.84, -.52), (1.0, -.34), (.78, -.04), (1.08, .2), (1.02, .44), (.84, .62), (.7, .94), (.46, .78), (.2, .88), (.12, .56), (-.1, .34)]      # schreitender Löwe, Pranke gehoben, Schweif über dem Rücken
EBER = [(-.85, .1), (-.62, .42), (-.2, .62), (.25, .5), (.6, .22), (.98, .02), (.9, -.16), (.5, -.2), (.42, -.62), (.26, -.62), (.22, -.25), (-.38, -.25), (-.46, -.62), (-.62, -.62), (-.66, -.1)]
DRACHE = [(1, .55), (.78, .78), (.5, .68), (.42, .4), (.1, .2), (-.1, .85), (-.5, .7), (-.42, .2), (-.9, -.1), (-1, -.55), (-.75, -.3), (-.3, -.3), (-.25, -.8), (-.05, -.8), (0, -.3), (.4, -.25), (.68, .2), (.68, .5)]
def z_rabe(k, r, c=GOLD): _teile(k, RABE, r, c)
_ro = lambda r, n=4, a=0.: [((lambda w: (math.sin(w) * r * (.66 + .34 * abs(math.cos((w - a) * 2.5))), math.cos(w) * r * (.66 + .34 * abs(math.cos((w - a) * 2.5)))))(-i / (5 * n) * TAU)) for i in range(5 * n)]
ROSEN = [(_ro(1., 4), 0xf3ede0), (_ro(.62, 4, PI / 5), 0xc23a30), (_ro(.27, 1), GOLD)]      # Tudorrose: weiß außen, rot innen, goldene Mitte (liest sich auf jeder Spielerfarbe)
def z_tudor(k, r, c=None): [_teile(k, P, r, f, .03 + i * .008) for i, (P, f) in enumerate(ROSEN)]
def z_loewe(k, r, c=GOLD): _teile(k, LOEWE, r, c)
def z_eber(k, r, c=GOLD): _teile(k, EBER, r, c)
def z_drache(k, r, c=GOLD): _teile(k, DRACHE, r, c)
def z_knoten(k, r, c=GOLD): [_teile(k, _balken(a, b, .26), r, tint(c, t), z) for a, b, t, z in (((-.8, -.5), (.8, .5), 1, .03), ((-.8, .5), (.8, -.5), .86, .034), ((-.5, .8), (-.5, -.8), 1.05, .038), ((.5, .8), (.5, -.8), .94, .042))]
def z_wirbel(k, r, c=WEISS):
    for i in range(4):
        a = i * PI / 2; _teile(k, [(math.cos(a + t) * q, math.sin(a + t) * q) for q, t in ((.1, 0), (.55, .1), (1, .55), (.95, .95), (.5, .55), (.1, .9))], r, c)
def z_lilie(k, r, c=GOLD):
    _teile(k, [(0, 1.05), (.26, .6), (.2, .15), (.12, -.2), (.16, -.9), (0, -1.05), (-.16, -.9), (-.12, -.2), (-.2, .15), (-.26, .6)], r, c); [_teile(k, [(e * .14, -.15), (e * .22, .1), (e * .42, .46), (e * .72, .5), (e * .9, .22), (e * .74, -.02), (e * .62, .2), (e * .5, .16), (e * .34, -.15), (e * .42, -.62), (e * .2, -.5)], r, tint(c, .94), .031) for e in (1, -1)]; _teile(k, _balken((-.48, -.22), (.48, -.22), .17), r, tint(c, 1.12), .036)
def z_andreas(k, r, c=WEISS): [_teile(k, _balken((-.85 * e, -.85), (.85 * e, .85), .36), r, c, .03 + .002 * (e > 0)) for e in (1, -1)]
def z_georg(k, r, c=0xc23a30): _teile(k, _kreis(0, 0, 1.25, 12), r, WEISS, .02); [_teile(k, _balken(a, b, .42), r, c, z) for a, b, z in (((-1.15, 0), (1.15, 0), .028), ((0, -1.15), (0, 1.15), .031))]
def z_schweiz(k, r, c=WEISS): [_teile(k, _balken(a, b, .46), r, c, z) for a, b, z in (((-.9, 0), (.9, 0), .028), ((0, -.9), (0, .9), .031))]
def z_distel(k, r, c=GOLD): _teile(k, _balken((0, -1), (0, -.1), .14), r, 0x6f9440); [_teile(k, [(0, -.75), (e * .7, -.5), (e * .85, -.05), (e * .4, -.35)], r, 0x7fa54a, .031) for e in (1, -1)]; _teile(k, _kreis(0, .1, .42), r, c, .034); _teile(k, [(-.3, .3), (-.62, .98), (-.28, .74), (0, 1.08), (.28, .74), (.62, .98), (.3, .3)], r, 0xc06ad0, .038)
def z_rose(k, r, c=0xc23a30): [_teile(k, _kreis(math.sin(i / 5 * TAU) * .55, math.cos(i / 5 * TAU) * .55, .46, 7), r, c, .024 + i * .001) for i in range(5)]; [_teile(k, _kreis(math.sin(i / 5 * TAU) * .28, math.cos(i / 5 * TAU) * .28, .27, 6), r, WEISS, .034 + i * .001) for i in range(5)]; _teile(k, _kreis(0, 0, .18, 6), r, GOLD, .044)
# ---------- Tuch: Muster sind Funktionen (u, v) → (Farbe, Netz), u quer, v der Länge nach, beide 0 … 1 ----------
def tuchgitter(k, P, U, V, farbe, hinten=True, ab=.008):
    """Tuch aus Feldern: P(u, v) → Punkt, U und V = Kanten der Felder"""
    for m in ('t', 'v'):
        Q, F, C = [], [], []
        for v0, v1 in zip(V, V[1:]):
            for u0, u1 in zip(U, U[1:]):
                c, mm = farbe((u0 + u1) / 2, (v0 + v1) / 2)
                if mm == m: o = len(Q); Q += [P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)]; F.append((o, o + 3, o + 2, o + 1)); C.append(c if isinstance(c, tuple) else rgb(c))
        if Q: faces(k, Q, F, C, m)
    if hinten: Q = [P(u, v) for v in (V[0], V[len(V) // 2], V[-1]) for u in (0, 1)]; n = (Vector(Q[2]) - Vector(Q[0])).cross(Vector(Q[1]) - Vector(Q[0])).normalized() * ab; faces(k, [(Vector(q) - n)[:] for q in Q], [(0, 1, 3, 2), (2, 3, 5, 4)], [tint(T, .55)] * 2, 't')
def _kanten(n, s=.16): return [0] + [x for i in range(n) for x in ((i + .5 - s) / n, (i + .5 + s) / n)] + [1]
def karo(nu=2, nv=3, hell=0xf3ead2):
    """Tartan in Spielerfarbe: dunkle Felder, wo sich die Streifen kreuzen, dazu feine helle Fäden. Gibt (U, V, Farbe) zurück"""
    U, V = _kanten(nu, .2), _kanten(nv, .2)
    def f(u, v):
        a, b = abs((u * nu) % 1 - .5) < .2, abs((v * nv) % 1 - .5) < .2; return (tint(T, .42 if a and b else .66), 't') if a or b else (tint(T, 1.06), 't')
    return U, V, f, [(i + .5) / nu for i in range(nu)], [(i + .5) / nv for i in range(nv)], hell
def borte(n=5, c=WEISS, c2=GOLD, rand=.13):
    """Gewebte Bahn: Spielerfarbe, an beiden Seiten eine gewürfelte Borte"""
    U, V = [0, rand * .35, rand, .5, 1 - rand, 1 - rand * .35, 1], [i / (2 * n) for i in range(2 * n + 1)]
    def f(u, v):
        e = min(u, 1 - u); j = int(v * 2 * n); return (c2, 'v') if e < rand * .35 else ((c if j % 2 else ROT), 'v') if e < rand else (tint(T, 1.02 if j % 2 else .94), 't')
    return U, V, f, [], [], None
def streifen(n=5, c=CREME, quer=False):
    U = [0, 1] if quer else [i / n for i in range(n + 1)]; V = [i / n for i in range(n + 1)] if quer else [0, .25, .5, .75, 1]
    def f(u, v): i = int((v if quer else u) * n); return (c, 'v') if i % 2 else (tint(T, 1.0), 't')
    return U, V, f, [], [], None
def rautentuch(nu=2, nv=4, c=WEISS):
    return [0, .08, .92, 1], [i / (nv * 2) for i in range(nv * 2 + 1)], lambda u, v: (GOLD, 'v') if min(u, 1 - u) < .08 else (tint(T, 1.02 if int(v * nv * 2) % 2 else .92), 't'), [], [], None
def _faeden(k, P, M, hinten=False):
    """Feine helle Fäden des Tartans als schmale Streifen knapp über dem Tuch"""
    U, V, f, fu, fv, h = M
    if h is None: return
    n = 6
    def streif(A, B): o = []; [o.extend((a, b)) for a, b in zip(A, B)]; faces(k, o, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(len(A) - 1)], [rgb(h)] * (len(A) - 1))
    e = .004; nrm = lambda u, v: (Vector(P(u, min(1, v + e))) - Vector(P(u, max(0, v - e)))).cross(Vector(P(min(1, u + e), v)) - Vector(P(max(0, u - e), v))).normalized() * .01; R = lambda u, v: (Vector(P(u, v)) + nrm(u, v))[:]; lu = (Vector(P(1, .5)) - Vector(P(0, .5))).length; lv = (Vector(P(.5, 1)) - Vector(P(.5, .5))).length * 2
    for u in fu: w = .011 / max(lu, .05); streif([R(u - w, i / n) for i in range(n + 1)], [R(u + w, i / n) for i in range(n + 1)])
    for v in fv: w = .011 / max(lv, .05); streif([R(i / 2, v + w) for i in range(3)], [R(i / 2, v - w) for i in range(3)])
def haengetuch(k, p, w=.5, h=1., ry=0, M=None, zeichen=None, zr=.3, stange=EICHE2, hinten=False, spitz=False, c2=GOLD):
    """Gemustertes Banner an einer Querstange vor der Wand"""
    M = M or borte(); z = lambda u, v: .07 + .018 * math.sin(u * 9) * v
    with k.at(p, ry):
        k.rod(stange, (-w / 2 - .09, 0, .06), (w / 2 + .09, 0, .06), .028, 5); [knauf(k, c2, (s * (w / 2 + .1), 0, .06), .045) for s in (1, -1)]; P = lambda u, v: ((u - .5) * w, -h * v - (.14 * w * (1 - abs(u - .5) * 2) * v if spitz else 0), z(u, v)); tuchgitter(k, P, M[0], M[1], M[2], hinten); _faeden(k, P, M)
        if zeichen:
            with k.at((0, -h * .42, .075)): zeichen(k, w * zr)
def bahn_auf(k, S, x, b, M, f1=1.03, hoch=.1, first=.1, n=0):
    """Stoffbahn quer über den First: S(x, f) → Punkt der Dachfläche (f 0 First … 1 Traufe, Seite +z), b = Breite"""
    def P(u, v): f = abs(v - .5) * 2 * f1; q = S(x + (u - .5) * b, min(1, f)); s = 1 if v >= .5 else -1; return (q[0] if s > 0 else q[0], q[1] + hoch + first * max(0, 1 - f * 5) - .25 * max(0, f - 1), s * (q[2] + .02 + (hoch - .1) * .6 + .4 * max(0, f - 1)))
    V = sorted(set([0, .5, 1] + [i / n for i in range(n and n + 1)] + list(M[1]))); tuchgitter(k, P, M[0], V, M[2], False); _faeden(k, P, M)
def satteldach_(k, p, w, d, h, ry=0, over=.28, seite=.2, deck=D_HOLZ, kurve=1.2, sag=0., bahnen=(), **kw):
    """Wie dach(…), dazu Stoffbahnen [(x, Breite, Muster)] über den First. Gibt die Firsthöhe zurück"""
    f = dach(k, p, w, d, h, ry, over, seite, deck=deck, kurve=kurve, sag=sag, **kw); Z = d / 2 + over; L = w + 2 * seite; H = lambda q: h * max(0, 1 - min(q, 1)) ** kurve; base = H((d / 2) / Z)
    with k.at(p, ry): [bahn_auf(k, lambda x, q: (x, H(q) - base + sag * (2 * x / L) ** 2 * (1 - q * .7), q * Z), x, b, M, 1.03, .2 if deck.art != 'schindel' else .1, .1, 8 if sag or kurve > 1.15 else 0) for x, b, M in bahnen]
    return f
def segel(k, p, w=1.4, d=1., h=.3, ry=0, M=None, seite=0, stangen=True, holz=EICHE2):
    """Schlepptuch von der Wand (p = Mitte der hohen Hinterkante) auf zwei Stangen nach vorn"""
    M = M or streifen()
    with k.at(p, ry): P = lambda u, v: ((u - .5) * w, -h * v - .09 * math.sin(v * PI) * (1 - .3 * abs(u - .5)), d * v); tuchgitter(k, P, M[0], M[1], M[2], True, .012); _faeden(k, P, M); k.rod(holz, (-w / 2 - .05, .01, .01), (w / 2 + .05, .01, .01), .03, 5); stangen and ([k.rod(holz, (e * w / 2, -p[1], d - .03), (e * w / 2, -h + .1, d - .03), .035, 5) for e in (1, -1)], k.rod(holz, (-w / 2 - .05, -h - .005, d - .02), (w / 2 + .05, -h - .005, d - .02), .026, 5))
# ---------- Dächer und Häuser ----------
def halle_(k, p, w, d, h=1.6, ry=0, wandh=.55, deck=D_GRAS, bauch=.16, schwung=.3, kurve=1.15, over=.3, seite=.18, wand=(0x8a5f38, 0x7a5230, 0x9a6e42), rc=EICHE, first=EICHE2, giebel='bretter', kopf=None, kreuz=.35, bahnen=(), streben=0, sockel_=None, rinne=True):
    """Hallendach fast bis zum Boden: bauchiger Grundriss (bauch), First schwingt an den Enden hoch (schwung). kopf(k, e, s) setzt Zier auf die Enden der gekreuzten Giebelbretter (Ursprung = Spitze).
    giebel = 'bretter' oder Putzfarbe, streben = Zahl schräger Außenstützen je Seite. Gibt (Firsthöhe Mitte, Firsthöhe Ende, Giebelfläche x) zurück"""
    with k.at(p, ry):
        Z = lambda x: (d / 2 + over) * (1 - bauch * (2 * x / w) ** 2); L = w + 2 * seite; fw = d / 2 / (d / 2 + over); Y = lambda x, f: wandh + h * (max(0., 1 - f) ** kurve - (1 - fw) ** kurve) + schwung * (2 * x / L) ** 2 * (1 - f); S = lambda x, f: (x, Y(x, f), f * Z(x))
        for s in (0, PI):
            with k.at((0, 0, 0), s):
                decken(k, S, lambda f: L / 2, deck, unten=True); n = max(4, round(w / .3)); sockel_ and rel(k, sockel_, (0, -.02, Z(0) * fw - .02), w * .96, .18, .09)
                for i in range(n): x = (-.5 + (i + .5) / n) * w; rel(k, k.pick(wand), (x, 0, Z(x) * fw - .03), w / n * .95, wandh + .04, .06)
                for i in range(streben): x = (-.5 + (i + .5) / streben) * w * .94; z = Z(x); k.beam(rc, (x, -.02, z + .3), (x, wandh - .06 + .0, z * fw + .02), .1, .1, 0)
        for e in (1, -1):
            x = e * w / 2; z = Z(x) * fw; n = 6; O = [(-z, 0), (z, 0)] + [(z * (1 - i / n), Y(x, fw * (1 - i / n)) - .03) for i in range(n + 1)] + [(-z * i / n, Y(x, fw * i / n) - .03) for i in range(1, n + 1)]; V = [(x, y, a) for a, y in O]; I = tuple(range(len(V))); faces(k, V, [tuple(reversed(I)) if e > 0 else I], [rgb(tint(wand[0], .8) if giebel == 'bretter' else giebel)])
            if giebel == 'bretter': m = max(5, round(2 * z / .24)); [leiste(k, k.pick(wand), (x, 0, a), (x, Y(x, fw * min(1, (abs(a) + z / m) / z)) - .04, a), 2 * z / m * .95, .045, (e, 0, 0)) for a in [-z + 2 * z * (i + .5) / m for i in range(m)]]
            else: N = (e, 0, 0); t = Y(x, 0); leiste(k, rc, (x, wandh, -z), (x, wandh, z), .13, .06, N); leiste(k, rc, (x, .05, 0), (x, t - .12, 0), .12, .05, N); [leiste(k, rc, (x, .05, s * z * .97), (x, wandh, s * z * .97), .14, .06, N) for s in (1, -1)]; [leiste(k, rc, (x, .05, s * z * .5), (x, Y(x, fw * .52) - .06, s * z * .5), .1, .05, N) for s in (1, -1)]
            xe = e * (L / 2 + .02); m = 4
            for s in (1, -1):
                Q = [(xe, Y(xe, i / m) + .03, s * i / m * Z(xe)) for i in range(m + 1)]; [k.beam(tint(rc, k.R(.95, 1.1)), a, b, .09, .17, 0) for a, b in zip(Q, Q[1:])]
                if kreuz: a, b = Vector(Q[0]), Vector(Q[1]); r = (a - b).normalized(); t = a + r * kreuz; k.beam(rc, a[:], t[:], .09, .15, 0); kopf and _kopf(k, t, e, -s, kopf)
        P = [(x, Y(x, 0) + .05, 0) for x in [L * (i / 6 - .5) * 1.02 for i in range(7)]]
        if first == 'stroh': firstkappe(k, tint(deck.c[0], .86), P, .13); [k.beam(EICHE2, (x, Y(x, .0) + .0, s * .22), (x + .1, Y(x, 0) + .17, -s * .03), .04, .04, 0) for x in [L * (i / 8 - .5) * .9 for i in range(9)] for s in (1, -1)]
        elif first is not None: firstkappe(k, first, P, .1)
        [bahn_auf(k, S, x, b, M, 1.05, .2 if deck.art != 'schindel' else .1, .08, 8) for x, b, M in bahnen]
    return p[1] + Y(0, 0), p[1] + Y(L / 2, 0), w / 2
def _kopf(k, t, e, s, kopf):
    with k.at(t[:], 0 if s > 0 else PI): kopf(k)
def drache(k, p=(0, 0, 0), s=.5, ry=0, c=0x7a4a28, c2=GOLD, zunge=True):
    """Geschnitzter Drachenkopf am Steven oder Giebel: geschwungener Hals, Schnauze nach +z, Mähne aus Zacken"""
    with k.at(p, ry, s):
        rohr(k, c, [(0, -.1, -.04, .11, .15), (0, .16, .1, .1, .14), (0, .4, .1, .095, .13), (0, .58, .12, .12, .15), (0, .62, .3, .1, .11), (0, .6, .5, .07, .07)], 6, 1, up=(0, 0, 1)); k.beam(tint(c, .85), (0, .5, .24), (0, .42, .46), .1, .05, 0); [knauf(k, c2, (e * .1, .68, .2), .045) for e in (1, -1)]; [k.beam(tint(c, 1.15), (e * .07, .68, .1), (e * .1, .82, -.08), .05, .05, 0) for e in (1, -1)]
        [k.add([(0, y + .1, z - .02), (0, y - .08, z), (0, y + .05, z - .2)], [(0, 1, 2), (2, 1, 0)], c2) for y, z in ((.58, .0), (.38, -.02), (.18, -.02))]; zunge and k.beam(ROT, (0, .5, .44), (0, .46, .62), .03, .02, 0)
def runenstein(k, p, h=.9, ry=0, c=0x9a9ca0, c2=0xb8402f):
    """Aufrechter Stein mit rotem Schlangenband"""
    with k.at(p, ry):
        O = [(-.24, 0), (.25, 0), (.27, .5), (.2, .86), (.02, 1.), (-.2, .88), (-.28, .5)]; V = [(x * h, y * h, z) for z in (.09 * h, -.09 * h) for x, y in O]; n = len(O); koerper(k, V, [tuple(range(n)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], [c, tint(c, .8)] + [tint(c, 1.12 if i in (2, 3, 4) else .9) for i in range(n)])
        L = [(-.15, .1), (-.19, .5), (-.12, .78), (.02, .87), (.13, .76), (.17, .5), (.12, .3), (-.02, .24), (-.05, .4), (.04, .52)]; [leiste(k, c2, (a[0] * h, a[1] * h, .09 * h), (b[0] * h, b[1] * h, .09 * h), .055 * h, .015) for a, b in zip(L, L[1:])]; stein(k, (.3 * h, 0, .1), (.16, .1, .14)); stein(k, (-.32 * h, 0, .05), (.14, .08, .14))
MUSTER_SCHILD = (None, (0xf1e6cc, 4), (ROT, 2), (GOLD, 6))
def rundschild_(k, p, r=.2, ry=0, rx=0., art=0, rand=0x8a8f96):
    """Bemalter Holzschild mit Eisenbuckel; art 0 Spielerfarbe ganz, 1 geviertelt, 2 halb, 3 Strahlen. rx < 0 lehnt nach hinten und ist dann von oben zu sehen"""
    n = 12
    with k.at(p, ry, 1, rx):
        q = MUSTER_SCHILD[art % 4]; A = [(math.sin(i / n * TAU) * r, math.cos(i / n * TAU) * r) for i in range(n)]; zwei = lambda i: q is not None and (i * q[1] // n) % 2
        for m in ('t', 'v'):
            F = [(n, (i + 1) % n, i) for i in range(n) if (m == 'v') == bool(zwei(i))]; F and faces(k, [(x, y, .03) for x, y in A] + [(0, 0, .07)], F, [rgb(q[0]) if m == 'v' else tint(T, 1. if i % 2 else .93) for i in range(len(F))], m)
        dreh(k, [rand, tint(rand, 1.2)], [(r * 1.0, -.01), (r * 1.06, .03), (r * .92, .048)], n, r=(PI / 2, 0, 0)); dreh(k, [STAHL, STAHL2], [(r * .28, .05), (r * .2, .11), (0, .13)], 6, r=(PI / 2, 0, 0))
def staffeln(k, p, w, d, h, ry=0, n=4, c=FELS2, t=.24, kurve=1., enden=(1, -1), deckel=None):
    """Treppengiebel an den Enden eines Satteldachs (Maße wie dach, over klein): abgetreppte Mauer über der Dachfläche"""
    with k.at(p, ry):
        for e in enden:
            for s in (1, -1):
                for i in range(n): z1 = (d / 2 + .06) * (1 - i / n); z0 = (d / 2 + .06) * (1 - (i + 1) / n); y = h * ((i + 1) / n) ** kurve; k.box(tint(c, k.R(.94, 1.06)), (e * w / 2, -.1 if i == 0 else h * (i / n) ** kurve - .22, s * (z0 + z1) / 2), (t, y + (.22 if i == 0 else .34 + h * 0) - (0 if i == 0 else h * (i / n) ** kurve - .0) + (0 if i == 0 else 0), z1 - z0 + .01), b=0); deckel and k.box(deckel, (e * w / 2, (y + .12), s * (z0 + z1) / 2), (t + .07, .05, z1 - z0 + .05), b=0)
def rundturm(k, p, r=.55, h=2., dh=1.2, deck=D_SCHIEFER, c=FELS, c2=(FELS2, FELS3), cr=None, n=14, steine=12, kragen=True, schlitze=(0,), spitze=GOLD, fenster_=(), over=1.24, zu=.04, band=None, grat=None, fuss=True):
    """Runder Turm mit Kegeldach, Kragsteinen unter der Traufe. schlitze = Winkel der Schießscharten, fenster_ = [(Winkel, Höhe)], band = Farbstreifen (Spielerfarbe T erlaubt). Gibt die Spitze zurück"""
    cr = cr or c2[0]
    with k.at(p):
        dreh(k, [tint(c, .86), c, c, tint(c, 1.04)], [(r * 1.1, 0), (r * (1 + zu), .2 if fuss else .02), (r, h * .5), (r * (1 - zu), h)], n); kragen and ([rel(k, cr, (math.sin(a) * r * .96, h - .2, math.cos(a) * r * .96), .13, .17, .14, a) for a in [(i + .5) / 10 * TAU for i in range(10)]], dreh(k, [cr, tint(cr, 1.1)], [(r * 1.16, h - .05), (r * 1.18, h + .1), (r * .9, h + .12)], n))
        for _ in range(steine): a, y = k.R(-1.9, 1.9), k.R(.25, max(.3, h - .45)); rel(k, mix(c, k.pick(c2), k.R(.4, 1)), (math.sin(a) * (r * (1 + zu * (1 - 2 * y / h)) - .01), y, math.cos(a) * (r * (1 + zu * (1 - 2 * y / h)) - .01)), k.R(.18, .28), k.R(.11, .17), .04, a)
        [fenster_schlitz(k, (math.sin(a) * r * .99, h * .55, math.cos(a) * r * .99), .1, .34, a, cr) for a in schlitze]; [fenster_bogen(k, (math.sin(a) * r * .985, y, math.cos(a) * r * .985), .22, .4, a, 'rund', cr) for a, y in fenster_]
        if band is not None: dreh(k, band, [(r * 1.0 + .012, h - .46), (r * (1 - zu) + .016, h - .26)], n, 't' if band == T else 'v')
        if dh: tw = r * over; spitzdach(k, (0, h + .08, 0), tw, dh, n=8, deck=deck, spitze=False, ph=PI / 8, grat=grat); spitze is not None and dreh(k, spitze, [(.07, h + dh - .04), (.1, h + .06 + dh), (.035, h + .16 + dh), (0, h + .42 + dh)], 6)
    return p[1] + h + dh + .1
def eckturm(k, p, r=.26, h=.7, dh=.6, deck=D_SCHIEFER, c=FELS, cr=FELS2, n=10, a=0., spitze=GOLD, grat=None):
    """Auskragendes Ecktürmchen (Pfefferbüchse); p = Mitte der Unterkante der Stube, darunter läuft es spitz an der Ecke aus"""
    with k.at(p): dreh(k, [tint(cr, .8), cr, tint(cr, 1.08), c, c, cr], [(.05, -.42), (r * .55, -.24), (r * .85, -.1), (r, 0), (r, h), (r * 1.1, h + .05)], n); fenster_schlitz(k, (math.sin(a) * r * .97, h * .3, math.cos(a) * r * .97), .08, .22, a, cr); spitzdach(k, (0, h, 0), r * 1.3, dh, n=7, deck=deck, spitze=False, grat=grat); spitze is not None and dreh(k, spitze, [(.04, h + dh - .04), (.06, h + dh + .03), (0, h + dh + .22)], 5)
def lukarne(k, p, w=.5, h=.5, dh=.4, ry=0, wand=CREME, deck=D_SCHIEFER, rc=MARMOR2, zier=GOLD, tief=.8, rund=True):
    """Dachgaube: p = Mitte unten auf der Dachfläche vorn, zeigt nach +z, reicht tief in das Dach"""
    with k.at(p, ry): k.box(wand, (0, -.15, -tief / 2), (w, h + .15, tief), b=0); (fenster_bogen if rund else fenster_gitter)(k, (0, .06, .0), w * .5, h * .74, 0, *(['rund', rc] if rund else [])); dach(k, (0, h, -tief / 2), tief, w, dh, PI / 2, .08, .06, deck=deck.neu(br=.24, la=.24) if deck.art == 'schindel' else deck, kurve=1, sag=0, giebel=wand, fach=False, rand=rc, first=rc); zier is not None and dreh(k, zier, [(.03, h + dh), (.05, h + dh + .05), (0, h + dh + .2)], 5, p=(0, 0, .04))
def schlotgruppe(k, p, n=2, h=1.3, c=BACK, c2=(0xc8694a, BACK2), fuss=.5, band=MARMOR2, abst=.27):
    """Gemauerte Kamingruppe: breiter Fuß, n achteckige Schäfte mit gedrehtem Muster und Krone; Rauch am ersten"""
    with k.at(p):
        w = abst * n + .1; kern(k, c, w, fuss, .36, .6); [rel(k, mix(c, k.pick(c2), k.R(.4, 1)), (k.R(-.3, .3) * w, k.R(.04, max(.06, fuss - .14)), .18), .2, .08, .025, b=.01) for _ in range(4)]; k.box(band, (0, fuss, 0), (w + .08, .07, .44), b=0)
        for i in range(n):
            x = (i - (n - 1) / 2) * abst; dreh(k, [c, tint(c, 1.1), c, band, tint(c, .9), band], [(.115, fuss + .05), (.1, fuss + .12), (.1, h - .14), (.13, h - .1), (.13, h - .03), (.145, h)], 8, p=(x, 0, 0)); [k.beam(tint(c, 1.3), (x + math.sin(a) * .1, fuss + .14 + (h - fuss - .3) * t, math.cos(a) * .1), (x + math.sin(a + 1.6) * .1, fuss + .14 + (h - fuss - .3) * (t + .33), math.cos(a + 1.6) * .1), .025, .025, 0) for t, a in ((0, -.8), (.33, -.8), (.66, -.8))]; flach_oben(k, 0x1c1512, (x, h + .005, 0), .1); i == 0 and k.mark('smoke', (x, h + .02, 0))
def leiter_(k, a, b, w=.24, n=None, c=EICHE2):
    L = math.dist(a, b); n = n or max(2, round(L / .24)); [k.beam(c, (a[0] + e * w / 2, a[1], a[2]), (b[0] + e * w / 2, b[1], b[2]), .05, .05, 0) for e in (1, -1)]; [k.beam(c, *[(a[0] + e * w / 2 + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t) for e in (1, -1)], .035, .035, 0) for t in [(i + .5) / n for i in range(n)]]
def glocke_(k, p, r=.1, c=GOLD): dreh(k, [c, tint(c, 1.1), tint(c, .9)], [(r * 1.05, 0), (r * .8, r * .5), (r * .6, r * 1.3), (0, r * 1.5)], 8, p=p); knauf(k, EISEN, (p[0], p[1] + .01, p[2]), r * .3)
def kuh(k, p, ry=0, c=0xa8703c, fleck=None):
    """Milchkuh mit Glocke"""
    with k.at(p, ry):
        rohr(k, c, [(0, .36, -.3, .07, .09), (0, .38, -.2, .13, .14), (0, .37, .08, .135, .145), (0, .41, .22, .1, .12), (0, .5, .32, .07, .08), (0, .5, .42, .065, .07), (0, .44, .5, .05, .05)], 7, 1, up=(0, 1, 0)); [k.beam(tint(c, .8), (x, 0, z), (x, .32, z), .06, .06, 0) for x in (.08, -.08) for z in (.17, -.2)]; [k.beam(0xf0e6cc, (e * .05, .56, .38), (e * .15, .64, .4), .03, .03, 0) for e in (1, -1)]; k.beam(tint(c, .7), (0, .42, -.3), (0, .14, -.36), .03, .03, 0); dreh(k, T, [(.088, 0), (.088, .05)], 8, 't', p=(0, .41, .29), r=(1.0, 0, 0)); glocke_(k, (0, .22, .31), .06); fleck and [knauf(k, fleck, (e * .1, .42, z), .06) for e, z in ((1, -.1), (-1, .05), (1, .1))]
def steine_(k, P, d=(.2, .15, .18), c=None): [stein(k, p, [q * k.R(.8, 1.2) for q in d], c) for p in P]
def moos(k, P, c=(0x6f9440, 0x84a64c)): [knauf(k, k.pick(c), p, k.R(.05, .09)) for p in P]
# ---------- Höfe: nur Zubehör, das Haus dazu baut jedes Volk selbst ----------
def exerzierhof(k, p=(.4, 1.15), w=2.9, d=1.7, c=SAND, rand=EICHE2, art='speer', gerten=True):
    """Übungsplatz der Kaserne (z .3 … 2)"""
    platz(k, (p[0], 0, p[1]), w, d, c, rand); strohmann(k, (p[0] - .45, 0, p[1] + .12), .2); strohmann(k, (p[0] + .4, 0, p[1] + .25), -.25); scheibe(k, (p[0] + 1.1, 0, p[1] - .35), -.35); waffenstaender(k, (p[0] - .05, 0, p[1] - .62), 0, art); [anker(k, 'laterne', (x, 0, 1.95), 1.1) for x in (-1.75, 2.0)]
def schuetzenhof(k, c=SAND, gras=0xb9b070, holz=EICHE, zaunf=zaun, gewehr=False):
    """Schießbahnen rechts (x −.4 … 2.1), Platz für das Schützenhaus links hinten"""
    platz(k, (0, 0, 0), 4.4, 4.3, gras, n=16); platz(k, (.75, 0, .1), 2.5, 2.9, c); [scheibe(k, (x, 0, -1.25 + .1 * abs(i - 1)), (1 - i) * .12, 1.15) for i, x in enumerate((.05, .9, 1.7))]; [k.box(0xe9dcc0, (x, .02, .25), (.05, .025, 1.7), b=0) for x in (.47, 1.3)]; k.beam(holz, (-.2, .42, 1.25), (1.95, .42, 1.25), .08, .08, 0); [k.beam(holz, (x, 0, 1.25), (x, .46, 1.25), .08, .08, 0) for x in (-.15, .9, 1.9)]; waffenstaender(k, (-1.35, 0, 1.2), 0, 'bogen')
    [(fass(k, (x, 0, 1.55), .8), [k.beam(EICHE2, (x + a, .25, 1.55), (x + a * 1.6, .62, 1.53), .025, .025, 0) for a in (-.06, 0, .06)], [knauf(k, 0xf3ead6, (x + a * 1.6, .62, 1.53), .035) for a in (-.06, 0, .06)]) for x in (.3, 1.5)]; bank(k, (.9, 0, 1.85), .9); [anker(k, 'laterne', (x, 0, 1.0), 1.05) for x in (-.55, 2.05)]
def koppelhof(k, zaunf=zaun, c=0xbfa06a, farben=(0x5a3a24, 0xe6dccb), trog=EICHE2, tier=pferd):
    """Koppel vor dem Stall (z −.3 … 2.1) mit zwei Tieren"""
    platz(k, (0, 0, 0), 4.4, 4.3, c, n=16); [zaunf(k, a, b) for a, b in (((-2.1, 2.1), (-.1, 2.1)), ((1.0, 2.1), (2.1, 2.1)), ((2.12, -.4), (2.12, 2.0)), ((-2.12, -.4), (-2.12, 2.0)))]; tier(k, (-.3, 0, .6), .9, farben[0]); tier(k, (1.0, 0, 1.15), -2.3, farben[1]); k.box(trog, (1.75, 0, .25), (.34, .26, .95), b=.02); flach_oben_r(k, WASSER, .265, .24, .84, (1.75, .25)); heuballen(k, (-.5, 0, 1.75), .3); heuballen(k, (-.1, 0, 1.8), -.1); heuhaufen(k, (-1.55, 0, 1.45), .36); anker(k, 'laterne', (-.9, 0, 1.0), 1.05); anker(k, 'laterne', (1.0, 0, 1.95), 1.05); anker(k, 'kessel', (-1.85, 0, .4), .7)
def boxen_(k, x0, w, h, n=3, farben=(0x8a5a34, 0xe6dccb, 0x5a3a24), z=-1.95, tief=1.2, wand=0x5a3c26, tier=pferd):
    """Stallboxen unter einem Dach: Rückwand, Gatter, Heu, Tiere (Pfosten und Dach baut das Volk)"""
    k.box(wand, (x0, 0, z), (w, h, .12), b=0)
    for i in range(n): x = x0 - w / 2 + w * (i + .5) / n; [rel(k, k.pick([0x9a6a3c, 0x85592f]), (x, .08 + .17 * j, z + tief), w / n - .12, .15, .05) for j in range(3)]; flach_oben_r(k, HALM, .03, w / n - .1, 1.0, (x, z + .6)); i % 2 == 0 and tier(k, (x, 0, z + .7), 0, farben[i % 3]); i % 2 and heuballen(k, (x, 0, z + .65), .2)
def werkhof(k, feuer=FELS, h=2.3, kran_=True, kat=True):
    """Werkplatz: Katapult vorn in der Halle, Kran, Hölzer. Die Halle steht bei x −2.1 … .9, z −2.1 … −.05"""
    kat and katapult(k, (-.6, 0, .35), 0, 1.1); [rad_(k, (-1.9, .28, .5 + .12 * i), .28, 0) for i in range(2)]; kran_ and kran(k, (1.5, 0, -.9), .35, 2.0, 1.4); werkbank(k, (-1.5, 0, -1.55), .9); esse(k, (.25, 0, -1.7), 0, feuer, h); k.fire.clear(); bretterstapel(k, (1.6, 0, 1.0), 6, .6, 1.3, .1); holzstoss(k, (-1.6, 0, 1.6), 5, 1.0, .1, .085); [k.cyl(FELS2, (.55 + i * .26, 0, 1.75), .12, .22, 7) for i in range(3)]; fass(k, (.5, 0, .2)); kiste(k, (2.0, 0, .05), .36, .2); saegebock(k, (.9, 0, .85), 1.4, 1.1); [anker(k, 'laterne', (x, 0, 1.15)) for x in (-1.3, .2)]; anker(k, 'kessel', (1.95, 0, -1.9), 1.0); anker(k, 'rohr', (1.95, .8, -1.9), [(1.95, 1.3, -1.9), (.9, 1.3, -1.9)])
def holzhof(k, c=0xc79a5e):
    """Holzplatz rechts und vorn, Hütte links hinten (x −2 … 0, z −1.3 … .05)"""
    platz(k, (0, 0, 0), 4.2, 2.85, c, n=14); holzstoss(k, (1.1, 0, -.75), 5, 1.5, PI / 2, .14, 3); bretterstapel(k, (.25, 0, .85), 6, .55, 1.1, .1); saegebock(k, (1.25, 0, .65), .15, 1.5); k.cyl(0x8a5f38, (-1.35, 0, .85), .2, .26, 8); k.beam(EICHE2, (-1.3, .26, .85), (-1.05, .68, .8), .045, .045, 0); k.box(STAHL, (-1.36, .26, .85), (.18, .13, .05), (0, 0, -.5), b=0); [k.box(0xe0bd8c, (-1.35 + math.sin(a) * .38, 0, .85 + math.cos(a) * .32), (.1, .07, .22), (0, a * 2, 0), b=0) for a in range(6)]; [dreh(k, [EICHE, 0xe0bd8c], [(.17, 0), (.14, .2), (0, .21)], 7, p=(x, 0, z)) for x, z in ((1.95, 1.1), (.55, -1.2))]
def lagerhof(k, c=0xd6bd88):
    """Vorräte rechts und vorn, Speicher links hinten (x −1.9 … .8, z −1.35 … .2)"""
    platz(k, (0, 0, 0), 4.2, 2.85, c, n=14); karren(k, (1.55, 0, .55), .35, 1.0); [dreh(k, [HALM2, ROPE, HALM], [(.15, 0), (.07, .26), (.08, .32), (.19, .58), (0, .6)], 7, p=p) for p in ((1.25, 0, -.75), (1.65, 0, -.6), (1.45, 0, -1.1), (1.9, 0, -1.0))]; [sack(k, p) for p in ((-1.75, 0, .75), (-1.5, 0, .9), (-1.62, .3, .82))]; fass(k, (.45, 0, .8)); kiste(k, (.85, 0, .95), .34, .2); huhn(k, (.1, 0, 1.25), .8); huhn(k, (-1.0, 0, 1.25), 2, 0xb5744a)
def hafenhof(k, kaic=(FELS, (FELS2, FELS3, FELS2)), belag=None, pc=EICHE, kran_=True, boden=SAND, boot_=None, fisch=True, steg=2.95):
    """Kai, zwei Stege, Waren; der Speicher steht an Land bei z −2.8 … −1"""
    platz(k, (0, 0, -1.9), 4.3, 2.2, boden, n=14); kai(k, *kaic, belag=belag); stege(k, pc=pc, z1=steg); kran_ and kran(k, (1.62, .18, -.75), .15, 2.1, 1.35); kiste(k, (-1.85, .2, -.35), .36, .2); kiste(k, (-1.45, .2, -.45), .3, -.2); fass(k, (-1.0, .2, -.35), .95); fass(k, (-.72, .2, -.5), .85); korb(k, (.1, .2, -.3), .17, ware=(0xa9bcc2, 0x8fa4ac)); korb(k, (.45, .2, -.42), .15, ware=(0xa9bcc2, 0xd0342c)); netz(k, (-.1, .14, -.62), 1.0, .55); [mastlaterne(k, (x, .2, steg - .23), .7) for x in (1.98, -1.98)]; sack(k, (1.6, .22, .7)); kiste(k, (-1.85, .22, 1.1), .3, .1); boot_ and boot_(k); anker(k, 'laterne', (1.1, .2, 0))
def bruchhof(k, C=(FELS, FELS3, 0x8d8a84), c=0xb5a98e, holz=EICHE, dach_=None, erz=GOLD, eingang=None, gruen=None):
    """Steinbruch ±2,1 × ±1,45: Felsen mit Stollen, Haspel unter dach_(k) (Ursprung = Spitze des Bocks, y 1.35), Lore. eingang(k) ersetzt den Türstock, gruen = Farben für Bewuchs auf den Simsen"""
    platz(k, (0, 0, 0), 4.2, 2.85, c, n=14); [felswand(k, p, d, C, n) for p, d, n in (((-1.4, 0, -.85), (1.15, 1.25, 1.0), 5), ((-.55, 0, -.92), (1.35, 1.9, .9), 7), ((.35, 0, -.9), (1.05, 1.35, .85), 5), ((-1.75, 0, -.2), (.6, .5, .6), 3), ((.95, 0, -.8), (.6, .55, .55), 2), ((.35, 0, -.35), (.5, .32, .4), 2))]; steine_(k, ((.1, 0, .1), (-1.35, 0, .25), (.5, 0, .2), (-.15, 0, .45)))
    gruen and [k.blob(mix(*gruen, k.R()), (x, y, z), (.3, .09, .24), 0, .1) for x, y, z in ((-1.4, 1.22, -.95), (-.5, 1.86, -1.05), (.35, 1.32, -1.0), (-1.75, .5, -.22))]; flach(k, 0x1f1814, (-.75, 0, -.28), .66, .88)
    if eingang: eingang(k)
    else: [balken(k, (-.75 + e * .4, 0, -.24), (-.75 + e * .36, .95, -.24), .15, holz) for e in (1, -1)]; balken(k, (-1.3, 1.0, -.22), (-.2, 1.0, -.22), .18, holz)
    [k.beam(EISEN, (-.75 + e * .14, .04, -.25), (-.5 + e * .14, .04, 1.1), .03, .03, 0) for e in (1, -1)]; [k.box(EICHE, (-.72 + i * .055, 0, -.05 + i * .25), (.5, .04, .09), b=0) for i in range(5)]
    with k.at((-.55, .05, .75), .18): k.box(EICHE2, (0, .14, 0), (.42, .3, .56), b=.02); [rad_(k, (e * .2, .1, z), .1, n=6, t=.03) for e in (1, -1) for z in (.17, -.17)]; [k.rock(erz, (k.R(-.1, .1), .46, k.R(-.16, .16)), .13, 7) for _ in range(5)]
    [k.beam(holz, (1.35 + a * .42, 0, -.35 + b * .32), (1.35 + a * .05, 1.5, -.35 + b * .05), .1, .1, 0) for a in (1, -1) for b in (1, -1)]; k.rod(EICHE2, (.95, .85, -.35), (1.75, .85, -.35), .09, 7); k.beam(ROPE, (1.35, .85, -.35), (1.35, .35, -.35), .025, .025, 0); dreh(k, EICHE2, [(.1, .2), (.13, .38), (0, .36)], 7, p=(1.35, 0, -.35))
    if dach_:
        with k.at((1.35, 1.35, -.35)): dach_(k)
    [stein(k, (1.1 + i * .33, 0, .85 - (i % 2) * .1), (.3, .24, .28)) for i in range(3)]; stein(k, (1.3, .23, .82), (.3, .22, .26), FELS2); [k.rock(erz, p, .14, 7) for p in ((.95, .5, -.78), (.35, .33, -.33), (-1.75, .5, -.1))]; k.beam(EICHE2, (-1.5, 0, .75), (-1.3, .7, .6), .045, .045, 0); k.beam(STAHL, (-1.5, .66, .6), (-1.12, .68, .64), .05, .05, 0); kiste(k, (-1.7, 0, 1.1), .3, .2)
WAREN = (((0xd0342c, 0xe6a52e), (0x7fae4a, 0xf2ead2)), ((0xe07b2c, 0x7fae4a), (0x8e6bd8, 0xd0342c)), ((0xc79a5e, 0xe6c15a), (0xd0342c, 0x7fae4a)))
def stand_(k, p, w=1.3, ry=0, M=None, ware=WAREN[0], c=EICHE2, hoch=1.24):
    """Marktstand mit gemustertem Tuch"""
    with k.at(p, ry):
        k.box(c, (0, 0, .16), (w, .4, .4), b=0); n = max(3, round(w / .28)); [rel(k, tint(c, 1.1), (-w / 2 + w * (i + .5) / n, .02, .36), w / n * .93, .36, .025) for i in range(n)]; [k.beam(EICHE, (e * w * .47, 0, z), (e * w * .47, hoch - .02 if z < 0 else hoch - .27, z), .07, .07, 0) for e in (1, -1) for z in (-.34, .46)]
        for i in range(3): x = (i - 1) * w * .31; k.box(0xb98a4e, (x, .4, .18), (w * .27, .07, .32), b=0); q = ware[i % len(ware)]; [knauf(k, k.pick(q), (x + a * .07, .5, .18 + b * .08), .06) for a in (-1, 0, 1) for b in (-1, 1)]
        segel(k, (0, hoch, -.38), w + .16, .98, .28, 0, M, stangen=False)
def standplatz(k, M, c=0xd2b887, holz=EICHE2):
    """Markttag: drei Stände und Waren rings um die Mitte"""
    platz(k, (0, 0, 0), 4.4, 4.3, c, n=16); stand_(k, (-1.35, 0, -1.35), 1.3, .35, M[0], WAREN[0], holz); stand_(k, (1.35, 0, -1.35), 1.3, -.35, M[1 % len(M)], WAREN[1], holz); stand_(k, (-1.5, 0, .95), 1.2, .3, M[2 % len(M)], WAREN[2], holz); karren(k, (1.2, 0, .85), -1.0, .95); kiste(k, (1.85, 0, .2), .32, .2); korb(k, (1.85, 0, .7), .16); korb(k, (.6, 0, 1.7), .17, ware=(0xe6a52e, 0xe07b2c)); kiste(k, (.15, 0, 1.75), .34, -.2); sack(k, (1.75, 0, 1.5)); sack(k, (1.95, 0, 1.75), .9); [anker(k, 'laterne', (x, 0, 1.6)) for x in (-.6, 1.0)]
# ---------- Tore ----------
def tuerblatt(k, c=EICHE2, band=EISEN, h=1.17):
    """Das bewegliche Teil 'door' des Stadttors"""
    with k.part('door', (0, 0, 0)): k.box(EICHE3, (0, 0, 0), (1.5, h, .05), b=0); [[rel(k, c, (-.75 + 1.5 * (i + .5) / 8, 0, q * .025), .18, h + .01, .03, 0 if q > 0 else PI) for i in range(8)] for q in (1, -1)]; [[rel(k, band, (0, y, q * .05), 1.48, .08, .02, 0 if q > 0 else PI) for y in (.22, .85)] for q in (1, -1)]; [knauf(k, GOLD, (e * .14, .55, .06), .04) for e in (1, -1)]
def tor_kern(k, arm, turm_, mitte, c=EICHE2, band=EISEN):
    """Stadttor ±2,25 × ±0,82: Mauerstümpfe aus arm(k), turm_(k) je Seite (Ursprung x ±1,25, e = Seite), mitte(k) über dem Durchgang, Torflügel"""
    for e in (0, PI):
        with k.at((0, 0, 0), e):
            with k.at((1.5, 0, 0)): arm(k)
    k.ao, k.aos = .9, .74
    for e in (1, -1):
        with k.at((e * 1.25, 0, 0)): turm_(k, e)
    mitte(k); tuerblatt(k, c, band)
# ---------- Türen, Mauerwerk, Kleinbauten (Völker 58, 25, 29, 28, 27) ----------
def bohlentor(k, p, w=.55, h=.9, ry=0, c=T, rahmen=EICHE, band=EISEN, bogen=True, stufe=FELS2, n=None, knaeufe=GOLD):
    """Bohlentür mit Beschlägen, rundbogig oder gerade; Blatt auch in Spielerfarbe"""
    with k.at(p, ry):
        n = n or max(3, round(w / .16)); H = lambda x: h - (w / 2 - math.sqrt(max(0, (w / 2) ** 2 - x * x))) * .8 if bogen else h; flach(k, 0x2a1c14, (0, 0, .01), w, h - (w * .3 if bogen else 0))
        for i in range(n): x = -w / 2 + w * (i + .5) / n; q = H(abs(x) + w / n / 2 if bogen else 0); rel(k, c, (x, .01, .012), w / n - .012, q - .02, .035, b=.008, m='t' if c == T else 'v')
        [flach(k, band, (0, h * y, .052), w * .84, .05) for y in (.2, .58)]; knauf(k, knaeufe, (w * .28, h * .42, .065), .032)
        if bogen: O = [(math.cos(a) * (w / 2 + .05), h - w * .4 + math.sin(a) * (w * .4 + .05)) for a in [i / 6 * PI for i in range(7)]]; [leiste(k, rahmen, (a[0], a[1], 0), (b[0], b[1], 0), .12, .09) for a, b in zip(O, O[1:])]; [rel(k, rahmen, (e * (w / 2 + .05), 0, 0), .12, h - w * .4 + .01, .09, b=.01) for e in (1, -1)]
        else: [rel(k, rahmen, (e * (w / 2 + .05), 0, 0), .12, h + .06, .09, b=.01) for e in (1, -1)]; rel(k, rahmen, (0, h, 0), w + .3, .12, .11, b=.01)
        stufe and k.box(stufe, (0, -.03, .18), (w + .28, .09, .26), b=0)
def giebelzier_(k, p, s=.3, ry=0, c=EICHE2, c2=GOLD):
    """Gekreuzte Giebelbretter mit Pferdeköpfen, Ursprung First, Blick +z"""
    with k.at(p, ry):
        for e in (1, -1): k.beam(c, (-e * s * .15, -s * .2, .02 * e), (e * s * .55, s * .8, .02 * e), .07, .1, 0); k.beam(c, (e * s * .5, s * .78, .02 * e), (e * s * 1.05, s * .62, .02 * e), .07, .11, 0); k.beam(c2, (e * s * .5, s * .95, .02 * e), (e * s * .38, s * .6, .02 * e), .04, .05, 0)
def steinbau(k, p, w, d, h, ry=0, c=FELS, c2=(FELS2, FELS3), ce=MARMOR2, n=None, lis=0, zu=0.):
    """Bruchsteinbau mit hellen Eckquadern; lis = senkrechte Streifen je Langseite (angelsächsisches Streifenwerk)"""
    with k.at(p, ry):
        mauer(k, (0, 0, 0), w, h, d, n if n is not None else round((w + d) * h * 1.5), c, True, zu, c2, ce)
        for s, L, D in ((0, w, d), (PI / 2, d, w), (PI, w, d), (-PI / 2, d, w)):
            with k.at((0, 0, 0), s): m = max(1, round(lis * L / w)) if lis else 0; [rel(k, ce, ((-.5 + (i + 1) / (m + 1)) * L, .0, D / 2), .07, h, .035, b=0) for i in range(m)]
def dreieckfenster(k, p, w=.22, h=.42, ry=0, c=MARMOR2, licht=GLUT):
    with k.at(p, ry): _teile(k, [(-w / 2, 0), (w / 2, 0), (w / 2, h * .6), (0, h), (-w / 2, h * .6)], 1, licht, .015, 'g'); [leiste(k, c, (e * (w / 2 + .03), 0, 0), (e * (w / 2 + .03), h * .62, 0), .08, .05) for e in (1, -1)]; [leiste(k, c, (e * (w / 2 + .05), h * .58, 0), (0, h + .06, 0), .08, .05) for e in (1, -1)]; rel(k, c, (0, -.07, 0), w + .16, .07, .06, b=0)
def halbwalm(k, p, w, d, h, ry=0, deck=D_STROH, **kw): return walmdach(k, p, w, d, h, ry, kw.pop('over', .26), deck, kw.pop('kurve', 1.05), lang=kw.pop('lang', w / 2 * .55), **kw)
def flechtwand(k, a, b, h=.5, c=0xb58e54): L = math.dist(a, b); rx = math.atan2(-(b[1] - a[1]), b[0] - a[0]); wand_flecht(k, ((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), L, h, .1) if abs(rx) < .01 or abs(abs(rx) - PI) < .01 else wand_flecht(k, ((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2), .1, h, L)
def schwein(k, p, ry=0, c=0xd9a08a):
    with k.at(p, ry): rohr(k, c, [(0, .2, -.2, .05, .06), (0, .2, -.1, .1, .11), (0, .2, .08, .1, .105), (0, .21, .2, .07, .075), (0, .19, .29, .035, .04)], 7, 1, up=(0, 1, 0)); [k.beam(tint(c, .85), (x, 0, z), (x, .14, z), .045, .045, 0) for x in (.055, -.055) for z in (.1, -.11)]; [k.add([(e * .03, .28, .16), (e * .09, .27, .15), (e * .07, .34, .2)], [(0, 1, 2), (2, 1, 0)], tint(c, .9)) for e in (1, -1)]
def treppengiebel(k, p, w, d, h, ry=0, n=4, c=FELS2, t=.2, enden=(1, -1), deckel=None, kopf=None):
    """Abgetreppte Giebelmauern auf den Enden eines Satteldachs (w, d, h wie dach, p = Mitte in Traufhöhe; Dach mit seite 0 und kurve 1)"""
    with k.at(p, ry):
        for e in enden:
            for s in (1, -1):
                for i in range(n): z0, z1 = (d / 2 + .05) * (1 - (i + 1) / n), (d / 2 + .05) * (1 - i / n); y = h * (i + 1) / n + .07; k.box(tint(c, k.R(.95, 1.06)), (e * w / 2, -.12 if i == 0 else h * i / n - .3, s * (z0 + z1) / 2), (t, y + (.12 if i == 0 else .3 - h * i / n), z1 - z0), b=0); deckel and rel_oben(k, deckel, (e * w / 2, y, s * (z0 + z1) / 2), t + .06, z1 - z0 + .03)
            kopf and kopf(k, e)
def rel_oben(k, c, p, w, d, h=.05): k.box(c, p, (w, h, d), b=0)
def rundmauer(k, p, w, d, h=.6, c=FELS, c2=(FELS2, FELS3), ry=0, n=22, a=.34, ein=.08):
    """Trockenmauer mit gerundeten Ecken, leicht nach innen geneigt"""
    with k.at(p, ry):
        R = lambda o: [(x * (w / 2 - o) - sx * 0, z * (d / 2 - o)) for x, z, sx in ((1, 1 - a * w / d * .7, 0), (1 - a, 1, 0), (-1 + a, 1, 0), (-1, 1 - a * w / d * .7, 0), (-1, -1 + a * w / d * .7, 0), (-1 + a, -1, 0), (1 - a, -1, 0), (1, -1 + a * w / d * .7, 0))]; A, B = R(0), R(ein); V = [(x, 0, z) for x, z in A] + [(x, h, z) for x, z in B]
        faces(k, V, [(i, 8 + i, 8 + (i + 1) % 8, (i + 1) % 8) for i in range(8)] + [tuple(range(15, 7, -1))], [rgb(tint(c, k.R(.92, 1.05))) for _ in range(8)] + [rgb(c2[0])])
        L = [(A[i], A[(i + 1) % 8]) for i in range(8)]; G = [math.dist(*q) for q in L]; S = sum(G[:3] + G[7:]) + G[3]
        for i, (q, g) in enumerate(zip(L, G)):
            if i in (4, 5, 6): continue      # Rückseite bleibt glatt
            ang = math.atan2(-(q[1][1] - q[0][1]), q[1][0] - q[0][0]) + PI
            for _ in range(max(1, round(n * g / S))): t, y = k.R(.15, .85), k.R(.02, h - .16); o = ein * y / h; x, z = q[0][0] + (q[1][0] - q[0][0]) * t, q[0][1] + (q[1][1] - q[0][1]) * t; l = math.hypot(x / w, z / d) or 1; rel(k, mix(c, k.pick(c2), k.R(.4, 1)), (x * (1 - o / (w / 2)), y, z * (1 - o / (d / 2))), min(.3, g * .5) * k.R(.7, 1), k.R(.1, .16), .045, ang, 0)
def dachseile(k, p, w, d, h, ry=0, xs=(-.5, 0, .5), over=.16, c=ROPE, stein=FELS2):
    """Seile quer über ein Gras- oder Strohdach, mit Steinen beschwert (Schottland, Alpen ohne Seil)"""
    with k.at(p, ry):
        for x in xs: [(k.beam(c, (x, h + .1, 0), (x, .02, s * (d / 2 + over * .8)), .035, .035, 0), k.beam(c, (x, .03, s * (d / 2 + over * .8)), (x, -.14, s * (d / 2 + over + .03)), .03, .03, 0), knauf(k, stein, (x, -.18, s * (d / 2 + over + .03)), .075)) for s in (1, -1)]
