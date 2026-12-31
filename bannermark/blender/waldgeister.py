# Volk 46 Waldgeister: nichts ist gezimmert, alles gewachsen. Hohle Stämme mit Wurzelfüßen und glimmenden Rundfenstern, Dächer aus Riesenpilzen, Blattschindeln, Eichelkappen und geschlossenen Blütenknospen,
# Hütten aus geflochtenen Zweigen, Glockenblumen als Laternen, Baumscheiben als Stufen und Plätze, Mauern als Dornenhecke, das Tor aus zwei gebogenen Stämmen. Volksbau: der Weltenbaum.
# Von gewöhnlichen Bäumen heben sich die Bauten ab durch helle Rinde, dunklen Waldboden, Licht in Fenstern und Lampen und große Flächen in Spielerfarbe (Hüte, Knospen, Blüten, Blattbahnen).
from joseon import *
from volk_waldgeister import *
import re, contextlib
STA, STA2, WALD, NACHT, STEIN46 = 0xa87c4a, 0x7d5630, 0x7f7a42, 0x2a1c14, 0x9aa08c                    # Hausrinde hell und dunkel, Waldboden, Hohlraum, Feldstein
GOLDL, SILB, STEINP = 0xdcc64e, 0xa9d6a0, 0xb57a42                                                                     # Laub der Hauskronen: Gold und Silbergrün
P2 = lambda a, r, y=0.: (math.sin(a) * r, y, math.cos(a) * r)
# ====================================================================== Stämme, Türen, Fenster
def stamm(k, r, h, c=STA, c2=STA2, n=10, fuss=1.3, oben=1., w=6, deckel=None, dx=0., frei=.62, lang=1.75):
    """Hohler Stamm als Hauskörper mit Wurzelanläufen; vorn bleibt Platz für die Tür"""
    rinde(k, [(0, r * fuss, 0, 0), (h * .14, r * 1.1, 0, 0), (h * .5, r * .96, dx * .4, 0), (h, r * oben, dx, 0)], n, c, c2, tief=.045, oben=deckel)
    for i in range(w): a = frei + (TAU - 2 * frei) * i / max(1, w - 1); b = a + .12 * (-1) ** i; schlauch(k, [c2, mix(c, c2, .5)], [P2(a, r * .9, h * .3), P2(a, r * 1.32, h * .08 + .05), P2(b, r * lang, -.03)], [r * .2 + .03, r * .16 + .03, .035], 5)
def tuer(k, z, w=.42, h=.68, c=T, y=0., tief=.3, rahmen=RI2):
    """Rundbogentür in einem Rahmen aus gebogenen Ästen, Blick nach +z"""
    n = 6; B = lambda a, e, q: (math.cos(a) * (w / 2 + e), y + h - w / 2 + math.sin(a) * (w / 2 + e), q); A = [(e, a) for a in [i / n * PI for i in range(n + 1)] for e in (0,)]
    I = [(w / 2, y, z)] + [B(a, 0, z) for _, a in A] + [(-w / 2, y, z)]; O = [(w / 2 + .08, y, z + .02)] + [B(a, .08, z + .02) for _, a in A] + [(-w / 2 - .08, y, z + .02)]; m = len(I)
    k.add(O + [(a, b, z - tief) for a, b, _ in O], [(i, i + 1, m + i + 1, m + i) for i in range(m - 1)], rahmen, jit=.1); k.add([(a, b, z + .02) for a, b, _ in I] + O, [(i, i + 1, m + i + 1, m + i)[::-1] for i in range(m - 1)], tint(rahmen, 1.35), jit=.08)
    k.add([(a, b, z) for a, b, _ in I], [tuple(range(m))], c, mt(c)); [kiste(k, tint(rahmen, 1.2), (x, y, z), (.02, h * (.93 - abs(x) * 1.0), .012), ohne=(0, 1, 3)) for x in (-w * .22, w * .22)]; disc(k, GLIM, (0, y + h * .7, z + .015), w * .16, 7, 'g'); perle(k, HARZ, (w * .33, y + h * .42, z + .02), .025, 'g')
def fenster(k, a, y, R, r=.13, c=GLIM):
    """Rundes Astlochfenster mit Licht, a = Winkel um den Stamm"""
    with k.at(P2(a, R, y), a): rng(k, RI2, (0, 0, -.12), r * 1.35, .2, 8); disc(k, c, (0, 0, .088), r, 8, 'g'); [kiste(k, RI2, (0, -r, .092), (.022, 2 * r, .014), ohne=(0, 1, 3)), kiste(k, RI2, (0, -.011, .092), (2 * r, .022, .014), ohne=(3, 4, 5))]
def flecht(k, r, h, y=0., n=14, z=4, c=0xc09a5a, c2=0x8d6a38, oben=1.):
    """Wand aus geflochtenen Zweigen"""
    for j in range(z):
        R = lambda i, q: r * (1 + (oben - 1) * q / z) * (1.03 if (i + j) % 2 else .97); V = [P2(i / n * TAU, R(i, q), y + h * q / z) for q in (j, j + 1) for i in range(n)]; k.add(V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], (c, c2)[j % 2], jit=.1)
    [stange(k, RI2, P2(i / n * TAU, r * 1.0, y), P2(i / n * TAU, r * oben, y + h), .035, 4) for i in range(0, n, 2)]
# ====================================================================== Dächer
def flecken(k, A, B, n, W, c=PILZW, g=.34):
    """Tupfen genau in den Dachflächen zwischen Ring A und B = (r, y); W = Nummern der Felder"""
    for i in W:
        P = [V3(P2(a / n * TAU, r, y)) for r, y in (A, B) for a in (i, i + 1)]; m = (P[0] + P[1] + P[2] + P[3]) / 4; u = (P[1] - P[0]).normalized(); o = u.cross((P[2] + P[3]) / 2 - (P[0] + P[1]) / 2).normalized(); v = o.cross(u); s = g * min((P[1] - P[0]).length, ((P[2] + P[3] - P[0] - P[1]) / 2).length); k.add([tuple(m + o * .012 + (u * math.cos(b) + v * math.sin(b)) * s) for b in [j / 6 * TAU for j in range(6)]], [tuple(range(6))], c, jit=.02)
HUTF = (0xb57a42, 0x7f9440, 0xb48c40, 0x96502e)                                                                       # Pilzhüte in Naturfarben: Steinpilz, Moos, Ocker, Rostrot
def hutdach(k, r, y, h, c=T, n=12, hals=.35, dx=0., blumen=None):
    """Riesenpilz als Dach: Hut in Naturfarbe mit breitem Rand und Blütenkranz in Spielerfarbe, Lamellen darunter. c = T: Farbe nach Größe gewählt; sonst feste Hutfarbe, dann schmaler Rand ohne Kranz"""
    voll = c == T; c = HUTF[int(r * 100) % 4] if voll else c; q, e = (.77, .6) if voll else (.93, .3); bl = (7 if r > 1.2 else 5) if blumen is None and voll else blumen or 0
    with k.at((dx, y, 0)):
        lat(k, [(r * .97, -.07 * r), (r * 1.01, .05 * r), (r * (q + .1), h * (e - .18)), (r * q, h * e)] if voll else [(r * .97, -.07 * r), (r, .05 * r), (r * q, h * e)], T, n); lat(k, [(r * q, h * e), (r * .56, h * .8), (r * .24, h * .97), (0, h)] if voll else [(r * q, h * e), (r * .8, h * .55), (r * .5, h * .83), (0, h)], [c, tint(c, 1.08), tint(c, 1.14)], n, jit=.09)
        m = n * 2; g = lambda i, R, Y: P2(i / m * TAU, R, Y); [k.add([g(i, r * hals, .06), g(i + 1, r * hals, .06), g(i + 1, r * .965, -.068 * r), g(i, r * .965, -.068 * r)], [(0, 1, 2, 3)], (0xe4d2a8, 0xa98d60)[i % 2], jit=.03) for i in range(m)]
        for i in range(bl): a = (i + .5) / bl * TAU + .1; bluete(k, P2(a, r * .65, h * .7 + .005), min(.3, r * .2), T, GLIM if r > .7 else None, 5, .28, P2(a, .55, 1))
def blattdach(k, r, y, h, C=(LB, LB2, LB3), z=3, n=9, band=T, spitze=T, ph=0.):
    """Dach aus großen Blattschindeln in Ringen, oberster Ring in Spielerfarbe"""
    with k.at((0, y, 0)):
        lat(k, [(r * .3, .02), (r * .86, .03), (0, h * .92)], [NACHT, tint(C[0], .7)], n)
        for j in range(z): t = j / z; c = band if band and j == z - 1 else C[j % len(C)]; zacken(k, c, r * (1 - t) * .56, h * (t + .44 * (1 - .2 * t)), r * (1.02 - .92 * t), h * t * .94 - .03, h * .13, n, 1., ph + (j % 2) * PI / n)
        spitze and (k.cone(spitze, (0, h * .84, 0), r * .13, h * .34, 6, m=mt(spitze)))
def knospe(k, r, y, h, c=T, n=6, kelch=LB, auf=0.):
    """Geschlossene Blütenknospe als Dach, unten grüne Kelchblätter"""
    with k.at((0, y, 0)):
        lat(k, [(r * .5, 0), (r * .98, .02), (r * 1.1, h * .3), (r * .78, h * .66), (0, h)], [NACHT, c, c, c], n * 2, ph=PI / n / 2)
        for i in range(n): a = i / n * TAU; o = V3(P2(a, 1)); s = V3((math.cos(a), 0, -math.sin(a))); f = lambda R, Y, W: [tuple(o * (r * R) + V3((0, h * Y, 0)) + s * (r * W)), tuple(o * (r * (R + .07)) + V3((0, h * Y, 0))), tuple(o * (r * R) - s * (r * W))[:1] + (h * Y,) + tuple(o * (r * R) - s * (r * W))[2:]]; V = f(1.0, .02, .34) + f(1.18, .32, .42) + f(.9, .68, .3); V = V + [tuple(o * (r * (.12 + auf)) + V3((0, h * 1.12, 0)))]; two(k, V, [(1, 0, 3, 4), (2, 1, 4, 5), (4, 3, 6, 7), (5, 4, 7, 8), (7, 6, 9), (8, 7, 9)], c, mt(c)); b = a + PI / n; blatt(k, kelch, P2(b, r * .85, -.06), (math.sin(b), 1.6, math.cos(b)), h * .5, r * .3, P2(b, 1, 0))
def eichdach(k, r, y, h, c=0x9a6c30):
    """Eichelkappe mit Stiel, Rand in Spielerfarbe"""
    with k.at((0, y, 0)): lat(k, [(r * .6, .0), (r, -.05), (r * 1.06, h * .16), (r * .98, h * .42), (r * .66, h * .78), (0, h)], [NACHT, T, c, tint(c, 1.2), c], 11, jit=.09); ast(k, [(0, h * .9, 0), (.03, h * 1.25, 0), (.16, h * 1.5, .03)], [r * .1, r * .08, r * .07], RI2, 5); [blatt(k, LB2, (.06, h * 1.32, 0), d, r * .55, r * .17) for d in ((-.8, .3, .4), (.5, .1, -.8))]
def krone(k, p, r, C=(GOLDL, LB3), bl=5, s=1, flach=.62):
    """Laubkrone eines Hauses: Gold- oder Silberlaub mit großen Blüten in Spielerfarbe"""
    with k.at(p):
        k.blob(C[0], (0, r * .3, 0), (r, r * flach, r * .95), s, .1); [k.blob(C[(i + 1) % len(C)], P2(a, r * .72, r * (.12 + .16 * (i % 2))), (r * .5, r * .36, r * .5), 0, .1) for i, a in enumerate([j / 4 * TAU + .5 for j in range(4)])]
        for i in range(bl): a = i / bl * TAU + .25; e = .32 if i % 2 else .6; bluete(k, P2(a, r * .81 * math.cos(e), r * (.3 + flach * math.sin(e) * .9) + .02), r * .32, T, GLIM, 5, .3, P2(a, 1, .55 + e))
# ====================================================================== Kleinzeug
def lampe(k, p, h=.9, ry=0., s=1., c=T):
    """Glockenblume als Laterne"""
    with k.at(p, ry, s): schlauch(k, LB, [(0, 0, 0), (-.03, h * .55, 0), (.04, h * .95, 0), (.17, h * 1.0, 0), (.22, h * .9, 0)], [.03, .024, .02, .018, .016], 4); zacken(k, c, .035, h * .92, .115, h * .92 - .19, .04, 6, 1.); lat(k, [(.05, h * .9), (0, h * .96)], LB2, 5, (.22, 0, 0)) if 0 else None; blatt(k, LB2, (-.02, h * .3, 0), (-.8, .7, .3), .2, .06)
def lampe_(k, p, h=.9, ry=0., s=1., c=T):
    with k.at(p, ry, s):
        schlauch(k, LB, [(0, 0, 0), (-.03, h * .55, 0), (.04, h * .95, 0), (.17, h * 1.0, 0), (.22, h * .9, 0)], [.03, .024, .02, .018, .016], 4); blatt(k, LB2, (-.02, h * .3, 0), (-.8, .7, .3), .2, .06); haengelampe(k, (.22, h * .92, 0), 1., c)
lampe = lampe_
def haengelampe(k, p, s=1., c=T, faden=0.):
    """Glockenblüte mit Licht, hängt an p"""
    with k.at(p, 0, s): zacken(k, c, .035, 0, .115, -.2, .04, 6, 1.); lat(k, [(.036, 0), (0, .03)], LB2, 5); perle(k, GLIM, (0, -.17, 0), .055, 'g'); faden and stange(k, LB, (0, 0, 0), (0, faden, 0), .012, 3)
def ranke(k, a, b, n=5, hang=.25, bl=True):
    """Blütengirlande von a nach b, Blätter in Spielerfarbe"""
    a, b = V3(a), V3(b); f = lambda t: tuple(a + (b - a) * t - V3((0, hang * 4 * t * (1 - t), 0))); schlauch(k, LB, [f(i / 5) for i in range(6)], [.018] * 6, 3); [blatt(k, T if i % 2 else LB2, f((i + .5) / n), (0, -1, .05), .19, .07, (0, 0, 1)) for i in range(n)]
def pilze(k, p, s=1., c=PILZ, n=3):
    with k.at(p, k.R(0, 6), s): [(stange(k, PILZW, (x, 0, z), (x, h, z), .03, 5), lat(k, [(.02, h), (r, h - .015), (r * .8, h + r * .45), (0, h + r * .72)], [0xe4d2a8, c, c], 7, (x, 0, z))) for x, z, h, r in ((0, 0, .24, .13), (.15, .07, .14, .09), (-.09, .13, .1, .075))[:n]]
def farn(k, p, s=1., C=(FARN, LB)): 
    with k.at(p, k.R(0, 6), s): [blatt(k, C[i % 2], (0, 0, 0), P2(a, 1, .9 + .3 * (i % 2)), .36, .075) for i, a in enumerate([j / 6 * TAU for j in range(6)])]
def geist(k, p, ry=0., s=1., c=T):
    """Kleiner Waldgeist als Bewohner: Stämmchen mit Eichelkappe oder Blattschopf, Leuchtaugen und Laubkragen"""
    q = int(abs(p[0]) * 100 + abs(p[2]) * 37) % 3; b, kappe = ((STA, None), (0x829a4a, 0x8a6028), (STA2, None))[q]; d = tint(b, .72)
    with k.at(p, ry, s):
        lat(k, [(.12, 0), (.085, .1), (.08, .34), (.1, .42), (.095, .54)], [d, b, tint(b, 1.08), b], 7, ph=PI / 7, cap=None if kappe else MO2); zacken(k, c, .07, .36, .16, .2, .05, 6, .95); [disc(k, NACHT, (x, .465, .098), .03, 6) or disc(k, GLIM, (x, .465, .103), .018, 5, 'g') for x in (-.042, .042)]; [stange(k, d, (e * .08, .32, 0), (e * .18, .2, .07), .026, 4, .6) for e in (1, -1)]
        if kappe: lat(k, [(.125, .515), (.125, .545)], c, 7, cap=False); lat(k, [(.125, .545), (.09, .61), (0, .645)], kappe, 7); stange(k, RI2, (0, .63, 0), (.02, .71, 0), .014, 3, .7)
        else: [blatt(k, (LB2, c)[a > 2], (0, .53, 0), P2(a, .8, 1), .17, .05) for a in (0, 1.6, 3.1, 4.7)]
def tier(k, p, ry=0., art='reh', c=RE, hell=RE2, s=1., blumen=False):
    """Stehendes Reittier, ohne bewegliche Teile"""
    alt = k.part; k.part = lambda n, q: k.at(q)
    try:
        with k.at(p, ry, s): hirsch(k, art, c, hell, blumen=blumen)
    finally: k.part = alt
def scheibe(k, p, r=.3, h=.08, n=9): x, y, z = p; lat(k, [(r, 0), (r * 1.03, h * .5), (r * .97, h)], RI2, n, (x, y, z), cap=KERN); disc_y(k, RI3, (x, y + h + .004, z), r * .6, n); disc_y(k, KERN, (x, y + h + .008, z), r * .4, n)
def disc_y(k, c, p, r, n=9, m=None): x, y, z = p; k.add([(x + math.sin(i / n * TAU) * r, y, z + math.cos(i / n * TAU) * r) for i in range(n)], [tuple(range(n))], c, m or mt(c), jit=.02)
def ziel(k, p, ry=0., r=.32):
    """Zielscheibe: Baumscheibe auf Astgabel"""
    with k.at(p, ry):
        with k.at((0, .58, -.03), PI): disc(k, STA, (0, 0, .002), r * 1.08, 10)
        [stange(k, RI2, (e * .2, 0, .0), (e * .05, .95, -.06), .035, 4) for e in (1, -1)]; stange(k, RI2, (0, 0, -.35), (0, .8, -.06), .03, 4); [(rng(k, c, (0, .58, z), q, .04 if j else .09, 10)) for j, (c, q, z) in enumerate(((RI2, r * 1.08, -.03), (KERN, r, .03), (T, r * .72, .045), (KERN, r * .42, .06), (HARZ, r * .16, .075)))]; [stange(k, RI3, (x, .58 + y, .1), (x * 1.3, .66 + y, .42), .011, 3) or blatt(k, T, (x * 1.25, .65 + y, .38), (x, .5, 1), .1, .03) for x, y in ((.06, .05), (-.09, -.06))]
def holzstoss(k, p, n=3, l=1., ry=0., r=.1):
    with k.at(p, ry): [(stange(k, (RI, STA, RI3)[(i + j) % 3], (-l / 2, r + j * r * 1.75, (i - (n - j - 1) / 2) * r * 2.05), (l / 2, r + j * r * 1.75, (i - (n - j - 1) / 2) * r * 2.05), r, 7), [disc_x(k, KERN, (e * l / 2, r + j * r * 1.75, (i - (n - j - 1) / 2) * r * 2.05), r, 7, e) for e in (1, -1)]) for j in range(n) for i in range(n - j)]
def disc_x(k, c, p, r, n, e): x, y, z = p; k.add([(x, y + math.cos(i / n * TAU) * r, z + math.sin(i / n * TAU) * r) for i in range(n)], [tuple(range(n))[::e]], c, mt(c), jit=.05)
def stein(k, p, s=.3, moos=True): x, y, z = p; k.rock(STEIN46, (x, y, z), (s, s * .8, s * .9), 8); moos and k.blob(MO, (x, y + s * .72, z), (s * .62, s * .2, s * .55), 0, .12)
def ring_steg(k, r0, r1, y, n=12, c=KERN, gel=True, luecke=()):
    """Umlaufende Plattform aus Rinde mit Zweiggeländer"""
    lat(k, [(r0, y - .22), (r1, y - .03), (r1 * 1.02, y + .03), (r0 * .9, y + .045)], [RI2, RI2, c], n, cap=False); disc_y(k, c, (0, y + .043, 0), r0 * .92, n); Q = [P2(i / n * TAU, r1 * .96, y) for i in range(n)]
    if gel: [stange(k, RI, q, (q[0], y + .28, q[2]), .022, 4) for i, q in enumerate(Q) if i not in luecke]; [stange(k, T, (Q[i][0], y + .27, Q[i][2]), (Q[(i + 1) % n][0], y + .27, Q[(i + 1) % n][2]), .03, 4, m='t') for i in range(n) if i not in luecke and (i + 1) % n not in luecke]
def blattfahne(k, p, h=1.8, ry=0., s=1.):
    """Lebendes Banner: dünner Birkenstamm mit großem Blatt in Spielerfarbe"""
    with k.at(p, ry): stange(k, BIR, (0, 0, 0), (0, h, 0), .035, 5, .6); ast(k, [(0, h * .95, 0), (.2 * s, h * 1.02, 0), (.42 * s, h * .97, 0)], [.02, .017, .008], BIR); O = [(.02, 0), (.42, 0), (.4, -.18), (.5, -.3), (.38, -.38), (.36, -.56), (.22, -.82), (.08, -.56), (.06, -.38), (-.03, -.3), (.05, -.18)]; f = lambda a, d, o=0.: (a * s, h * .97 + d * s, .03 * math.sin(a * 9) + o); m = len(O); two(k, [f(*q) for q in O] + [f(.22, -.3)], [(i, (i + 1) % m, m) for i in range(m)], T, 't'); [k.add([f(.205, -.02, e * .012), f(.235, -.02, e * .012), f(.22, -.76, e * .012)], [(0, 1, 2)[::-e]], LB3, jit=0) for e in (1, -1)]; [blatt(k, LB2, (0, h * .97, 0), P2(a, 1, .9), .2, .06) for a in (.4, 2.5, 4.4)]
def hecke(k, x0, x1, h=.86, w=.24, bl=1, laub=12, n=3):
    """Lebende Dornenhecke längs x, Enden passen aneinander"""
    q = [(-w, 0), (-w * 1.05, h * .45), (-w * .72, h * .86), (0, h), (w * .72, h * .86), (w * 1.05, h * .45), (w, 0)]; m = len(q); V = []
    for i in range(n + 1): s = 0 if i in (0, n) else 1; V += [(x0 + (x1 - x0) * i / n + s * k.R(-.03, .03), y + (s * k.R(-.05, .09) if y else 0), z * (1 + s * k.R(-.04, .2))) for z, y in q]
    [k.add(V, [(i * m + j, i * m + j + 1, i * m + m + j + 1, i * m + m + j)], mix(mix(FARN, LB, (.3, .8, 1, 1, .8, .3)[j]), LB2, (0, .25, .6, .6, .25, 0)[j] * k.R(0, 1)), jit=.1) for i in range(n) for j in range(m - 1)]
    L = x1 - x0; [blatt(k, (LB2, LB3, LB)[i % 3], (x0 + L * ((i * .618) % 1 * .84 + .08), h * (.3 + .55 * ((i * .37) % 1)), e * w * (1.06 if (i * .37) % 1 < .5 else .86)), (k.R(-.8, .8), .75, e * .45), .24, .08, (0, .3, e)) for i in range(laub) for e in ((1, -1)[i % 2],)]
    for e in (1, -1): schlauch(k, RI2, [(x0 + .03, 0, e * w * .8), (x0 + L * .4, h * .62, e * w * 1.12), (x1 - .03, h * .4, e * w * 1.1)], [.05, .04, .028], 4)
    [rohr(k, DORN, (x0 + L * u, h * .86, z), .032, .27, 3, 0, (z * 3.4, 0, r)) for u, z, r in ((.12, .08, .3), (.38, -.1, -.2), (.62, .1, .25), (.88, -.07, -.3))]; [rohr(k, DORN, (x0 + L * u, h * .55, e * w), .028, .2, 3, 0, (e * 1.15, 0, .2)) for u, e in ((.3, 1), (.7, 1), (.5, -1))]
    for i in range(bl): e = (1, -1)[i % 2]; bluete(k, (x0 + L * (i + .5) / bl, h * .8, e * w * .92), .1, T, GLIM, 5, .35, (0, .7, e))
def boden(k, w=4.4, d=4.4, c=WALD): bod(k, w, d, c, 16, 3, 2); [disc_y(k, mix(MO, c, .3), (x * w * .33, .05, z * d * .33), .3, 7) for x, z in ((-1, .8), (1, -.9), (.9, .75))]; [farn(k, (x * w * .43, 0, z * d * .42), 1.) for x, z in ((-1, -1), (1, -.9), (-.98, .5))]
def weg(k, Q, r=.2): [scheibe(k, (x, .0, z), r * k.R(.85, 1.1), .075, 8) for x, z in Q]
def haus(k, p, r, h, dach='hut', ry=0., c=STA, c2=STA2, rd=1.55, hd=.8, fe=(1.1, -1.1, PI), tw=.42, th=.68, etage=False, oben=1., **kw):
    """Ein gewachsenes Haus: Stamm, Tür, Rundfenster rundum, Dach nach Wahl"""
    with k.at(p, ry):
        stamm(k, r, h, c, c2, oben=oben, **kw); tuer(k, r * 1.13 + .06, tw, th); [fenster(k, a, h * (.62 if not etage else .4), r * .97, r * .15 + .045) for a in fe]
        if etage: [fenster(k, a, h * .78, r * (.96 + (oben - 1) * .6), r * .13 + .04) for a in (0, 1.6, -1.6, PI)]
        q = r * oben
        if dach == 'hut': hutdach(k, q * rd, h, hd, hals=1 / rd)
        elif dach == 'rot': hutdach(k, q * rd, h, hd, STEINP, hals=1 / rd)
        elif dach == 'blatt': blattdach(k, q * rd, h - .03, hd)
        elif dach == 'knospe': knospe(k, q * rd * .74, h, hd)
        elif dach == 'eichel': eichdach(k, q * rd * .82, h, hd)
def astschlot(k, p, h=.5, rauch=True, r=.07): x, y, z = p; ast(k, [(x, y, z), (x * 1.15, y + h * .5, z), (x * 1.12, y + h, z)], [r * 1.3, r, r * 1.15], RI2, 6); disc_y(k, NACHT, (x * 1.12, y + h, z), r, 6); rauch and k.mark('smoke', (x * 1.12, y + h + .05, z))
def feuerschale(k, p, s=1.):
    """Glühendes Harz in einem ausgehöhlten Stumpf"""
    with k.at(p, 0, s): lat(k, [(.3, 0), (.22, .1), (.25, .26), (.19, .26), (.17, .2)], [RI2, RI, KERN, KERN], 9, cap=False); disc_y(k, HARZ, (0, .2, 0), .18, 9, 'g'); [k.cone(e, (x, .2, z), .06, q, 5, m='g') for x, z, q, e in ((0, 0, .3, 0xffb84a), (.08, .05, .2, GLIM), (-.07, .04, .18, 0xff9a3a))]; k.mark('fire', (0, .3, 0))
# ====================================================================== Haupthaus
def hall_0_46(k):                                                       # großer hohler Stumpf mit Pilzhut, Flechthütte, Feuerschale
    boden(k, 5.8, 5.6); haus(k, (0, 0, -.6), 1.05, 1.75, 'hut', rd=1.6, hd=1.05, fe=(.95, -.95, 2.2, -2.2, PI), tw=.6, th=.95, w=8); bluete(k, (0, 1.32, .66), .2, T, GLIM, 6, .3, (0, .15, 1)); astschlot(k, (.62, 2.45, -.75), .6)
    with k.at((-1.95, 0, .55), .5): flecht(k, .5, .55, 0, 12, 4); tuer(k, .53, .34, .48, RI3, tief=.2); blattdach(k, .82, .52, .62)
    with k.at((1.95, 0, .3), -.4): haus(k, (0, 0, 0), .4, .62, 'eichel', rd=1.6, hd=.45, fe=(1.5, -1.5, PI), tw=.28, th=.46, w=5)
    feuerschale(k, (.9, 0, 1.6), 1.1); [holzstoss(k, (x, 0, z), 1, .7, a, .12) for x, z, a in ((1.55, 1.95, -.7), (.25, 1.95, .5))]; weg(k, ((0, 1.0), (-.1, 1.5), (-.3, 2.0))); lampe(k, (-.75, 0, .85), 1.1, PI); lampe(k, (.75, 0, .85), 1.1, 0); blattfahne(k, (-1.2, 0, 1.7), 2.1); pilze(k, (2.3, 0, -1.2), 1.6, HERBST); pilze(k, (-2.2, 0, -1.3), 1.5); stein(k, (-1.75, 0, -1.9), .3); geist(k, (-.75, 0, 1.55), .5); ranke(k, (-1.0, 1.72, .75), (1.0, 1.72, .75), 6, .22); k.mark('spots', (0, 0, 1.4), PI)
def hall_1_46(k):                                                       # Haupthaus mit Ringsteg, zwei Seitenstämme, Hängebrücken
    boden(k, 5.9, 5.8); haus(k, (0, 0, -.7), 1.1, 2.55, None, fe=(.85, -.85, 2.2, -2.2), tw=.66, th=1.02, etage=True, w=8, deckel=KERN)
    with k.at((0, 0, -.7)): ring_steg(k, 1.02, 1.55, 1.42, 12, luecke=(0,)); hutdach(k, 1.95, 2.5, 1.0, hals=.55); flecht(k, .45, .35, 3.35, 10, 2); blattdach(k, .82, 3.62, .75); bluete(k, (0, 1.95, 1.17), .2, T, GLIM, 6, .3, (0, .1, 1)) if 0 else None
    for s, d in ((1, 'knospe'), (-1, 'eichel')): haus(k, (s * 2.05, 0, .35), .5, 1.25, d, -s * .35, rd=1.65, hd=.8 if s > 0 else .55, fe=(1.4, -1.4, PI), tw=.34, th=.56, w=5); schlauch(k, RI3, [(s * 1.3, 1.38, -.35), (s * 1.62, 1.18, .0), (s * 1.85, 1.12, .2)], [.09, .08, .09], 5)
    astschlot(k, (-.75, 3.1, -1.1), .6); weg(k, ((0, .95), (.05, 1.45), (-.05, 1.95), (.1, 2.45)), .24); [lampe(k, (s * .85, 0, .95), 1.2, 0 if s > 0 else PI, 1.1) for s in (1, -1)]; [blattfahne(k, (s * 1.35, 0, 1.75), 2.3, 0 if s > 0 else PI) for s in (1, -1)]; feuerschale(k, (-.8, 0, 2.2), .9); ranke(k, (-.95, 1.35, .75), (.95, 1.35, .75), 6, .1); [pilze(k, (x, 0, z), 1.5, c) for x, z, c in ((2.3, -1.5, PILZ), (-2.4, -1.1, HERBST))]; geist(k, (.75, 0, 1.75), -.5); geist(k, (-1.9, 0, 1.5), .6); stein(k, (1.9, 0, -2.1), .32); k.mark('spots', (0, 0, 1.5), PI)
def hall_2_46(k):                                                       # Königsbaum: drei verwachsene Stämme, Stege, Blütenknospen, goldene Krone
    boden(k, 6.0, 6.0); z = -.6
    haus(k, (0, 0, z), 1.12, 3.0, None, fe=(.8, -.8, 2.3, -2.3), tw=.74, th=1.15, etage=True, w=7, deckel=KERN)
    with k.at((0, 0, z)):
        ring_steg(k, 1.02, 1.62, 1.6, 12, luecke=(0,)); hutdach(k, 1.62, 2.88, .62, n=13, hals=.66); rinde(k, [(3.3, .62, 0, 0), (4.0, .5, 0, 0)], 9, STA, STA2, tief=.045); [fenster(k, a, 3.72, .54, .12) for a in (0, 1.6, -1.6, PI)]; [ast(k, [P2(a, .3, 3.8), P2(a, .7, 4.05), P2(a + .2, .95, 4.35)], [.13, .1, .05], STA2, 5) for a in (.8, 2.4, 3.9, 5.5)]; krone(k, (0, 4.15, 0), 1.12, bl=7)
        [haengelampe(k, P2(a, 1.38, 2.83), 1.1, T) for a in (.5, -.5, 1.5, -1.5)]
    for s in (1, -1):
        haus(k, (s * 2.02, 0, .0), .58, 1.95, 'knospe', -s * .3, rd=1.75, hd=1.05, fe=(1.3, -1.3, PI), tw=.38, th=.62, etage=True, w=5); schlauch(k, RI3, [(s * 1.4, 1.55, -.45), (s * 1.62, 1.5, -.3), (s * 1.8, 1.45, -.1)], [.1, .1, .1], 5)
        with k.at((s * 1.55, 0, 1.75)): stamm(k, .3, .55, w=5, deckel=KERN, frei=.2); hutdach(k, .55, .5, .36, STEINP, 10)
        lampe(k, (s * .8, 0, 1.0), 1.35, 0 if s > 0 else PI, 1.15); blattfahne(k, (s * 2.35, 0, 1.45), 2.6, 0 if s < 0 else PI, 1.1); schlauch(k, [STA2, RI], [(s * 2.4, -.03, -1.9), (s * 1.8, .75, -1.75), (s * .7, 1.1, -1.4)], [.08, .16, .2], 6)
    astschlot(k, (.9, 3.2, -.95), .5); weg(k, ((0, 1.05), (.06, 1.55), (-.06, 2.05), (0, 2.6)), .28); ranke(k, (-1.0, 1.5, .85), (1.0, 1.5, .85), 7, .12); feuerschale(k, (-.85, 0, 2.35), .9); [pilze(k, (x, 0, zz), 1.6, c) for x, zz, c in ((-2.5, -1.0, PILZ), (1.6, -2.3, HERBST))]; geist(k, (.75, 0, 1.9), -.5, 1.1); geist(k, (-.9, 0, 1.7), .5, 1.1); k.mark('spots', (0, 0, 1.6), PI)
# ====================================================================== Wohnhäuser
def klein_(k, c=WALD): bod(k, 2.85, 2.85, c, 14, 2, 1); farn(k, (-1.15, 0, -.95), .9); disc_y(k, mix(MO, c, .3), (.9, .05, .8), .22, 7)
def fhome_46_0(k):                                                      # Flechthütte mit Blattdach
    klein_(k)
    with k.at((0, 0, -.15)): flecht(k, .66, .62, 0, 14, 4); tuer(k, .7, .36, .54, tief=.2); fenster(k, 1.35, .36, .66, .1); fenster(k, -1.35, .36, .66, .1); fenster(k, PI, .36, .66, .1); blattdach(k, 1.02, .58, .85)
    lampe(k, (.62, 0, .8), .75); pilze(k, (-.85, 0, .8), 1.); weg(k, ((0, .9),), .17); holzstoss(k, (1.05, 0, -.7), 2, .5, 1.3, .07); k.mark('spots', (0, 0, 1.0), PI)
def fhome_46_0_b(k):                                                    # Eichelhaus im Stumpf
    klein_(k); haus(k, (.05, 0, -.15), .6, .82, 'eichel', rd=1.62, hd=.6, fe=(1.25, -1.25, PI), tw=.36, th=.56); lampe(k, (-.72, 0, .75), .75, PI); [k.ball(0xb8863c, (x, .09, z), (.08, .1, .08), 0, .05) or lat(k, [(.088, .15), (.06, .2), (0, .215)], RI, 6, (x, 0, z)) for x, z in ((.8, .75), (1.0, .55), (.95, .85))]; weg(k, ((.05, .95),), .17); pilze(k, (1.05, 0, -.85), .9, HERBST); k.mark('spots', (0, 0, 1.0), PI)
def fhome_46_0_c(k):                                                    # Pilzhaus: heller Stiel, Hut in Spielerfarbe
    klein_(k); haus(k, (0, 0, -.1), .52, .72, 'hut', c=BIR, c2=0xc9b892, rd=1.95, hd=.72, fe=(1.25, -1.25, PI), tw=.34, th=.54, w=5, lang=1.6); pilze(k, (.95, 0, .55), 1.7, HUTF[2]); pilze(k, (-1.0, 0, .45), 1.1); lampe(k, (-.55, 0, .85), .7, PI); weg(k, ((0, .9),), .17); k.mark('spots', (0, 0, 1.0), PI)
def fhome_46_1(k):                                                      # Stammhaus mit Pilzhut und kleinem Anbau
    klein_(k); haus(k, (-.15, 0, -.15), .68, 1.2, 'hut', rd=1.55, hd=.78, fe=(1.2, -1.2, PI), tw=.4, th=.66, w=7); astschlot(k, (.32, 1.75, -.35), .42)
    with k.at((.95, 0, .3), .5): flecht(k, .3, .4, 0, 10, 3); blattdach(k, .5, .37, .42)
    lampe(k, (-.85, 0, .75), .9, PI); pilze(k, (.75, 0, .95), .9); weg(k, ((-.1, 1.0),), .18); ranke(k, (-.8, 1.12, .5), (.5, 1.12, .5), 4, .14); k.mark('spots', (0, 0, 1.05), PI)
def fhome_46_1_b(k):                                                    # Doppelstock mit Blattdach und Austritt
    klein_(k); haus(k, (0, 0, -.2), .62, 1.55, 'blatt', rd=1.7, hd=.95, fe=(1.4, -1.4, PI), tw=.38, th=.62, etage=True, w=6)
    with k.at((0, 0, -.2)): lat(k, [(.1, .7), (.34, .86), (.36, .92)], [RI2, KERN], 8, (0, 0, .72), cap=KERN); [stange(k, T, (x, .92, .72 + z), (x, 1.12, .72 + z), .025, 4, m='t') for x, z in ((-.3, .1), (.3, .1), (0, .33), (-.2, .26), (.2, .26))]
    lampe(k, (.72, 0, .75), .85); pilze(k, (-.9, 0, .75), 1.1, HERBST); weg(k, ((0, 1.05),), .18); holzstoss(k, (-1.05, 0, -.5), 2, .5, 1.4, .07); astschlot(k, (-.35, 2.0, -.4), .35); k.mark('spots', (0, 0, 1.1), PI)
def fhome_46_1_c(k):                                                    # liegender hohler Stamm, vorn Tür in der Schnittfläche
    klein_(k); n = 10
    with k.at((0, .56, 0)):
        R = [[(math.sin(i / n * TAU) * r * (1.04 if i % 2 else .96), math.cos(i / n * TAU) * r + dy, z) for i in range(n)] for z, r, dy in ((.75, .68, .03), (.2, .62, 0), (-.5, .6, 0), (-1.05, .66, .02))]; [k.add(R[j] + R[j + 1], [(i, (i + 1) % n, n + (i + 1) % n, n + i)], mix(STA, STA2, (.1, .7)[(i + j) % 2] * k.R(.6, 1.1))) for j in range(3) for i in range(n)]
        disc(k, KERN, (0, .03, .74), .66, n); disc(k, RI3, (0, .03, .746), .6, n); disc(k, KERN, (0, .03, .75), .56, n); k.add([(x, y, z - .0) for x, y, z in R[3]], [tuple(range(n))], KERN); fenster(k, PI, .1, 1.0, .16); [rng(k, T, (0, .03, .755), .5, .01, n)]
    tuer(k, .82, .42, .68, RI3, .02, .1); [fenster(k, 0, 0, 0, .1) for _ in ()]; k.blob(MO, (0, 1.12, -.35), (.5, .14, .6), 1, .1); [(stange(k, PILZW, (x, 1.1, z), (x, 1.1 + h, z), .06, 6), hutdach(k, r, 1.1 + h, r * .6, T, 9)) if 0 else None for x, z, h, r in ()]
    for x, z, h, r in ((.18, -.1, .3, .38), (-.2, -.62, .22, .3)):
        with k.at((x, 1.12, z)): stange(k, PILZW, (0, 0, 0), (0, h + .05, 0), .07, 6); hutdach(k, r, h, r * .62, T, 10)
    for s in (1, -1):
        with k.at((s * .6, .62, -.3), s * PI / 2): rng(k, RI2, (0, 0, -.1), .17, .16, 8); disc(k, GLIM, (0, 0, .066), .12, 8, 'g')
    lampe(k, (-.75, 0, .95), .8, PI); [stein(k, (s * .72, 0, z), .18, False) for s, z in ((1, .4), (-1, .35), (1, -.75), (-1, -.8))]; pilze(k, (.95, 0, .85), 1.); k.mark('spots', (0, 0, 1.1), PI)
def fhome_46_2(k):                                                      # Doppelpilz mit Steg
    klein_(k); haus(k, (-.35, 0, -.25), .66, 1.75, 'hut', rd=1.5, hd=.82, fe=(1.3, -1.3, PI), tw=.4, th=.66, etage=True, w=6); haus(k, (.82, 0, .1), .4, .95, 'rot', -.2, rd=1.6, hd=.45, fe=(1.4, PI), tw=.28, th=.48, w=4); ring = None
    schlauch(k, RI3, [(.15, 1.2, -.1), (.5, 1.12, .0), (.75, 1.0, .1)], [.08, .07, .08], 5); astschlot(k, (-.72, 2.25, -.45), .4); lampe(k, (.35, 0, .85), 1.0); lampe(k, (-1.1, 0, .65), .9, PI); weg(k, ((-.35, .95), (-.2, 1.25)), .17); ranke(k, (-.95, 1.0, .45), (.3, 1.0, .45), 4, .1) if 0 else None; bluete(k, (-.35, .92, .48), .13, T, GLIM, 6, .3, (0, .2, 1)); k.mark('spots', (0, 0, 1.15), PI)
def fhome_46_2_b(k):                                                    # Baumhaus: Knospe auf Astgabel, Wendelstufen
    klein_(k); z = -.15
    with k.at((0, 0, z)):
        stamm(k, .42, 1.25, w=6, frei=.5, lang=2.1); tuer(k, .52, .32, .56); ring_steg(k, .4, .92, 1.25, 10); flecht(k, .55, .5, 1.28, 12, 3); [fenster(k, a, 1.55, .55, .1) for a in (0, 1.6, PI, -1.6)]; knospe(k, .8, 1.76, .95)
        for i in range(7): a = .75 + i * .42; q = P2(a, .62, .14 + i * .155); kiste(k, KERN, q, (.34, .05, .16), (0, a + PI / 2, 0), ohne=())
    [haengelampe(k, P2(a, .84, 1.19), .9) for a in (.6, -.9)] and None; lampe(k, (-.85, 0, .75), .8, PI); pilze(k, (.95, 0, .7), 1.1, HERBST); stein(k, (-1.0, 0, .1), .16); k.mark('spots', (0, 0, 1.1), PI)
def fhome_46_2_c(k):                                                    # hohes Haus mit Goldkrone und Blütenerker
    klein_(k); z = -.2; haus(k, (0, 0, z), .66, 1.6, None, fe=(1.25, -1.25, PI), tw=.42, th=.68, etage=True, w=7, deckel=KERN)
    with k.at((0, 0, z)): zacken(k, T, .6, 1.72, 1.0, 1.4, .1, 10, 1.); lat(k, [(.7, 1.68), (.45, 1.95)], STA2, 9, cap=False); krone(k, (0, 1.85, 0), .82, bl=6)
    with k.at((.8, 0, .25), .6): stange(k, STA2, (-.35, .6, -.3), (0, .95, 0), .08, 5); lat(k, [(.05, .82), (.24, .95), (.25, 1.25)], [RI2, 0xc09a5a], 9); fenster(k, 0, 1.12, .23, .08); knospe(k, .3, 1.25, .42, T, 5)
    lampe(k, (-.75, 0, .75), .95, PI); pilze(k, (1.0, 0, .85), 1.); weg(k, ((0, 1.05),), .18); k.mark('spots', (0, 0, 1.12), PI)
# ====================================================================== Weltenbaum
def uniq_46(k):
    """Weltenbaum: Wurzelbögen als Eingang, Wendelstufen, Plattformen mit Knospenhäusern, Lampions und Bänder in Spielerfarbe, goldene Krone"""
    boden(k, 4.5, 4.5); C, D = 0xb98d58, 0x85603a; tw = lambda y: .16 * math.sin(y * 1.2)
    rinde(k, [(0, 1.0, 0, 0), (.45, .84, 0, 0), (1.3, .7, tw(1.3), 0), (2.3, .6, tw(2.3), 0), (3.3, .56, tw(3.3), 0), (4.0, .66, tw(4), 0)], 12, C, D, tief=.06)
    for i, a in enumerate((.62, 1.35, 2.15, PI, -2.15, -1.35, -.62)): b = a + .1 * (-1) ** i; schlauch(k, [C, mix(C, D, .5), D], [P2(a, .55, 1.55), P2(a, 1.12, 1.12), P2(a * 1.02, 1.62, .55), P2(b, 2.05, -.04)], [.3, .25, .19, .08], 7); k.blob(MO, P2(a, 1.18, 1.28), (.24, .09, .24), 0, .12)
    schlauch(k, [C, C, C, C], [(-.86, -.03, 1.62), (-.72, .85, 1.42), (0, 1.32, 1.3), (.72, .85, 1.42), (.86, -.03, 1.62)], [.17, .15, .14, .15, .17], 7); tuer(k, 1.0, .74, 1.1, T, tief=.5); bluete(k, (0, 1.42, 1.42), .26, T, GLIM, 7, .3, (0, .25, 1)); [haengelampe(k, (s * .42, 1.08, 1.4), 1.15) for s in (1, -1)]
    for i in range(12): a = .75 + i * .36; y = .5 + i * .135; R = .92 - .012 * i; kiste(k, KERN, (P2(a, R)[0] + tw(y), y, P2(a, R)[2]), (.42, .06, .2), (0, a + PI / 2, 0), ohne=())
    with k.at((tw(2.15), 0, 0)): ring_steg(k, .6, 1.28, 2.15, 14, luecke=(12,))
    for a in (.0, 2.1, -2.1):
        with k.at((tw(2.15) + P2(a, .92)[0], 2.17, P2(a, .92)[2]), a): lat(k, [(.26, 0), (.3, .2), (.26, .44)], [0xc09a5a, STA2], 9); tuer(k, .31, .22, .36, GLIM if 0 else RI3, tief=.1); knospe(k, .34, .43, .52, T, 5)
    with k.at((tw(3.2), 0, 0)): ring_steg(k, .55, 1.0, 3.2, 12); [fenster(k, a, 3.62, .6, .13) for a in (0, 1.57, PI, -1.57)]; [fenster(k, a, 2.72, .6, .13) for a in (1.05, -1.05, PI)]
    for a, r in ((.4, 1.5), (1.5, 1.45), (2.6, 1.5), (3.7, 1.4), (4.75, 1.5), (5.75, 1.4)): schlauch(k, [C, D], [P2(a, .35, 3.75), P2(a, .95, 4.3), P2(a + .15, r, 4.75)], [.24, .17, .07], 6)
    k.blob(LB3, (0, 5.5, 0), (1.55, 1.05, 1.5), 2, .1); [blatt(k, (LB3, GOLDL, T)[i % 3], P2(i * 2.4, 1.72 * math.cos(e) + .1, 5.2 + 1.15 * math.sin(e)), P2(i * 2.4, 1, .1 + e), .4, .16) for i in range(34) for e in ((-.15, .2, .55, .95)[i % 4],)]; [k.blob(c, P2(a, r, y), (q, q * .68, q), 1, .1) for a, r, y, q, c in ((.35, 1.3, 4.95, .85, GOLDL), (1.4, 1.35, 5.1, .82, LB3), (2.45, 1.3, 4.9, .85, GOLDL), (3.5, 1.35, 5.05, .82, SILB), (4.5, 1.3, 4.95, .85, GOLDL), (5.5, 1.35, 5.15, .82, SILB), (1., .55, 6.25, .7, GOLDL), (4., .5, 6.3, .65, SILB))]
    for i in range(16): a = i * 2.4; e = (.1, .45, .8, 1.15)[i % 4]; R = 1.56 * math.cos(e) + .28 * (e < .3); bluete(k, P2(a, R, 5.3 + 1.15 * math.sin(e)), .32, T, GLIM, 5, .35, P2(a, math.cos(e), math.sin(e) + .25))
    for i in range(9): a = i / 9 * TAU + .2; haengelampe(k, P2(a, 1.62, 4.18 - .22 * (i % 3)), 1.35, T if i % 3 else GOLDL, .42 + .16 * (i % 3))
    for a in (.75, 2.3, -.75, -2.3): f = lambda y, o: P2(a + .1 * math.sin(y * 3), 1.33 + .04 * math.sin(y * 4), y)[:1] + (y,) + P2(a + .1 * math.sin(y * 3), 1.33 + .04 * math.sin(y * 4), y)[2:]; s = V3((math.cos(a), 0, -math.sin(a))) * .13; Y = [2.1, 1.75, 1.4, 1.05]; V = [tuple(V3(f(y, 0)) + s * e) for y in Y for e in (-1, 1)] + [tuple(V3(f(.86, 0)))]; two(k, V, [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6), (6, 7, 8)], T, 't')
    n = 22; V = []                                                      # Blütenband windet sich um den oberen Stamm
    for i in range(n + 1): a = i / n * TAU * 1.5 + 3.6; y = 2.35 + i / n * .72; V += [(P2(a, .68)[0] + tw(y), y, P2(a, .68)[2]), (P2(a, .66)[0] + tw(y), y + .13, P2(a, .66)[2])]
    two(k, V, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)], T, 't')
    weg(k, ((0, 1.72), (.02, 2.05)), .2); [lampe(k, (s * 1.25, 0, 1.75), 1.0, 0 if s > 0 else PI) for s in (1, -1)]; pilze(k, (1.85, 0, 1.0), 1.5, PILZ); pilze(k, (-1.9, 0, -.7), 1.4, HERBST); geist(k, (.62, 0, 1.95), -.4, 1.05); geist(k, (-.6, 0, 2.0), .5, .95); k.mark('spots', (0, 0, 1.9), PI)
# ====================================================================== Militär
def waffen(k, p, ry=0.):
    """Astgabel mit Dornlanzen und Blattschild"""
    with k.at(p, ry): [ast(k, [(s * .42, 0, 0), (s * .4, .5, 0), (s * .5, .72, 0)], [.05, .04, .02], RI2) for s in (1, -1)]; stange(k, RI2, (-.45, .5, 0), (.45, .5, 0), .03, 4); [(stange(k, RI3, (x, 0, .16), (x, 1.05, -.1), .02, 4), stange(k, DORN, (x, 1.03, -.095), (x, 1.3, -.16), .04, 4, 0)) for x in (-.27, -.05, .17)]; blattschild(k, (.33, .3, .1), 0, .15, .21)
def puppe(k, p, ry=0.):
    """Übungspfahl: Baumstumpf mit Kerben, Zielscheibe und Band in Spielerfarbe"""
    with k.at(p, ry): lat(k, [(.2, 0), (.14, .16), (.15, .8)], [RI2, STA], 8, cap=KERN, ph=PI / 8, jit=.12); lat(k, [(.158, .16), (.158, .27)], T, 8, cap=False, ph=PI / 8); [disc(k, c, (0, .56, z), r, 9) for c, r, z in ((RI2, .2, .15), (KERN, .175, .155), (T, .11, .16), (KERN, .045, .165))]; ast(k, [(.1, .6, 0), (.26, .72, 0), (.3, .9, .02)], [.04, .03, .012], RI2); ast(k, [(-.1, .45, 0), (-.27, .53, .03)], [.035, .012], RI2); blatt(k, LB2, (.29, .86, .02), (.6, .7, .2), .16, .05)
def liegestamm(k, r, l, c=STA, c2=STA2, n=11):
    """Riesiger liegender Hohlstamm längs x, Boden bei y = 0"""
    S = [(-l / 2, 1.06), (-l / 4, .98), (l * .02, 1.0), (l / 4, .97), (l / 2, 1.05)]; R = [[(x, r * .82 + math.cos(i / n * TAU) * r * q * (1.03 if (i + j) % 2 else .97), math.sin(i / n * TAU) * r * q) for i in range(n)] for j, (x, q) in enumerate(S)]; [k.add(R[j] + R[j + 1], [(i, n + i, n + (i + 1) % n, (i + 1) % n)[::-1]], mix(c, c2, (.1, .7)[(i + j) % 2] * k.R(.6, 1.1))) for j in range(4) for i in range(n)]
    for e in (1, -1): q = [(e * (l / 2 - .0), r * .82 + math.cos(i / n * TAU) * r * .86, math.sin(i / n * TAU) * r * .86) for i in range(n)]; k.add(R[4 if e > 0 else 0] + q, [(i, (i + 1) % n, n + (i + 1) % n, n + i)[::e] for i in range(n)], KERN); k.add([(x - e * .3, y, z) for x, y, z in q], [tuple(range(n))[::e]], NACHT); k.add(q + [(x - e * .3, y, z) for x, y, z in q], [(i, (i + 1) % n, n + (i + 1) % n, n + i)[::e] for i in range(n)], STA2)
def n46_barracks_0(k):                                                  # Lager im liegenden Riesenstamm, Dornenverhau
    boden(k)
    with k.at((0, 0, -.85)): liegestamm(k, .78, 3.0); tuer(k, .86, .56, .86); [fenster(k, 0, .8, .74, .13) for _ in ()]; k.blob(MO, (.1, 1.4, 0), (1.1, .13, .42), 1, .1)
    for x in (-.85, .85):
        with k.at((x, .82, -.12)): rng(k, RI2, (0, 0, -.1), .19, .16, 8); disc(k, GLIM, (0, 0, .066), .14, 8, 'g')
        with k.at((x, .82, -1.58), PI): rng(k, RI2, (0, 0, -.1), .19, .16, 8); disc(k, GLIM, (0, 0, .066), .14, 8, 'g')
    for x, h, r in ((-.75, .35, .55), (.05, .55, .72), (.85, .3, .5)):
        with k.at((x, 1.38, -.85)): stange(k, PILZW, (0, 0, 0), (0, h + .06, 0), .13, 7); hutdach(k, r, h, r * .6, T, 11)
    [rohr(k, DORN, (s * 1.95, .05, z), .07, .7, 5, 0, (0, 0, -s * .35)) for s in (1, -1) for z in (.1, .5, .9)]; [schlauch(k, RI2, [(s * 1.95, 0, -.2), (s * 1.9, .25, .5), (s * 1.95, .05, 1.2)], [.07, .06, .05], 5) for s in (1, -1)]; waffen(k, (-1.15, 0, .55), .1); puppe(k, (1.1, 0, 1.0), -.4); puppe(k, (.55, 0, 1.45), -.6); blattfahne(k, (-1.75, 0, 1.5), 1.9); feuerschale(k, (-.5, 0, 1.5), .8); weg(k, ((0, .35), (.05, .85)), .22); geist(k, (-1.0, 0, 1.25), .4, 1.05); k.mark('spots', (.1, 0, 1.1), PI)
def n46_barracks_1(k):                                                  # Kriegshain: zwei Stammtürme, Halle mit Geweih, Dornenwall
    boden(k, 4.5, 4.5)
    with k.at((0, 0, -.95)):
        liegestamm(k, .86, 2.7); tuer(k, .94, .62, .95); blattdach(k, .01, 0, .01) if 0 else None; zacken(k, T, .2, 2.0, 1.3, 1.35, .15, 11, .8, 0, None, True); lat(k, [(.34, 1.2), (.3, 2.0), (.18, 2.2)], [STA2, T], 9)
        lat(k, [(.2, 2.1), (.17, 2.5), (.21, 2.62)], STA2, 8, cap=KERN); geweih(k, 2.5, 0, .1, 2.4, KERN, T, 3, None)
        [(rng(k, RI2, (x, .9, .68), .2, .16, 8), disc(k, GLIM, (x, .9, .846), .14, 8, 'g')) for x in (-.8, .8)]
        with k.at((0, 0, 0), PI): [(rng(k, RI2, (x, .9, .68), .2, .16, 8), disc(k, GLIM, (x, .9, .846), .14, 8, 'g')) for x in (-.7, 0, .7)]
    for s in (1, -1):
        with k.at((s * 1.62, 0, -.75)): stamm(k, .44, 2.0, w=5); [fenster(k, a, 1.5, .43, .1) for a in (0, s * 1.6, PI)]; ring_steg(k, .42, .66, 2.0, 10, gel=False); [stange(k, RI2, P2(a, .5, 2.0), P2(a, .5, 2.45), .035, 4) for a in (.4, 1.45, 2.5, 3.55, 4.6, 5.6)]; hutdach(k, .82, 2.42, .52, T, 11); [rohr(k, DORN, P2(a, .6, 1.92), .05, .3, 4, 0, (math.cos(a) * 1.2, 0, -math.sin(a) * 1.2)) for a in [i / 6 * TAU for i in range(6)]]
        with k.at((s * 1.95, 0, .85), PI / 2): hecke(k, -.7, .7, .6, .17, 1, 16)
    waffen(k, (-1.05, 0, .55), .2); waffen(k, (1.05, 0, .55), -.2); puppe(k, (.95, 0, 1.55), -.5); puppe(k, (-.95, 0, 1.6), .5); [blattfahne(k, (s * .62, 0, .35), 2.0, 0 if s > 0 else PI, .8) for s in (1, -1)]; weg(k, ((0, .35), (0, .85), (.05, 1.35)), .23); geist(k, (.4, 0, 1.45), -.3, 1.05); k.mark('spots', (0, 0, 1.25), PI)
def n46_range_0(k):                                                     # Schießlichtung unter Blattdach
    boden(k)
    with k.at((-1.0, 0, -1.1)): [ast(k, [(x, 0, z), (x * .9, .6, z * .9), (x * .7, 1.15, z * .7)], [.1, .07, .06], STA2, 5) for x in (-.65, .65) for z in (-.5, .5)]; flecht(k, .5, .6, 0, 12, 4); tuer(k, .53, .34, .52, RI3, tief=.15); blattdach(k, 1.2, 1.0, .95)
    [ziel(k, (x, 0, z), a, r) for x, z, a, r in ((.45, -1.45, .1, .36), (1.45, -1.25, -.25, .36))]; hecke_an(k, (1.2, 0, -1.92), 1.4, 0); [holzstoss(k, (x, 0, .95), 1, .7, 0, .1) for x in (.35, 1.35)]; bogenstand(k, (-1.55, 0, .45), .4); koecherstumpf(k, (-.35, 0, .85)); blattfahne(k, (1.85, 0, .55), 1.9, PI); lampe(k, (-.4, 0, .1), .95); geist(k, (.45, 0, 1.45), PI, 1.05); pilze(k, (-1.8, 0, 1.2), 1.2); k.mark('spots', (.4, 0, 1.3), PI)
def hecke_an(k, p, l, ry, h=.6, w=.18, bl=1):
    with k.at(p, ry): hecke(k, -l / 2, l / 2, h, w, bl, 16)
def bogenstand(k, p, ry=0.):
    with k.at(p, ry): [stange(k, RI2, (s * .4, 0, 0), (s * .36, .7, 0), .04, 5) for s in (1, -1)]; stange(k, RI2, (-.42, .62, 0), (.42, .62, 0), .03, 4); [schlauch(k, (LB, T, RI3)[i], [(x, .15, .1), (x, .4, .2), (x, .65, .2), (x, .9, .08)], [.008, .02, .02, .008], 4) or stange(k, 0xf0ead0, (x, .15, .1), (x, .9, .08), .006, 3) for i, x in enumerate((-.22, 0, .22))]
def koecherstumpf(k, p):
    with k.at(p): lat(k, [(.19, 0), (.15, .15), (.16, .32), (.12, .32), (.11, .24)], [RI2, RI, KERN, NACHT], 8, cap=NACHT); [(stange(k, RI3, (x, .25, z), (x * 2.2, .72, z * 2.2), .012, 3), blatt(k, T, (x * 1.9, .62, z * 1.9), (x * 2, 1, z * 2), .14, .04, (0, 0, 1))) for x, z in ((.05, 0), (-.04, .04), (0, -.05), (.03, .05))]
def n46_range_1(k):                                                     # Schützenbaum: Plattform mit Knospe, drei Ziele
    boden(k)
    with k.at((-.95, 0, -.95)): stamm(k, .55, 1.55, w=6); tuer(k, .68, .38, .62); [fenster(k, a, .95, .53, .11) for a in (1.5, -1.5, PI)]; ring_steg(k, .52, 1.12, 1.55, 12); [stange(k, STA2, P2(a, .7, 1.55), P2(a, .62, 2.3), .05, 5) for a in (.5, 1.57, 2.6, 3.7, 4.7, 5.75)]; blattdach(k, 1.18, 2.22, 1.0); geist(k, (.55, 1.59, .62), .6)
    [ziel(k, (x, 0, z), a, r) for x, z, a, r in ((.75, -1.6, .0, .34), (1.6, -1.3, -.3, .38), (1.75, -.35, -.75, .3))]; hecke_an(k, (1.0, 0, -2.0), 1.7, 0); [scheibe(k, (x, 0, .85), .26, .1) for x in (.2, .9, 1.6)]; bogenstand(k, (-1.6, 0, .75), .5); koecherstumpf(k, (.55, 0, 1.3)); koecherstumpf(k, (-.6, 0, .7)); blattfahne(k, (1.95, 0, 1.35), 2.0, PI); lampe(k, (-.05, 0, .0), 1.0); geist(k, (.9, .1, .9), PI, 1.05); pilze(k, (-1.9, 0, -.1), 1.2, HERBST); k.mark('spots', (.3, 0, 1.45), PI)
def hirschhain(k, x0, x1, z, h, d=.6, laub=(LB, LB2)):
    """Offener Unterstand: lebende Stämme tragen ein langes Blätterdach"""
    n = max(2, round((x1 - x0) / 1.0) + 1); X = [x0 + (x1 - x0) * i / (n - 1) for i in range(n)]
    for x in X: [ast(k, [(x, 0, z + e * d), (x + .03, h * .6, z + e * d * .95), (x, h * 1.05, z + e * d * .7)], [.12, .08, .06], STA2, 6) for e in (1, -1)]
    a, b = x0 - .35, x1 + .35; m = round((b - a) / .36); W = lambda j, o=0.: a + (b - a) * (j + o) / m
    for e in (1, -1): k.add([(a, h + .62, z), (b, h + .62, z), (b, h - .06, z + e * (d + .22)), (a, h - .06, z + e * (d + .22))], [(0, 3, 2, 1), (0, 1, 2, 3)] if 1 else [], tint(FARN, .7)); [[blatt(k, T if r == 2 else laub[(j + r) % 2], (W(j, .5 + .5 * (r % 2) - .25), h + .66 - r0 * .5, z + e * (d + .22) * r0 * .92), (0, -.62, e * .85), .44, .26, (0, 1, e * .3), .2) for j in range(m)] for r, r0 in enumerate((.62, .3, .0))]
    stange(k, STA2, (a - .08, h + .68, z), (b + .08, h + .68, z), .08, 6, anfang=True, ende=True); [bluete(k, (x, h + .72, z), .17, T, GLIM, 6, .3, (s, .5, 0)) for x, s in ((a - .06, -1), (b + .06, 1))]
def krippe(k, p, ry=0.):
    with k.at(p, ry): lat_halb(k, .95, .16); k.blob(LB2, (0, .3, 0), (.4, .09, .1), 0, .15)
def lat_halb(k, l, r):
    """Trog aus halbem Stamm"""
    n = 5; O = [(math.cos(PI + i / n * PI), math.sin(PI + i / n * PI)) for i in range(n + 1)]
    for q, f in ((r, 1), (r * .72, -1)): k.add([(x, .28 + b * q, a * q) for x in (-l / 2, l / 2) for a, b in O], [(i, i + 1, n + 2 + i, n + 1 + i)[::-f] for i in range(n)], RI if f > 0 else KERN)
    [k.add([(e * l / 2, .28 + b * r, a * r) for a, b in O], [tuple(range(n + 1)), tuple(range(n + 1))[::-1]], KERN) for e in (1, -1)]; [k.add([(x, .28, s * r) for x in (-l / 2, l / 2)] + [(x, .28, s * r * .72) for x in (-l / 2, l / 2)], [(0, 1, 3, 2)[::s]], KERN) for s in (1, -1)]
def n46_stable_0(k):                                                    # Hirschhain: offenes Blätterdach, Hirsch und Reh
    boden(k); hirschhain(k, -1.35, 1.35, -1.0, 1.35); krippe(k, (-.6, 0, -1.45)); krippe(k, (.7, 0, -1.45)); tier(k, (-.65, 0, -.6), .15, 'hirsch', HI, HI2, 1.1); tier(k, (1.15, 0, .85), -2.2, 'reh', RE, RE2, 1.1); [hecke_an(k, (s * 1.95, 0, .55), 1.5, PI / 2, .48, .15) for s in (1, -1)]; [k.blob(MO2, (x, .06, z), (.3, .14, .24), 0, .12) for x, z in ((.5, -.7), (-1.5, .6))]; blattfahne(k, (-1.5, 0, 1.6), 1.8); lampe(k, (1.5, 0, 1.6), .9, PI); geist(k, (.45, 0, 1.0), .9, 1.05); k.mark('spots', (0, 0, 1.4), PI)
def n46_stable_1(k):                                                    # Elchhain mit Futterstamm und Pilzdach
    boden(k); hirschhain(k, -.3, 1.6, -1.05, 1.5); haus(k, (-1.35, 0, -1.0), .6, 1.3, 'hut', rd=1.45, hd=.7, fe=(1.3, -1.3, PI), tw=.36, th=.6, w=6); krippe(k, (.1, 0, -1.5)); krippe(k, (1.2, 0, -1.5)); tier(k, (.15, 0, -.7), .1, 'elch', EL_, EL2_, 1.15); tier(k, (1.25, 0, -.65), -.2, 'hirsch', HI, HI2, 1.1); tier(k, (-1.15, 0, .85), 1.4, 'reh', RE, RE2, 1.05); [hecke_an(k, (s * 1.98, 0, .75), 1.5, PI / 2, .48, .15) for s in (1, -1)]; k.blob(MO2, (1.45, .06, .75), (.35, .2, .3), 0, .12); blattfahne(k, (1.55, 0, 1.65), 2.0, PI); lampe(k, (-1.55, 0, 1.6), .95); geist(k, (-.2, 0, 1.0), -1.2, 1.05); k.mark('spots', (.1, 0, 1.45), PI)
# ====================================================================== Markt, Tempel, Türme
def stand(k, p, ry=0., c=T, w=(HERBST, PILZ, 0x7a4a9a)):
    """Marktstand unter einem Pilz"""
    with k.at(p, ry): ast(k, [(0, 0, -.2), (.03, .6, -.22), (0, 1.08, -.1)], [.12, .085, .1], PILZW, 7); hutdach(k, .72, 1.05, .4, c, 11); lat(k, [(.3, 0), (.24, .2), (.27, .36)], [RI2, RI], 8, (0, 0, .22), cap=KERN); [k.ball(w[i % 3], (x, .4, .22 + z), .055, 0) for i, (x, z) in enumerate(((-.12, .05), (0, .1), (.12, .04), (-.05, -.08), (.08, -.07)))]
def korb46(k, p, c=HERBST, s=1.):
    with k.at(p, 0, s): lat(k, [(.13, 0), (.17, .1), (.19, .2)], [0xc09a5a, 0x9a7440], 8, cap=c); [k.ball(c, P2(a, .08, .23), .06, 0) for a in (.3, 2.4, 4.5)]
def n46_market_0(k):                                                    # Pilzmarkt
    boden(k); stand(k, (-1.1, 0, -.9), .3); stand(k, (.95, 0, -1.15), -.15, STEINP, (0x7a4a9a, GOLDL, LB2)); stand(k, (1.35, 0, .55), -.9, T, (LB3, HERBST, GOLDL)); [korb46(k, (x, 0, z), c) for x, z, c in ((-.35, -.35, HERBST), (.2, -.55, 0x7a4a9a), (-1.65, .0, PILZ), (.75, 0, 1.05))[:3]]; korb46(k, (.8, 0, 1.15), GOLDL); scheibe(k, (-.15, 0, .55), .45, .12); ranke(k, (-1.0, 1.2, -.75), (.9, 1.2, -1.0), 7, .2); blattfahne(k, (-1.8, 0, 1.2), 1.9); lampe(k, (-.95, 0, 1.45), .9); geist(k, (-.1, .12, .55), .2, 1.05); geist(k, (-1.15, 0, .2), PI + .3); pilze(k, (1.85, 0, 1.5), 1.2, HERBST); k.mark('spots', (0, 0, 1.3), PI)
def n46_market_1(k):                                                    # Tauschbaum: Haus mit Krone, ringsum Stände
    boden(k, 4.5, 4.5); haus(k, (0, 0, -.95), .8, 1.7, None, fe=(1.1, -1.1, PI), tw=.52, th=.85, etage=True, w=7, deckel=KERN)
    with k.at((0, 0, -.95)): zacken(k, T, .72, 1.75, 1.35, 1.35, .12, 11, 1., 0, PILZW); lat(k, [(.86, 1.7), (.6, 1.95)], STA2, 10, cap=False); krone(k, (0, 1.95, 0), 1.0, bl=7)
    stand(k, (-1.5, 0, .1), .7); stand(k, (1.5, 0, .1), -.7, STEINP, (0x7a4a9a, GOLDL, LB2)); stand(k, (-1.0, 0, 1.55), .5, T, (LB3, PILZ, GOLDL)); [korb46(k, (x, 0, z), c, 1.1) for x, z, c in ((.75, .2, HERBST), (-.75, .25, 0x7a4a9a), (1.75, .95, PILZ), (1.35, 1.15, GOLDL))]; [ranke(k, (s * .55, 1.35, -.1), (s * 1.45, 1.3, .15), 4, .12) for s in (1, -1)]; blattfahne(k, (1.7, 0, 1.75), 2.0, PI); lampe(k, (.65, 0, 1.65), .95, PI); weg(k, ((0, .25), (.05, .75), (0, 1.25)), .23); geist(k, (.55, 0, .85), -.4, 1.05); geist(k, (-.35, 0, 1.0), .8); k.mark('spots', (.1, 0, 1.4), PI)
def quell46(k, p, r=.8):
    """Heilquelle in einem Wurzelring"""
    with k.at(p): lat(k, [(r * 1.15, 0), (r * 1.05, .16), (r * .85, .18), (r * .8, .1)], [RI2, RI, KERN], 13, cap=False, jit=.12); disc_y(k, 0x5fd0c8, (0, .12, 0), r * .86, 13); disc_y(k, 0xa8f0dc, (0, .125, 0), r * .45, 9, 'g'); [(disc_y(k, LB2, P2(a, r * .55, .135), .12, 7), a > 2 and bluete(k, P2(a, r * .55, .14), .1, T, GLIM, 6, .8)) for a in (.7, 2.6, 4.6)]
def n46_temple_0(k):                                                    # Heilquelle unter der Riesenblüte
    boden(k); quell46(k, (.15, 0, -.35), .95); schlauch(k, [LB, LB2], [(-1.1, 0, -1.35), (-1.0, 1.1, -1.35), (-.65, 1.95, -.95), (-.1, 2.05, -.5)], [.17, .13, .1, .08], 7) if 0 else schlauch(k, [LB, LB2, LB2], [(-1.1, 0, -1.35), (-1.0, 1.1, -1.35), (-.65, 1.95, -.95), (-.1, 2.05, -.5)], [.17, .13, .1, .08], 7)
    with k.at((0, 2.1, -.42)): zacken(k, T, .12, .02, 1.02, -.42, .3, 8, 1., 0, None, True); lat(k, [(.3, -.1), (.2, .06), (0, .12)], LB2, 8); k.ball(HEIL, (0, -.42, 0), .17, 1, m='g'); [blatt(k, LB2, (0, .04, 0), P2(a, 1, .15), .55, .16) for a in (.4, 1.9, 3.5, 5.)]
    [blatt(k, LB2, (-1.05, .5, -1.35), d, .8, .24) for d in ((-1, .7, .2), (.4, .8, -1), (.6, .5, 1))]; haus(k, (1.4, 0, -1.35), .42, .8, 'eichel', -.4, rd=1.6, hd=.5, fe=(1.4, -1.4, PI), tw=.28, th=.5, w=5); [stein(k, (x, 0, z), s) for x, z, s in ((1.5, .3, .26), (-1.3, .25, .3), (-.95, -.0, .18), (1.2, .75, .18))]; [scheibe(k, (x, 0, z), .24, .09) for x, z in ((.1, .95), (.0, 1.45))]; heil(k, (1.55, .72, .75), .2); stange(k, BIR, (1.55, 0, .72), (1.55, .62, .72), .04, 5); [lampe(k, (x, 0, z), .85, r, 1., PILZW) for x, z, r in ((-.75, 1.1, PI), (.85, 1.3, 0))]; blattfahne(k, (-1.75, 0, 1.0), 1.8); farn(k, (-1.7, 0, -.4), 1.3); geist(k, (.6, 0, 1.45), .2, 1.05, PILZW); k.mark('spots', (.05, 0, 1.6), PI); k.mark('smoke', (.15, .3, -.35))
def n46_temple_1(k):                                                    # Lichtdom: Birkenrund mit Blütenkuppel über der Quelle
    boden(k, 4.5, 4.5); z = -.7
    with k.at((0, 0, z)):
        lat(k, [(1.62, 0), (1.58, .12), (1.5, .14)], [RI2, KERN], 14, cap=0xd8c79a); quell46(k, (0, .1, 0), .72); n = 8
        for i in range(n): a = (i + .5) / n * TAU; schlauch(k, [BIR, BIR, BIR2], [P2(a, 1.42, .08), P2(a, 1.4, 1.0), P2(a, 1.12, 1.7), P2(a, .6, 2.2)], [.13, .1, .085, .06], 6); i % 2 and bluete(k, P2(a, 1.53, 1.12), .16, T, GLIM, 6, .3, P2(a, 1, .2))
        lat(k, [(1.0, 1.84), (1.36, 1.55), (1.4, 1.62), (1.1, 1.92)], [NACHT, T, LB2], 16, cap=False); knospe(k, 1.02, 1.82, 1.35, T, 8, LB2); k.ball(HEIL, (0, 1.05, 0), .2, 1, m='g'); [ast(k, [P2(a, .25, .75), P2(a + .4, .32, 1.0), P2(a + .9, .18, 1.3)], [.03, .025, 0], BIR) for a in (0, 2.1, 4.2)]; stange(k, BIR, (0, .1, 0), (0, .86, 0), .07, 6, .7); [blatt(k, LB2, P2(a, .06, .8), P2(a, 1, .3), .3, .09) for a in (.8, 2.9, 5.)]
        [flecht_b(k, a, 1.36, .75) for a in (PI, PI - PI / 4, PI + PI / 4)]
    haus(k, (-1.7, 0, .85), .36, .75, 'eichel', .5, rd=1.6, hd=.45, fe=(1.4, PI), tw=.25, th=.45, w=4); [stein(k, (x, 0, zz), s) for x, zz, s in ((1.75, .5, .28), (1.95, .1, .17))]; heil(k, (1.3, .76, 1.4), .2); stange(k, BIR, (1.3, 0, 1.38), (1.3, .66, 1.38), .04, 5); [lampe(k, (s * .55, 0, 1.15), 1.0, 0 if s > 0 else PI, 1., PILZW) for s in (1, -1)]; blattfahne(k, (1.85, 0, 1.5), 2.0, PI); weg(k, ((0, 1.1), (.04, 1.55)), .25); geist(k, (-.75, 0, 1.6), .3, 1.05, PILZW); k.mark('spots', (0, 0, 1.75), PI); k.mark('smoke', (0, .45, z))
def flecht_b(k, a, r, h):
    """Geflochtenes Wandfeld zwischen zwei Stämmen, a = Winkel der Mitte"""
    for j in range(4): V = [P2(a + (i / 4 - .5) * .72, r * (1.02 if (i + j) % 2 else .98), .1 + h * q / 4) for q in (j, j + 1) for i in range(5)]; two(k, V, [(i, i + 1, 6 + i, 5 + i) for i in range(4)], (0xc09a5a, 0x8d6a38)[j % 2])
def n46_tower_0(k):                                                     # Wachstamm mit Ausguck
    bod(k, 2.75, 2.75, WALD, 14, 2, 1); stamm(k, .52, 2.35, w=7, lang=2.1); tuer(k, .64, .34, .58); [fenster(k, a, y, .5, .1) for a, y in ((0, 1.35), (1.7, 1.0), (-1.7, 1.6), (PI, 1.3))]
    with k.at((0, 0, 0)): ring_steg(k, .5, .98, 2.35, 12); [stange(k, STA2, P2(a, .55, 2.35), P2(a, .5, 2.98), .05, 5) for a in (.5, 1.57, 2.6, 3.7, 4.7, 5.75)]; blattdach(k, 1.0, 2.88, .85); haengelampe(k, (0, 2.86, 0), 1.)
    for i in range(9): a = .8 + i * .55; kiste(k, KERN, P2(a, .7, .2 + i * .2), (.36, .05, .15), (0, a + PI / 2, 0), ohne=())
    rohr(k, T, (0, 1.78, 0), .54, .16, 10, 1.0, m='t'); lampe(k, (-.75, 0, .8), .85, PI); blattfahne(k, (.95, 0, .75), 1.6, PI, .8); pilze(k, (-1.0, 0, -.2), 1.); k.mark('spots', (0, 0, 1.05), PI)
def n46_tower_1(k):                                                     # Dornenturm: gedrehter Stamm, Knospe mit Schießluken, Dornenkranz
    bod(k, 2.8, 2.8, WALD, 14, 2, 1); stamm(k, .62, 2.2, w=8, lang=1.95, frei=.55, oben=.95); tuer(k, .76, .38, .64); [fenster(k, a, y, .59, .1) for a, y in ((0, 1.5), (1.6, 1.15), (-1.6, 1.5), (PI, 1.2))]; rinde(k, [(2.12, .62, 0, 0), (2.42, .92, 0, 0), (2.95, .88, 0, 0)], 12, STA, STA2, tief=.03, oben=KERN)
    for a in [i / 6 * TAU for i in range(6)]:
        with k.at(P2(a, .86, 2.68), a): rng(k, RI2, (0, 0, -.1), .16, .17, 8); disc(k, GLIM, (0, 0, .076), .11, 8, 'g')
    [rohr(k, DORN, P2(a, .84, 2.42), .07, .42, 4, 0, (math.cos(a) * 1.35, 0, -math.sin(a) * 1.35)) for a in [(i + .5) / 9 * TAU for i in range(9)]]; zacken(k, T, .8, 3.05, 1.12, 2.86, .08, 12, 1.); knospe(k, .84, 2.95, 1.05, T, 7); rohr(k, T, (0, 1.88, 0), .65, .15, 11, 1.0, m='t'); [schlauch(k, RI2, [P2(a + i * .55, .72 - .02 * i, .1 + i * .42) for i in range(5)], [.07, .06, .055, .045, .03], 5) for a in (.9, 3.0, 5.2)]; [rohr(k, DORN, P2(a, .74, y), .035, .2, 3, 0, (math.cos(a) * 1.3, 0, -math.sin(a) * 1.3)) for a, y in ((1.5, .6), (2.0, 1.0), (3.6, .6), (4.1, 1.0), (5.8, .6), (.05, 1.02))]; lampe(k, (.85, 0, .85), .85); pilze(k, (-1.0, 0, .75), 1., HERBST); blattfahne(k, (-1.0, 0, -.6), 1.7, .4, .8); k.mark('spots', (0, 0, 1.12), PI)
# ====================================================================== Handwerk, Wissen, Belagerung
def n46_arms_0(k):                                                      # Harzschmiede: Glut im hohlen Stamm, Ambossstumpf
    boden(k); haus(k, (-.75, 0, -.95), .78, 1.35, 'blatt', rd=1.55, hd=.95, fe=(1.6, -1.6, PI), tw=.6, th=.85, w=7)
    with k.at((.95, 0, -1.05)): stamm(k, .5, 1.15, RI2, RI, w=6, oben=.75); tuer(k, .62, .46, .56, 0xff9a3a, tief=.2) if 0 else None; rng(k, RI2, (0, .5, .42), .3, .2, 9); disc(k, HARZ, (0, .5, .628), .23, 9, 'g'); disc(k, 0xffe9a0, (0, .46, .634), .12, 7, 'g'); lat(k, [(.42, 1.1), (.3, 1.5), (.24, 2.05), (.3, 2.15), (.22, 2.15)], [RI2, RI2, T, KERN], 8, cap=NACHT); k.mark('smoke', (0, 2.2, 0)); k.mark('fire', (0, .5, .62))
    lat(k, [(.25, 0), (.18, .12), (.2, .4)], [RI2, RI], 8, (.45, 0, .35), cap=KERN); kiste(k, 0x6a7078, (.45, .4, .35), (.4, .12, .17), ohne=()); rohr(k, 0x6a7078, (.65, .46, .35), .06, .2, 5, 0, (0, 0, -PI / 2)); waffen(k, (1.5, 0, .55), -.6); lat_halb_an(k, (-.45, 0, .55), .3, .75); [scheibenschild(k, (x, .28, 1.35), .15, .2) or stange(k, RI2, (x, 0, 1.2), (x, .4, 1.28), .03, 4) for x in (-1.45, -.95)]; holzstoss(k, (-1.75, 0, .2), 3, .6, 1.5, .09); [perle(k, HARZ, (x, .1, z), .1, 'g') for x, z in ((1.75, -.35), (1.6, -.15))]; blattfahne(k, (1.8, 0, 1.45), 1.8, PI); geist(k, (.45, 0, .85), PI, 1.05); weg(k, ((-.7, .35), (-.2, .95)), .2); k.mark('spots', (.3, 0, 1.4), PI)
def lat_halb_an(k, p, ry, l):
    with k.at(p, ry): lat_halb(k, l, .17); k.add([(x, .25, z) for x, z in ((-l * .45, -.11), (-l * .45, .11), (l * .45, .11), (l * .45, -.11))], [(0, 1, 2, 3)], 0x5fb8d0)
def n46_know_0(k):                                                      # Eulenbaum: Bücherhöhlen, Sternkuppel aus Blüten
    boden(k); haus(k, (0, 0, -.85), .88, 2.15, None, fe=(1.2, -1.2, 2.4, -2.4), tw=.5, th=.8, w=7, deckel=KERN)
    with k.at((0, 0, -.85)):
        for s in (1, -1): a = s * .4; o = P2(a, .84, 1.5); [k.at(o, a).__enter__() for _ in ()]; eulenauge(k, o, a)
        with k.at((0, 1.12, .88)): rohr(k, DORN, (0, .14, .02), .1, .3, 4, 0, (2.3, 0, 0))
        [blatt(k, T, P2(a, .82, 1.95), P2(a, .75, 1), .62, .2, P2(a, -1, .3)) for a in (.62, -.62)]; hutdach(k, 1.35, 2.1, .72, T, 13, hals=.6); flecht(k, .36, .3, 2.76, 10, 2); knospe(k, .42, 3.05, .6, GOLDL, 6)
    for s in (1, -1):
        with k.at((s * 1.55, 0, -.2), -s * .5): stamm(k, .4, .85, w=4); [kiste(k, c, (-.2 + i * .1, .32, .36), (.085, .26 + .05 * (i % 2), .16), ohne=(0, 3)) for i, c in enumerate((PILZ, T, HERBST, LB, 0x7a4a9a))]; kiste(k, KERN, (0, .27, .34), (.56, .05, .24), ohne=()); hutdach(k, .72, .82, .4, STEINP, 11)
    scheibe(k, (.95, 0, 1.2), .3, .35); book(k, (.95, .36, 1.2), 1.1, -.4); scheibe(k, (-.85, 0, 1.15), .24, .2); [kiste(k, c, (-.85, .2 + i * .07, 1.15), (.26, .065, .2), (0, .3 * i, 0), ohne=(0,)) for i, c in enumerate((T, HERBST, 0x7a4a9a))]; [lampe(k, (s * .6, 0, .5), 1.0, 0 if s > 0 else PI) for s in (1, -1)]; blattfahne(k, (-1.75, 0, 1.35), 1.9); geist(k, (.55, 0, 1.45), .9, 1.05); weg(k, ((0, .45), (0, .95)), .22); astschlot(k, (-.6, 2.65, -1.2), .4); k.mark('spots', (0, 0, 1.4), PI)
def eulenauge(k, o, a):
    with k.at(o, a): rng(k, KERN, (0, 0, -.14), .3, .24, 10); disc(k, GLIM, (0, 0, .106), .22, 10, 'g'); disc(k, NACHT, (0, 0, .112), .1, 8)
def n46_siege_0(k):                                                     # Wurfbaum: gespannter junger Baum schleudert Kastanien
    boden(k); haus(k, (-1.25, 0, -1.1), .62, 1.15, 'hut', rd=1.5, hd=.65, fe=(1.4, -1.4, PI), tw=.4, th=.64, w=6)
    with k.at((.75, 0, -.35)):
        [schlauch(k, [RI2, RI], [(s * .42, .1, -.85), (s * .4, .22, 0), (s * .42, .1, .95)], [.1, .11, .09], 6) for s in (1, -1)]; [schlauch(k, STA2, [(s * .4, .15, -.1), (s * .3, .75, 0), (0, 1.12, .05)], [.09, .08, .08], 6) for s in (1, -1)]; [stange(k, RI2, (-.45, .2, z), (.45, .2, z), .07, 6, anfang=True, ende=True) for z in (-.6, .65)]
        schlauch(k, [STA, STA, RI3], [(0, .25, .62), (0, .95, .15), (0, 1.35, -.45), (0, 1.3, -1.1)], [.11, .1, .08, .06], 6); lat(k, [(.05, 0), (.2, .06), (.24, .16)], [RI2, 0xc09a5a], 8, (0, 1.24, -1.18), cap=NACHT); k.ball(KAST, (0, 1.46, -1.18), .19, 1); [rohr(k, LB3, tuple(V3((0, 1.46, -1.18)) + V3(d) * .16), .035, .14, 3, 0, (d[2] * 1.4, 0, -d[0] * 1.4)) for d in ((.7, .7, 0), (-.7, .7, 0), (0, .7, .7), (0, .7, -.7))]; [blatt(k, T, (0, 1.0 + i * .12, .1 - i * .18), (s * .9, .4, -.2), .4, .13) for i in range(3) for s in (1, -1)]; stange(k, LB, (0, 1.25, -.9), (.3, .25, -.6), .018, 4); lat(k, [(.14, 0), (.14, .1)], T, 8, (0, 1.05, .05), rx=0)
    for x, y, z in ((-.35, .15, .95), (-.68, .15, 1.0), (-.5, .15, 1.28), (-.5, .4, 1.08)): k.ball(0x8fae3c, (x, y, z), .17, 1, .03); [rohr(k, LB3, tuple(V3((x, y, z)) + V3(P2(a, .13, .09))), .03, .1, 3, 0, (math.cos(a) * .9, 0, -math.sin(a) * .9)) for a in (0, 1.6, 3.1, 4.7)]
    feuerschale(k, (-1.45, 0, .35), .85); holzstoss(k, (1.85, 0, -1.3), 3, .8, 1.5, .1); blattfahne(k, (1.75, 0, 1.2), 1.9, PI); lampe(k, (-1.75, 0, 1.45), .9); geist(k, (.1, 0, .9), 2.4, 1.05); astschlot(k, (-1.5, 1.62, -1.25), .35); k.mark('spots', (.4, 0, 1.4), PI)
def n46_castle_0(k):                                                    # Hainburg: vier Dornentürme, lebende Mauern, Herzbaum in der Mitte
    boden(k, 6.3, 6.3); E_ = 2.35
    with k.at((0, 0, -.55)):
        haus(k, (0, 0, 0), 1.0, 2.7, None, fe=(.95, -.95, 2.3, -2.3), tw=.68, th=1.05, etage=True, w=6, deckel=KERN, lang=1.5); ring_steg(k, .94, 1.42, 1.62, 12, luecke=(0,)); hutdach(k, 1.62, 2.62, .72, T, 13, hals=.6); rinde(k, [(3.1, .55, 0, 0), (3.75, .46, 0, 0)], 9, STA, STA2, tief=.04); [fenster(k, a, 3.5, .5, .11) for a in (0, 1.6, -1.6, PI)]; knospe(k, .72, 3.7, 1.05, T, 7); [haengelampe(k, P2(a, 1.4, 2.55), 1.1) for a in (.6, -.6)]
    for sx in (1, -1):
        for sz in (1, -1):
            with k.at((sx * E_, 0, sz * E_)): stamm(k, .5, 1.75, w=5, lang=1.45, frei=.3); [fenster(k, a, 1.2, .48, .1) for a in (0, PI, sx * PI / 2)]; ring_steg(k, .48, .7, 1.75, 10, gel=False); [stange(k, RI2, P2(a, .52, 1.75), P2(a, .52, 2.2), .04, 4) for a in (.5, 1.57, 2.6, 3.7, 4.7, 5.75)]; hutdach(k, .86, 2.16, .58, T if sz > 0 else STEINP, 11); [rohr(k, DORN, P2(a, .64, 1.68), .05, .3, 4, 0, (math.cos(a) * 1.25, 0, -math.sin(a) * 1.25)) for a in [i / 6 * TAU for i in range(6)]]
        with k.at((sx * E_, 0, 0), PI / 2): hecke(k, -1.9, 1.9, 1.05, .25, 5, 40, 8)
        with k.at((sx * 1.4, 0, E_)): hecke(k, -.52, .52, 1.05, .25, 1, 12)
        schlauch(k, [STA, STA2, STA2], [(sx * .86, -.03, E_), (sx * .84, .9, E_), (sx * .5, 1.55, E_), (sx * -.05, 1.8, E_ + sx * .06)], [.24, .19, .15, .11], 7); blattfahne(k, (sx * 1.35, 0, 1.4), 2.1, 0 if sx < 0 else PI, .9); haengelampe(k, (sx * .45, 1.42, E_), 1.1)
    with k.at((0, 0, -E_)): hecke(k, -1.9, 1.9, 1.05, .25, 5, 40, 8)
    krone(k, (0, 1.72, E_), .5, (GOLDL, LB3), 0, 0); [bluete(k, (x, y, E_ + z), .2, T, GLIM, 6, .3, (x, .3, z * 4)) for x, y, z in ((0, 1.78, .52), (.42, 1.85, .3), (-.42, 1.85, .3), (0, 1.85, -.5))]; weg(k, ((0, .95), (.05, 1.5), (0, 2.1), (0, 2.75)), .27); waffen(k, (-1.35, 0, .55), .5); feuerschale(k, (1.3, 0, .75), .85); geist(k, (.5, 0, 1.6), .3, 1.1); geist(k, (-.55, 0, 2.85), .1, 1.1); astschlot(k, (.75, 3.05, -.95), .4); k.mark('spots', (0, 0, 1.6), PI)
# ====================================================================== Rohstoffe
def n46_store_0(k):                                                     # Vorratsbaum: Nussspeicher und Eichelkrüge
    bod(k, 4.4, 2.9, WALD); haus(k, (-1.2, 0, -.5), .62, .95, 'eichel', .1, rd=1.65, hd=.65, fe=(1.4, -1.4, PI), tw=.38, th=.6, w=6)
    for x, z, s in ((.25, -.65, 1.), (1.3, -.6, .9)):
        with k.at((x, 0, z), 0, s): [stange(k, RI2, P2(a, .32, 0), P2(a, .28, .3), .05, 5) for a in (.5, 2.1, 3.7, 5.3)]; flecht(k, .42, .62, .28, 12, 4, oben=1.08); lat(k, [(.42, .28), (.2, .24)][::-1], RI2, 12, cap=False); rohr(k, T, (0, .55, 0), .46, .12, 12, 1.02, m='t'); blattdach(k, .68, .86, .5, z=3, n=8)
    [korb46(k, (x, 0, z), c, 1.15) for x, z, c in ((-.35, .55, KAST), (.1, .75, HERBST), (1.75, .35, 0xb8863c))]; [k.ball(0xb8863c, (x, y, z), (.12, .15, .12), 1, .03) for x, y, z in ((.75, .13, .5), (1.0, .13, .62), (.9, .13, .35), (.88, .35, .5))]; lampe(k, (-1.9, 0, .7), .85); pilze(k, (1.95, 0, -.95), 1.1); blattfahne(k, (1.8, 0, .95), 1.5, PI, .75); geist(k, (-.75, 0, .85), .3); k.mark('spots', (0, 0, 1.15), PI)
def n46_wood_0(k):                                                      # Setzlingsgarten: gefallene Stämme, neue Keimlinge, ein Reh zieht
    bod(k, 4.4, 2.9, WALD)
    with k.at((-1.35, 0, -.6)): stamm(k, .42, .75, w=6, frei=.5); tuer(k, .55, .3, .52); fenster(k, 1.6, .45, .41, .09); fenster(k, PI, .45, .41, .09); hutdach(k, .82, .72, .5, T, 11)
    holzstoss(k, (.2, 0, -.85), 4, 1.3, 0, .105); holzstoss(k, (1.55, 0, -.8), 3, 1.0, .15, .1); tier(k, (-.75, 0, .55), PI / 2, 'reh', RE, RE2); stange(k, RI, (-1.75, .1, .55), (-1.15, .1, .6), .09, 7, anfang=True, ende=True); [stange(k, LB, (-1.2, .14, .58 + e * .07), (-.95, .4, .55 + e * .09), .012, 3) for e in (1, -1)]
    [schoessling46(k, (x, 0, z), s) for x, z, s in ((.55, .35, 1.2), (.95, .6, 1.), (1.4, .3, 1.3), (1.75, .65, 1.05), (.6, .85, .9), (1.3, .95, 1.1))]; lampe(k, (.15, 0, .55), .8); blattfahne(k, (1.95, 0, -.1), 1.5, PI, .75); geist(k, (.05, 0, .95), -.6); k.mark('spots', (.1, 0, 1.2), PI)
def schoessling46(k, p, s=1.):
    with k.at(p, k.R(0, 3), s): lat(k, [(.13, 0), (.07, .05)], 0x7a5634, 7); stange(k, LB2, (0, .04, 0), (0, .24, 0), .016, 4); [blatt(k, (LB2, LB3)[i], (0, .23, 0), (e, .55, .1), .2, .07) for i, e in enumerate((1, -1))]
def n46_stone_0(k):                                                     # Findlinge: Wurzeln sprengen den Fels
    bod(k, 4.4, 2.9, 0x8a8a62); [stein(k, (x, 0, z), s, m) for x, z, s, m in ((-1.35, -.75, .72, True), (-.55, -.95, .5, True), (-1.85, .0, .36, False), (.45, -1.0, .42, True))]; [schlauch(k, RI, P, [.12, .1, .07, .03], 6) for P in ([(-.75, 0, -.2), (-1.0, .55, -.25), (-1.3, .68, -.6), (-1.6, .3, -1.25)], [(-.2, 0, -.3), (-.4, .4, -.5), (-.6, .48, -.9), (-.7, .1, -1.3)])]; [k.rock(tint(STEIN46, k.R(.9, 1.1)), (x, y, z), (.2, .17, .19), 7) for x, y, z in ((1.15, 0, -.65), (1.55, 0, -.6), (1.35, 0, -.95), (1.35, .22, -.72), (.85, 0, .5), (1.2, 0, .65))]
    lat_halb_an(k, (-.35, 0, .6), .1, .8); blattfahne(k, (1.85, 0, .75), 1.6, PI, .8); lampe(k, (-1.75, 0, .85), .85); bluete(k, (-1.0, .62, -.08), .15, T, GLIM, 5, .3, (.2, .4, 1)); geist(k, (.45, 0, .85), .3); pilze(k, (1.95, 0, -.9), 1.); k.mark('spots', (.1, 0, 1.2), PI)
def n46_harbor_0(k):                                                    # Wurzelhafen: Uferhaus, schwimmende Stämme als Stege, Blattkahn
    with k.at((0, 0, -1.55)): bod(k, 4.35, 2.85, WALD)
    see(k); [schlauch(k, [RI2, STA2, RI2], [(x - .7, -.5, -.12), (x - .25, .0, -.05), (x + .25, -.02, -.02), (x + .75, -.5, -.1)], [.16, .2, .2, .15], 6) for x in (-1.5, -.45, .6, 1.55)]
    for x in (-1.4, .75):
        [stange(k, (STA, STA2, RI3)[i % 3], (x - .38 * k.R(.93, 1.05), .13, .2 + i * .165), (x + .38 * k.R(.93, 1.05), .13, .2 + i * .165), .085, 6, anfang=True, ende=True) for i in range(15)]; [stange(k, RI2, (x + e * .27, .03, .1), (x + e * .27, .03, 2.62), .06, 5, anfang=True, ende=True) for e in (1, -1)]; [(lat(k, [(.1, -1.4), (.085, .2), (.1, .5)], [RI2, RI], 7, (x + e * .42, 0, z), cap=KERN), lat(k, [(.105, .3), (.105, .38)], T, 7, (x + e * .42, 0, z), cap=False)) for e in (1, -1) for z in (.95, 2.5)]
    haus(k, (-.75, 0, -1.85), .74, 1.45, 'hut', rd=1.5, hd=.8, fe=(1.3, -1.3, PI), tw=.46, th=.72, etage=False, w=7); haus(k, (.95, 0, -2.1), .46, .85, 'eichel', -.2, rd=1.6, hd=.5, fe=(1.4, -1.4, PI), tw=.3, th=.52, w=5)
    with k.at((1.65, 0, -.75)): schlauch(k, [LB, LB, LB2], [(0, 0, 0), (0, 1.1, -.05), (.05, 1.75, .25), (.05, 1.7, .85)], [.13, .1, .08, .05], 7); haengelampe(k, (.05, 1.62, .86), 1.9, T, .1); [blatt(k, LB2, (0, .7, 0), d, .55, .17) for d in ((-1, .6, .3), (.6, .7, -.8))]; k.mark('fire', (.05, 1.32, .86))
    with k.at((-.35, -.5, 1.4), .1): kahn(k, .85)
    [korb46(k, (x, .0, z), c, 1.1) for x, z, c in ((.1, -.75, 0x9ab4c0), (-.25, -.6, HERBST))]; holzstoss(k, (.45, 0, -1.35), 2, .7, .3, .09); lampe(k, (-1.95, 0, -.6), 1.0); lampe(k, (-.05, 0, -1.15), .85); geist(k, (-1.4, .21, 1.6), .3); geist(k, (.75, .21, 1.1), .1); blattfahne(k, (-1.85, 0, -2.45), 1.9, 0, .85); pilze(k, (1.8, 0, -2.6), 1.2, HERBST); k.mark('spots', (-.4, .1, -.35), PI)
def kahn(k, s=1.):
    """Eingerolltes Blatt als Kahn"""
    with k.at((0, 0, 0), 0, s):
        Q = [(-.75, .02, .3), (-.45, .22, .08), (0, .3, .0), (.45, .24, .08), (.8, .02, .42)]; V = []
        for z, w, y in Q: V += [(-w, y + .26, z), (-w * .7, y + .04, z), (0, y - .02, z), (w * .7, y + .04, z), (w, y + .26, z)]
        two(k, V, [(j * 5 + i, j * 5 + 5 + i, j * 5 + 6 + i, j * 5 + 1 + i) for j in range(4) for i in range(4)], LB2, 'v', .01) if 0 else two(k, V, [(j * 5 + i, j * 5 + 5 + i, j * 5 + 6 + i, j * 5 + 1 + i) for j in range(4) for i in range(4)], LB2); schlauch(k, LB3, [(0, y + .01, z) for z, w, y in Q], [.02, .03, .03, .03, .015], 4); [stange(k, RI2, (-w, y + .22, z), (w, y + .22, z), .03, 4) for z, w, y in Q[1:4]]; blatt(k, T, (0, .3, -.1), (0, 1, .1), .8, .28, (0, 0, 1)); stange(k, RI3, (0, .0, -.12), (0, .75, -.1), .02, 4)
# ====================================================================== Hecke und Tor
def n46_walls_c(k):
    k.ao = .6; k.aos = .5; rinde(k, [(0, .4, 0, 0), (.16, .27, 0, 0), (.7, .22, 0, 0), (1.0, .3, 0, 0)], 8, STA, STA2, tief=.06); [schlauch(k, STA2, [P2(a, .2, .35), P2(a, .43, -.02)], [.09, .04], 4) for a in (.8, 2.35, 3.95, 5.5)]; k.blob(LB, (0, 1.1, 0), (.4, .27, .4), 1, .1); [rohr(k, DORN, P2(a, .3, 1.12), .045, .3, 4, 0, (math.cos(a) * .95, 0, -math.sin(a) * .95)) for a in [i / 6 * TAU for i in range(6)]]; [bluete(k, P2(a, .33, 1.2), .15, T, GLIM, 5, .3, P2(a, 1, .7)) for a in (.5, 2.1, 3.65, 5.2)]; rohr(k, T, (0, .52, 0), .262, .13, 8, .95, m='t'); k.cone(T, (0, 1.32, 0), .12, .32, 6, m='t')
def n46_walls_a(k): k.ao = .6; k.aos = .35; hecke(k, 0, .75, .86, .22, 1, 12)
def n46_gates(k):                                                       # Tor aus zwei gebogenen Stämmen, Kronen ineinander verwachsen
    bod(k, 4.4, 1.5, WALD, 18); k.ao = .9; k.aos = .5
    for s in (1, -1):
        with k.at((s * 1.9, 0, 0)): hecke(k, -.35, .35, .86, .22, 0, 10, 2)
        rinde(k, [(0, .44, s * 1.24, 0), (.3, .34, s * 1.2, 0), (.95, .29, s * 1.2, 0), (1.45, .27, s * 1.05, 0), (1.85, .25, s * .72, 0)], 9, STA, STA2, tief=.06); schlauch(k, [STA, STA2], [(s * .78, 1.78, 0), (s * .32, 2.05, s * .05), (-s * .25, 2.12, s * .12)], [.24, .19, .11], 7); [schlauch(k, STA2, [(s * 1.24 + a, .42, b * .6), (s * 1.24 + a * 1.9, .1, b * 1.25), (s * 1.24 + a * 2.2, -.03, b * 1.55)], [.11, .09, .03], 5) for a, b in ((.17, .35), (.17, -.35), (-.1, .4), (-.1, -.4))]
        for e in (1, -1): eul = (s * 1.21, 1.05, e * .29); [disc_an(k, eul, 0 if e > 0 else PI)]; blattbahn(k, (s * 1.2, .88, e * .36), e)
        haengelampe(k, (s * .62, 1.74, .16), .95); haengelampe(k, (s * .62, 1.74, -.16), .95); [rohr(k, DORN, (s * x, y, z), .055, .34, 4, 0, (z * 2, 0, -s * r)) for x, y, z, r in ((1.36, 1.3, .1, 1.), (1.3, 1.6, -.1, .7), (1.44, .95, 0, 1.2))]; k.blob(LB3, (s * 1.0, 2.05, 0), (.52, .33, .42), 1, .1); k.blob(GOLDL, (s * .42, 2.3, 0), (.48, .32, .42), 0, .1)
    for x, y, e in ((0, 2.32, 1), (.62, 2.35, 1), (-.62, 2.35, 1), (0, 2.32, -1), (.62, 2.35, -1), (-.62, 2.35, -1)): bluete(k, (x, y, e * .42), .2, T, GLIM, 6, .3, (x * .4, .35, e))
    k.cone(T, (0, 2.5, 0), .16, .42, 6, m='t')
    with k.part('door', (0, 0, 0)):
        [stange(k, mix(RI3, RI2, k.R()), (-.66 + i * .22, .04, 0), (-.66 + i * .22 + .02 * (-1) ** i, 1.2 + .06 * (i % 2), 0), .062, 6, .85, anfang=True) for i in range(7)]; [schlauch(k, RI2, [(x, y + .03 * (-1) ** (i + j), .085 * (-1) ** (i + j)) for i, x in enumerate((-.74, -.55, -.33, -.11, .11, .33, .55, .74))], [.035] * 8, 4) for j, y in enumerate((.28, .52, .98))]
        for e in (1, -1): rng_an(k, e); [rohr(k, DORN, (x, .28, e * .06), .035, .17, 4, 0, (e * PI / 2, 0, 0)) for x in (-.44, 0, .44)]
def disc_an(k, p, ry):
    with k.at(p, ry): rng(k, RI2, (0, .2, -.1), .15, .17, 8); disc(k, GLIM, (0, .2, .075), .1, 8, 'g')
def rng_an(k, e):
    with k.at((0, .74, 0), 0 if e > 0 else PI): rng(k, T, (0, 0, .06), .24, .06, 10); disc(k, KERN, (0, 0, .125), .15, 10); disc(k, T, (0, 0, .13), .08, 8)
def blattbahn(k, p, e, l=.72, w=.2):
    """Hängende Blattbahn in Spielerfarbe"""
    x, y, z = p; two(k, [(x - w * .5, y, z), (x + w * .5, y, z), (x + w, y - l * .4, z + e * .03), (x + w * .6, y - l * .75, z + e * .02), (x, y - l, z + e * .06), (x - w * .6, y - l * .75, z + e * .02), (x - w, y - l * .4, z + e * .03)], [(0, 1, 2, 3, 4, 5, 6)], T, 't')
_G = dict(globals()); ALL = {n: _G[n] for n in _G if callable(_G[n]) and re.match(r'(hall_\d_46|fhome_46_\d(_[bc])?|uniq_46|n46_\w+)$', n)}
