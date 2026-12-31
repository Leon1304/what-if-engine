# Schiffe von Volk 47 Schattenorden (Gruppe m47) aus dem Baukasten schiffe.py: Schleichschiff (u_war_v47), flach und schwarz, am Bug eine spitze Kapuze mit violetten Augen, zwei schwarze Dreieckssegel mit Streifen in Spielerfarbe,
# mit Tuch umwickelte Riemen · Schmugglerboot (u_cog_v47) und Großes Schmugglerschiff (u_troop_v47): dunkle Kähne mit abgedeckter Beute, Truhen und abgeblendeten Laternen. Helle Reling und Kanten, damit man sie auf dem Wasser sieht.
# Besatzung des Schleichschiffs (js/voelker_w2a.js HULL_W2A): Bugdeck .41 bei z 1,35, Hauptdeck .25, Heckdeck .42 bei z −1,5; Rumpf .95-mal so breit wie üblich.
from schiffe import *
from schlank import kiste, schlauch, perle, stange
from volk_schattenorden import kapuze_zeichen
from schattenorden import SF, SF2, HO, HO2, BA, KI, KI2, KA, VG, NA, SI, EI, GO, truhe, augen
from mathutils import Matrix, Vector
R1, R2, R3, TUCH, TUCH2 = 0x3f3752, 0x322b44, 0x51476a, 0x3a334f, 0x473e61     # geteertes Holz, schwarzes Tuch
def kb(k, c, p, d, ohne=(0,), r=(0, 0, 0), m=None): kiste(k, c, p, d, r, m or mt(c), None, ohne)
def dreieck(k, z, H, L, y0=.62, B=.2, streifen=(1, 3), rake=.16, r=.04, n=5, zeichen=None):
    """Schwarzes Dreieckssegel am geneigten Mast: Vorliek am Mast, Spitze oben, Schothorn hinten; Querstreifen in Spielerfarbe, helle Säume. z = Mastfuß, L = Länge des Unterlieks"""
    M = lambda y: Vector((0, y, z - rake * y / H)); k.rod(HO2, (0, 0, z), tuple(M(H)), r, 6, .55); k.cone(SI, tuple(M(H)), .035, .15, 4); a, b = M(y0), M(H * .97); c = Vector((.03, y0 + .06, z - rake * y0 / H - L)); m = 4
    f = lambda i, j: (lambda P, q: (.03 + B * math.sin(PI * min(.96, i / n * .82 + .12)) * math.sin(PI * q) * (1 - i / n) ** .6, P.y, P.z))(a.lerp(b, i / n).lerp(c.lerp(b, i / n), j / m), j / m)
    for i in range(n):
        own = i in streifen; C = T if own else (TUCH, TUCH2)[i % 2]; two(k, [f(i, j) for j in range(m + 1)] + [f(i + 1, j) for j in range(m + 1)] if i < n - 1 else [f(i, j) for j in range(m + 1)] + [f(n, 0)], [(j, j + 1, m + 2 + j, m + 1 + j) if i < n - 1 else (j, j + 1, m + 1) for j in range(m)], C, 't' if own else 'v')
    A = [Vector(f(i, m)) for i in range(n + 1)]; two(k, [tuple(q) for q in A] + [tuple(q + Vector((0, .0, -.035))) for q in A], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], KA); U = [Vector(f(0, j)) for j in range(m + 1)]; two(k, [tuple(q) for q in U] + [tuple(q - Vector((0, .035, 0))) for q in U], [(j, j + 1, m + 2 + j, m + 1 + j) for j in range(m)], KA)
    k.rod(BA, (0, y0 - .05, z + .06), (.03, y0 + .0, c.z - .1), .024, 5); ropeline(k, [(.03, y0, c.z - .06), (.2, .1, c.z - .02)], .009)
    if zeichen:
        i, j, s = zeichen; g = lambda a_, b_: Vector(f(a_, b_)); P = (g(i, j) + g(i + 1, j) + g(i, j + 1) + g(i + 1, j + 1)) / 4
        for e in (1, -1): X = Vector((0, 0, -e)); Y = Vector((0, 1, 0)); N = X.cross(Y); Mx = Matrix((X, Y, N)).transposed().to_4x4(); Mx.translation = P + N * .055; k.st.append(k.st[-1] @ Mx); kapuze_zeichen(k, s, 0, sx=1); k.st.pop()
    return f
def riemen47(k, h, L, y, n, z0, d, l, lo):
    """Umwickelte Riemen: dunkle Schäfte, wo sie auf der Bordwand liegen ein dickes helles Tuch, schwarze Blätter mit Band in Spielerfarbe; je Seite ein Teil"""
    Z = [z0 + i * d for i in range(n)]; X = [h.x(z / L * 2, y) for z in Z]; x0, zm = sum(X) / n, sum(Z) / n
    for s in (1, -1):
        with k.part('oarL' if s > 0 else 'oarR', (s * x0, y, zm)):
            for z, x in zip(Z, X):
                A, B = Vector((s * (x - x0 - .22), .06, z - zm)), Vector((s * (x - x0 + l), lo, z - zm)); r = (B - A).normalized(); e = Vector((-r.y, r.x, 0)) * .2 + Vector((0, 0, .98)); q0, q1 = B - r * .02, B + r * .18; t = (.22 + .04) / (l + .22); k.rod(HO, A, B, .017, 4); k.rod(KA, A.lerp(B, t - .06), A.lerp(B, t + .16), .032, 5); two(k, [q0 - e * .03, q0 + e * .03, q1 + e * .058, q1 - e * .058], [(0, 1, 2, 3)], R3); two(k, [q1 - e * .058, q1 + e * .058, q1 + r * .05 + e * .05, q1 + r * .05 - e * .05], [(0, 1, 2, 3)], T, 't')
def bugkapuze(k, p, s=1.):
    """Galionsfigur: spitze Kapuze, nach vorn gebeugt, dunkles Gesicht mit violetten Augen, helle Kante; p = Ansatz am Steven"""
    with k.at(p, 0, s, .22):
        O = [(-.13, -.2), (-.15, .02), (-.1, .18), (0, .3), (.1, .18), (.15, .02), (.13, -.2)]; n = len(O); V = [(x, y, .13 + max(0, y) * .32) for x, y in O] + [(x * .8, y * .86 + .02, -.1) for x, y in O] + [(0, .33, -.22)]; two(k, V, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)] + [(n + 2, n + 3, 2 * n), (n + 3, n + 4, 2 * n)], R3); two(k, [(x, y, z - .012) for x, y, z in V[:n]], [(0, 1, 5, 6), (1, 2, 4, 5), (2, 3, 4)], NA)
        W = [(x * 1.14, y * 1.1 + .005, z + .012) for x, y, z in V[:n]]; two(k, V[:n] + W, [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], KA); k.st.append(k.st[-1] @ Matrix.Translation((0, .03, .165)) @ Matrix.Rotation(.3, 4, 'X')); augen(k, (0, 0, 0), .24); k.st.pop(); two(k, [(-.14, -.17, .14), (.14, -.17, .14), (0, -.42, .12), (-.11, -.17, -.11), (.11, -.17, -.11)], [(0, 1, 2), (0, 2, 3), (1, 4, 2)], T, 't')
def blendlaterne(k, p, l=.3):
    """Abgeblendete violette Laterne am Heck"""
    x, y, z = p; k.rod(EI, (x, y - l, z), (x, y, z), .018, 4); kb(k, VG, (x, y, z), (.09, .12, .09), (), m='g'); k.cone(SF, (x, y + .12, z), .09, .11, 4, ph=PI / 4); kb(k, SI, (x, y - .015, z), (.11, .02, .11), ()); kb(k, SF2, (x, y + .005, z + .05), (.1, .11, .012), ())
def plane(k, p, w, d, h):
    """Abgedeckte Beute: schwarze Plane mit Streifen in Spielerfarbe, verschnürt"""
    with k.at(p):
        Z = [-d / 2, -d * .16, d * .16, d / 2]; Y = lambda z: h * (1. if abs(z) < d * .3 else .72); P = lambda z: [(-w / 2, 0, z), (-w * .42, Y(z) * .75, z), (0, Y(z), z), (w * .42, Y(z) * .75, z), (w / 2, 0, z)]
        for i, (a, b) in enumerate(zip(Z, Z[1:])): V = P(a) + P(b); k.add(V, [(j, j + 1, 6 + j, 5 + j)[::-1] for j in range(4)], T if i == 1 else TUCH2, 't' if i == 1 else 'v', jit=.04)
        for z in (Z[0], Z[-1]): k.add(P(z), [tuple(range(5)) if z < 0 else tuple(range(5))[::-1]], TUCH2, jit=.02)
        [k.tube(KA, [(x, y + .006, z) for x, y, _ in P(z)], .011, 3) for z in Z[1:3]]
def farbe(a, b): return lambda j, i: (T, 't') if j == 0 else (mix(a, b, (j * .45 + i * .13) % 1), 'v')
def haken(k, p):
    """Aufgerolltes Kletterseil mit Wurfhaken"""
    x, y, z = p; lat(k, [(.07, 0), (.12, .02), (.12, .06), (.07, .08)], 0xdcc48e, 8, p, cap=0x9a8458); [k.tube(SI, [(x + .02, y + .08, z), (x + .02 + math.sin(a) * .06, y + .1, z + math.cos(a) * .06), (x + .02 + math.sin(a) * .07, y + .16, z + math.cos(a) * .07)], [.012, .011, .003], 3) for a in (.4, 2.5, 4.6)]
def u_war_v47(k):                                                       # Schleichschiff
    L = 4.1; h = rumpf(k, L, .475, .4, .2, .2, -.3, (.3, .24), farbe(R1, R2), deck=.25, n=14, e=2.4, strips=4, rail=KA, ends=(R3, R3), full=.5, pb=4); stem(k, h, 1, R3, .04, .05); stem(k, h, -1, R3, .05, .16, curl=-.1); decks(k, h, (0x6e5f78, 0x5d5068), R1); y, z = bug(h)[1:]; bugkapuze(k, (0, y + .17, z + .03), .92)
    for e in (1, -1):                                                   # Klingenkämme an der Bordwand, seitlich je eine Bahn in Spielerfarbe
        for zz in (-1.35, -1.12): x = h.x(zz / (L / 2), .36); two(k, [(e * (x + .012), h.top(zz / (L / 2)) + .02, zz - .06), (e * (x + .012), h.top(zz / (L / 2)) + .02, zz + .06), (e * (x + .05), h.top(zz / (L / 2)) + .2, zz - .08)], [(0, 1, 2)], SI)
    haken(k, (.24, .25, .22)); kb(k, KI, (-.22, .25, -.2), (.2, .15, .2)); kb(k, T, (-.22, .25, -.2), (.05, .156, .206), (0,)); cask(k, (.24, .25, -.95), .5, HO); blendlaterne(k, (0, h.top(-1) + .3, -L / 2 + .02), .42); ruder(k, -1.72, .5, HO, False); riemen47(k, h, L, .3, 5, -.95, .36, .56, -.34)
    def m(k): dreieck(k, .84, 1.75, 1.05, .62, .2, (1, 3)); dreieck(k, -.4, 2.12, .92, .66, .24, (1, 3), zeichen=None); [ropeline(k, [(0, H * .93, zz - .15), (q * .36, .16, zz + .12)], .009) for q in (1, -1) for H, zz in ((1.72, .84), (2.12, -.4))]; ropeline(k, [(0, 1.66, .69), (0, .3, 1.98)], .009); ropeline(k, [(0, 2.06, -.55), (0, 1.66, .69)], .009)
    mast_(k, m, .25, 0)
def u_cog_v47(k):                                                       # Schmugglerboot
    L, D = 3.96, .32; h = rumpf(k, L, .66, .46, .16, .14, -.26, (.28, .22), farbe(R1, R3), deck=D, n=14, e=3., rail=KA, ends=(R3, R2), full=.68, pb=3); stem(k, h, 1, R3, .05, .05); y, z = bug(h)[1:]; bugkapuze(k, (0, y + .15, z + .03), .85)
    plane(k, (0, D, -.95), .86, .95, .4); truhe(k, (.36, D, .42), -.4, .85); kb(k, KI, (-.4, D, .4), (.24, .19, .24)); kb(k, SI, (-.4, D + .12, .4), (.25, .025, .25), ()); haken(k, (-.4, D + .19, .4)); cask(k, (.42, D, -.12), .6, KI); blendlaterne(k, (0, D + .62, -1.72), .64); ruder(k, -1.7, .7, HO, False); riemen47(k, h, L, D + .1, 3, -.4, .5, .6, -D * .85); kb(k, HO2, (0, D, .3), (.2, .1, .2))
    def m(k): dreieck(k, .2, 2.1, 1.4, .72, .26, (1, 3)); [ropeline(k, [(0, 1.92, .06), (q * .52, .16, .45)], .009) for q in (1, -1)]; ropeline(k, [(0, 1.98, .05), (0, .28, 1.68)], .009)
    mast_(k, m, D, .1)
def u_troop_v47(k):                                                     # Großes Schmugglerschiff
    L, D = 5.5, .5; h = rumpf(k, L, .9, .68, .26, .3, -.32, (.34, .28), farbe(R1, R3), deck=D, n=14, e=2.7, rail=KA, ends=(R3, R3), full=.62, pb=3); stem(k, h, 1, R3, .06, .06); stem(k, h, -1, R3, .06, .2, curl=-.12); y, z = bug(h)[1:]; bugkapuze(k, (0, y + .2, z + .04), 1.15)
    plane(k, (.0, D, -1.62), 1.0, 1.0, .5); [cask(k, (x, D, zz), .75, KI) for x, zz in ((.58, -.78), (-.58, -.72))]; truhe(k, (.52, D, .52), -.5, 1.05); kb(k, KI, (-.56, D, .52), (.28, .22, .28)); kb(k, SI, (-.56, D + .14, .52), (.29, .03, .29), ()); haken(k, (-.56, D + .22, .52)); kb(k, KI2, (0, D, 1.98), (.34, .2, .26)); kb(k, T, (0, D, 1.98), (.08, .206, .266), (0,))
    blendlaterne(k, (0, h.top(-1) + .38, -L / 2 + .1), .7); [blendlaterne(k, (e * (h.x(.5, .62) - .02), h.top(.5) + .26, L / 4), .3) for e in (1, -1)]; ruder(k, -2.45, .7, HO, True); riemen47(k, h, L, D + .1, 5, -1.0, .46, .68, -.42); [kb(k, HO2, (0, D, zz), (.24, .11, .24)) for zz in (.95, -.6)]
    def m(k): dreieck(k, .85, 2.2, 1.3, .82, .28, (1, 3), r=.05); dreieck(k, -.7, 2.6, 1.4, .86, .3, (1, 3), r=.055); [ropeline(k, [(0, H * .93, zz - .15), (q * .74, .24, zz + .2)], .01) for q in (1, -1) for H, zz in ((2.15, .85), (2.55, -.7))]; ropeline(k, [(0, 2.08, .7), (0, .42, 2.5)], .01); ropeline(k, [(0, 2.48, -.85), (0, 2.08, .7)], .01)
    mast_(k, m, D, .1)
ALL = {'u_war_v47': lift(u_war_v47), 'u_cog_v47': lift(u_cog_v47), 'u_troop_v47': lift(u_troop_v47)}
