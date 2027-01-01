# Schiffe von Volk 67 Polynesier, Gruppe m67, aus dem Baukasten schiffe.py: Doppelrumpfkanu (u_war_v67) aus zwei gleich langen Rümpfen, darauf ein Deck mit kleiner Hütte und zwei Krebsscherensegel ·
# Auslegerkanu (u_cog_v67) mit Schwimmer an der Seite, Setzlingen, Hühnern und Krebsscherensegel · Großes Auslegerkanu (u_troop_v67) mit Mattenhütte. Keine Bugfiguren: nur hohe Steven, Muscheln, Blattbüschel und Tapa-Dreiecke (y = 0 ist die Wasserlinie).
# Besatzung des Doppelrumpfkanus (HULL, js/voelker_w3b.js): vorn [.3, .46, 1.2], Mitte [.34, .46, .1], achtern [0, .46, −1.42]; außen 1.3-mal so breit wie üblich.
from schiffe import *
import polynesier as P
from mathutils import Vector
from schlank import schlauch, stange, perle
TA, TA2, TA3, HO, HO2, HO3, SI, SI2, SI3, KO3 = P.TA, P.TA2, P.TA3, P.HO, P.HO2, P.HO3, P.SI, P.SI2, P.SI3, P.KO3
def kb(k, c, p, d, r=(0, 0, 0)): k.box(c, p, d, r, b=0, m=mt(c))
def bord(j, i): return (T, 't') if j == 0 else (mix(0x7a4e30, 0x5f3a24, (j * .45 + i * .19) % 1), 'v')      # Bordbrett in Spielerfarbe, darunter dunkles Holz
def zacken(k, h, U, y0, y1, c=TA, w=.05, S=(1, -1)):
    """Reihe heller Dreiecke auf der Bordwand (u, Höhe unter der Reling)"""
    for s in S:
        for u in U: t = h.top(u); a, b, d = h.q(u - w / 2, t - y0, .016, s), h.q(u + w / 2, t - y0, .016, s), h.q(u, t - y1, .016, s); k.add([a, b, d], [(0, 1, 2), (2, 1, 0)], c)
def steven(k, h, q, H=.5, r=.06, blatt=True):
    """Hochgezogener Steven, oben nach innen gebogen, Muschelreihe und Blattbüschel in Spielerfarbe"""
    x, y, z = bug(h, q); A = [(0, y - .16, z - q * .1), (0, y + .02, z + q * .03), (0, y + H * .5, z + q * H * .3), (0, y + H * .9, z + q * H * .36), (0, y + H * 1.08, z + q * H * .22)]; schlauch(k, [HO2, HO, HO, HO2], A, [r * 1.2, r * 1.1, r * .9, r * .7, r * .35], 6, ende=True)
    [perle(k, KO3, tuple(Vector(A[1]).lerp(Vector(A[3]), t) + Vector((0, 0, q * r * .8))), .026) for t in (.15, .4, .65, .9)]
    if blatt: b = Vector(A[4]); [two(k, [b + Vector((0, .0, 0)), b + Vector((s * .05, -.13, -q * .06)), b + Vector((s * .03, -.34, -q * .1)), b + Vector((-s * .01, -.16, -q * .09))], [(0, 1, 2, 3)], c, mt(c)) for s, c in ((1, T), (-1, T), (.2, P.BL3))]
def einzelrumpf(k, L, w, top, bow, stern, deck, n=14, full=.55, keel=-.3): return rumpf(k, L, w, top, bow, stern, keel, (.2, .2), bord, deck=deck, n=n, e=2.8, strips=3, rail=HO3, ends=(HO2, HO2), full=full, pb=3)
def paddel(k, X, y, n, z0, d, l=.32, lo=-.36, s_=(1, -1)):
    """Paddel mit breitem Blatt, jede Seite ein Teil; X(z) = halbe Breite der Bordwand"""
    zm = z0 + (n - 1) * d / 2; x0 = X(zm)
    for s in s_:
        with k.part('oarL' if s > 0 else 'oarR', (s * x0, y, zm)):
            for i in range(n):
                z = z0 + i * d; x = X(z); A, B = Vector((s * (x - x0 - .12), .24, z - zm)), Vector((s * (x - x0 + l), lo, z - zm)); r = (B - A).normalized(); e = Vector((-r.y, r.x, 0)) * .25 + Vector((0, 0, .97)); k.rod(HO3, A, B, .017, 4); f = lambda t, w: B + r * t + e * w; c = T if i % 2 else HO; two(k, [f(-.06, 0), f(.03, -.062), f(.17, -.056), f(.25, 0), f(.17, .056), f(.03, .062)], [(0, 1, 2, 3, 4, 5)], c, mt(c))
def segel(k, z, H, w=.9, y0=.5, ry=PI / 2 - .3, C=(T, T, TA, T), mast=.72, r=.04, x=0.):
    """Krebsscherensegel an kurzem Mast, Spitze unten auf dem Deck, Wimpel aus Bast an beiden Spieren"""
    k.rod(HO, (x, 0, z), (x, H * mast, z), r, 6, .7); P.krebssegel(k, (x + .02, y0 * .3, z + .1), H, ry, w, 4, 4, C, HO3, .1, .017); [ropeline(k, [(x, H * mast * .97, z), (q * .42, .06, z - .45)], .009) for q in (1, -1)]
    with k.at((x + .02, y0 * .3, z + .1), ry, H): [two(k, [(a, b, 0), (a + .06, b + .03, -.02), (a + .2, b - .02, -.05), (a + .06, b - .035, -.02)], [(0, 1, 2, 3)], P.BL3) for a, b in ((-.318 * w + .006, 1.03), (.63 * w, .95))]
def huette(k, p, w=.62, d=.7, h=.3, dh=.24, n=6, rein=4):
    """Kleine Mattenhütte mit rundem Dach aus Streifen in Spielerfarbe und Creme, vorn offen"""
    with k.at(p):
        [kb(k, SI, (s * w / 2, 0, 0), (.025, h, d)) for s in (1, -1)]; kb(k, SI2, (0, 0, -d / 2), (w, h, .025)); fq(k, [(-w / 2 + .02, .02, d / 2 - .03), (w / 2 - .02, .02, d / 2 - .03), (w / 2 - .02, h, d / 2 - .03), (-w / 2 + .02, h, d / 2 - .03)], (0, 0, 1), 0x3a2a20); [k.rod(HO2, (s * w / 2, 0, e * d / 2), (s * w / 2, h, e * d / 2), .024, 4) for s in (1, -1) for e in (1, -1)]
        g = lambda i, z, o=0.: (-math.cos(i / n * PI) * (w / 2 + .06 + o), h - .02 + math.sin(i / n * PI) * (dh + o), z); D = d + .16
        for j in range(rein): a, b = -D / 2 + D * j / rein, -D / 2 + D * (j + 1) / rein; c = (T, SI3)[j % 2] if rein % 2 else (T, SI3, T, T)[j % 4]; two(k, [g(i, z) for z in (a, b) for i in range(n + 1)], [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], c, mt(c))
        [k.add([g(i, e * (D / 2 - .07)) for i in range(n + 1)], [tuple(range(n + 1)), tuple(range(n, -1, -1))], SI2) for e in (1, -1)]; [k.tube(HO2, [g(i, z, .012) for i in range(n + 1)], .016, 4) for z in (-D / 2, D / 2)]
def deckbretter(k, x, z0, z1, y, n=9, lat_=None):
    """Plattform aus Querbrettern auf zwei Längsbalken"""
    [kb(k, HO2, (s * x * .8, y - .08, (z0 + z1) / 2), (.06, .05, z1 - z0)) for s in (1, -1)]; d = (z1 - z0) / n; [kb(k, (HO3, 0xa0784e)[i % 2], (0, y - .035, z0 + d * (i + .5)), (2 * x, .035, d * .95)) for i in range(n)]
def ausleger(k, x, L, y, Z, x0=.0, r=.075, d=1):
    """Schwimmer an Querstangen, Riemen aus Kokosschnur, Steven leicht hochgezogen"""
    schlauch(k, [HO2, HO3, HO3, HO2], [(d * x, .1, -L / 2), (d * x, -.02, -L * .38), (d * x, -.04, 0), (d * x, -.02, L * .36), (d * x, .16, L / 2)], [.02, r, r * 1.1, r, .02], 6, anfang=True, ende=True); schlauch(k, T, [(d * x, .035, -L * .3), (d * x, .035, L * .3)], [.03, .03], 4, anfang=True, ende=True)
    for z in Z: schlauch(k, HO, [(d * x0, y, z), (d * x * .6, y + .05, z), (d * x * .93, y - .06, z), (d * x, .02, z)], [.034, .03, .026, .022], 5, anfang=True); [k.rod(HO3, (d * x * .97, .02, z), (d * x * .82, y - .02, z + e * .12), .014, 3) for e in (1, -1)]
def u_war_v67(k):                                                       # Doppelrumpfkanu
    L, X, w = 4.5, .44, .195; Z = [-.84 + i * .14 for i in range(13)]
    for s in (1, -1):
        with k.at((s * X, 0, 0)): h = einzelrumpf(k, L, w, .36, .26, .34, .2, 12, .6, -.3); steven(k, h, 1, .5); steven(k, h, -1, .6); zacken(k, h, [-.66 + i * .12 for i in range(12)], .27, .16)
    [k.rod(HO, (-X - .26, .39, z), (X + .26, .39, z), .035, 5) for z in (-1.35, -.45, .45, 1.3)]; [k.rod(P.SI2, (s * X - .05, .36, z), (s * X + .05, .43, z), .045, 4) for s in (1, -1) for z in (-1.35, -.45, .45, 1.3)]; deckbretter(k, .54, -1.62, 1.5, .46, 11)
    huette(k, (0, .44, -.82), .62, .62, .3, .22); paddel(k, lambda z: X + h.x(z / h.L, .3), .46, 7, -1.02, .34, .3, -.36); [k.rod(HO3, (s * .5, .44, z), (s * .5, .62, z), .014, 4) for s in (1, -1) for z in (.35, .75, 1.15)]; [k.rod(ROPE, (s * .5, .6, .35), (s * .5, .6, 1.15), .011, 3) for s in (1, -1)]
    with k.at((-.33, .44, .05)): P.korb(k, (0, 0, 0), .75, 0x8aa648, P.SI2)
    P.nussberg(k, (-.36, .44, -.3), .7); k.rod(HO, (.36, .4, -1.45), (.5, .92, -1.62), .022, 5); k.rod(HO, (.36, .4, -1.45), (.22, -.26, -2.1), .022, 5); two(k, [(.24, -.16, -2.0), (.3, -.24, -2.06), (.2, -.5, -2.3), (.12, -.5, -2.3), (.12, -.3, -2.12)], [(0, 1, 2, 3, 4)], T, 't')
    def M(k): segel(k, 0, 2.35, .72, .6, PI / 2 - .7, r=.045); segel(k, -1.02, 1.75, .72, .95, PI / 2 - .7, (T, TA, T, T), .78, r=.036)
    mast_(k, M, .44, .78)
def u_cog_v67(k):                                                       # Auslegerkanu mit Fracht
    L, D = 4.0, .32; h = einzelrumpf(k, L, .36, .34, .3, .34, .2, 14, .6, -.33); steven(k, h, 1, .48, .07); steven(k, h, -1, .56, .07); zacken(k, h, [-.7 + i * .117 for i in range(13)], .3, .17); deckbretter(k, .43, -1.25, 1.3, D + .01, 9); ausleger(k, .98, 2.9, D + .05, (-.7, .62)); huette(k, (0, D, -.72), .6, .62, .28, .2)
    paddel(k, lambda z: h.x(z / h.L, .3) + .03, D + .12, 3, -.32, .42, .26, -.4); [P.korb(k, (x, D, z), .85, c, P.SI2) for x, z, c in ((-.26, -.18, P.BL3), (.26, -.2, 0xc86a4a))]; [P.taro(k, (x, D, z), .75, 4) for x, z in ((-.27, .6), (-.05, .72))]; P.huhn(k, (.14, D, .58), 2.2, .9); P.huhn(k, (-.02, D, 1.12), -.6, .8, 0xf0e6d4); P.nussberg(k, (-.28, D, .26), .75)
    mast_(k, lambda k: segel(k, 0, 2.15, .85, .4, PI / 2 - .8), D, .24)
def u_troop_v67(k):                                                     # Großes Auslegerkanu
    L, D = 5.6, .5; h = einzelrumpf(k, L, .5, .5, .34, .42, .34, 18, .62, -.38); steven(k, h, 1, .6, .085); steven(k, h, -1, .72, .085); zacken(k, h, [-.76 + i * .101 for i in range(16)], .36, .19, TA, .046); deckbretter(k, .6, -1.95, 1.85, D + .01, 12); ausleger(k, 1.28, 4.0, D + .05, (-1.25, -.1, 1.05), r=.095); huette(k, (0, D, -1.2), .92, 1.05, .42, .3, 6, 5)
    paddel(k, lambda z: h.x(z / h.L, .45) + .05, D + .14, 5, -.45, .4, .36, -.6); [P.korb(k, (x, D, z), 1., c, P.SI2) for x, z, c in ((-.4, -.42, P.BL3), (.4, -.45, 0xc86a4a), (-.42, -.1, 0x8aa648))]; [P.taro(k, (x, D, z), .85, 4) for x, z in ((.4, .75), (.18, .88))]; P.huhn(k, (-.3, D, .85), .8); P.nussberg(k, (.38, D, -.08), .9); [k.rod(HO3, (s * .56, D, z), (s * .56, D + .22, z), .017, 4) for s in (1, -1) for z in (.6, 1.1, 1.65)]; [k.rod(ROPE, (s * .56, D + .2, .6), (s * .56, D + .2, 1.65), .013, 3) for s in (1, -1)]
    mast_(k, lambda k: segel(k, 0, 2.9, .85, .5, PI / 2 - .8, r=.055), D, .25)
ALL = {'u_war_v67': lift(u_war_v67), 'u_cog_v67': lift(u_cog_v67), 'u_troop_v67': lift(u_troop_v67)}
