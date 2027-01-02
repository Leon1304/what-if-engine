"""Zusatzteile für die Völker der Steppe und des Ostens: Mongolen 15, Hunnen 39, Ungarn 56, Saporoger Kosaken 41, Russen 32, Waräger der Rus 62. Setzt auf stilbaukit.py auf, ändert dort nichts.
Flächen: haut (Punktgitter) · segel (Tuch zwischen vier Punkten) · vieleck (Umriss mit Einbuchtungen, für Zeichen)
Bauteile: leiter · flammen · feuer · feuerschale · lat (Anker Laterne) · wagen (vierrädrig und größer) · rossschweif (Feldzeichen) · zwiebel (Zwiebelturm mit Trommel) · ochse_ · hund_ · kamel_ · gans · grasbusch · steinhaufen · rammbock_ · spiess (Kessel am Spieß)
Plätze mit Zubehör, das Haus kommt als Funktion vom Volk: hafenplatz · holzhof · bruch · speicherhof · werkhof · uebungsplatz · schiessbahn · koppel · marktplatz"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stilbaukit import *
M_BR = 0xb8863c      # Bronze an Gebäuden: Glocken, Kanonenrohre, Kessel
WEISS, GLUT_, FILZ, FILZ2, KOBALT = 0xf6efdd, 0xff8a2a, 0xf4efe2, 0xe3dac6, 0x2f5fae
S_, C_ = math.sin, math.cos
# ---------- Flächen ----------
def vieleck(k, P, r, c, z=.045, m='v'):
    """Umriss (auch mit Einbuchtungen) in Dreiecke zerlegt; Blick nach +z"""
    P = [(x * r, y * r) for x, y in P]; a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1])); P = P if a > 0 else P[::-1]; I = list(range(len(P))); F = []; kr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    while len(I) > 3:
        for j in range(len(I)):
            u, v, w = I[j - 1], I[j], I[(j + 1) % len(I)]
            if kr(P[u], P[v], P[w]) > 0 and not any(kr(P[u], P[v], P[q]) > 0 and kr(P[v], P[w], P[q]) > 0 and kr(P[w], P[u], P[q]) > 0 for q in I if q not in (u, v, w)): F.append((u, v, w)); I.pop(j); break
        else: break
    F.append(tuple(I)); faces(k, [(x, y, z) for x, y in P], F, [rgb(c)] * len(F), m)
def kreis(r, n=10, p=(0, 0), a0=0., a1=TAU): return [(p[0] + S_(a0 + (a1 - a0) * i / n) * r, p[1] + C_(a0 + (a1 - a0) * i / n) * r) for i in range(n if a1 - a0 > 6.28 else n + 1)]
def haut(k, G, c, m='v', beid=True, cu=None):
    """Fläche aus Punktreihen G[i][j], Oberseite dort, wo i × j nach oben zeigt; c = Farbe oder Funktion (i, j)"""
    a, b = len(G), len(G[0]); V = [tuple(p) for z in G for p in z]; F = [(i * b + j, (i + 1) * b + j, (i + 1) * b + j + 1, i * b + j + 1) for i in range(a - 1) for j in range(b - 1)]; C = [rgb(c(i, j) if callable(c) else tint(c, k.R(.95, 1.04))) for i in range(a - 1) for j in range(b - 1)]; faces(k, V, F, C, m)
    if beid: faces(k, [(x, y - .012, z) for x, y, z in V], [tuple(reversed(f)) for f in F], [tint(cu or (c if not callable(c) else c(0, 0)), .6)] * len(F), m)
def segel(k, A, B, C, D, sag=.16, n=4, c=T, c2=None):
    """Tuch zwischen vier Punkten (A B hinten links/rechts, D C vorn links/rechts), hängt durch; c2 = zweite Streifenfarbe"""
    m = 't' if c == T else 'v'; L = lambda p, q, t: [p[i] + (q[i] - p[i]) * t for i in range(3)]
    def P(u, v): x = L(L(A, B, u), L(D, C, u), v); x[1] -= sag * .5 * (4 * u * (1 - u) + 4 * v * (1 - v)) * .5; return tuple(x)
    if c2 is None: haut(k, [[P(j / n, i / n) for j in range(n + 1)] for i in range(n + 1)], lambda i, j: tint(c, .92 + .1 * ((i + j) % 2)), m)
    else: [haut(k, [[P((s + j) / (n + 2), i / n) for j in (0, 1)] for i in range(n + 1)], c2 if s % 2 else c, 'v' if s % 2 else m) for s in range(n + 2)]
# ---------- Bauteile ----------
def leiter(k, a, b, w=.24, n=None, c=EICHE2):
    L = math.dist(a, b); n = n or round(L / .24); [k.beam(c, (a[0] + e * w / 2, a[1], a[2]), (b[0] + e * w / 2, b[1], b[2]), .05, .05, 0) for e in (1, -1)]; [k.beam(c, *[(a[0] + e * w / 2 + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t) for e in (1, -1)], .035, .035, 0) for t in [(i + .5) / n for i in range(n)]]
def flammen(k, p, s=.1, marke=True, rauch=False):
    [knauf(k, q, (p[0] + S_(a) * s * .8, p[1] + s * h, p[2] + C_(a) * s * .8), s, 'g') for a, h, q in ((0, .9, 0xffb03a), (2.1, .7, 0xff8a2a), (4.2, .8, 0xffa03a))]; marke and k.mark('fire', p); rauch and k.mark('smoke', (p[0], p[1] + .15, p[2]))
def feuer(k, p, r=.2, rauch=False, topf=True, c=(FELS, FELS2, FELS3)):
    """Kochstelle; rauch = ist selbst Rauchstelle des Hauses"""
    herdstelle(k, p, r, topf, True, c); rauch or k.smoke.pop()
def feuerschale(k, p, r=.24, h=.44, c=0xb5723a, rauch=False, marke=True): dreh(k, [c, c, tint(c, 1.15), GLUT_], [(r * .5, 0), (r * .25, h * .3), (r, h), (r * .88, h), (0, h * .92)], 10, p=p); flammen(k, (p[0], p[1] + h * .95, p[2]), r * .36, marke, rauch)
def lat(k, x, z, h=1.05): anker(k, 'laterne', (x, 0, z), h)
def wagen(k, p, ry=0, w=1.1, d=1.7, h=.5, r=.34, achsen=2, c=(0x9a6a3c, 0x85592f, 0xa97a48), rc=0x9a6a3c, speichen=8, bord=.0, s=1., deichsel=True, t=.06):
    """Plattform auf Rädern, Oberkante h; Räder neben der Plattform. Gibt h zurück"""
    with k.at(p, ry, s):
        n = max(3, round(w / .28)); [k.box(tint(k.pick(c), k.R(.92, 1.08)), (-w / 2 + w * (i + .5) / n, h - .08, 0), (w / n * .97, .08, d), b=0) for i in range(n)]; [k.box(c[1], (e * w * .36, h - .2, 0), (.12, .13, d * .96), b=0) for e in (1, -1)]
        Z = [(-d / 2 + d * (i + .5) / achsen) for i in range(achsen)]
        for z in Z: k.rod(EICHE, (-w / 2 - .1, r, z), (w / 2 + .1, r, z), .045, 6); [rad_(k, (e * (w / 2 + .09), r, z), r, 0, rc, speichen, t) for e in (1, -1)]
        bord and [k.box(c[1], (e * (w / 2 - .03), h, 0), (.06, bord, d), b=0) for e in (1, -1)]; bord and k.box(c[1], (0, h, -d / 2 + .03), (w, bord, .06), b=0)
        deichsel and k.beam(EICHE, (0, h - .14, d / 2), (0, .14, d / 2 + .6), .07, .07, 0)
    return h * s
def rossschweif(k, p, h=2., c=0x2a211c, band=True, tuch=True, n=7):
    """Feldzeichen der Steppe: Stange, goldene Spitze und Scheibe, Kranz aus Rosshaar; tuch = Wimpel in Spielerfarbe"""
    with k.at(p):
        k.rod(0x7a3324, (0, 0, 0), (0, h, 0), .035, 6, .8); dreh(k, GOLD, [(.05, h - .02), (.13, h + .01), (.13, h + .05), (.04, h + .08), (.05, h + .14), (0, h + .36)], 8)
        for i in range(n): a = i / n * TAU; k.beam(tint(c, 1 + .25 * (i % 2)), (S_(a) * .1, h + .02, C_(a) * .1), (S_(a) * .15, h - .42, C_(a) * .15), .06, .05, 0)
        band and dreh(k, T, [(.07, h * .62), (.075, h * .66), (.06, h * .7)], 7, 't'); tuch and wimpel(k, (.03, h * .74, 0), .5 if p[0] < 1 else -.5, .26)
def zwiebel(k, p, r=.35, h=.75, c=T, c2=None, trommel=.35, tc=WEISS, kreuz=True, n=12, band=GOLD, rippen=None, form='zwiebel', fensterchen=True, m=None, spitze=GOLD):
    """Turmtrommel mit Zwiebelhaube: p = Fuß der Trommel, r = Radius der Trommel. Gibt die Spitze zurück"""
    with k.at(p):
        dreh(k, [tc, tc, band, band], [(r * .95, 0), (r * .92, trommel * .78), (r * 1.08, trommel * .84), (r * 1.08, trommel), (r * .9, trommel)], n); fensterchen and [flach(k, GLUT, (S_(a) * r * .95, trommel * .16, C_(a) * r * .95), r * .26, trommel * .5, a, 'g') for a in [i / 4 * TAU for i in range(4)]]
        kuppel(k, (0, trommel, 0), r * 1.12, h, form, c, c2, n, rippen, None, None, m); y = trommel + h; k.rod(spitze, (0, y - .05, 0), (0, y + r * .9, 0), .022, 5); knauf(k, spitze, (0, y + .03, 0), r * .17)
        if kreuz: k.beam(spitze, (-r * .34, y + r * .62, 0), (r * .34, y + r * .62, 0), .035, .03, 0)
    return p[1] + y + r * .9
def kreuz_hoch(k, p, h=.34, c=GOLD): k.rod(c, p, (p[0], p[1] + h, p[2]), .024, 5); k.beam(c, (p[0] - h * .32, p[1] + h * .64, p[2]), (p[0] + h * .32, p[1] + h * .64, p[2]), .04, .035, 0)
def _tier(k, p, ry, s, c, koerper_, beine_, hals, kopf_, dunkel=.72):
    with k.at(p, ry, s): k.blob(c, koerper_[0], koerper_[1], 1, .05); [k.beam(tint(c, dunkel), (x, y, z), (x, 0, z + .02), .085, .085, 0) for x, y, z in beine_]; k.beam(c, hals[0], hals[1], hals[2], hals[2] * 1.15, .02); k.blob(c, kopf_[0], kopf_[1], 0, .04)
def ochse_(k, p, ry=0, c=0x8a5f42, s=1., horn=.16, decke=False):
    _tier(k, p, ry, s, c, ((0, .52, -.05), (.2, .2, .4)), [(x, .44, z) for x in (-.11, .11) for z in (-.32, .24)], ((0, .58, .22), (0, .62, .46), .2), ((0, .58, .54), (.1, .11, .15)))
    with k.at(p, ry, s): [k.rod(0xefe6cf, (e * .06, .67, .5), (e * (.06 + horn), .74, .53), .032, 5, .7) for e in (1, -1)]; [k.cone(0xefe6cf, (e * (.06 + horn), .73, .53), .024, .14, 5) for e in (1, -1)]; k.beam(tint(c, .7), (0, .6, -.42), (0, .2, -.47), .035, .035, 0); decke and haut(k, [[(x, y, z) for x, y in ((-.24, .42), (-.19, .66), (0, .74), (.19, .66), (.24, .42))] for z in (.12, -.1, -.3)], lambda i, j: rgb(T), 't')
def kamel_(k, p, ry=0, c=0xc9985a, last=True, s=1., hoecker=2):
    _tier(k, p, ry, s, c, ((0, .78, 0), (.21, .2, .42)), [(x, .72, z) for x in (-.13, .13) for z in (-.28, .28)], ((0, .78, .36), (0, 1.16, .62), .13), ((0, 1.22, .72), (.085, .09, .17)))
    with k.at(p, ry, s): [k.blob(tint(c, .85), (0, 1.0, z), (.12, .17, .13), 1, .05) for z in ((.16, -.2) if hoecker > 1 else (0,))]; k.beam(tint(c, .7), (0, .8, -.42), (0, .5, -.5), .035, .035, 0); last and [(k.box(0xb98a4e, (e * .27, .62, 0), (.17, .26, .34), b=.03), flach(k, T, (e * .36, .68, 0), .3, .14, e * PI / 2, 't')) for e in (1, -1)]
def hund_(k, p, ry=0, c=0x8d8a86, s=1.): _tier(k, p, ry, s, c, ((0, .3, 0), (.09, .1, .22)), [(x, .26, z) for x in (-.05, .05) for z in (-.14, .14)], ((0, .34, .16), (0, .46, .25), .08), ((0, .48, .31), (.06, .06, .1)))
def gans(k, p, ry=0, c=0xf6f2e6):
    with k.at(p, ry): kugel(k, c, (0, .13, 0), (.07, .07, .12), 7); k.beam(c, (0, .15, .09), (0, .32, .13), .035, .035, 0); knauf(k, c, (0, .33, .14), .04); k.cone(0xe6852e, (0, .32, .17), .018, .06, 4, (PI / 2, 0, 0))
def schwein(k, p, ry=0, c=0xd9a08a): 
    with k.at(p, ry): kugel(k, c, (0, .2, 0), (.12, .12, .2), 8); kugel(k, c, (0, .2, .2), (.08, .08, .08), 7); k.cyl(tint(c, .9), (0, .18, .26), .04, .05, 6, 1, (PI / 2, 0, 0)); [k.beam(tint(c, .8), (x, .12, z), (x, 0, z), .05, .05, 0) for x in (.07, -.07) for z in (.11, -.11)]; [k.cone(c, (e * .05, .26, .2), .03, .06, 3) for e in (1, -1)]
def grasbusch(k, x, z, h=.45, n=6, c=(0xd9c068, 0xa9a84e, 0xc8b45a)):
    for _ in range(n): a = k.R(0, TAU); k.cone(k.pick(c), (x + S_(a) * .07, 0, z + C_(a) * .07), .035, h * k.R(.6, 1.1), 3, (C_(a) * .25, 0, -S_(a) * .25))
def steinhaufen(k, p, r=.5, h=.6, n=18, c=(FELS, FELS2, FELS3)):
    """Aufgeschichteter Steinhügel"""
    dreh(k, [tint(c[2], .9), c[2]], [(r * .85, 0), (r * .55, h * .5), (0, h * .96)], 9, p=p)
    for i in range(n): f = (i / n) ** .8; a = i * 2.4; q = r * (1 - f) * .92; k.rock(k.pick(c), (p[0] + S_(a) * q, p[1] + h * f * .92 + .03, p[2] + C_(a) * q), .2 * (1 - .4 * f), 7)
def spiess(k, p, ry=0, c=0xa5643a):
    """Braten am Spieß über Glut"""
    with k.at(p, ry): [k.beam(EICHE2, (e * .34, 0, 0), (e * .34, .5, 0), .045, .045, 0) for e in (1, -1)]; k.rod(EISEN, (-.42, .46, 0), (.42, .46, 0), .018, 4); k.ball(c, (0, .46, 0), (.17, .1, .1), 1); [k.box(0x3a2c24, (x, 0, 0), (.16, .06, .14), (0, x * 3, 0), b=0) for x in (-.12, 0, .12)]; flammen(k, (0, .08, 0), .07)
def fellrahmen(k, x, z, ry=0., c=0xa5764a, s=1.):
    with k.at((x, 0, z), ry, s): [k.rod(EICHE2, (e * .32, 0, 0), (e * .32, .85, 0), .03, 4) for e in (1, -1)]; [k.rod(EICHE2, (-.36, y, 0), (.36, y, 0), .03, 4) for y in (.12, .82)]; P = [(-.2, .18), (.2, .18), (.26, .4), (.18, .5), (.22, .76), (-.22, .76), (-.18, .5), (-.26, .4)]; k.add([(a, b, .03) for a, b in P] + [(a, b, -.03) for a, b in P], [tuple(range(8)), tuple(reversed(range(8, 16)))], c)
def windmuehle(k, p, ry=0, s=1., wand=0xf4eedd, dachdeck=None, segelc=WEISS, holz=EICHE2, bock=False):
    """Bockwindmühle (Holz) oder Turmwindmühle mit vier Gitterflügeln; feststehend. Flügelachse nach +z. Höhe 2,3, Flügel bis 2,9"""
    with k.at(p, ry, s):
        if bock: [k.beam(holz, (a * .55, 0, b * .55), (a * .08, .75, b * .08), .11, .11, 0) for a in (1, -1) for b in (1, -1)]; balken(k, (0, 0, 0), (0, .9, 0), .2, holz); wand_bretter(k, (0, .7, 0), .95, 1.15, 1.05); dach(k, (0, 1.85, 0), 1.05, .95, .6, PI / 2, .14, .1, deck=dachdeck or D_HOLZ, fach=False, giebel=0x9a6a3c); y, z = 1.62, .56; leiter(k, (0, 0, -1.15), (0, .75, -.5), .34, 4, holz)
        else: dreh(k, [FELS3, FELS, wand, wand], [(.66, 0), (.62, .24), (.6, .24), (.44, 1.65)], 10); spitzdach(k, (0, 1.62, 0), .62, .68, n=8, deck=dachdeck or D_HOLZ.neu(br=.24, la=.24)); y, z = 1.55, .52; tuer(k, (0, .05, .58), .38, .62); fenster(k, (0, .95, .5), .2, .24, blumen=False, laden=False)
        k.rod(EICHE, (0, y, z - .3), (0, y, z + .14), .06, 6); knauf(k, GOLD, (0, y, z + .17), .07)
        for i in range(4):
            with k.at((0, y, z + .1), 0, 1, 0, .5 + i * PI / 2): k.beam(EICHE2, (0, 0, 0), (0, 1.18, 0), .05, .05, 0); G = [(.03, .26, 0), (.3, .26, .03), (.3, 1.14, .03), (.03, 1.14, 0)]; c = T if i % 2 == 0 else segelc; m = 't' if i % 2 == 0 else 'v'; faces(k, G, [(0, 1, 2, 3)], [rgb(c)], m); faces(k, [(a, b, q - .01) for a, b, q in G], [(3, 2, 1, 0)], [tint(c, .75)], m); [k.beam(EICHE2, (0, h, .012), (.32, h, .03), .025, .02, 0) for h in (.26, .55, .84, 1.14)]
def grossboot(k, p, ry=0, l=3., b=.42, h=.42, c=0x8f6036, steven=True, drachen=False, schilde_=0, mast=0., sitze=3, n=9, c2=0xa97443):
    """Klinkerboot (Langboot, Tschaika): beidseitig hochgezogen, innen offen. Kiel auf p, Länge entlang x"""
    with k.at(p, ry):
        m = n - 1; t = [i / m * 2 - 1 for i in range(n)]; B = lambda u: b * max(.02, 1 - abs(u) ** 2.4); O = lambda u: h + (.55 if steven else .16) * h * 1.2 * abs(u) ** 3; U = lambda u: .0 + .5 * h * abs(u) ** 4
        for s in (1, -1):
            G = [[(u * l / 2, U(u), s * B(u) * .18), (u * l / 2 * 1.005, U(u) + (O(u) - U(u)) * .4, s * B(u) * .72), (u * l / 2 * 1.02, U(u) + (O(u) - U(u)) * .72, s * B(u) * .95), (u * l / 2 * 1.03, O(u), s * B(u))] for u in t]; V = [p_ for z in G for p_ in z]; F, C = [], []
            for i in range(m):
                for j in range(3): f = (i * 4 + j, i * 4 + j + 1, i * 4 + j + 5, i * 4 + j + 4); F.append(f if s < 0 else f[::-1]); C.append(tint((c, c2, c)[j], .92 + .1 * (i % 2)))
            faces(k, V, [f[::-1] for f in F], C); faces(k, [(x, y + .02, z * .93) for x, y, z in V], F, [tint(EICHE3, 1.25)] * len(F)); [k.beam(c2, (G[i][3][0], G[i][3][1], G[i][3][2]), (G[i + 1][3][0], G[i + 1][3][1], G[i + 1][3][2]), .05, .06, 0) for i in range(m)]
        haut(k, [[(u * l / 2 * .93, U(u) + .09, e * B(u) * .5) for e in (-1, 1)] for u in t], 0x9a6f42, beid=False); [k.box(0xb98a5a, ((i - (sitze - 1) / 2) * l * .2, h * .58, 0), (.13, .05, b * 1.8), b=0) for i in range(sitze)]
        if steven:
            for e in (1, -1): Q = [(e * l / 2, O(1) - .2, 0), (e * l / 2 * 1.07, O(1) + .12, 0), (e * l / 2 * 1.08, O(1) + .36, 0), (e * l / 2 * 1.02, O(1) + .52, 0)]; [k.beam(c2, a, d, .085, .1, 0) for a, d in zip(Q, Q[1:])]; drachen and drachenkopf(k, Q[-1], .2 * (1 if e > 0 else .01), 0 if e > 0 else PI) if e > 0 else knauf(k, c2, Q[-1], .07)
        [wappen(k, ((i - (schilde_ - 1) / 2) * l * .7 / max(1, schilde_ - 1), h * .78, s * (b * .93)), .15, 0 if s > 0 else PI) for s in (1, -1) for i in range(schilde_)]
        if mast: k.rod(EICHE2, (0, .1, 0), (0, mast, 0), .045, 6, .7); k.rod(EICHE2, (0, mast * .86, -.75), (0, mast * .86, .75), .03, 5); k.rod(T, (0, mast * .8, -.68), (0, mast * .8, .68), .07, 7, m='t')
def drachenkopf(k, p, s=.2, ry=0, c=0x9a5f34, auge=GOLD, zier=GOLD):
    """Geschnitzter Drachenkopf, schaut nach +x (ry = 0), offenes Maul, Zackenkamm"""
    with k.at(p, ry, s / .2):
        k.beam(c, (-.05, -.1, 0), (.02, .1, 0), .12, .15, 0); V = [(0, .0, -.07), (0, .0, .07), (0, .2, .06), (0, .2, -.06), (.3, .1, -.035), (.3, .1, .035), (.3, .17, .03), (.3, .17, -.03)]; koerper(k, V, [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], tint(c, 1.12)); k.beam(tint(c, .9), (.0, .02, 0), (.25, -.03, 0), .05, .1, 0); k.beam(0xb5392c, (.06, .05, 0), (.28, .05, 0), .02, .05, 0)
        [knauf(k, auge, (.12, .17, e * .06), .028) for e in (1, -1)]; [k.cone(zier, (-.02 - i * .045, .2 - i * .07, 0), .035, .12, 4, (0, 0, .5 + .25 * i)) for i in range(3)]; [k.beam(tint(c, 1.2), (.02, .17, e * .05), (-.12, .3, e * .1), .035, .035, 0) for e in (1, -1)]
# ---------- Plätze mit Zubehör (Haus kommt vom Volk) ----------
def hafenplatz(k, A, haus_, kaic=None, belag=None, art='kran', pc=EICHE, zeichen=None, extra=None, zp=-1.9, z1=2.95):
    """Hafen: haus_(k) steht an Land in x −2,1 … .9, z −2,9 … −.9; Kai, zwei Stege; art = kran | kisten"""
    platz(k, (0, 0, zp), 4.3, 2.2, A.platz, n=14); kai(k, *(kaic or (A.stein[0], A.stein[1:] * 2)), belag=belag); stege(k, pc=pc, z1=z1); haus_(k)
    art == 'kran' and kran(k, (1.62, .18, -.75), .15, 2.1, 1.35); kiste(k, (-1.85, .2, -.35), .36, .2); fass(k, (-1.45, .2, -.4), .95); korb(k, (-.2, .2, -.36), .17, ware=(0xa9bcc2, 0x8fa4ac)); korb(k, (.2, .2, -.45), .15, ware=(0xa9bcc2, 0xd0342c)); netz(k, (-.85, .2, -.5), .9, .6); fahne(k, (-2.0, .2, .05), 1.7, .55, .36); [mastlaterne(k, (x, .2, z1 - .23), .7) for x in (1.98, -1.98)]; sack(k, (1.6, .22, .7)); kiste(k, (-1.85, .22, 1.1), .3, .1); extra and extra(k); anker(k, 'laterne', (1.1, .2, 0))
def holzhof(k, A, haus_, c=0xc79a5e, extra=None):
    """Holzfäller: haus_(k) in x −2 … 0, z −1,3 … .2"""
    platz(k, (0, 0, 0), 4.2, 2.85, c, n=14); haus_(k); holzstoss(k, (1.15, 0, -.78), 5, 1.4, PI / 2, .14, 3); bretterstapel(k, (.25, 0, .85), 6, .55, 1.05, .1); saegebock(k, (1.25, 0, .6), .15, 1.5); k.cyl(0x8a5f38, (-1.35, 0, .9), .2, .26, 8); k.beam(EICHE2, (-1.3, .26, .9), (-1.05, .68, .85), .045, .045, 0); k.box(STAHL, (-1.36, .26, .9), (.18, .13, .05), (0, 0, -.5), b=0); [k.box(0xe0bd8c, (-1.35 + S_(a) * .38, 0, .9 + C_(a) * .32), (.1, .07, .22), (0, a * 2, 0), b=0) for a in range(6)]; fahne(k, (-2.0, 0, 1.15), 1.5, .5, .32); dreh(k, [EICHE, 0xe0bd8c], [(.17, 0), (.14, .2), (0, .21)], 7, p=(1.95, 0, 1.15)); extra and extra(k)
def bruch(k, A, dach_, C=None, erz=GOLD, extra=None):
    """Steinbruch: Felswand mit Stollen, Lore, Haspel; dach_(k) = Schutzdach um (1.35, 0, −.35), Traufe 1,35"""
    C = C or (FELS, FELS3, 0x8d8a84); platz(k, (0, 0, 0), 4.2, 2.85, mix(A.platz, FELS2, .5), n=14); [felswand(k, p, d, C, n) for p, d, n in (((-1.35, 0, -.85), (1.25, 1.35, 1.0), 5), ((-.5, 0, -.9), (1.35, 1.9, .95), 7), ((.4, 0, -.9), (1.05, 1.2, .85), 5), ((-1.75, 0, -.2), (.6, .5, .6), 3), ((.95, 0, -.9), (.6, .5, .55), 2))]; flach(k, 0x1f1814, (-.75, 0, -.28), .66, .88)
    [balken(k, (-.75 + e * .4, 0, -.24), (-.75 + e * .36, .95, -.24), .15, A.holz) for e in (1, -1)]; balken(k, (-1.3, 1.0, -.22), (-.2, 1.0, -.22), .18, A.holz); wappen(k, (-.75, 1.05, -.1), .17, zeichen=A.zeichen); [k.beam(EISEN, (-.75 + e * .14, .04, -.25), (-.5 + e * .14, .04, 1.1), .03, .03, 0) for e in (1, -1)]; [k.box(EICHE, (-.72 + i * .055, 0, -.05 + i * .25), (.5, .04, .09), b=0) for i in range(5)]
    with k.at((-.55, .05, .75), .18): k.box(EICHE2, (0, .14, 0), (.42, .3, .56), b=.02); [rad_(k, (e * .2, .1, z), .1, n=6, t=.03) for e in (1, -1) for z in (.17, -.17)]; [k.rock(erz, (k.R(-.1, .1), .46, k.R(-.16, .16)), .13, 7) for _ in range(5)]
    dach_(k); k.rod(EICHE2, (.95, .85, -.35), (1.75, .85, -.35), .09, 7); k.beam(ROPE, (1.35, .85, -.35), (1.35, .35, -.35), .025, .025, 0); dreh(k, EICHE2, [(.1, .2), (.13, .38), (0, .36)], 7, p=(1.35, 0, -.35)); [stein(k, (1.05 + i * .33, 0, .85 - (i % 2) * .1), (.3, .24, .28)) for i in range(3)]; stein(k, (1.25, .23, .82), (.3, .22, .26), FELS2); [k.rock(erz, p, .14, 7) for p in ((.95, .5, -.85), (.35, 1.2, -.6), (-1.75, .5, -.18))]; k.beam(EICHE2, (-1.5, 0, .75), (-1.3, .7, .6), .045, .045, 0); k.beam(STAHL, (-1.5, .66, .6), (-1.12, .68, .64), .05, .05, 0); fahne(k, (1.95, 0, 1.2), 1.5, .5, .32); mastlaterne(k, (.2, 0, 1.2), .8); extra and extra(k)
def haspelpfosten(k, A): [k.beam(A.holz, (1.35 + a * .42, 0, -.35 + b * .32), (1.35 + a * .3, 1.4, -.35 + b * .24), .1, .1, 0) for a in (1, -1) for b in (1, -1)]
def werkhof(k, A, halle_, extra=None, esse_=True):
    """Belagerungswerkstatt: halle_(k) in x −2,1 … .9, z −2,1 … 0, vorn offen; davor Katapult, rechts Kran"""
    platz(k, (0, 0, 0), 4.4, 4.4, A.platz, n=16); halle_(k); katapult(k, (-.6, 0, .55), 0, 1.05); [rad_(k, (-1.85, .28, .5 + .12 * i), .28, 0) for i in range(2)]; kran(k, (1.45, 0, -.9), .35, 2.1, 1.5); werkbank(k, (-1.5, 0, -1.5), .9); esse_ and (esse(k, (1.75, 0, -1.85), 0, A.stein[0], 2.3), k.fire.clear()); bretterstapel(k, (1.6, 0, 1.0), 6, .6, 1.3, .1); holzstoss(k, (-1.6, 0, 1.7), 5, .9, .1, .085); [k.cyl(FELS2, (.55 + i * .26, 0, 1.8), .12, .22, 7) for i in range(3)]; fass(k, (.55, 0, .2)); kiste(k, (2.0, 0, .05), .36, .2); kiste(k, (.1, 0, 1.95), .3, -.2); fahne(k, (2.05, 0, 1.95), 1.8); [lat(k, x, 1.25, 1.15) for x in (-1.3, .25)]; anker(k, 'kessel', (1.95, 0, -.2), .8); extra and extra(k)
def uebungsplatz(k, P=((0, .9), (.8, .9), (1.6, .9)), staender=((-1.6, .3, .3, 'speer'), (-.7, .1, 0, 'bogen')), fahnen=True): [strohmann(k, (x, 0, z), (.2, 0, -.2)[i % 3]) for i, (x, z) in enumerate(P)]; [waffenstaender(k, (x, 0, z), r, a) for x, z, r, a in staender]; fahnen and [fahne(k, (e * 2.05, 0, 1.95), 1.8, .58, .38) for e in (1, -1)]
def schiessbahn(k, xs=(0, .85, 1.7), z=-1.1, linie=1.5): [scheibe(k, (x, 0, z + .08 * abs(i - 1)), (1 - i) * .12, 1.1) for i, x in enumerate(xs)]; [heuballen(k, (x, 0, z - .6), 0, .9) for x in xs]; k.beam(EICHE2, (xs[0] - .3, .42, linie), (xs[-1] + .3, .42, linie), .07, .07, 0); [k.beam(EICHE2, (x, 0, linie), (x, .46, linie), .07, .07, 0) for x in (xs[0] - .25, xs[1], xs[-1] + .25)]; [k.box(0xe9dcc0, (x, .02, .3), (.05, .025, 1.5), b=0) for x in ((xs[0] + xs[1]) / 2, (xs[1] + xs[2]) / 2)]
def koppel(k, zaun_fn, tiere=True, farben=(0xa97044, 0xe0d0b4)): [zaun_fn(k, a, b) for a, b in (((-2.05, 2.05), (-.55, 2.05)), ((.55, 2.05), (2.05, 2.05)), ((2.08, -.2), (2.08, 2.0)), ((-2.08, -.2), (-2.08, 2.0)))]; tiere and (pferd(k, (.9, 0, .7), -2.0, farben[0]), pferd(k, (-.9, 0, .8), .9, farben[1])); k.box(EICHE2, (1.72, 0, .3), (.38, .28, .95), b=.02); flach_oben_r(k, WASSER, .285, .28, .84, (1.72, .3)); heuhaufen(k, (-1.6, 0, 1.5), .36); heuballen(k, (-.5, 0, 1.65), .3)
def schleifstein(k, p, r=.2, ry=0, fest=True):
    """Schleifstein im Bock, p = Boden; fest=False dreht sich (Teil grind, nur wenn das alte Modell es hatte: 15)"""
    with k.at(p, ry): [k.beam(EICHE2, (x, 0, e * .13), (x * .2, r + .14, e * .1), .05, .04, 0) for x in (-.2, .2) for e in (1, -1)]; k.box(EICHE2, (0, .0, 0), (.3, .12, .16), b=0)
    with (k.at((p[0], r + .14, p[2])) if fest else k.part('grind', (p[0], r + .14, p[2]), [0, 0, -5])), k.at((0, 0, 0), ry): dreh(k, [0xb9bcc4, 0xa3a7b0, 0xb9bcc4, 0xa3a7b0], [(0, -.05), (r, -.05), (r, .05), (0, .05)], 12, r=(PI / 2, 0, 0)); k.rod(EISEN, (0, 0, -.14), (0, 0, .18), .02, 5); k.beam(EISEN, (0, 0, .17), (0, .1, .17), .025, .025, 0)
# ---------- Truppen: Mitfahrer und Gespanne vereinfachen (gleicher Weg wie in stilextra_altorient.py) ----------
import contextlib
def verschmelzen(k, z, m=0, n0={}, weg=0):
    """Punkte jedes Stücks ab Nummer m auf ein Raster der Weite z zusammenziehen; dünne Stücke, geschützte Zeichen und Beine bleiben. weg = kleinere Stücke ganz weglassen"""
    neu, k.stuecke[m:] = k.stuecke[m:], []
    for cur in {s[0] for s in neu}:
        v, f, col, mat = k.L[cur]; v0, f0 = n0.get(cur, (0, 0)); D = 2 if cur.startswith(('leg', 'wheel')) else 0; NV, NF, NC, NM, G, W = [], [], [], [], {}, {}
        for c, a, n, gr, d, fest in neu:
            if c != cur or not n: continue
            U = sorted({i for g in f[a:a + n] for i in g}); e = sorted(max(v[i][j] for i in U) - min(v[i][j] for i in U) for j in range(3)); duenn = D or e[1] < z * 1.3 or fest and z < .04; b = len(NF); seen = set()
            if e[2] < weg and not D and not (fest and z < .04): continue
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
    vor = getattr(k, '_grob', 0); k._grob = 1
    try: yield k
    finally: FEIN[0] = alt; k._grob = vor
    z and verschmelzen(k, z, m, n0, 0 if alt else .075)
