# Volk 48 Atlanter: eine Meeresstadt an Land. Runde, gewachsene Formen statt Giebel und Tempelfront: Trommeln aus hellem Muschelkalk, Dächer aus gerippten Napfschnecken und Kammmuscheln, Perlmuttkuppeln,
# Türme als gewundene Schneckenhäuser, Nautilushäuser, Säulen mit Korallenästen, Fächermuscheln über den Türen, türkise Leuchtkristalle als Lampen, Boden aus Sand und Muschelplatten. Volksbau: der Kristallbrunnen.
from joseon import *
from volk_atlanter import *
import re
KALK3, SANDB, FEN, DUNK, SCHILF = 0xc3b08f, 0xd8c594, 0xc4f5ee, 0x2c5563, 0xc8b06a                    # Sockelstein, Sandboden, Fensterlicht, dunkler Innenraum, Netzwerk
SCHM = (PERL, 0xe9dcee, 0xf3d9da, 0xd6ecec, PERL2)                       # Perlmuttschimmer
# ====================================================================== Grundformen
def rippen(k, P, n=10, C=(T, PERL), tief=.1, p=(0, 0, 0), a0=0., a1=TAU, innen=None, m=None, schein=KOR2):
    """Gerippter Drehkörper (Napfschnecke, Muscheldach): P = [(r, y), …] von unten nach oben, n Rippen, C = Farben reihum, helle Rippen röten sich zur Spitze hin (schein); innen = Farbe der Unterseite"""
    x, y0, z = p; rad = lambda r, y, i: (lambda a, q: (x + math.sin(a) * r * q, y0 + y, z + math.cos(a) * r * q))(a0 + (a1 - a0) * i / (2 * n), 1 - (tief if i % 2 == 0 else 0)); L = len(P) - 1
    for j in range(n):
        c = C[j % len(C)]
        for q in range(L): f = c if c == T or not schein else mix(c, schein, .85 * (q / max(1, L - 1)) ** 1.4); V = [rad(r, y, 2 * j + i) for r, y in P[q:q + 2] for i in range(3)]; k.add(V, [(i, i + 1, i + 4, i + 3) if P[q + 1][0] > 1e-4 else (i, i + 1, 3) for i in (0, 1)], f, m or mt(c), jit=.04)
    innen and k.add([rad(P[0][0], P[0][1], i) for i in range(2 * n)], [tuple(range(2 * n))[::-1]], innen)
def schnecke(k, R, H, N=4, rho=.68, C=(T, PERL), n=12, p=(0, 0, 0), dreh=0., bauch=1.1, rand=None):
    """Gewundenes Schneckenhaus: ein Band läuft in N Windungen nach oben; C = Farbe des unteren und oberen Bandteils"""
    q = 1 - rho ** N; f = lambda t: (R * rho ** t, H * (1 - rho ** t) / q); x, y0, z = p; W = lambda t, r, y: (lambda a: (x + math.sin(a) * r, y0 + y, z + math.cos(a) * r))(dreh + t * TAU); M = N * n; S = []
    for i in range(M + 1): t = i / n; (r0, a), (r1, b) = f(t), f(t + 1); S.append((W(t, r0 * .9, a), W(t, r0 * bauch * .98, a + (b - a) * .26), W(t, (r0 * .5 + r1 * .5) * bauch * 1.03, a + (b - a) * .68), W(t, r1 * .9, b)))
    for j, c in enumerate((C[1], C[0], C[1])): k.add([q for s in S for q in s[j:j + 2]], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(M)], c if c == T or j else tint(c, .93), mt(c), jit=.05)
    c = rand or C[1]; k.add([W(i / n, R * .9, -.02) for i in range(n + 1)] + [W(i / n, f(i / n)[0] * .9, f(i / n)[1]) for i in range(n + 1)], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], c, mt(c)); two(k, [W(0, R * .9, -.02)] + list(S[0]), [(0, 1, 2, 3, 4)], tint(c, .9) if c != T else T, mt(c)); r, y = f(N); k.cone(KRI if rand is None else rand, (x, y0 + y * .985, z), r * 1.15, r * 2.6 + .06, 6, m='g' if rand is None else 'v')      # vorn die Öffnung der ersten Windung geschlossen
def disc_y(k, c, p, r, n=9, m=None): x, y, z = p; k.add([(x + math.sin(i / n * TAU) * r, y, z + math.cos(i / n * TAU) * r) for i in range(n)], [tuple(range(n))], c, m or mt(c), jit=.02)
def spirale(R, N=1.7, wuchs=.42, n=10, a0=0.):
    """Punkte und Dicken einer Nautiluswindung in der x-y-Ebene, von innen nach außen; Außenradius rund R"""
    M = int(N * n); P, D = [], []
    for i in range(M + 1): t = i / n; s = wuchs ** (N - t); a = a0 + t * TAU; r = R * .62 * s; P.append((math.cos(a) * r, math.sin(a) * r, 0)); D.append(R * .4 * s)
    return P, D
def nautilus(k, R, N=1.8, C=(T, PERL), n=10, breit=1.15, a0=0., wuchs=.38, mund=FEN):
    """Nautilusgehäuse um den Ursprung, Windung in der x-y-Ebene, Streifen im Wechsel; mund = leuchtende Öffnung"""
    P, D = spirale(R, N, wuchs, 11, a0); k.st.append(k.st[-1] @ Matrix.Diagonal((1, 1, breit, 1))); perle(k, KRI2, (0, 0, 0), R * .1, 'g'); schlauch(k, [C[(i // 2) % len(C)] for i in range(len(P) - 1)], P, D, n, anfang=True)
    a, b = V3(P[-2]), V3(P[-1]); d = (b - a).normalized(); u = V3((0, 0, 1)); w = d.cross(u); q = lambda r, h: [tuple(b + d * h + (u * math.cos(i / n * TAU) + w * math.sin(i / n * TAU)) * r) for i in range(n)]; two(k, q(D[-1], 0) + q(D[-1] * 1.12, .05 * R) + q(D[-1] * .8, .02 * R), [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in (0, 1) for i in range(n)], KALK); mund and two(k, q(D[-1] * .82, .015 * R), [tuple(range(n))], mund, 'g'); k.st.pop()
# ====================================================================== Wände, Türen, Fenster
def trommel(k, r, h, y=0., c=KALK, n=14, band=T, sockel=True, bauch=1.03, deckel=None):
    """Runde Wand aus Muschelkalk mit Sockel und Farbband unter dem Dach"""
    P, C = ([(r * 1.12, 0), (r * 1.12, .09), (r * 1.02, .13)], [KALK3, KALK2]) if sockel else ([(r, 0)], []); hh = min(.2, h * .2)
    P += [(r * bauch, h * .45), (r, h - hh - .05), (r * 1.05, h - hh), (r * 1.05, h - .05), (r * 1.09, h)]; C += [c, mix(c, KALK2, .35), KALK2, band, KALK2]; lat(k, P if sockel else P, C if sockel else C, n, (0, y, 0), PI / n, cap=deckel or KALK2)
def tuer(k, z, w=.42, h=.68, c=T, y=0., tief=.3, rahmen=KALK, faecher=True, licht_=True):
    """Runde Tür in dickem Kalkrahmen, darüber eine Fächermuschel"""
    n = 8; B = lambda a, e, q: (math.cos(a) * (w / 2 + e), y + h - w / 2 + math.sin(a) * (w / 2 + e), q); A = [i / n * PI for i in range(n + 1)]; f = w * .2
    I = [(w / 2, y, z)] + [B(a, 0, z) for a in A] + [(-w / 2, y, z)]; O = [(w / 2 + f, y, z + .03)] + [B(a, f, z + .03) for a in A] + [(-w / 2 - f, y, z + .03)]; m = len(I)
    k.add(O + [(a, b, z - tief) for a, b, _ in O], [(i, i + 1, m + i + 1, m + i)[::-1] for i in range(m - 1)], tint(rahmen, .93), jit=.04); k.add([(a, b, z + .03) for a, b, _ in I] + O, [(i, i + 1, m + i + 1, m + i)[::-1] for i in range(m - 1)], rahmen, jit=.04)
    k.add([(a, b, z) for a, b, _ in I], [tuple(range(m))], c, mt(c)); [k.add([(s * .012 - .008, y + .02, z + .008), (s * .012 + .008, y + .02, z + .008), (s * w * .3 + .01, y + h * .8, z + .008), (s * w * .3 - .01, y + h * .8, z + .008)], [(0, 1, 2, 3)], PERL if c == T else T, mt(PERL if c == T else T), jit=0) for s in (-1, 0, 1)]
    licht_ and [perle(k, KRI, (s * w * .16, y + h * .4, z + .02), .025, 'g') for s in (1,)]; faecher and muschel(k, (0, y + h + f * .7, z + .0), w * .62, 4, 1.4, (PERL, T) if c == T else (T, PERL), rx=.12, tief=.3)
def fenster(k, a, y, R, r=.13, c=FEN, rahmen=MESS):
    """Bullauge, a = Winkel um die Trommel"""
    with k.at(P2(a, R, y), a): rng(k, rahmen, (0, 0, -.12), r * 1.32, .19, 9); disc(k, c, (0, 0, .078), r * 1.02, 9, 'g'); kiste(k, rahmen, (0, -r, .08), (.022, 2 * r, .012), ohne=(0, 1, 3)); kiste(k, rahmen, (0, -.011, .08), (2 * r, .022, .012), ohne=(3, 4, 5))
# ====================================================================== Dächer
def perle_auf(k, y, r=.09, c=PERL): lat(k, [(r * .7, 0), (r * .5, r * .5)], MESS, 7, (0, y - r * .3, 0), cap=False); k.ball(c, (0, y + r * 1.05, 0), r, 1, 0, (0, 0, 0), jit=.03)
def napf(k, r, y, h, C=(T, PERL), n=10, spitze=True):
    """Napfschnecke: gerippter Kegel mit leicht geschwungenem Rand"""
    rippen(k, [(r * 1.04, -.05), (r * .98, .03), (r * .66, h * .45), (r * .3, h * .82), (0, h)], n, C, .13, (0, y, 0), innen=KALK3); spitze and perle_auf(k, y + h, r * .1 + .02)
def muscheldach(k, r, y, h, C=(T, PERL), n=12, spitze=True):
    """Hohe gerippte Muschelkuppel"""
    lat(k, [(r * .98, -.06), (r * 1.06, -.02), (r * 1.02, .05)], [KALK2, MESS], 16, (0, y, 0), cap=False); rippen(k, [(r * 1.0, .02), (r * 1.05, h * .22), (r * .93, h * .55), (r * .6, h * .85), (r * .24, h * .98), (0, h)], n, C, .15, (0, y, 0)); spitze and perle_auf(k, y + h, r * .1 + .03)
def perlkuppel(k, r, y, h, n=14, spitze='perle', ring=T):
    """Schimmernde Perlmuttkuppel: jedes Feld eine andere Spur Rosa, Violett, Wasserblau"""
    lat(k, [(r * .98, -.06), (r * 1.1, -.01), (r * 1.08, .07), (r * .99, .1)], [KALK2, ring, ring], n, (0, y, 0), cap=False, m=None); Q = [(r, .08), (r * 1.03, h * .3), (r * .86, h * .64), (r * .5, h * .9), (0, h)]
    for j in range(4): V = [P2(i / n * TAU, q, y + b) for q, b in Q[j:j + 2] for i in range(n)]; [k.add(V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n) if (i + j * 2) % len(SCHM) == s] if j < 3 else [(i, (i + 1) % n, n) for i in range(n) if (i + j) % len(SCHM) == s], c, jit=.03) for s, c in enumerate(SCHM)]
    if spitze == 'perle': perle_auf(k, y + h, r * .1 + .03)
    elif spitze == 'kristall': lat(k, [(r * .22, -.04), (r * .16, .06)], MESS, 8, (0, y + h, 0), cap=False); kristall(k, (0, y + h, 0), r * .15 + .02, r * .62 + .1, KRI, 6)
def igeldach(k, r, y, h, c=0x3f7f92, st=KOR2, n=12, band=T):
    """Seeigelkuppel mit Buckeln und stumpfen Stacheln"""
    lat(k, [(r * .98, -.06), (r * 1.08, -.01), (r * 1.04, .08)], band, n, (0, y, 0), cap=False, m=mt(band)); lat(k, [(r * .98, .06), (r * 1.04, h * .3), (r * .88, h * .62), (r * .5, h * .9), (0, h)], [c, tint(c, 1.15), c, tint(c, 1.15)], n, (0, y, 0)); [rohr(k, st, P2(a, r * q, y + h * v), r * .055, r * .34, 4, .25, (math.cos(a) * e, 0, -math.sin(a) * e), oben=True) for v, q, e, m, o in ((.24, 1.0, 1.35, 9, 0), (.55, .9, .95, 7, .3), (.84, .56, .5, 4, .2)) for a in [o + i / m * TAU for i in range(m)]]; rohr(k, st, (0, y + h * .96, 0), r * .06, r * .36, 4, .25, oben=True)
def faecherkranz(k, r, y, R, n=6, C=(T, PERL), rippe=4, neig=.45, a0=0., tief=.25): [muschel(k, P2(a, r, y), R, rippe, 1.35, C, a, neig, tief=tief, ohren=False) for a in [a0 + i / n * TAU for i in range(n)]]      # Muscheln stehen wie Kronenblätter
def haus(k, p, r, h, dach='napf', ry=0., rd=1.28, hd=.8, fe=(1.1, -1.1, PI), tw=.42, th=.68, etage=False, c=KALK, C=(T, PERL), faecher=True, n=14, band=T, tc=T):
    """Ein Rundhaus: Trommel, Tür, Bullaugen rundum, Dach nach Wahl"""
    with k.at(p, ry):
        trommel(k, r, h, 0, c, n, band); tuer(k, r * 1.05 + .06, tw, th, tc, faecher=faecher); [fenster(k, a, h * (.5 if not etage else .3), r * 1.0, r * .13 + .045) for a in fe]
        if etage: lat(k, [(r * 1.0, h * .52), (r * 1.09, h * .545), (r * 1.0, h * .57)], KALK2, n, ph=PI / n, cap=False); [fenster(k, a, h * .7, r * .99, r * .11 + .04) for a in (0, 1.57, -1.57, PI)]
        q = r * rd
        if dach == 'napf': napf(k, q, h, hd, C)
        elif dach == 'muschel': muscheldach(k, q * .9, h, hd, C)
        elif dach == 'perl': perlkuppel(k, q * .86, h, hd)
        elif dach == 'kristall': perlkuppel(k, q * .86, h, hd, spitze='kristall')
        elif dach == 'igel': igeldach(k, q * .86, h, hd)
        elif dach == 'schnecke': schnecke(k, q * .95, hd, 3, .6, C, 12, (0, h, 0), rand=None)
# ====================================================================== Kleinzeug
def saeule(k, p, h=1.4, r=.1, aeste=True, c=KALK, ball=PERL, kor=KOR, s=1.):
    """Säule wie ein Schneckenstiel: Wulstringe, Farbband, Korallenäste wachsen daran hoch"""
    with k.at(p, 0, s):
        lat(k, [(r * 1.6, 0), (r * 1.6, .07), (r * 1.05, .1), (r * 1.15, h * .3), (r * .95, h * .34), (r * 1.05, h * .6), (r * .9, h * .64), (r * .95, h * .88), (r * 1.5, h * .97), (r * 1.5, h)], [KALK3, KALK2, c, KALK2, T, KALK2, c, KALK2, KALK2], 8, cap=KALK2, m=None)
        if aeste: [(schlauch(k, kor, [P2(a, r * 1.2, .02), P2(a + .4, r * 1.35, h * .28), P2(a + .9, r * 1.2, h * .5)], [.045, .035, .025], 5, ende=True), stange(k, kor, P2(a + .4, r * 1.3, h * .27), P2(a + .1, r * 2.6, h * .46), .028, 4, .8, ende=True), stange(k, kor, P2(a + .7, r * 1.3, h * .4), P2(a + 1.3, r * 2.3, h * .6), .024, 4, .8, ende=True)) for a in (.6, 3.6)]
        ball and k.ball(ball, (0, h + r * 1.1, 0), r * 1.2, 1, 0, (0, 0, 0), jit=.03)
def leuchte(k, p, h=.85, s=1., ry=0.):
    """Laterne: Korallenstiel, darauf eine offene Muschel mit leuchtender Perle"""
    with k.at(p, ry, s): lat(k, [(.11, 0), (.08, .06), (.04, .09)], KALK2, 7); schlauch(k, KOR2, [(0, .05, 0), (.025, h * .45, 0), (0, h * .82, 0)], [.036, .03, .026], 5); stange(k, KOR2, (.02, h * .4, 0), (.12, h * .62, .02), .02, 4, .8, ende=True); muschel(k, (0, h * .82, -.03), .17, 3, 1.4, (T, PERL, T), rx=-.25, tief=.3, ohren=False); lat(k, [(.03, 0), (.075, .035)], KALK2, 6, (0, h * .8, .02), cap=KALK2); k.ball(KRI2, (0, h * .8 + .1, .03), .068, 1, 0, (0, 0, 0), m='g')
def kristalle(k, p, s=1., ry=0., n=3):
    """Gruppe leuchtender Kristalle am Boden"""
    with k.at(p, ry, s): [kristall(k, (x, -.03, z), r, h, KRI if i % 3 != 2 else KRI2, 5, rz, rx) for i, (x, z, r, h, rz, rx) in enumerate(((0, 0, .085, .52, 0, 0), (.13, .04, .06, .34, -.35, .1), (-.1, .08, .055, .28, .35, .3), (.03, -.13, .055, .36, -.1, -.35))[:n + 1])]; lat(k, [(.2, 0), (.16, .05), (.05, .07)], KALK3, 7, (0, 0, .01))
def korallenstock(k, p, s=1., c=KOR, ry=0.):
    with k.at(p, ry, s): k.blob(tint(c, .85), (0, .04, 0), (.15, .08, .13), 0, .1); koralle(k, (0, .04, 0), .5, c, .05, 5, 0, 1., 4); koralle(k, (.09, .03, .06), .32, tint(c, 1.12), .036, 5, 1.2, 1., 2); koralle(k, (-.1, .03, .02), .3, tint(c, 1.12), .036, 5, 2.6, 1., 2)
def seegras(k, p, s=1., c=TANG, n=6):
    with k.at(p, k.R(0, 6), s): [two(k, [(math.cos(a) * .02 + x, 0, z - math.sin(a) * .02), (x - math.cos(a) * .02, 0, z + math.sin(a) * .02), (x * 1.5 - .02, h * .55, z * 1.5 + .03), (x * 1.3 + .05, h, z * 1.6)], [(0, 1, 2), (0, 2, 3)], (c, TANG2)[i % 2]) for i in range(n) for a in [i / n * TAU] for x, z, h in [(math.sin(a) * .09, math.cos(a) * .09, .3 + .16 * (i % 3))]]
def platte(k, p, r=.24, ry=0., c=KALK, c2=0xe2d3b8):
    """Muschelplatte als Trittstein"""
    n = 5; a = 1.7
    with k.at(p, ry): f = lambda i: (lambda b, q: (math.sin(b) * r * q, .062 + (.012 if i % 2 else 0), -r * .35 + math.cos(b) * r * q * 1.15))(-a + 2 * a * i / (2 * n), 1 if i % 2 else .9); [k.add([(0, .058, -r * .45), f(2 * j), f(2 * j + 1), f(2 * j + 2)], [(0, 1, 2), (0, 2, 3)], (c, c2)[j % 2], jit=.03) for j in range(n)]
def weg(k, Q, r=.24): [platte(k, (x, 0, z), r * k.R(.92, 1.08), k.R(-.4, .4)) for x, z in Q]
def becken(k, p, r=.55, h=.2, n=14, c=WASS):
    """Rundes Wasserbecken aus Muschelkalk"""
    with k.at(p): lat(k, [(r * 1.14, 0), (r * 1.14, h * .75), (r * 1.2, h * .8), (r * 1.18, h), (r * .98, h), (r * .95, h * .55)], [KALK2, KALK, T, KALK, KALK2], n, cap=False, m=None); disc_y(k, c, (0, h * .7, 0), r * .98, n); disc_y(k, WASS2, (r * .12, h * .7 + .004, r * .1), r * .55, 9, 'g')
def bogenstrahl(k, a, b, h, r=.05, n=7, c=(WASS2, WASS)):
    """Wasserbogen von a nach b, h = Scheitel über a"""
    a, b = V3(a), V3(b); f = lambda t: a + (b - a) * t + V3((0, h * 4 * t * (1 - t), 0)); schlauch(k, [c[i % 2] for i in range(n)], [tuple(f(i / n)) for i in range(n + 1)], [r * (.8 + .5 * i / n) for i in range(n + 1)], 6, 'g')
def spritzer(k, p, r=.12): x, y, z = p; [rohr(k, 0xf2fdff, (x + math.sin(a) * r * .45, y, z + math.cos(a) * r * .45), r * .22, r * 1.05, 4, 0, (math.cos(a) * .6, 0, -math.sin(a) * .6), m='g') for a in [i / 6 * TAU for i in range(6)]]; disc_y(k, 0xf2fdff, (x, y + .012, z), r, 8, 'g')
def buerger(k, p, ry=0., c=T, s=1., haar=TANG):
    """Atlanter als Bewohner"""
    with k.at(p, ry, s): lat(k, [(.12, .0), (.085, .2), (.095, .34), (.035, .39)], [c, c, PERL], 7, m=None); k.ball(H48, (0, .46, 0), .078, 1, 0, (0, 0, 0)); k.ball(haar, (0, .485, -.018), (.08, .066, .074), 0, 0, (0, 0, 0)); [two(k, [(e * .07, .49, 0), (e * .15, .54, -.04), (e * .16, .46, -.05), (e * .065, .43, 0)], [(0, 1, 2, 3)], KOR2) for e in (1, -1)]; [stange(k, H48, (e * .085, .34, 0), (e * .13, .2, .05), .026, 4, .8) for e in (1, -1)]
def tangfahne(k, p, h=1.9, ry=0., s=1.):
    """Mast mit langem Banner in Spielerfarbe, Dreizackzeichen, oben Fächermuschel"""
    with k.at(p, ry):
        lat(k, [(.11, 0), (.08, .08), (.035, .11)], KALK2, 7); stange(k, TIEF, (0, .05, 0), (0, h, 0), .032, 5, .8); muschel(k, (0, h - .02, 0), .17, 3, 1.4, (PERL, T, PERL), tief=.25); stange(k, MESS, (-.04, h * .93, 0), (.5 * s, h * .93, 0), .018, 4, anfang=True, ende=True); w, l, y = .44 * s, h * .56, h * .92
        V = [(.04 + w * i / 2, y - l * j / 3, .035 * math.sin(j * 1.4 + i)) for j in range(4) for i in range(3)]; two(k, V, [(j * 3 + i, j * 3 + i + 1, j * 3 + i + 4, j * 3 + i + 3) for j in range(3) for i in range(2)], T, 't'); two(k, [V[9], V[10], V[11], (.04 + w * .75, y - l * 1.12, V[10][2]), (.04 + w * .5, y - l * 1.03, V[10][2]), (.04 + w * .25, y - l * 1.12, V[10][2])], [(0, 1, 4, 5), (1, 2, 3, 4)], PERL)
        for e in (1, -1):
            with k.at((.04 + w * .5, y - l * .46, e * .05 + .01), 0 if e > 0 else PI): dreizack_zeichen(k, w * .8)
def tier(k, p, ry=0., c=0xa9c9c4, s=1., decke_=True, fin=T):
    """Stehendes Flossenpferd ohne bewegliche Teile"""
    alt = k.part; k.part = lambda n, q: k.at(q)
    try:
        with k.at(p, ry, s):
            if decke_: ross48(k, c, fin)
            else: pferd(k, c, tint(c, .72), huf=TIEF, maehne=None); flosse(k, [(0, .56, .13), (0, .655, .2), (0, .745, .275), (0, .8, .35)], [(0, .6, .0), (0, .75, .075), (0, .885, .19), (0, .915, .33)], fin, .4)
    finally: k.part = alt
def ziel(k, p, ry=0., r=.34):
    """Zielscheibe: runde Muschelscheibe auf Korallenständer"""
    with k.at((p[0], p[1] + .6, p[2]), ry + PI): disc(k, T, (0, 0, .075), r * 1.05, 11)
    with k.at(p, ry):
        [stange(k, KOR, (e * .22, 0, .02), (e * .06, .95, -.06), .035, 4) for e in (1, -1)]; stange(k, KOR, (0, 0, -.36), (0, .8, -.06), .03, 4); y = .6; [rng(k, c, (0, y, z), q, d, 11) for c, q, z, d in ((KALK2, r * 1.1, -.04, .08), (PERL, r, .035, .015))]; disc(k, PERL, (0, y, .05), r, 11); disc(k, T, (0, y, .056), r * .74, 11); disc(k, PERL, (0, y, .062), r * .46, 9); disc(k, KOR, (0, y, .068), r * .2, 7); [(stange(k, KALK2, (x, y + b, .06), (x * 1.3, y + b + .08, .4), .011, 3), two(k, [(x * 1.3, y + b + .11, .4), (x * 1.3, y + b + .05, .4), (x * 1.22, y + b + .06, .3)], [(0, 1, 2)], T, 't')) for x, b in ((.08, .05), (-.1, -.08))]
def dreizackstand(k, p, ry=0.):
    """Ständer mit drei Dreizacken und Muschelschild"""
    with k.at(p, ry):
        [stange(k, KOR, (s * .42, 0, 0), (s * .4, .62, 0), .04, 5, .85) for s in (1, -1)]; stange(k, KOR, (-.46, .56, 0), (.46, .56, 0), .03, 4, anfang=True, ende=True)
        for x in (-.28, -.05, .18): stange(k, TIEF, (x, 0, .16), (x, 1.0, -.1), .016, 4); zacke(k, (x, 1.0, -.1), -.25, .85, MESS)
        muschelschild(k, (.36, .3, .13), 0, .18, 5)
def puppe(k, p, ry=0.):
    """Übungspuppe aus Seegras"""
    with k.at(p, ry): stange(k, KOR, (0, 0, 0), (0, .5, 0), .04, 5); lat(k, [(.1, .32), (.16, .52), (.12, .74)], SCHILF, 8); stange(k, KOR, (-.36, .64, 0), (.36, .64, 0), .03, 4, anfang=True, ende=True); k.ball(SCHILF, (0, .86, 0), .12, 1, .02); lat(k, [(.162, .48), (.166, .56)], T, 8, cap=False, m='t'); lat(k, [(.13, .9), (.1, .98), (0, 1.02)], KOR, 7)
def amphore(k, p, s=1., c=KALK, band=T): lat(k, [(.06, 0), (.12, .1), (.13, .2), (.06, .3), (.075, .36)], [c, band, c, KALK2], 8, p, cap=DUNK, m=None, s=s)
def fangkorb(k, p, s=1., C=(KOR2, 0xa9d6e0, SAND48)):
    with k.at(p, 0, s): lat(k, [(.14, 0), (.19, .12), (.2, .2)], [SCHILF, tint(SCHILF, .85)], 9, cap=0x6f8a86); [fischlein(k, (math.sin(a) * .08, .235, math.cos(a) * .08), a + 1.2, 1.25, C[i % 3], 1.3) for i, a in enumerate((.3, 1.9, 3.4, 5.1))]
def perlschale(k, p, s=1., c=PERL):
    with k.at(p, 0, s): lat(k, [(.05, 0), (.13, .05), (.19, .13)], [KALK2, T], 9, cap=TIEF, m=None); [k.ball(q, (x, .16, z), .048, 0, 0, m='v') for x, z, q in ((0, 0, c), (.08, .03, ROSE), (-.06, .06, c), (-.03, -.08, PERL2), (.05, -.07, c))]
def boden(k, w=4.4, d=4.4, c=SANDB): bod(k, w, d, c, 16, 2, 2); [disc_y(k, mix(c, KALK, .4), (x * w * .33, .05, z * d * .33), .32, 8) for x, z in ((-1, .8), (1, -.9), (.9, .75))]; [seegras(k, (x * w * .43, 0, z * d * .42), 1.) for x, z in ((-1, -1), (1, -.95), (-.98, .5))]; stern(k, (w * .4, .05, d * .36), .1, KOR, 0, -PI / 2)
def feuerbecken(k, p, s=1.):
    """Blaue Glut in einer Muschelschale"""
    with k.at(p, 0, s): lat(k, [(.13, 0), (.07, .09), (.08, .2)], KALK2, 8); lat(k, [(.08, .18), (.25, .32), (.29, .4), (.22, .37)], [T, T, KALK], 10, cap=DUNK, m=None); [k.cone(c, (x, .34, z), .065, q, 5, m='g') for x, z, q, c in ((0, 0, .32, KRI), (.09, .05, .2, KRI2), (-.07, .06, .22, WASS2), (0, -.09, .2, KRI2))]; k.mark('fire', (0, .42, 0))
# ====================================================================== Haupthaus
def hall_0_48(k):                                                       # große Muschelkuppel mit Fächerportal, Napfhütte, Schneckenturm
    boden(k, 5.8, 5.6); haus(k, (0, 0, -.6), 1.2, 1.35, 'muschel', rd=1.22, hd=1.5, fe=(.85, -.85, 1.75, -1.75, 2.6, -2.6), tw=.66, th=1.0, faecher=False); muschel(k, (0, 1.12, .82), .62, 6, 1.45, (T, PERL), rx=.2, tief=.3); [saeule(k, (s * .72, 0, .92), 1.1, .085) for s in (1, -1)]
    haus(k, (-2.0, 0, .45), .5, .62, 'napf', .5, hd=.62, tw=.3, th=.48, rd=1.35, fe=(1.5, -1.5, PI))
    with k.at((2.02, 0, .15), -.4): trommel(k, .42, .75); tuer(k, .5, .28, .5); fenster(k, 1.6, .42, .42, .08); fenster(k, -1.6, .42, .42, .08); schnecke(k, .52, 1.25, 4, .66, (T, PERL), 12, (0, .75, 0))
    becken(k, (.95, 0, 1.75), .42, .2); weg(k, ((0, 1.1), (-.08, 1.6), (-.2, 2.1)), .27); feuerbecken(k, (-.95, 0, 1.75), 1.); kristalle(k, (2.35, 0, 1.35), 1.2, .5); kristalle(k, (-2.35, 0, -.95), 1.1); korallenstock(k, (1.75, 0, -1.75), 1.3); korallenstock(k, (-1.7, 0, -1.9), 1.1, KOR2, 1.); tangfahne(k, (-1.75, 0, 1.75), 2.1); buerger(k, (-.35, 0, 1.75), .4, T, 1.1); k.mark('spots', (0, 0, 1.4), PI)
def saeulenkranz(k, r, y, h, n, c=KALK2, rs=.06):
    """Umlaufende Galerie: kleine Säulen, darauf ein Ring"""
    for i in range(n): x, _, z = P2((i + .5) / n * TAU, r); lat(k, [(rs * 1.5, 0), (rs, .05), (rs * 1.1, h * .5), (rs, h - .06), (rs * 1.6, h)], [KALK2, PERL, T, KALK2], 6, (x, y, z), cap=False, m=None)
    lat(k, [(r * .9, y + h), (r * 1.1, y + h), (r * 1.13, y + h + .05), (r * 1.1, y + h + .12)], [KALK3, KALK2, KALK], n * 2, cap=c)
def hall_1_48(k):                                                       # zweistöckige Perlmutthalle mit Säulengalerie, zwei Schneckentürme
    boden(k, 5.9, 5.8)
    with k.at((0, 0, -.65)):
        trommel(k, 1.38, 1.3, n=16, deckel=KALK2); [fenster(k, a, .72, 1.4, .15) for a in (.85, -.85, 1.6, -1.6, 2.4, -2.4, PI)]; tuer(k, 1.52, .72, 1.05, faecher=False); saeulenkranz(k, 1.18, 1.3, .62, 10); lat(k, [(.92, 1.3), (.92, 1.95)], KALK, 14, cap=False); [fenster(k, a, 1.62, .9, .12) for a in [i / 5 * TAU for i in range(5)]]; perlkuppel(k, 1.22, 2.05, 1.05, 16, 'kristall'); faecherkranz(k, 1.42, 1.24, .4, 12, (T, PERL), 3, .5, PI / 12)
    muschel(k, (0, 1.18, .95), .7, 6, 1.45, (T, PERL), rx=.2, tief=.3); [saeule(k, (s * .82, 0, 1.08), 1.2, .095) for s in (1, -1)]
    for s in (1, -1):
        with k.at((s * 2.1, 0, .3), -s * .35): trommel(k, .46, 1.05); tuer(k, .54, .3, .54); fenster(k, 1.6, .55, .46, .09); fenster(k, -1.6, .55, .46, .09); fenster(k, PI, .55, .46, .09); schnecke(k, .57, 1.5, 4, .66, (T, PERL) if s > 0 else (PERL, T), 12, (0, 1.05, 0))
    weg(k, ((0, 1.25), (.05, 1.75), (-.05, 2.3)), .28); [leuchte(k, (s * .95, 0, 1.95), 1.0, 1.1) for s in (1, -1)]; [tangfahne(k, (s * 1.6, 0, 1.65), 2.3, 0 if s > 0 else PI) for s in (1, -1)]; becken(k, (-2.05, 0, 1.9), .36, .18); kristalle(k, (2.3, 0, 1.9), 1.2); korallenstock(k, (2.2, 0, -1.6), 1.4); korallenstock(k, (-2.2, 0, -1.5), 1.3, KOR2, 2.); kristalle(k, (-1.4, 0, -2.3), 1.1, 1.); buerger(k, (.5, 0, 1.75), -.5, T, 1.1); buerger(k, (-.55, 0, 2.15), .5, KALK, 1.1, KOR); k.mark('spots', (0, 0, 1.55), PI)
def hall_2_48(k):                                                       # Muschelpalast: Doppelkuppel mit Fächerkrone, vier Schneckentürme, Wasserspiele
    boden(k, 6.0, 6.0)
    with k.at((0, 0, -.6)):
        trommel(k, 1.5, 1.5, n=18, deckel=KALK2); [fenster(k, a, .8, 1.52, .16) for a in (.8, -.8, 1.57, -1.57, 2.35, -2.35, PI)]; tuer(k, 1.64, .8, 1.2, faecher=False); saeulenkranz(k, 1.3, 1.5, .7, 12); lat(k, [(1.02, 1.5), (1.02, 2.25)], KALK, 16, cap=False); [fenster(k, a, 1.86, 1.0, .13) for a in [i / 6 * TAU for i in range(6)]]
        muscheldach(k, 1.3, 2.38, 1.35, (T, PERL), 14, False); lat(k, [(.42, 3.55), (.4, 3.95), (.48, 4.02)], [KALK, KALK2], 10, cap=KALK2); faecherkranz(k, .36, 3.96, .42, 6, (T, PERL, T), 3, .3); kristall(k, (0, 3.95, 0), .2, 1.05, KRI, 6); [kristall(k, P2(a, .17, 3.95), .09, .5, KRI2, 5, -math.sin(a) * .3, math.cos(a) * .3) for a in (.5, 2.6, 4.7)]; faecherkranz(k, 1.55, 1.44, .42, 13, (T, PERL), 3, .5, PI / 13)
    muschel(k, (0, 1.36, 1.12), .85, 7, 1.45, (T, PERL), rx=.2, tief=.3); [saeule(k, (s * .95, 0, 1.25), 1.4, .11) for s in (1, -1)]
    for s in (1, -1):
        with k.at((s * 2.12, 0, .35), -s * .35): trommel(k, .5, 1.35, n=12); tuer(k, .58, .32, .58); [fenster(k, a, .85, .5, .095) for a in (0, 1.6, -1.6, PI)]; schnecke(k, .63, 1.8, 5, .7, (T, PERL), 12, (0, 1.35, 0))
        with k.at((s * 1.85, 0, -1.75)): trommel(k, .44, 1.0, n=12); [fenster(k, a, .6, .44, .09) for a in (s * 1.57, PI, s * 2.4)]; perlkuppel(k, .52, 1.0, .62, 12)
        becken(k, (s * 1.55, 0, 2.05), .42, .2); lat(k, [(.1, .05), (.06, .3), (.14, .42)], KALK, 8, (s * 1.55, 0, 2.05), cap=WASS2); [bogenstrahl(k, (s * 1.55 + P2(a, .1)[0], .42, 2.05 + P2(a, .1)[2]), (s * 1.55 + P2(a, .3)[0], .16, 2.05 + P2(a, .3)[2]), .14, .022, 4) for a in (.4, 2.5, 4.6)]
        tangfahne(k, (s * 2.5, 0, 1.35), 2.6, 0 if s < 0 else PI, 1.05); leuchte(k, (s * .72, 0, 1.95), 1.1, 1.15)
    weg(k, ((0, 1.4), (.06, 1.9), (-.04, 2.45)), .3); kristalle(k, (-2.55, 0, -.75), 1.3, 1.); kristalle(k, (2.6, 0, -.7), 1.3); korallenstock(k, (0, 0, -2.6), 1.4); korallenstock(k, (2.65, 0, 2.35), 1.1, KOR2); buerger(k, (.45, 0, 2.35), -.4, T, 1.1); buerger(k, (-.5, 0, 2.2), .6, KALK, 1.1, KOR); k.mark('spots', (0, 0, 1.75), PI)
# ====================================================================== Wohnhäuser
def klein_(k, c=SANDB): bod(k, 2.85, 2.85, c, 14, 1, 1); seegras(k, (-1.15, 0, -.95), .9); disc_y(k, mix(c, KALK, .4), (.9, .05, .8), .22, 8)
def fhome_48_0(k):                                                      # Napfschneckenhütte
    klein_(k); haus(k, (0, 0, -.12), .64, .6, 'napf', rd=1.42, hd=.85, fe=(1.3, -1.3, PI), tw=.36, th=.54); leuchte(k, (.72, 0, .78), .65); kristalle(k, (-.9, 0, .7), .65); weg(k, ((0, .95),), .19); fangkorb(k, (1.0, 0, -.5), .9); k.mark('spots', (0, 0, 1.05), PI)
def fhome_48_0_b(k):                                                    # halb offene Riesenmuschel, innen leuchtet die Perle
    klein_(k); z = -.15
    with k.at((0, 0, z)):
        trommel(k, .8, .46, n=15); [fenster(k, a, .24, .82, .085) for a in (1.3, -1.3, 2.3, -2.3, PI)]; muschel(k, (0, .44, -.72), 1.42, 7, 1.25, (T, PERL), rx=1.08, tief=-.34, ohren=False)
        [stange(k, KOR, P2(a, .72, .42), P2(a, .74, 1.1), .05, 5, .8) for a in (.85, -.85)]; lat(k, [(.5, .44), (.52, .95)], KALK, 12, (0, 0, -.12), cap=False); [fenster(k, a, .7, .62 if 0 else .52, .1) for a in ()]; tuer(k, .92, .36, .56, faecher=False, tief=.2); k.ball(PERL, (0, .62, .52), .16, 1, 0, (0, 0, 0), jit=.03); [stange(k, KALK2, P2(a, .52, .44), P2(a, .5, 1.0), .06, 5) for a in (2.4, -2.4)]
    [fenster(k, a, .72, .45, .1) for a in ()]; [(rng(k, MESS, (s * .3, .7, .24), .12, .06, 8), disc(k, FEN, (s * .3, .7, .305), .1, 8, 'g')) for s in (1, -1)]
    k.ball(PERL, (.95, .14, .62), .15, 1, 0, (0, 0, 0)); leuchte(k, (-.85, 0, .75), .62); weg(k, ((0, 1.02),), .19); k.mark('spots', (0, 0, 1.12), PI)
def fhome_48_0_c(k):                                                    # bewohntes Schneckenhaus
    klein_(k)
    with k.at((0, 0, -.12)): schnecke(k, .85, 1.45, 4, .62, (T, KALK), 14, (0, .05, 0), PI, 1.08); lat(k, [(.86, 0), (.84, .08)], KALK3, 14, cap=False); tuer(k, .92, .38, .6); [fenster(k, a, .42, .8, .1) for a in (1.35, -1.35, PI)]
    korallenstock(k, (-.95, 0, .6), .7); amphore(k, (.85, 0, .75), .9); amphore(k, (1.05, 0, .55), .75, ROSE); weg(k, ((0, 1.05),), .19); k.mark('spots', (0, 0, 1.12), PI)
def fhome_48_1(k):                                                      # Perlmutthaus mit Napfanbau
    klein_(k); haus(k, (-.15, 0, -.18), .74, .95, 'perl', rd=1.24, hd=.75, fe=(1.2, -1.2, PI), tw=.42, th=.66); haus(k, (.92, 0, .28), .32, .42, 'napf', -.4, rd=1.4, hd=.42, fe=(1.5, PI), tw=.2, th=.34, faecher=False, n=10); leuchte(k, (-.95, 0, .72), .8); weg(k, ((-.15, 1.0),), .19); kristalle(k, (.75, 0, -.95), .8); k.mark('spots', (0, 0, 1.12), PI)
def fhome_48_1_b(k):                                                    # hohes Haus mit Schneckendach und Balkon
    klein_(k); haus(k, (0, 0, -.2), .64, 1.25, 'schnecke', rd=1.35, hd=1.15, fe=(1.4, -1.4, PI), tw=.38, th=.6, etage=True, faecher=False)
    with k.at((0, 0, -.2)): lat(k, [(.1, .64), (.32, .78), (.34, .83)], [KALK2, T], 9, (0, 0, .7), cap=KALK, m=None); [stange(k, KOR, (x, .83, .7 + z), (x, 1.0, .7 + z), .02, 4) for x, z in ((-.3, .1), (.3, .1), (0, .32), (-.21, .25), (.21, .25))]; schlauch(k, T, [(-.31, 1.0, .72), (-.21, 1.01, .96), (0, 1.01, 1.03), (.21, 1.01, .96), (.31, 1.0, .72)], [.026] * 5, 4, 't')
    leuchte(k, (.82, 0, .72), .7); fangkorb(k, (-.95, 0, .55), 1.); weg(k, ((0, 1.1),), .19); korallenstock(k, (-.95, 0, -.65), .8, KOR2); k.mark('spots', (0, 0, 1.15), PI)
def fhome_48_1_c(k):                                                    # Nautilushaus: das Gehäuse steht hochkant auf einem Kalkrund, unten die Tür
    klein_(k); trommel(k, .74, .62, n=14); tuer(k, .86, .4, .56, faecher=False); [fenster(k, a, .32, .75, .1) for a in (1.0, -1.0, 2.2, -2.2, PI)]
    with k.at((-.1, 1.36, -.05)): nautilus(k, 1.32, 2.2, (T, PERL), 11, .95, .1, .4)
    leuchte(k, (-.8, 0, .8), .75); kristalle(k, (1.0, 0, .3), .8); amphore(k, (.75, 0, .85), .8); weg(k, ((0, 1.1),), .19); k.mark('spots', (0, 0, 1.15), PI)
def fhome_48_2(k):                                                      # Doppelhaus: Muschelkuppel und Schneckenturm, Brücke
    klein_(k); haus(k, (-.38, 0, -.22), .7, 1.4, 'muschel', rd=1.26, hd=.95, fe=(1.3, -1.3, PI), tw=.42, th=.66, etage=True)
    with k.at((.82, 0, .02), -.2): trommel(k, .36, 1.0, n=11); tuer(k, .43, .24, .44, faecher=False); fenster(k, 1.5, .6, .36, .075); fenster(k, PI, .6, .36, .075); schnecke(k, .46, 1.0, 4, .64, (PERL, T), 11, (0, 1.0, 0))
    leuchte(k, (.3, 0, .9), .75); kristalle(k, (-1.15, 0, .55), .75); weg(k, ((-.38, .95), (-.2, 1.22)), .18); korallenstock(k, (.95, 0, -.85), .8); k.mark('spots', (0, 0, 1.2), PI)
def fhome_48_2_b(k):                                                    # Seeigelhaus mit Säulengang
    klein_(k)
    with k.at((0, 0, -.2)): trommel(k, .82, .8, n=14, deckel=KALK2); tuer(k, .92, .4, .6, faecher=False); [fenster(k, a, .42, .82, .11) for a in (1.2, -1.2, 2.2, -2.2, PI)]; saeulenkranz(k, .72, .8, .48, 8, rs=.045); lat(k, [(.52, .8), (.52, 1.3)], KALK, 12, cap=False); [fenster(k, a, 1.04, .5, .09) for a in (0, 1.57, PI, -1.57)]; igeldach(k, .78, 1.42, .72)
    leuchte(k, (-.92, 0, .75), .75); perlschale(k, (.9, 0, .72), .95); weg(k, ((0, 1.08),), .19); kristalle(k, (1.1, 0, -.75), .7); k.mark('spots', (0, 0, 1.15), PI)
def fhome_48_2_c(k):                                                    # Fächerhaus: hinter der Kuppel stehen drei hohe Kammmuscheln
    klein_(k); haus(k, (0, 0, -.12), .72, 1.35, 'kristall', rd=1.2, hd=.6, fe=(1.25, -1.25, PI), tw=.42, th=.68, etage=True)
    with k.at((0, 0, -.12)): muschel(k, (0, 1.2, -.62), 1.2, 6, 1.2, (T, PERL), rx=-.14, tief=.2, ohren=False); [muschel(k, (s * .6, 1.05, -.38), .8, 4, 1.2, (PERL, T), s * .75, -.1, tief=.22, ohren=False) for s in (1, -1)]; [saeule(k, (s * .42, 0, .92), .78, .05, False, s=1.) for s in (1, -1)]
    leuchte(k, (.95, 0, .65), .75); korallenstock(k, (-.98, 0, .55), .75); weg(k, ((0, 1.12),), .19); k.mark('spots', (0, 0, 1.2), PI)
# ====================================================================== Kristallbrunnen
def uniq_48(k):
    """Kristallbrunnen: Stufenrund, Ring aus neun Korallensäulen mit Muschelbögen, große Schale, darüber der schwebend gefasste Riesenkristall, drei Wasserbögen in drei Muschelbecken"""
    k.ao = 1.; bod(k, 4.5, 4.5, SANDB, 18, 1, 1)
    lat(k, [(2.05, 0), (2.05, .1), (1.98, .13), (1.86, .13), (1.86, .23), (1.8, .26)], [KALK3, KALK2, KALK, KALK3, KALK2], 24, cap=KALK); n = 9
    [k.add([P2(a - .08, .95, .266), P2(a - .16, 1.72, .266), P2(a + .16, 1.72, .266), P2(a + .08, .95, .266)], [(0, 1, 2, 3)], T, 't', jit=.02) for a in [(i + .5) / n * TAU for i in range(n)]]
    for i in range(n):                                                  # Säulenring; vorn bleibt der Blick frei
        a = (i + .5) / n * TAU; b = a + TAU / n; x, _, z = P2(a, 1.62); saeule(k, (x, .26, z), 1.0, .1, True, KALK, None, (KOR, KOR2)[i % 2], 1.); lat(k, [(.16, 0), (.19, .05), (.12, .12)], [MESS, KALK2], 8, (x, 1.24, z)); k.ball((PERL, ROSE)[i % 2], (x, 1.49, z), .15, 1, 0, (0, 0, 0), jit=.03)
        m = (a + b) / 2; tor = (i + 1) % 3 == 0; A, B = V3(P2(a, 1.62, 1.2)), V3(P2(b, 1.62, 1.2)); f = lambda t: tuple(A.lerp(B, t) + V3((0, (-.2 if tor else .2) * math.sin(t * PI), 0))); schlauch(k, [KALK, T, T, KALK], [f(t) for t in (0, .28, .5, .72, 1)], [.07, .065, .065, .065, .07], 6, None); tor or muschel(k, tuple(V3(f(.5)) + V3((0, .02, 0))), .32, 4, 1.35, (T, PERL), m, .12, tief=.25)      # unter den Wasserbögen hängen die Bögen durch
    # Sockel und Schale
    lat(k, [(.95, .26), (.95, .4), (.88, .44)], [KALK2, T], 16, cap=False, m=None); disc_y(k, WASS, (0, .4, 0), .92, 16); [disc_y(k, WASS2, P2(a, .62, .405), .16, 8, 'g') for a in (.5, 2.6, 4.7)]
    lat(k, [(.42, .38), (.3, .6), (.26, .85), (.4, 1.08)], [KALK2, KALK, T], 12, cap=False, m=None); [schlauch(k, KOR, [P2(a, .42, .4), P2(a + .5, .36, .7), P2(a + .9, .46, 1.02), P2(a + 1.0, .72, 1.22)], [.07, .055, .05, .03], 5, ende=True) for a in [i / 6 * TAU for i in range(6)]]
    rippen(k, [(.36, 1.02), (.8, 1.16), (1.12, 1.4), (1.22, 1.56)], 12, (T, PERL), .07); rippen(k, [(1.2, 1.56), (1.05, 1.44)][::1], 12, (KALK, KALK2), .07) if 0 else None; two(k, [P2(i / 24 * TAU, r * (1 if i % 2 else .93), y) for r, y in ((1.22, 1.56), (1.06, 1.45)) for i in range(24)], [(i, (i + 1) % 24, 24 + (i + 1) % 24, 24 + i) for i in range(24)], PERL); disc_y(k, WASS, (0, 1.47, 0), 1.06, 20); disc_y(k, WASS2, (0, 1.476, 0), .72, 14, 'g')
    # Kristall in Bronzekralle
    lat(k, [(.42, 1.46), (.3, 1.6), (.34, 1.74), (.24, 1.8)], [MESS, MESS2, MESS], 10, cap=MESS2); [schlauch(k, MESS, [P2(a, .28, 1.68), P2(a, .56, 1.98), P2(a, .6, 2.4), P2(a, .44, 2.72)], [.06, .055, .045, .015], 5) for a in (PI / 3, PI, -PI / 3)]
    kristall(k, (0, 1.76, 0), .5, 2.8, KRI, 6, fuss=.22, ry=.3); [kristall(k, P2(a, .26, 1.76), .13, .85 + .14 * (i % 2), (KRI2, KRI)[i % 2], 5, -math.sin(a) * .55, math.cos(a) * .55) for i, a in enumerate([.0, 1.25, 2.1, 4.2, 5.0])]
    lat(k, [(.53, 2.94), (.56, 2.99), (.53, 3.04)], MESS, 12, cap=False) if 0 else None
    for a in (0, TAU / 3, -TAU / 3):                                    # Delfinspeier am Rand, Bogen in das Muschelbecken davor
        x, _, z = P2(a, 1.16)
        with k.at((x, 1.55, z), a): schlauch(k, [0x5f9fb8, 0x6fb0c6, 0x6fb0c6, 0x8cc6d6], [(0, -.12, -.3), (0, .1, -.2), (0, .2, .0), (0, .13, .17), (0, .06, .3)], [.03, .085, .1, .075, .03], 7, ende=True); flosse(k, [(0, .2, -.1), (0, .27, .02)], [(0, .4, -.16), (0, .33, -.02)], T, .3); two(k, [(0, -.1, -.3), (.14, -.16, -.38), (.03, -.13, -.34), (-.03, -.13, -.34), (-.14, -.16, -.38)], [(0, 1, 2), (0, 3, 4)], 0x5f9fb8)
        bogenstrahl(k, P2(a, 1.46, 1.6), P2(a, 1.96, .3), .34, .062, 7); q = P2(a, 1.95, .1)
        with k.at(q, a): rippen(k, [(.16, .0), (.3, .06), (.38, .2)], 8, (PERL, T), .08); disc_y(k, WASS, (0, .15, 0), .33, 12)
        spritzer(k, (q[0], .27, q[2]), .15)
    [leuchte(k, P2(a, 2.0, .08), .7, 1.) for a in (.55, -.55)]; [kristalle(k, P2(a, 2.0, .05), .85, a) for a in (1.4, -1.4, 2.75, -2.75)]; buerger(k, (.62, .26, 1.45), PI + .4, T, .95); buerger(k, (-.75, 0, 2.0), 2.6, KALK, .95, KOR); k.mark('spots', (0, 0, 2.35), PI)
# ====================================================================== Militär
def muschelhalle(k, l, r, n=3, C=(T, PERL), y=.5):
    """Halle wie eine Reihe hintereinander aufgestellter Kammmuscheln längs x, Rückwand geschlossen"""
    b = l / n; trog = [(-l / 2, 0), (l / 2, 0)]; lat(k, [(1.0, 0), (1.0, .1)], KALK3, 4, cap=KALK3, s=.001) if 0 else None
    k.box(KALK, (0, 0, 0), (l, y + .22, r * 1.5), b=.06); k.box(KALK3, (0, 0, 0), (l + .12, .12, r * 1.5 + .12), b=0); k.box(T, (0, y + .06, 0), (l + .04, .12, r * 1.5 + .04), b=0, m='t'); [lat(k, [(r * .62, 0), (r * .64, y + .2)], KALK, 10, (e * l / 2, 0, 0), cap=KALK2) for e in (1, -1)]
    for i in range(n):
        x = -l / 2 + b * (i + .5); [muschel(k, (x, y + .16, -s * r * .1 + s * r * .72), r * 1.12 * (1 if i % 2 else .92), 5, 1.2, C, 0 if s > 0 else PI, -.62, tief=.3, ohren=False, seiten=2) for s in (1, -1)]
def turm(k, r, h, hd, C=(T, PERL), N=4, fe=((0, .62),), n=12, tuer_=True):
    """Schneckenturm"""
    trommel(k, r, h, n=n); tuer_ and tuer(k, r * 1.05 + .06, r * .62, r * 1.15, faecher=False); [fenster(k, a, h * y, r * 1.0, r * .19) for a, y in fe]; schnecke(k, r * 1.26, hd, N, .66, C, n, (0, h, 0))
def n48_barracks_0(k):                                                  # Fächerhalle, Dreizackständer, Puppen
    boden(k)
    with k.at((0, 0, -.95)): muschelhalle(k, 2.7, .72, 3, y=.6); tuer(k, .62, .52, .74, faecher=False); [(rng(k, MESS, (s * .88, .48, .5), .17, .08, 9), disc(k, FEN, (s * .88, .48, .585), .13, 9, 'g')) for s in (1, -1)]
    for x in (-.8, 0, .8):
        with k.at((x, .48, -1.45), PI): rng(k, MESS, (0, 0, .0), .17, .08, 9); disc(k, FEN, (0, 0, .085), .13, 9, 'g')
    dreizackstand(k, (-1.3, 0, .35), .15); puppe(k, (1.15, 0, .75), -.4); puppe(k, (.55, 0, 1.45), -.6); weg(k, ((0, .1), (.02, .6), (-.05, 1.1)), .25); feuerbecken(k, (-.65, 0, 1.4), .9); tangfahne(k, (-1.75, 0, 1.45), 1.95); kristalle(k, (1.85, 0, -.35), 1.); korallenstock(k, (1.8, 0, 1.55), .9); buerger(k, (-1.0, 0, 1.15), .5, T, 1.05); k.mark('spots', (.1, 0, 1.1), PI)
def n48_barracks_1(k):                                                  # Kriegshalle: große Fächer, zwei Schneckentürme mit Kristall, Muschelwall
    boden(k, 4.5, 4.5)
    with k.at((0, 0, -1.0)):
        muschelhalle(k, 2.3, .85, 3, y=.85); tuer(k, .72, .62, .95, faecher=False); muschel(k, (0, 1.0, .72), .46, 5, 1.45, (PERL, KOR), rx=.1, tief=.3); [(rng(k, MESS, (s * .75, .62, .6), .18, .08, 9), disc(k, FEN, (s * .75, .62, .685), .14, 9, 'g')) for s in (1, -1)]
        for x in (-.7, 0, .7):
            with k.at((x, .62, -.6), PI): rng(k, MESS, (0, 0, .0), .17, .08, 9); disc(k, FEN, (0, 0, .085), .13, 9, 'g')
    for s in (1, -1):
        with k.at((s * 1.68, 0, -.75)): turm(k, .42, 1.5, 1.25, (T, PERL), 4, ((0, .72), (s * 1.57, .55), (PI, .62)))
        for i in range(3): muschel(k, (s * 2.0, .0, .2 + i * .52), .46, 4, 1.35, (T, PERL) if i % 2 else (PERL, T), s * PI / 2, 0, tief=.18)
    dreizackstand(k, (-1.05, 0, .55), .2); dreizackstand(k, (1.05, 0, .55), -.2); puppe(k, (1.0, 0, 1.6), -.5); puppe(k, (-1.0, 0, 1.65), .5); [tangfahne(k, (s * .62, 0, .15), 2.1, 0 if s > 0 else PI, .8) for s in (1, -1)]; weg(k, ((0, .2), (0, .75), (.05, 1.3)), .26); buerger(k, (.42, 0, 1.45), -.3, T, 1.05); k.mark('spots', (0, 0, 1.3), PI)
def pavillon(k, r, h, hd, dach='napf', n=6, frei_=0., C=(T, PERL), boden_=True, stuetz=KALK):
    """Offenes Rund auf Korallensäulen"""
    boden_ and lat(k, [(r * 1.08, 0), (r * 1.08, .07), (r * 1.02, .1)], [KALK3, KALK2], 16, cap=KALK)
    for i in range(n): x, _, z = P2((i + .5) / n * TAU, r * .86); saeule(k, (x, .08, z), h - .08, .06, False, stuetz, None); koralle(k, (x, .08, z), .5, KOR, .035, 4, i * 1.7, 1., 2)
    lat(k, [(r * .8, h - .04), (r * .98, h - .02), (r * .98, h + .06)], [KALK2, T], 16, cap=False, m=None); napf(k, r * 1.2, h + .04, hd, C) if dach == 'napf' else muscheldach(k, r * 1.08, h + .06, hd, C) if dach == 'muschel' else perlkuppel(k, r * 1.0, h + .06, hd)
def koecherfass(k, p):
    with k.at(p): lat(k, [(.16, 0), (.18, .12), (.17, .34)], [KALK, T], 9, cap=DUNK, m=None); [(stange(k, KALK2, (x, .3, z), (x * 2.2, .74, z * 2.2), .012, 3), two(k, [(x * 2.0, .7, z * 2.0), (x * 2.35, .78, z * 2.0), (x * 1.9, .58, z * 1.9)], [(0, 1, 2)], T, 't')) for x, z in ((.05, 0), (-.04, .05), (0, -.06), (.03, .06))]
def bogenstand(k, p, ry=0.):
    with k.at(p, ry): [stange(k, KOR, (s * .4, 0, 0), (s * .36, .72, 0), .04, 5) for s in (1, -1)]; stange(k, KOR, (-.44, .64, 0), (.44, .64, 0), .03, 4, anfang=True, ende=True); [(schlauch(k, (KOR2, T, MESS)[i], [(x, .15, .1), (x, .4, .2), (x, .65, .2), (x, .9, .08)], [.008, .02, .02, .008], 4), stange(k, KALK, (x, .15, .1), (x, .9, .08), .006, 3)) for i, x in enumerate((-.22, 0, .22))]
def muschelwand(k, p, l, ry=0., R=.42):
    """Reihe aufgestellter Kammmuscheln als Pfeilfang"""
    n = max(1, round(l / (R * 1.35)))
    with k.at(p, ry): [muschel(k, (-l / 2 + l * (i + .5) / n, 0, (i % 2) * .05), R, 4, 1.35, (T, PERL) if i % 2 else (PERL, KOR2), 0, 0, tief=.18) for i in range(n)]
def n48_range_0(k):                                                     # Schützenpavillon, zwei Ziele
    boden(k)
    with k.at((-1.0, 0, -1.0)): pavillon(k, .85, 1.1, .75, 'napf', 6)
    [ziel(k, (x, 0, z), a, .36) for x, z, a in ((.5, -1.45, .1), (1.5, -1.2, -.25))]; muschelwand(k, (1.0, 0, -1.95), 1.8, 0, .55); bogenstand(k, (-1.55, 0, .5), .4); koecherfass(k, (-.35, 0, .9)); [kiste(k, KALK, (x, 0, .95), (.7, .12, .2)) for x in (.4, 1.4)]; tangfahne(k, (1.85, 0, .4), 1.9, PI); leuchte(k, (-.2, 0, .05), .85); buerger(k, (.45, 0, 1.45), PI, T, 1.05); buerger(k, (-1.0, .1, -.95), .5, KALK, 1., KOR); kristalle(k, (-1.85, 0, 1.4), .9); korallenstock(k, (1.8, 0, 1.55), .9, KOR2); k.mark('spots', (.3, 0, 1.4), PI)
def n48_range_1(k):                                                     # Schützenturm mit Plattform, drei Ziele
    boden(k)
    with k.at((-.95, 0, -.95)):
        trommel(k, .6, 1.3); tuer(k, .7, .38, .6); [fenster(k, a, .75, .6, .1) for a in (1.5, -1.5, PI)]; lat(k, [(.62, 1.22), (1.02, 1.42), (1.05, 1.48)], [KALK2, T], 14, cap=KALK, m=None); [muschel(k, P2(a, .98, 1.46), .24, 3, 1.35, (PERL, T, PERL), a, 0, tief=.2, ohren=False) for a in [i / 9 * TAU for i in range(9)]]
        for i in range(5): x, _, z = P2((i + .5) / 5 * TAU, .72); saeule(k, (x, 1.47, z), .78, .05, False, KALK, None)
        muscheldach(k, .92, 2.28, .85); buerger(k, (.25, 1.48, .55), .4, T, 1.)
    [ziel(k, (x, 0, z), a, r) for x, z, a, r in ((.75, -1.5, .0, .34), (1.6, -1.2, -.3, .38), (1.75, -.3, -.75, .32))]; muschelwand(k, (1.1, 0, -2.0), 1.7, 0, .55); [kiste(k, KALK, (x, 0, .85), (.55, .12, .2)) for x in (.3, 1.0, 1.7)]; bogenstand(k, (-1.6, 0, .75), .5); koecherfass(k, (.6, 0, 1.3)); koecherfass(k, (-.55, 0, .55)); tangfahne(k, (1.95, 0, 1.4), 2.0, PI); leuchte(k, (-.05, 0, .1), .95); buerger(k, (1.0, 0, 1.35), PI, T, 1.05); kristalle(k, (-1.95, 0, -.15), .9); k.mark('spots', (.2, 0, 1.5), PI)
def wellendach(k, x0, x1, z, h, d=.7, n=4, C=(T, PERL)):
    """Offener Stall: Korallensäulen tragen ein Dach aus nebeneinander liegenden Riesenmuscheln"""
    m = max(2, n // 2 + 1); [(saeule(k, (x0 + (x1 - x0) * i / (m - 1), 0, z + e * d), h, .07, e > 0, KALK, None)) for i in range(m) for e in (1, -1)]; b = (x1 - x0 + .5) / n; [k.beam(KALK2, (x0 - .2, h + .04, z + e * d), (x1 + .2, h + .04, z + e * d), .12, .1, 0) for e in (1, -1)]
    for i in range(n): c = C[i % 2], C[(i + 1) % 2]; x = x0 - .25 + b * (i + .5); [two(k, [(x + b * .5 * u * (.62 + .38 * math.sin(PI * min(1, .25 + t * .75))), h + .12 + .34 * math.sin(PI * t) ** .8 + (.09 if abs(u) < .1 else 0) + (.05 if abs(abs(u) - .5) < .1 else 0), z - d - .22 + (2 * d + .44) * t) for t in (0, .2, .5, .8, 1) for u in (-1, -.75, -.5, -.25, 0, .25, .5, .75, 1)], [(j * 9 + q, j * 9 + q + 1, j * 9 + q + 10, j * 9 + q + 9) for j in range(4) for q in range(8)], c[0], mt(c[0]))]
def trog(k, p, ry=0., l=.95):
    with k.at(p, ry): k.box(KALK, (0, 0, 0), (l, .26, .3), b=.02); k.add([(-l * .44, .264, .1), (l * .44, .264, .1), (l * .44, .264, -.1), (-l * .44, .264, -.1)], [(0, 1, 2, 3)], WASS); k.box(T, (0, .12, 0), (l + .02, .06, .32), b=0, m='t')
def zaunmuscheln(k, x, z0, z1): n = max(2, round((z1 - z0) / .5)); [(lat(k, [(.07, 0), (.05, .42), (.08, .46)], [KALK2, KALK], 6, (x, 0, z0 + (z1 - z0) * i / n), cap=KALK2), k.ball(PERL, (x, .52, z0 + (z1 - z0) * i / n), .065, 0)) for i in range(n + 1)]; [stange(k, KOR, (x, y, z0), (x, y, z1), .025, 4) for y in (.18, .36)]
def n48_stable_0(k):                                                    # Muschelstall mit Tränke, zwei Flossenpferde
    boden(k); wellendach(k, -1.3, 1.3, -1.05, 1.2); trog(k, (-.6, 0, -1.55)); trog(k, (.7, 0, -1.55)); tier(k, (-.6, 0, -.8), .15, 0x9cc4c2, 1.05); tier(k, (1.1, 0, .75), -2.2, 0xd9e0d4, 1.05, True, KOR2); [zaunmuscheln(k, s * 1.98, -.2, 1.3) for s in (1, -1)]; [k.blob(TANG, (x, .06, z), (.28, .13, .22), 0, .12) for x, z in ((.55, -.75), (-1.45, .55))]; becken(k, (-.75, 0, 1.05), .42, .18); tangfahne(k, (-1.55, 0, 1.75), 1.8); leuchte(k, (1.5, 0, 1.7), .85); buerger(k, (.4, 0, .95), .9, T, 1.05); k.mark('spots', (.1, 0, 1.45), PI)
def n48_stable_1(k):                                                    # großer Stall mit Perlmutthaus
    boden(k); wellendach(k, -.35, 1.6, -1.05, 1.35); haus(k, (-1.4, 0, -1.05), .56, 1.15, 'perl', .1, rd=1.24, hd=.6, fe=(1.4, -1.4, PI), tw=.36, th=.58); trog(k, (.15, 0, -1.55)); trog(k, (1.2, 0, -1.55)); tier(k, (.1, 0, -.8), .1, 0x7fa9b8, 1.08); tier(k, (1.2, 0, -.8), -.15, 0xe39a86, 1.08, True, T); tier(k, (-1.1, 0, .75), 1.4, 0xd9e0d4, 1.03, True, KOR2); [zaunmuscheln(k, s * 1.98, -.1, 1.5) for s in (1, -1)]; becken(k, (1.15, 0, .85), .45, .18); k.blob(TANG, (.35, .06, .3), (.3, .16, .26), 0, .12); tangfahne(k, (1.6, 0, 1.75), 2.0, PI); leuchte(k, (-1.55, 0, 1.7), .95); buerger(k, (-.15, 0, .95), -1.2, T, 1.05); k.mark('spots', (.1, 0, 1.5), PI)
# ====================================================================== Markt, Tempel, Türme
def stand(k, p, ry=0., C=(T, PERL), ware=0):
    """Marktstand: Theke unter einer großen, schräg stehenden Muschel"""
    with k.at(p, ry):
        [stange(k, KOR, (s * .42, 0, -.25), (s * .4, 1.0, -.22), .045, 5, .85) for s in (1, -1)]; [stange(k, KOR, (s * .45, 0, .32), (s * .42, .86, .3), .035, 5, .85) for s in (1, -1)]; muschel(k, (0, 1.0, -.42), .95, 6, 1.1, C, rx=1.32, tief=-.26, ohren=False); k.box(KALK, (0, 0, .12), (.95, .36, .3), b=.02); k.box(T, (0, .27, .12), (.97, .07, .32), b=0, m='t')
        if ware == 0: [fischlein(k, (-.32 + i * .16, .39, .12), .3, 1.3, (KOR2, 0xa9d6e0, SAND48)[i % 3], 1.35) for i in range(5)]
        elif ware == 1: [(k.ball((PERL, ROSE, PERL2)[i % 3], (-.33 + i * .11, .41, .08 + .08 * (i % 2)), .05, 0)) for i in range(7)]
        else: [(kristall(k, (-.3 + i * .2, .34, .12), .045, .2 + .05 * (i % 2), (KRI, KRI2)[i % 2], 5)) for i in range(4)]
def n48_market_0(k):                                                    # Perlenmarkt um ein Becken
    boden(k); stand(k, (-1.15, 0, -.95), .3); stand(k, (.85, 0, -1.2), -.12, (KOR2, PERL), 1); stand(k, (1.35, 0, .45), -.95, (T, PERL), 2); becken(k, (-.1, 0, .35), .5, .2); [bogenstrahl(k, (-.1, .2, .35), tuple(V3((-.1, .16, .35)) + V3(P2(a, .32))), .3, .025, 5) for a in (.4, 2.5, 4.6)]; [fangkorb(k, (x, 0, z), 1.1) for x, z in ((-1.7, .0), (.05, -.7))]; amphore(k, (1.75, 0, -.45), 1.1); amphore(k, (.45, 0, 1.45), 1.); perlschale(k, (.8, 0, 1.3), 1.1); tangfahne(k, (-1.8, 0, 1.25), 1.9); leuchte(k, (-.95, 0, 1.5), .85); buerger(k, (-1.0, 0, .1), PI + .3, T, 1.05); buerger(k, (.7, 0, .75), 1.2, KALK, 1.05, KOR); korallenstock(k, (1.85, 0, 1.55), .9); k.mark('spots', (0, 0, 1.45), PI)
def n48_market_1(k):                                                    # Markthalle mit Fächerkrone, vier Stände
    boden(k, 4.5, 4.5); z = -.95
    with k.at((0, 0, z)): trommel(k, .85, 1.35, deckel=KALK2); tuer(k, .96, .52, .82, faecher=False); [fenster(k, a, .75, .86, .13) for a in (1.1, -1.1, 2.1, -2.1, PI)]; faecherkranz(k, .86, 1.32, .5, 8, (T, PERL), 3, .55); saeulenkranz(k, .68, 1.35, .45, 8, rs=.045); perlkuppel(k, .74, 1.9, .7, 14, 'kristall')
    stand(k, (-1.5, 0, .0), .7); stand(k, (1.5, 0, .0), -.7, (KOR2, PERL), 1); stand(k, (-1.1, 0, 1.45), .5, (PERL, T), 2); [fangkorb(k, (x, 0, zz), 1.1) for x, zz in ((.75, .3), (1.75, .95))]; amphore(k, (-.7, 0, .3), 1.15); amphore(k, (1.4, 0, 1.2), 1.1, ROSE); perlschale(k, (.95, 0, 1.25), 1.1); wimpel(k, (-.8, 1.45, .0), (-1.5, 1.05, .5), 5, .1) if 0 else None; tangfahne(k, (1.75, 0, 1.75), 2.0, PI); leuchte(k, (.6, 0, 1.75), .95); weg(k, ((0, .25), (.05, .8), (0, 1.35)), .26); buerger(k, (.55, 0, .85), -.4, T, 1.05); buerger(k, (-.4, 0, 1.05), .8, KALK, 1.05, KOR); k.mark('spots', (.1, 0, 1.45), PI)
def n48_temple_0(k):                                                    # Heilgrotte: offene Riesenmuschel mit Perle im Quellbecken
    boden(k); becken(k, (.1, 0, -.35), .98, .24, 18)
    with k.at((.1, .1, -.55)):
        rippen(k, [(.3, .06), (.62, .14), (.8, .3)], 10, (PERL, ROSE), .07); disc_y(k, HEIL, (0, .22, .0), .68, 14, 'g'); k.ball(PERL, (0, .46, .02), .27, 2, 0, (0, 0, 0), jit=.03); muschel(k, (0, .18, -.62), 1.55, 7, 1.2, (T, PERL), rx=-.12, tief=.34)
    haus(k, (-1.5, 0, -1.3), .44, .72, 'napf', .5, rd=1.36, hd=.55, fe=(1.4, -1.4, PI), tw=.28, th=.48, faecher=False, n=11); [saeule(k, (x, 0, z), 1.0, .075) for x, z in ((-1.2, .35), (1.4, .35))]; heil(k, (1.6, .76, 1.0), .2); stange(k, KOR2, (1.6, 0, .97), (1.6, .66, .97), .04, 5); [leuchte(k, (x, 0, 1.3), .8) for x in (-.75, .85)]; weg(k, ((.1, .95), (.05, 1.45)), .26); tangfahne(k, (-1.8, 0, 1.15), 1.85); kristalle(k, (1.75, 0, -1.2), 1.1); korallenstock(k, (1.7, 0, -.3), .9); buerger(k, (.6, 0, 1.45), .2, PERL, 1.05, ROSE); k.mark('spots', (.05, 0, 1.6), PI); k.mark('smoke', (.1, .3, -.35))
def quallendach(k, r, y, h):
    """Kuppel wie eine Qualle: Perlmuttglocke, Lappenrand in Spielerfarbe, Bänder hängen herab"""
    perlkuppel(k, r, y, h, 16, 'perle'); n = 16
    for i in range(n): a, b = i / n * TAU, (i + 1) / n * TAU; m = (a + b) / 2; c = (T, ROSE)[i % 2]; two(k, [P2(a, r * 1.09, y + .03), P2(b, r * 1.09, y + .03), P2(b, r * 1.14, y - .12), P2(m, r * 1.16, y - .24), P2(a, r * 1.14, y - .12)], [(0, 1, 2, 3, 4)], c, mt(c))
def n48_temple_1(k):                                                    # Quallendom: Säulenrund über der Heilquelle
    boden(k, 4.5, 4.5); z = -.7
    with k.at((0, 0, z)):
        lat(k, [(1.6, 0), (1.6, .09), (1.5, .12), (1.42, .12), (1.42, .2)], [KALK3, KALK2, KALK, KALK2], 18, cap=KALK); becken(k, (0, .2, 0), .72, .2, 14); k.ball(PERL, (0, .62, 0), .24, 2, 0, (0, 0, 0)); lat(k, [(.1, .25), (.14, .42)], KALK2, 8, cap=False); k.ball(HEIL, (0, 1.12, 0), .15, 1, m='g'); lat(k, [(.02, .84), (.02, 1.0)], MESS, 5, cap=False); n = 8
        for i in range(n): x, _, zz = P2((i + .5) / n * TAU, 1.22); saeule(k, (x, .2, zz), 1.45, .085, True, KALK, None, (KOR, KOR2)[i % 2])
        lat(k, [(1.05, 1.62), (1.36, 1.65), (1.38, 1.76)], [KALK2, T], 18, cap=False, m=None); quallendach(k, 1.28, 1.8, 1.15); [muschel(k, P2(a, 1.38, .2), .62, 4, 1.3, (PERL, ROSE), a, 0, tief=.2) for a in (PI, PI - PI / 4, PI + PI / 4)]
        [two(k, [P2(a - .05, 1.0, 1.66), P2(a + .05, 1.0, 1.66), P2(a + .04, .95, 1.3), P2(a, 1.0, .95), P2(a - .04, .95, 1.3)], [(0, 1, 2, 3, 4)], c, mt(c)) for i in range(8) for a, c in [(i / 8 * TAU, (T, ROSE)[i % 2])]]
    haus(k, (-1.72, 0, .85), .36, .62, 'napf', .5, rd=1.36, hd=.48, fe=(1.4, PI), tw=.24, th=.42, faecher=False, n=11); heil(k, (1.3, .8, 1.4), .2); stange(k, KOR2, (1.3, 0, 1.37), (1.3, .7, 1.37), .04, 5); [leuchte(k, (s * .62, 0, 1.2), .95) for s in (1, -1)]; tangfahne(k, (1.85, 0, 1.5), 2.0, PI); weg(k, ((0, 1.15), (.04, 1.6)), .26); kristalle(k, (1.9, 0, .2), 1.); korallenstock(k, (-1.95, 0, -.4), .9); buerger(k, (-.75, 0, 1.65), .3, PERL, 1.05, ROSE); k.mark('spots', (0, 0, 1.75), PI); k.mark('smoke', (0, .55, z))
def n48_tower_0(k):                                                     # Schneckenwarte
    bod(k, 2.75, 2.75, SANDB, 14, 1, 1); trommel(k, .56, 1.6, n=13); lat(k, [(.58, .82), (.62, .85), (.62, .98), (.58, 1.01)], [KALK2, T, KALK2], 13, cap=False, m=None); tuer(k, .66, .34, .56); [fenster(k, a, y, .56, .1) for a, y in ((0, 1.18), (1.7, .55), (-1.7, 1.2), (PI, 1.2))]
    lat(k, [(.58, 1.5), (.9, 1.72), (.94, 1.8)], [KALK2, T], 14, cap=KALK, m=None); [saeule(k, (P2(a, .7)[0], 1.8, P2(a, .7)[2]), .56, .045, False, KALK, None) for a in [(i + .5) / 5 * TAU for i in range(5)]]; schnecke(k, .95, 1.35, 4, .62, (T, PERL), 14, (0, 2.36, 0)); lat(k, [(.86, 2.33), (.9, 2.4)], KALK2, 14, cap=False); k.add([P2(i / 14 * TAU, .88, 2.34) for i in range(14)], [tuple(range(14))[::-1]], KALK3); k.ball(KRI2, (0, 2.05, 0), .11, 1, m='g')
    leuchte(k, (-.85, 0, .8), .75); tangfahne(k, (.98, 0, .72), 1.6, PI, .75); kristalle(k, (-1.0, 0, -.45), .8); weg(k, ((0, 1.0),), .2); k.mark('spots', (0, 0, 1.12), PI)
def n48_tower_1(k):                                                     # Kristallturm: breiter Kopf mit Muschelzinnen, großer Leuchtkristall
    bod(k, 2.8, 2.8, SANDB, 14, 1, 1); trommel(k, .66, 1.95, n=14); [lat(k, [(.67, y), (.72, y + .03), (.72, y + .13), (.67, y + .16)], [KALK2, c, KALK2], 14, cap=False, m=None) for y, c in ((.78, KOR2), (1.36, T))]; tuer(k, .77, .38, .62); [fenster(k, a, y, .67, .1) for a, y in ((0, 1.18), (1.6, 1.18), (-1.6, .55), (PI, 1.18))]
    lat(k, [(.68, 1.84), (1.02, 2.1), (1.02, 2.42), (1.08, 2.46), (1.08, 2.52)], [KALK2, KALK, KALK2, T], 16, cap=KALK, m=None); [fenster(k, a, 2.27, 1.0, .09) for a in [i / 6 * TAU for i in range(6)]]; [muschel(k, P2(a, 1.0, 2.5), .32, 3, 1.35, (T, PERL, T), a, .1, tief=.22, ohren=False) for a in [i / 9 * TAU for i in range(9)]]; [koralle(k, P2(a, .92, 1.95), .3, KOR, .035, 4, a, 1., 2) for a in ()]
    lat(k, [(.36, 2.5), (.28, 2.68), (.34, 2.76)], [MESS, MESS2], 9, cap=MESS); kristall(k, (0, 2.74, 0), .24, 1.2, KRI, 6); [kristall(k, P2(a, .2, 2.72), .1, .55, KRI2, 5, -math.sin(a) * .4, math.cos(a) * .4) for a in (.3, 2.4, 4.5)]; [schlauch(k, KOR, [P2(a, .74, .0), P2(a + .3, .74, .5), P2(a + .5, .74, .95), P2(a + .4, .76, 1.3)], [.07, .055, .045, .025], 5, ende=True) for a in (.75, 2.5, -1.9)]
    leuchte(k, (.95, 0, .85), .75); korallenstock(k, (-1.05, 0, .7), .8); tangfahne(k, (-1.02, 0, -.6), 1.75, .4, .8); weg(k, ((0, 1.08),), .2); k.mark('spots', (0, 0, 1.15), PI)
# ====================================================================== Handwerk, Wissen, Belagerung
def schlotmuschel(k, p, r=.3, h=1.8):
    """Schwarzer Raucher: Esse aus Meeresvulkanstein mit Farbband und Korallen"""
    with k.at(p): lat(k, [(r * 1.7, 0), (r * 1.35, h * .2), (r * 1.05, h * .5), (r * .98, h * .58), (r * .8, h * .85), (r * 1.0, h)], [0x5a6a74, 0x6b7c86, T, 0x5a6a74, 0x6b7c86], 9, cap=0x22282e, m=None, jit=.1); [schlauch(k, KOR, [P2(a, r * 1.6, .02), P2(a + .3, r * 1.45, h * .22), P2(a + .5, r * 1.25, h * .42)], [.06, .045, .03], 5, ende=True) for a in (2.0, 3.6)]; k.mark('smoke', (0, h + .06, 0))
def n48_arms_0(k):                                                      # Vulkanschmiede: Napfhalle, Raucheresse, Amboss
    boden(k); haus(k, (-.8, 0, -.95), .82, .95, 'napf', rd=1.3, hd=.95, fe=(1.6, -1.6, PI), tw=.56, th=.78)
    schlotmuschel(k, (1.0, 0, -1.1), .36, 2.0)
    with k.at((1.0, 0, -.7)): rng(k, 0x5a6a74, (0, .45, .0), .32, .2, 9); disc(k, 0xff9a4a, (0, .45, .21), .27, 9, 'g'); disc(k, 0xffe9a0, (0, .4, .216), .14, 7, 'g'); k.mark('fire', (0, .45, .25))
    lat(k, [(.24, 0), (.18, .12), (.2, .36)], [KALK3, KALK2], 8, (.5, 0, .3), cap=KALK); kiste(k, 0x6a7680, (.5, .36, .3), (.4, .13, .17), ohne=()); rohr(k, 0x6a7680, (.7, .43, .3), .06, .2, 5, 0, (0, 0, -PI / 2)); stange(k, KRI, (.35, .51, .3), (.6, .51, .3), .025, 4, m='g', ende=True, anfang=True); dreizackstand(k, (1.5, 0, .45), -.6); becken(k, (-.35, 0, .6), .3, .22, 10); [(muschelschild(k, (x, .3, 1.3), .15, .22, 5), stange(k, KOR, (x, 0, 1.15), (x, .42, 1.24), .03, 4)) for x in (-1.55, -1.0)]
    [k.rock(0x5a6a74, (x, y, z), (.16, .13, .15), 7) for x, y, z in ((1.75, 0, -.45), (1.6, 0, -.2), (1.7, .15, -.33))]; tangfahne(k, (1.8, 0, 1.5), 1.85, PI); buerger(k, (.5, 0, .85), PI, T, 1.05); weg(k, ((-.75, .35), (-.25, 1.1)), .23); kristalle(k, (-1.9, 0, -.2), .9); k.mark('spots', (.3, 0, 1.5), PI)
def n48_know_0(k):                                                      # Nautilusakademie: das Riesengehäuse ruht auf einer Trommel, vorn Bücher und Sternglobus
    boden(k)
    with k.at((0, 0, -.9)):
        trommel(k, 1.05, .95, n=16, deckel=KALK2); tuer(k, 1.17, .5, .74, faecher=False); [fenster(k, a, .5, 1.06, .13) for a in (.8, -.8, 1.7, -1.7, 2.6, -2.6)]; lat(k, [(.95, .95), (.75, 1.06), (.6, 1.12)], [KALK2, T], 14, cap=KALK2, m=None)
        with k.at((-.06, 2.02, 0)): nautilus(k, 1.55, 2.3, (T, PERL), 12, .95, .2, .4)
    for s in (1, -1): saeule(k, (s * .62, 0, .62), .95, .08); leuchte(k, (s * 1.0, 0, 1.3), .85)
    with k.at((1.6, 0, .3)): lat(k, [(.26, 0), (.12, .1), (.1, .42), (.2, .5)], [KALK3, KALK, KALK2], 9, cap=KALK2); k.ball(TIEF, (0, .78, 0), .24, 1, 0, jit=.04); [lat(k, [(.3, -.018), (.31, 0), (.3, .018)], MESS, 14, (0, .78, 0), cap=False, rx=a, rz=b) for a, b in ((.4, .3), (1.5, .4))]; [perle(k, KRI2, tuple(V3((0, .78, 0)) + V3(P2(a, .22, y))), .03, 'g') for a, y in ((.3, .1), (1.3, -.06), (-.8, .02), (2.8, .1))]
    with k.at((-1.55, 0, .3), .5): k.box(KALK, (0, 0, 0), (.8, .34, .36), b=.02); book(k, (-.15, .35, 0), .95, 0, .2, 0x8f3f5c); [kiste(k, c, (.25, .34 + i * .07, 0), (.24, .065, .2), (0, .3 * i, 0), ohne=(0,)) for i, c in enumerate((T, KOR, TIEF))]
    tangfahne(k, (-1.8, 0, 1.4), 1.9); weg(k, ((0, .55), (0, 1.05)), .25); buerger(k, (.45, 0, 1.4), .9, T, 1.05, PERL2); kristalle(k, (1.75, 0, -1.5), 1.); korallenstock(k, (-1.75, 0, -1.5), 1.); k.mark('spots', (0, 0, 1.45), PI)
def n48_siege_0(k):                                                     # Belagerungswerft: Muschelschleuder und Kristallvorrat
    boden(k); haus(k, (-1.3, 0, -1.15), .6, .95, 'muschel', .1, rd=1.28, hd=.75, fe=(1.4, -1.4, PI), tw=.4, th=.62)
    with k.at((.75, 0, -.4)):
        [(stange(k, KALK2, (s * .42, .2, -.9), (s * .42, .2, .95), .09, 7, anfang=True, ende=True), schlauch(k, KOR, [(s * .42, .2, -.25), (s * .36, .75, -.05), (s * .3, 1.12, .05)], [.08, .065, .06], 6, ende=True)) for s in (1, -1)]; [stange(k, KALK3, (-.5, .2, z), (.5, .2, z), .075, 7, anfang=True, ende=True) for z in (-.65, .7)]; stange(k, MESS, (-.42, 1.08, .04), (.42, 1.08, .04), .05, 7, anfang=True, ende=True)
        for s in (1, -1):
            for z in (-.6, .65):
                with k.at((s * .56, .22, z), s * PI / 2): muschel(k, (0, -.2, 0), .42, 4, 1.45, (T, PERL), tief=.12, ohren=False); disc(k, MESS, (0, 0, .07), .06, 7)
        stange(k, TIEF, (0, .35, .75), (0, 1.62, -.85), .06, 6, .8, anfang=True); lat(k, [(.12, 0), (.12, .16)], T, 8, (0, .98, -.02), rx=-.9, m='t'); muschel(k, (0, 1.5, -.72), .5, 5, 1.35, (PERL, T), 0, -1.25, tief=-.4); kristall(k, (0, 1.68, -1.05), .13, .4, KRI, 6, rx=-.3); stange(k, KALK2, (0, 1.4, -.6), (0, .28, -.6), .018, 4)
    for x, z, q in ((-.45, .95, 1.), (-.75, 1.2, .8), (-.35, 1.35, .9)): kristalle(k, (x, 0, z), q, x * 5)
    [k.ball(KALK, (x, y, z), .14, 1, .02) for x, y, z in ((1.75, .14, .75), (1.75, .14, 1.05), (1.5, .14, .92), (1.67, .36, .9))]; feuerbecken(k, (-1.6, 0, .3), .85); tangfahne(k, (1.85, 0, 1.5), 1.9, PI); leuchte(k, (-1.75, 0, 1.5), .85); buerger(k, (.1, 0, .95), 2.4, T, 1.05); weg(k, ((-1.1, .0),), .22); korallenstock(k, (1.85, 0, -1.6), .9); k.mark('spots', (.35, 0, 1.45), PI)
def mauer48(k, x0, x1, h=.86, w=.2, n=None, voll=True):
    """Muschelkalkmauer längs x mit Farbband und Wellenkrone; Enden passen aneinander"""
    L = x1 - x0; q = [(-w * 1.15, 0), (-w * 1.1, .12), (-w * .92, .15), (-w * .85, h * .62), (-w * .98, h * .65), (-w * .98, h * .78), (-w * .8, h * .8), (w * .8, h * .8), (w * .98, h * .78), (w * .98, h * .65), (w * .85, h * .62), (w * .92, .15), (w * 1.1, .12), (w * 1.15, 0)]; C = [KALK3, KALK2, KALK, KALK2, T, KALK2, KALK2, KALK2, T, KALK2, KALK, KALK2, KALK3]
    [k.add([(x, y, z) for x in (x0, x1) for z, y in (q[j], q[j + 1])], [(0, 1, 3, 2)], c, mt(c), jit=.03) for j, c in enumerate(C)]
    m = n or max(1, round(L / .375)); b = L / m; [muschel(k, (x0 + b * (i + .5), h * .78, 0), b * .56, 3, 1.3, (PERL, T, PERL) if i % 2 else (T, PERL, T), tief=.22, ohren=False) for i in range(m)]
    voll and [stern(k, (x0 + b * (i + .5) + e * .04, h * .38, e * w * .895), .06, (KOR, KOR2)[i % 2], 0 if e > 0 else PI) for i in range(0, m, 2) for e in (1, -1)]
def n48_castle_0(k):                                                    # Muschelburg: vier Schneckentürme, Wellenmauern, Kuppelbergfried
    boden(k, 6.3, 6.3); E_ = 2.35
    with k.at((0, 0, -.5)):
        trommel(k, 1.12, 1.75, n=16, deckel=KALK2); tuer(k, 1.24, .66, 1.0); [fenster(k, a, .75, 1.13, .14) for a in (.9, -.9, 1.7, -1.7, 2.5, -2.5)]; [fenster(k, a, 1.3, 1.12, .12) for a in (.6, -.6, 1.57, -1.57, PI)]; faecherkranz(k, 1.12, 1.7, .46, 9, (T, PERL), 3, .45, PI / 9); saeulenkranz(k, .92, 1.75, .55, 9, rs=.05); lat(k, [(.7, 1.75), (.7, 2.35)], KALK, 13, cap=False); perlkuppel(k, 1.0, 2.42, .95, 16, 'kristall')
    for sx in (1, -1):
        for sz in (1, -1):
            with k.at((sx * E_, 0, sz * E_)): turm(k, .5, 1.4, 1.5, (T, PERL), 4, ((0 if sz > 0 else PI, .55), (sx * PI / 2, .55), (sx * PI / 4 if sz > 0 else sx * 2.35, .55)), 12, False)
        with k.at((sx * E_, 0, 0), PI / 2): mauer48(k, -1.88, 1.88, 1.05, .23, 6)
        with k.at((sx * 1.42, 0, E_)): mauer48(k, -.5, .5, 1.05, .23, 2)
        with k.at((sx * .84, 0, E_)): lat(k, [(.26, 0), (.26, .12), (.21, .16), (.21, 1.2), (.27, 1.26), (.27, 1.36)], [KALK3, KALK2, KALK, KALK2, T], 10, cap=KALK2, m=None); k.ball(PERL, (0, 1.52, 0), .17, 1, 0, (0, 0, 0))
        tangfahne(k, (sx * 1.35, 0, 1.35), 2.1, 0 if sx < 0 else PI, .9)
    with k.at((0, 0, -E_)): mauer48(k, -1.88, 1.88, 1.05, .23, 6)
    schlauch(k, [KALK, T, T, KALK], [(-.84, 1.3, E_), (-.5, 1.62, E_), (0, 1.75, E_), (.5, 1.62, E_), (.84, 1.3, E_)], [.12, .13, .13, .13, .12], 7, None); muschel(k, (0, 1.72, E_), .55, 6, 1.4, (T, PERL), tief=.25)
    weg(k, ((0, .95), (.05, 1.5), (0, 2.1), (0, 2.75)), .29); dreizackstand(k, (-1.35, 0, .45), .5); feuerbecken(k, (1.3, 0, .55), .9); kristalle(k, (1.6, 0, -1.6), 1.); korallenstock(k, (-1.65, 0, -1.6), 1.); buerger(k, (.5, 0, 1.6), .3, T, 1.1); buerger(k, (-.55, 0, 2.85), .1, T, 1.1); k.mark('spots', (0, 0, 1.6), PI)
# ====================================================================== Rohstoffe
def n48_store_0(k):                                                     # Speicher: Muschelhaus, zwei Vorratskugeln auf Korallenfüßen, Amphoren
    bod(k, 4.4, 2.9, SANDB); haus(k, (-1.25, 0, -.45), .62, .75, 'muschel', .1, rd=1.3, hd=.75, fe=(1.4, -1.4, PI), tw=.38, th=.56)
    for x, z, s in ((.3, -.6, 1.), (1.4, -.55, .92)):
        with k.at((x, 0, z), 0, s): [stange(k, KOR, P2(a, .38, 0), P2(a, .28, .34), .05, 5, .85) for a in (.5, 2.1, 3.7, 5.3)]; lat(k, [(.26, .3), (.46, .46), (.5, .72), (.44, .82), (.44, .94)], [KALK2, KALK, KALK, T], 13, m=None); napf(k, .56, .94, .48); fenster(k, 0, .64, .45, .1)
    [amphore(k, (x, 0, z), s, c) for x, z, s, c in ((-.35, .55, 1.15, KALK), (-.1, .8, 1., ROSE), (1.85, .3, 1.1, KALK))]; fangkorb(k, (.75, 0, .65), 1.15); fangkorb(k, (1.25, 0, .8), 1.); perlschale(k, (.3, 0, .95), 1.); leuchte(k, (-1.95, 0, .7), .75); tangfahne(k, (1.9, 0, .85), 1.5, PI, .75); buerger(k, (-.8, 0, .85), .3, T, 1.05); k.mark('spots', (0, 0, 1.2), PI)
def holzstoss(k, p, n=3, l=1., ry=0., r=.1, C=(0xc9a987, 0xb8946e, 0xd6bb98)):
    with k.at(p, ry): [stange(k, C[(i + j) % 3], (-l / 2, r + j * r * 1.75, (i - (n - j - 1) / 2) * r * 2.05), (l / 2, r + j * r * 1.75, (i - (n - j - 1) / 2) * r * 2.05), r, 7, anfang=True, ende=True) for j in range(n) for i in range(n - j)]
def n48_wood_0(k):                                                      # Treibholzhof: Napfhütte, Stämme, Sägefischsäge, Setzlinge
    bod(k, 4.4, 2.9, SANDB); haus(k, (-1.35, 0, -.55), .5, .62, 'napf', .1, rd=1.4, hd=.62, fe=(1.6, PI, -1.6), tw=.32, th=.5, faecher=False, n=11); holzstoss(k, (.15, 0, -.85), 4, 1.3, 0, .105); holzstoss(k, (1.55, 0, -.75), 3, 1.0, .15, .1)
    with k.at((.35, 0, .4), .15): [(stange(k, KOR, (x - .16, 0, z), (x + .1, .5, z), .035, 4), stange(k, KOR, (x + .16, 0, z), (x - .1, .5, z), .035, 4)) for x in (-.4, .4) for z in (0,)]; stange(k, 0xc9a987, (-.7, .46, 0), (.7, .46, 0), .1, 7, anfang=True, ende=True); [k.add([(.1 - .008, .4, -.3), (.1 + .008, .4, -.3), (.1 + .008, .74, .34), (.1 - .008, .74, .34), (.1 - .008, .52, -.32), (.1 + .008, .52, -.32), (.1 + .008, .84, .3), (.1 - .008, .84, .3)], [(0, 3, 7, 4), (1, 5, 6, 2), (4, 7, 6, 5), (0, 1, 2, 3), (0, 4, 5, 1), (3, 2, 6, 7)], KALK)]; stange(k, T, (.1, .76, .3), (.1, .92, .46), .03, 5, m='t', ende=True)
    k.box(0xb8946e, (1.1, 0, .75), (.6, .1, .3), b=.01) ; [kiste(k, 0xd6bb98, (1.1, .1 + i * .05, .75), (.56, .045, .26), (0, .06 * i, 0), ohne=(0,)) for i in range(3)]; [seegras(k, (x, 0, z), 1.2, TANG, 7) for x, z in ((1.8, .4), (1.7, .95))]; [amphore(k, (-.75, 0, .75), .95)]; leuchte(k, (-1.9, 0, .6), .75); tangfahne(k, (1.95, 0, -.05), 1.5, PI, .75); buerger(k, (-.35, 0, .85), .9, T, 1.05); kristalle(k, (-.6, 0, -1.0), .7); k.mark('spots', (.1, 0, 1.2), PI)
def n48_stone_0(k):                                                     # Muschelkalkbruch: Felsen mit eingeschlossenen Muscheln
    bod(k, 4.4, 2.9, SANDB); [(k.rock(tint(KALK2, f), (x, y, z), s, 10)) for x, y, z, s, f in ((-1.3, 0, -.7, (.8, .75, .6), 1.), (-.45, 0, -.95, (.55, .5, .42), .95), (-1.85, 0, -.05, (.34, .3, .32), 1.05), (.45, 0, -1.0, (.4, .36, .34), .95))]; [muschel(k, (x, y, z), R, 4, 1.35, C, ry, -.3, tief=.25) for x, y, z, R, ry, C in ((-1.1, .22, -.1, .3, .2, (PERL, KOR2)), (-.42, .15, -.5, .24, -.1, (T, PERL)), (-1.65, .4, -.2, .2, -.5, (ROSE, PERL)))]; [kristall(k, (x, y, z), .07, .42, KRI, 5, rz, .1) for x, y, z, rz in ((-1.35, .62, -.6, .2), (-1.15, .6, -.72, -.3))]
    [k.box(tint(KALK, f), (x, y, z), (.36, .22, .24), (0, a, 0), b=.02) for x, y, z, a, f in ((1.1, 0, -.75, .1, 1.), (1.55, 0, -.7, -.1, .95), (1.32, .22, -.72, .3, 1.02), (1.95, 0, -.35, .5, .97))]
    with k.at((.75, 0, .5), -.3): k.box(KOR2, (0, .14, 0), (.6, .06, .38), b=.01); [k.box(T, (0, .2, z), (.6, .13, .03), b=0, m='t') for z in (.18, -.18)]; [(disc(k, KALK2, (x, .13, .24), .13, 9), rng(k, MESS, (x, .13, .2), .13, .035, 9), rng(k, MESS, (x, .13, -.24), .13, .035, 9)) for x in (-.18, .18)]; [k.rock(KALK, (x, .2, 0), (.13, .12, .12), 7) for x in (-.13, .13)]
    tangfahne(k, (1.9, 0, .8), 1.55, PI, .8); leuchte(k, (-1.85, 0, .8), .75); buerger(k, (-.1, 0, .65), .3, T, 1.05); seegras(k, (-1.0, 0, .95), 1.); korallenstock(k, (1.95, 0, -1.0), .7); k.mark('spots', (.1, 0, 1.25), PI)
def muschelkahn(k, s=1.):
    """Kahn aus einer flachen Muschelschale"""
    with k.at((0, 0, 0), 0, s):
        Q = [(-.72, .06, .26), (-.45, .26, .1), (0, .34, .03), (.45, .27, .08), (.78, .05, .34)]; V = []
        for z, w, y in Q: V += [(-w, y + .26, z), (-w * .72, y + .05, z), (0, y, z), (w * .72, y + .05, z), (w, y + .26, z)]
        for c, I in ((T, (0, 3)), (PERL, (1, 2))): two(k, V, [(j * 5 + i, j * 5 + 5 + i, j * 5 + 6 + i, j * 5 + 1 + i) for j in range(4) for i in I], c, mt(c))
        [kiste(k, KOR2, (0, .16 + .03, z), (.5, .04, .1), ohne=()) for z in (-.22, .22)]; fangkorb(k, (0, .1, .0), .7)
def n48_harbor_0(k):                                                    # Muschelhafen: Hafenhaus, Kalkstege auf Korallenpfählen, Kristall-Leuchtfeuer, Kahn
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, SANDB)
    see(k); [k.box(KALK2, (x, -.5, -.14), (1.02, .56, .24), b=.03) for x in (-1.6, -.55, .5, 1.55)]
    for x in (-1.4, .75):
        n = 8; [k.box(mix(KALK, KALK2, (i * .37) % 1), (x, .06, .2 + i * .33), (.82, .1, .31), b=.015) for i in range(n)]; [k.box(KALK3, (x + e * .3, -.06, 1.35), (.1, .14, 2.55), b=0) for e in (1, -1)]; [(lat(k, [(.1, -1.4), (.08, .16), (.095, .42), (.06, .48)], [KOR, KALK, T], 7, (x + e * .46, 0, z), cap=KALK, m=None), k.ball(PERL, (x + e * .46, .54, z), .075, 0)) for e in (1, -1) for z in (.95, 2.55)]
    haus(k, (-.75, 0, -1.9), .78, 1.0, 'muschel', rd=1.26, hd=.95, fe=(1.3, -1.3, PI), tw=.46, th=.7); haus(k, (.7, 0, -2.2), .42, .65, 'napf', -.2, rd=1.36, hd=.5, fe=(1.4, PI), tw=.28, th=.46, faecher=False, n=11)
    with k.at((1.65, 0, -1.0)): trommel(k, .3, 1.35, n=11); lat(k, [(.31, .5), (.34, .53), (.34, .68), (.31, .71)], [KALK2, T, KALK2], 11, cap=False, m=None); tuer(k, .37, .22, .4, faecher=False, tief=.15); lat(k, [(.32, 1.33), (.44, 1.44), (.44, 1.5)], [KALK2, T], 11, cap=KALK, m=None); kristall(k, (0, 1.48, 0), .15, .7, KRI, 6); [muschel(k, P2(a, .36, 1.46), .22, 3, 1.3, (PERL, T, PERL), a, .3, tief=.25, ohren=False) for a in (0, 2.1, -2.1)]; k.mark('fire', (0, 1.8, 0))
    with k.at((-.35, -.12, 1.45), .1): muschelkahn(k, .95)
    fangkorb(k, (.1, 0, -.75), 1.1); amphore(k, (-.3, 0, -.6), 1.1); net(k, (.55, 0, -1.25), .8, .62, .2, SCHILF, KOR); leuchte(k, (-1.95, 0, -.65), .85); buerger(k, (-1.4, .16, 1.6), .3, T, 1.05); buerger(k, (.75, .16, 1.1), .1, KALK, 1.05, KOR); tangfahne(k, (-1.9, 0, -2.45), 1.9, 0, .8); korallenstock(k, (1.85, 0, -2.6), .9); k.mark('spots', (-.4, .1, -.38), PI)
# ====================================================================== Mauer und Tor
def n48_walls_c(k): k.ao = .6; k.aos = .5; lat(k, [(.36, 0), (.36, .12), (.28, .16), (.27, .55), (.31, .58), (.31, .72), (.27, .75), (.26, .92), (.35, .98), (.35, 1.04)], [KALK3, KALK2, KALK, KALK2, T, KALK2, KALK, KALK2, KALK2], 10, cap=KALK2, m=None); [muschel(k, P2(a, .28, 1.02), .26, 3, 1.3, (T, PERL, T), a, .35, tief=.25, ohren=False) for a in (PI / 4, 3 * PI / 4, -PI / 4, -3 * PI / 4)]; k.ball(PERL, (0, 1.2, 0), .17, 1, 0, (0, 0, 0), jit=.03)
def n48_walls_a(k): k.ao = .6; k.aos = .35; mauer48(k, 0, .75, .86, .2, 2)
def n48_gates(k):                                                       # Tor: zwei Schneckentürme, Korallenbogen mit Fächermuschel, Flügel als Kammmuscheln
    bod(k, 4.4, 1.5, SANDB, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 1.9, 0, 0)): mauer48(k, -.3, .35, .86, .2, 2)
        with k.at((s * 1.22, 0, 0)):
            lat(k, [(.42, 0), (.42, .12), (.36, .16), (.35, .95), (.4, 1.0), (.4, 1.16), (.36, 1.2), (.36, 1.45), (.44, 1.52), (.44, 1.58)], [KALK3, KALK2, KALK, KALK2, T, KALK2, KALK, KALK2, KALK2], 12, cap=KALK2, m=None); schnecke(k, .44, 1.0, 4, .64, (T, PERL), 12, (0, 1.58, 0))
            for e in (0, PI): fenster(k, e, .62, .34, .09); [stange(k, KOR, P2(e + a, .4, .02), P2(e + a * .8, .39, .5), .035, 4, .7, ende=True) for a in (.8, -.8)]
    schlauch(k, [KOR, KALK, T, T, KALK, KOR], [(-.95, 1.2, 0), (-.72, 1.48, 0), (-.4, 1.68, 0), (0, 1.76, 0), (.4, 1.68, 0), (.72, 1.48, 0), (.95, 1.2, 0)], [.13, .125, .12, .12, .12, .125, .13], 8, None); [muschel(k, (0, 1.72, e * .02), .55, 6, 1.35, (T, PERL), 0 if e > 0 else PI, .05, tief=.2) for e in (1,)]; [muschel(k, (s * .5, 1.66, 0), .32, 4, 1.3, (PERL, T), 0, 0, 0 - s * .45, tief=.2) for s in (1, -1)]; [leuchte_h(k, (s * .55, 1.5, e * .13)) for s in (1, -1) for e in (1, -1)]
    with k.part('door', (0, 0, 0)):
        for s in (1, -1):
            n = 5; O = lambda i: (lambda a: (s * (.02 + math.sin(a) * .72), .06 + math.cos(a) * (1.18 if i % 2 else 1.1)))(i / (2 * n) * PI / 2)
            for e in (1, -1):
                for j in range(n): c = (T, PERL)[j % 2]; z = lambda i: e * (.075 if i % 2 else .045); V = [(s * .02, .06, e * .05)] + [(*O(i), z(i)) for i in (2 * j, 2 * j + 1, 2 * j + 2)]; F = [(0, 1, 2), (0, 2, 3)]; k.add(V, F if (s * e) < 0 else [f[::-1] for f in F], c, mt(c), jit=.03)
            P = [(s * .02, .06)] + [O(i) for i in range(2 * n + 1)]; m = len(P); two(k, [(x, y, .046) for x, y in P] + [(x, y, -.046) for x, y in P], [(i, (i + 1) % m, m + (i + 1) % m, m + i) for i in range(m)], MESS); k.box(KALK2, (s * .37, .02, 0), (.7, .08, .12), b=0)
        [(rng(k, MESS, (0, .55, .075 * e - (.0 if e > 0 else .05)), .1, .05, 8)) for e in (1,)]; k.ball(KRI, (0, .55, 0), (.09, .09, .14), 1, 0, (0, 0, 0), m='g')
def leuchte_h(k, p): x, y, z = p; stange(k, MESS, (x, y, z), (x, y - .14, z), .012, 4); k.ball(KRI2, (x, y - .2, z), .062, 1, 0, (0, 0, 0), m='g'); lat(k, [(.07, 0), (.03, .05)], T, 6, (x, y - .17, z), m='t')
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_48|fhome_48_\d(_[bc])?|uniq_48|n48_\w+)$', n)}
