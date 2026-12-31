# Schiffe von Volk 45 Pestärzte (Gruppe m45) aus dem Baukasten schiffe.py: Quarantäneschiff (u_war_v45), eine bauchige dunkle Kogge, deren Bug eine lederne Schnabelmaske mit grün leuchtender Messingbrille trägt, gelbe Flagge am Mast,
# vier Räucherpfannen an der Reling, Maskenzeichen im Rahsegel · Lazarettkahn (u_cog_v45) und Großes Lazarettschiff (u_troop_v45): breite Kähne mit gestreiftem Zeltdach und Kräuterkisten.
# Besatzung des Quarantäneschiffs (js/voelker_w2a.js HULL_W2A): Bugdeck .41 bei z 1,3, Hauptdeck .25, Heckkastell .62 bei z −1,5; Rumpf 1,1-mal so breit wie üblich.
from schiffe import *
from schiffe_polen import riemen22
from schlank import kiste, schlauch, perle
from volk_pestaerzte import maske_zeichen, phiole45, SUD, SUD2, LED, LED2, MES, MOOS, VIO, GELB, WE
from pestaerzte import SF, SF2, BA, BA2, KU, EI, PU
from mathutils import Matrix, Vector
H1, H2, H3 = 0x6d5848, 0x4a3a34, 0x8a7058                              # dunkel geteertes Holz
def kb(k, c, p, d, ohne=(0,), r=(0, 0, 0), m=None): kiste(k, c, p, d, r, m or mt(c), None, ohne)
def zeichen_auf(k, f, i, j, s, o=.05):
    """Maskenzeichen beidseitig auf der Segelfläche f(i, j), nach der Flächennormalen ausgerichtet"""
    g = lambda a, b: Vector(f(a, b)); P = g(i, j); u = g(i + .2, j) - g(i - .2, j); v = g(i, j - .2) - g(i, j + .2); N = u.cross(v).normalized(); Y = (Vector((0, 1, 0)) - N * N.y).normalized()
    for e in (1, -1): n = N * e; x = Y.cross(n); M = Matrix((x, Y, n)).transposed().to_4x4(); M.translation = P + n * o; k.st.append(k.st[-1] @ M); maske_zeichen(k, s, 0, WE, SUD, 1 if x.x > 0 else -1); k.st.pop()
def wehflagge(k, p, w, l, c, zeichen=False):
    """Flagge, weht nach hinten (−z)"""
    x, y, z = p; F = lambda u: x + .05 * math.sin(u * 7); C = [0, w * .33, w * .66, w]
    for a, b in zip(C, C[1:]): two(k, [(F(a), y, z - a), (F(b), y, z - b), (F(b), y + l, z - b), (F(a), y + l, z - a)], [(0, 1, 2, 3)], c, mt(c))
    for e in (1, -1) if zeichen else ():
        with k.at((F(w * .5) + e * .05, y + l * .5, z - w * .5), e * PI / 2): maske_zeichen(k, w * .6, 0, WE, SUD, -e)
def pfanne(k, p, s=1., arm=0, rauch=True):
    """Räucherpfanne auf dem Bordrand: Kupferschale, Glut, Kräuter"""
    with k.at(p, 0, s): k.rod(EI, (0, -.06, 0), (arm * .1, .16, 0), .02, 4); lat(k, [(.03, .14), (.1, .19), (.115, .25)], [EI, KU], 7, (arm * .1, 0, 0), cap=0x3a2c26); k.ball(0xff8a34, (arm * .1, .25, 0), (.065, .03, .065), 0, .1, m='g'); k.cone(MOOS, (arm * .1 + .02, .25, .02), .03, .08, 4); rauch and k.mark('smoke', (arm * .1, .4, 0))
def bugmaske(k, p, s=1.):
    """Schnabelmaske als Galionsfigur, p = Ansatz am Steven"""
    with k.at(p, 0, s):
        A = [(-.2, -.1, -.12), (.2, -.1, -.12), (.17, .16, -.08), (0, .26, -.05), (-.17, .16, -.08)]; g = lambda q, y, z: [(x * q, yy * q + y, z + zz * q) for x, yy, zz in A]; B, C = g(.62, .01, .27), g(.32, -.05, .52); n = 5
        for P, Q, c in ((A, B, LED), (B, C, tint(LED, .92))): k.add(P + Q, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], c, jit=.05)
        k.add(C + [(0, -.24, .74)], [(i, (i + 1) % n, n) for i in range(n)], LED2, jit=.03); k.add(A, [(4, 3, 2, 1, 0)], LED2, jit=0)
        for e in (1, -1):
            with k.at((e * .135, .1, .06), e * .85, 1, -.25): lat(k, [(.07, -.08), (.095, -.02), (.085, .035)], MES, 8, rx=PI / 2, cap=False); k.add([(-math.sin(i / 8 * TAU) * .085, math.cos(i / 8 * TAU) * .085, .036) for i in range(8)], [tuple(range(8))], MES, jit=0); k.add([(-math.sin(i / 8 * TAU) * .062, math.cos(i / 8 * TAU) * .062, .042) for i in range(8)], [tuple(range(8))], SUD2, 'g', jit=0)
def kraeuterkiste(k, p, w=.3, d=.22, C=(VIO, MOOS, GELB)):
    """Kiste mit wachsenden Kräutern"""
    x, y, z = p; kb(k, H3, p, (w, .14, d)); kb(k, T, (x, y + .085, z), (w + .015, .03, d + .015), ()); kb(k, 0x5a4636, (x, y + .1, z), (w * .88, .045, d * .84)); n = max(2, round(max(w, d) / .1))
    for i in range(n): t = (i + .5) / n - .5; q = (x + (t * w * .85 if w > d else 0), y + .145, z + (0 if w > d else t * d * .85)); k.cone(MOOS, q, .045, .12, 5); perle(k, C[i % len(C)], (q[0], q[1] + .13, q[2]), .03)
def zeltdach(k, z0, z1, w, y0, y1, yf, n=5, C=(T, WE)):
    """Gestreiftes Zeltdach auf Pfosten: Deck y0, Traufe y1, First yf, Zackensaum"""
    [k.rod(BA, (e * w / 2, y0, z), (e * w / 2, y1, z), .024, 5) for e in (1, -1) for z in (z0 + .06, z1 - .06)]; [k.rod(BA, (0, y0, z), (0, yf + .05, z), .026, 5) for z in (z0 + .03, z1 - .03)]; W = w / 2 + .07
    for i in range(n):
        a, b = z0 + (z1 - z0) * i / n, z0 + (z1 - z0) * (i + 1) / n; c = C[i % 2]
        for e in (1, -1): two(k, [(e * W, y1, a), (e * W, y1, b), (0, yf, b), (0, yf, a)], [(0, 1, 2, 3)], c, mt(c)); two(k, [(e * W, y1, a), (e * W, y1, b), (e * W, y1 - .1, (a + b) / 2)], [(0, 1, 2)], c, mt(c))
    [two(k, [(-W, y1, z), (W, y1, z), (0, yf, z)], [(0, 1, 2)], PU) for z in (z0 + .005,)]; k.rod(MES, (0, yf + .012, z0 - .03), (0, yf + .012, z1 + .03), .018, 4)
def pritsche(k, p):
    """Leeres, sauberes Krankenlager"""
    x, y, z = p; kb(k, H3, (x, y, z), (.26, .07, .52)); kb(k, WE, (x, y + .07, z), (.24, .05, .5)); kb(k, T, (x, y + .08, z - .08), (.25, .05, .3)); kb(k, WE, (x, y + .11, z + .18), (.17, .035, .1))
def laterne45(k, p):
    x, y, z = p; k.rod(EI, (x, y - .3, z), (x, y, z), .016, 4); kb(k, SUD2, (x, y, z), (.09, .12, .09), (), m='g'); k.cone(EI, (x, y + .12, z), .085, .1, 4, ph=PI / 4); kb(k, EI, (x, y - .015, z), (.11, .02, .11), ())
def u_war_v45(k):                                                       # Quarantäneschiff
    L = 4.1; h = rumpf(k, L, .56, .47, .3, .34, -.36, (.2, .16), lambda j, i: ((T, 't') if j == 0 else (GELB, 'v') if j == 1 and i % 2 else (mix(H1, H2, (j * .45 + i * .13) % 1), 'v')), deck=.25, n=14, e=2.9, strips=4, rail=BA, ends=(H2, H2), full=.52, pb=3); stem(k, h, 1, H2, .06, .04); stem(k, h, -1, H2, .06, .06)
    y, z = bug(h)[1:]; dais(k, h, (.5, .72, .93), .41, .25, (CUT, WOOD2), H1); bugmaske(k, (0, y - .06, z - .03), 1.05)
    W, za, zb = .84, -1.98, -1.12; zm, D = (za + zb) / 2, zb - za       # Heckkastell mit Brillenfenstern, vorn der Schnabel als Vordach
    kb(k, PU, (0, .25, zm), (W, .345, D)); kb(k, CUT, (0, .59, zm), (W + .1, .03, D + .08), ()); [kb(k, BA, (e * W / 2, .25, zz), (.05, .34, .05)) for e in (1, -1) for zz in (za, zm, zb)]
    for ry, x, o in ((0, .24, zb), (PI, .24, -za)):
        with k.at((0, 0, 0), ry): [(k.add([(e * x - math.sin(i / 8 * TAU) * .085, .44 + math.cos(i / 8 * TAU) * .085, o + .01) for i in range(8)], [tuple(range(8))], MES, jit=0), k.add([(e * x - math.sin(i / 8 * TAU) * .06, .44 + math.cos(i / 8 * TAU) * .06, o + .016) for i in range(8)], [tuple(range(8))], SUD2, 'g', jit=0)) for e in (1, -1)]
    kb(k, T, (0, .25, zb + .008), (.2, .28, .02))
    [kb(k, T, (e * (W / 2 + .03), .62, zm), (.035, .16, D + .06)) for e in (1, -1)]; kb(k, T, (0, .62, za - .02), (W + .06, .2, .035)); [kb(k, MES, (e * (W / 2 + .03), .78, zm), (.055, .025, D + .08), ()) for e in (1, -1)]; kb(k, MES, (0, .82, za - .02), (W + .1, .028, .055), ())
    with k.at((0, .72, za - .042), PI): maske_zeichen(k, .26)
    laterne45(k, (0, 1.12, za - .02)); kb(k, H2, (0, -.36, -2.13), (.055, .95, .2)); k.rod(PINE, (0, .74, -1.9), (0, .6, -2.2), .022, 5)
    for zz, r in ((.78, True), (-.72, False)):                          # vier Räucherpfannen an der Reling
        for e in (1, -1): pfanne(k, (e * h.x(zz / (L / 2), .47), h.top(zz / (L / 2)) + .04, zz), 1.15, e, r and e > 0 or (not r and e < 0))
    cask(k, (.3, .25, -.85), .55); kraeuterkiste(k, (.3, .25, .45), .2, .34); [phiole45(k, (-.32, .25, zz), .95, c) for zz, c in ((-.86, SUD), (-.72, SUD))]
    schilde(k, h, [-.42, -.02, .38], .155, (T,), MES, 0, .44); riemen22(k, h, L, .3, 3, -.55, .5, .55, -.32)
    def m(k):
        k.rod(H3, (0, 0, .05), (0, 2.7, .05), .055, 7, .6); nx, ny = 5, 4; f = lambda i, j: ((1.5 + .1 * j / ny) * (i / nx - .5), 2.12 - 1.36 * j / ny + .1 * (1 - (2 * i / nx - 1) ** 2) * j / ny, .12 + .34 * math.sin(PI * .82 * j / ny) * (1 - .72 * abs(2 * i / nx - 1) ** 2))
        for i in range(nx):
            for j in range(ny): c = SF if j == ny - 1 else T; two(k, [f(i, j), f(i, j + 1), f(i + 1, j + 1), f(i + 1, j)], [(0, 1, 2, 3)], tint(c, (1, .93)[(i + j) % 2]), 't' if c == T else 'v')
        yard_(k, 1.5, 2.14, .11, H2, .03); zeichen_auf(k, f, 2.4, 1.6, .66, .055); lat(k, [(.06, 0), (.14, .06), (.155, .2)], [H2, T], 8, (0, 2.24, .05), cap=CUT, m=None); wehflagge(k, (0, 2.66, .04), .62, .32, GELB); k.rod(H3, (0, 2.68, .05), (0, 3.02, .05), .018, 4); perle(k, MES, (0, 3.04, .05), .035)
        [ropeline(k, [(0, 2.3, .05), (q * .5, .2, zz)], .009) for q in (1, -1) for zz in (-.35, .4)]
    mast_(k, m, .25, .02)
def u_cog_v45(k):                                                       # Lazarettkahn
    L, D = 3.96, .32; h = rumpf(k, L, .78, .5, .16, .16, -.26, (.26, .22), lambda j, i: (T, 't') if j == 0 else ((WE, 'v') if j == 1 else (mix(H1, H3, (j * .45 + i * .13) % 1), 'v')), deck=D, n=14, e=3.4, rail=BA, ends=(H2, H1), full=.7, pb=3); stem(k, h, 1, H2, .06, .06); y, z = bug(h)[1:]; bugmaske(k, (0, y - .06, z - .02), .78)
    zeltdach(k, -1.42, -.18, .94, D, .98, 1.42, 6); [pritsche(k, (x, D, -.8)) for x in (-.29, .29)]; kb(k, H1, (0, D, -1.28), (.3, .2, .18)); phiole45(k, (-.05, D + .2, -1.28), .9); phiole45(k, (.09, D + .2, -1.28), .75, VIO)
    [kraeuterkiste(k, p, w, d) for p, w, d in (((-.52, D, .5), .24, .5), ((.54, D, .42), .22, .36), ((.0, D, 1.42), .36, .2))]; cask(k, (.52, D, .02), .6)
    pfanne(k, (0, D + .06, -1.62), 1., 0); ruder(k, -1.72, .78, H3, False); riemen22(k, h, L, D + .1, 3, -.35, .5, .62, -D * .8); kb(k, H2, (0, D, .1), (.2, .1, .2))
    def m(k): k.rod(H3, (0, 0, .02), (0, 2.3, .02), .045, 7, .6); f = sheet_(k, 1.2, 1.3, 1.95, .95, .07, .24, 4, 3, T, 't', edge=WE); yard_(k, 1.2, 1.97, .07, H2, .025); zeichen_auf(k, f, 1.9, 1.15, .5, .05); wehflagge(k, (0, 2.06, .01), .44, .22, GELB); perle(k, MES, (0, 2.33, .02), .035); [ropeline(k, [(0, 1.98, .02), (q * .66, .2, .3)], .009) for q in (1, -1)]
    mast_(k, m, D, .1)
def u_troop_v45(k):                                                     # Großes Lazarettschiff
    L, D = 5.5, .5; h = rumpf(k, L, 1.0, .72, .3, .3, -.32, (.3, .26), lambda j, i: ((T, 't') if i % 2 == 0 else (WE, 'v')) if j == 0 else ((T, 't') if j == 1 else (mix(H1, H3, (j * .45 + i * .13) % 1), 'v')), deck=D, n=14, e=2.9, rail=BA, ends=(H2, H2), full=.64, pb=3); stem(k, h, 1, H2, .08, .08); stem(k, h, -1, H2, .08, .08); y, z = bug(h)[1:]; bugmaske(k, (0, y - .08, z - .03), 1.1)
    zeltdach(k, -1.9, -.25, 1.22, D, 1.28, 1.84, 7); [pritsche(k, (x, D, zz)) for x in (-.38, .38) for zz in (-.8, -1.5)]
    with k.at((0, 1.6, -.238)): lat(k, [(.15, 0), (.15, .03)], MES, 10, rx=PI / 2, cap=PU); maske_zeichen(k, .24, .036, 0x37343d)
    [kraeuterkiste(k, p, w, d) for p, w, d in (((-.76, D, .55), .24, .62), ((.76, D, .5), .24, .5), ((0, D, 2.0), .62, .22), ((0, D, 1.62), .4, .2))]; [cask(k, (x, D, zz), .7) for x, zz in ((.72, .02), (.5, -.08))]; [phiole45(k, (x, D, zz), 1.4, c) for x, zz, c in ((-.62, .02, SUD), (-.46, -.08, VIO))]
    [pfanne(k, (e * (h.x(zz / (L / 2), .7) - .02), h.top(zz / (L / 2)) + .05, zz), 1.3, e, (e > 0) == (zz > 0)) for e in (1, -1) for zz in (1.02, -2.0)]; laterne45(k, (0, h.top(-1) + .42, -L / 2 + .12)); kb(k, H2, (0, -.35, -L / 2 - .1), (.07, 1.15, .26)); riemen22(k, h, L, D + .1, 5, -.9, .46, .7, -.42); kb(k, H2, (0, D, .1), (.26, .12, .26))
    def m(k): k.rod(H3, (0, 0, .02), (0, 2.75, .02), .06, 7, .6); f = sheet_(k, 1.7, 1.85, 2.3, .98, .08, .34, 5, 4, T, 't', edge=WE); yard_(k, 1.7, 2.32, .08, H2, .032); zeichen_auf(k, f, 2.4, 1.6, .76, .055); lat(k, [(.06, 0), (.15, .06), (.165, .2)], [H2, T], 8, (0, 2.38, .02), cap=CUT, m=None); wehflagge(k, (0, 2.78, .01), .7, .34, GELB); k.rod(H3, (0, 2.73, .02), (0, 3.16, .02), .018, 4); perle(k, MES, (0, 3.18, .02), .04); [ropeline(k, [(0, 2.36, .02), (q * .86, .22, .3)], .01) for q in (1, -1)]
    mast_(k, m, D, .1)
ALL = {'u_war_v45': lift(u_war_v45), 'u_cog_v45': lift(u_cog_v45), 'u_troop_v45': lift(u_troop_v45)}
