# Schiffe von Volk 28 Franzosen (Gruppe m28) aus dem Baukasten schiffe.py: Königsgaleere (u_war_v28) nach Art der Réale mit vergoldetem Schnabel, einer Reihe langer Riemen, zwei Lateinersegeln mit Lilien, Prunkzelt am Heck
# und Kanone auf der Rambate, dazu Handels- und Truppenschiff (u_cog_v28, u_troop_v28). Besatzung (js/ships.js HULL): Bugdeck .41 bei z 1.5, Heckdeck .42 bei z -1.45.
from schiffe import *
from franzosen import lilie
from sea import cannon
from mathutils import Matrix, Vector
GE, KB, WE, RO, H1, H2 = 0xe8b93a, 0x27459a, 0xf5f0e4, 0x8a2f3a, 0xa86c40, 0x7e4c2c
def lilie_auf(k, f, i, j, s, o=.035):
    """Lilie beidseitig auf der Segelfläche f(i, j), nach der Flächennormalen ausgerichtet; o = Abstand"""
    g = lambda a, b: Vector(f(a, b)); P = g(i, j); u = g(i + .2, j) - g(i - .2, j); v = g(i, j - .2) - g(i, j + .2); N = u.cross(v).normalized(); Y = (Vector((0, 1, 0)) - N * N.y).normalized()
    for e in (1, -1): n = N * e; x = Y.cross(n); M = Matrix((x, Y, n)).transposed().to_4x4(); M.translation = P + n * o - Y * s / 2; k.st.append(k.st[-1] @ M); lilie(k, (0, 0, 0), s, 0, GE); k.st.pop()
def segel28(k, z, H, L, B, tilt, y0):
    """Lateinersegel in Spielerfarbe mit goldenen Lilien auf beiden Seiten"""
    f = lateiner(k, z, H, L, B, tilt, (T, WE), 't', y0); [lilie_auf(k, f, i, j, s) for i, j, s in ((3.1, 1.2, .3), (4., 2., .26), (2.3, 2.0, .26), (3.4, 2.9, .22))]
def u_war_v28(k):
    h = rumpf(k, 4.2, .5, .42, .16, .5, -.33, (.12, .34), streif_(H1, H2, lambda i: (T, 't') if i % 4 < 2 else (KB, 'v')), rail=GE, ends=(GE, GE)); decks(k, h, (0xdcb882, 0xb08a58)); ruder(k)
    y, z = bug(h)[1:]                                                   # Schnabel: langer vergoldeter Sporn über Wasser mit Galionsfigur
    k.rod(GE, (0, y - .16, z - .3), (0, y - .02, z + .62), .085, 6, .35); k.cone(GE, (0, y - .02, z + .6), .032, .12, 5, (PI / 2 - .15, 0, 0)); k.box(T, (0, y - .1, z + .02), (.17, .05, .3), (-.15, 0, 0), b=0, m='t'); lilie(k, (0, y + .04, z + .3), .34, PI / 2, GE, False, True); [k.tube(GE, [(q * .2, y - .1, z - .45), (q * .15, y - .16, z - .1), (q * .05, y - .1, z + .25)], [.03, .026, .014], 4) for q in (1, -1)]
    for s in (1, -1):                                                   # Ausleger und eine Reihe langer Riemen
        k.box(GE, (s * .57, .3, -.12), (.05, .05, 2.5), b=0); [k.beam(H2, (s * .46, .2, zz), (s * .58, .29, zz), .04, .04, 0) for zz in (-1.3, -.7, -.1, .5, 1.05)]
        with k.part('oarL' if s > 0 else 'oarR', (s * .57, .34, 0)):
            for i in range(11): zz = -1.28 + i * .235; A, B_ = Vector((-s * .12, .03, zz)), Vector((s * .82, -.42, zz)); k.rod(WE, A, B_, .014, 3); d = (B_ - A).normalized(); two(k, [B_ + Vector((0, 0, -.028)), B_ + Vector((0, 0, .028)), B_ + d * .17 + Vector((0, 0, .048)), B_ + d * .17 - Vector((0, 0, .048))], [(0, 1, 2, 3)], T, 't')
        for i, zz in enumerate((-1.02, -.55, -.08, .39, .86)):          # goldene Lilien auf der Bordwand
            x = h.x(zz / 2.1, .3) + .03; lilie(k, (s * x, .12, zz), .2, s * PI / 2, GE)
    cannon(k, .1, .85, BRONZE, T, 8, p=(0, .6, 1.42)); k.box(H2, (0, .41, 1.38), (.16, .14, .5), b=0)
    [k.box(GE, (q * .3, .41, 1.05), (.05, .3, .05), b=0) for q in (1, -1)]; k.box(T, (0, .62, 1.05), (.65, .08, .05), b=0, m='t')
    with k.at((0, .42, -1.66)):                                         # Prunkzelt (Tendelet) am Heck
        n = 6; b = lambda i, r=.36, o=.0: (math.cos(i / n * PI) * r, .5 + math.sin(i / n * PI) * .24 + o); [k.rod(GE, (x, 0, zz), (x, .52, zz), .02, 5) for x in (.34, -.34) for zz in (-.36, .32)]
        for j in range(4): z0, z1 = -.42 + j * .2, -.22 + j * .2; c = T if j % 2 == 0 else KB; two(k, [(*b(i), zz) for zz in (z0, z1) for i in range(n + 1)], [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)], c, 't' if c == T else 'v')
        [k.tube(GE, [(*b(i, .37, .005), zz) for i in range(n + 1)], .02, 4) for zz in (-.42, .38)]; [k.cone(GE, (q * .365, .44, -.34 + i * .165), .025, -.08, 4) for q in (1, -1) for i in range(5)]; lilie(k, (0, .75, .38), .24, 0, GE, False, True); lilie(k, (0, .45, -.44), .24, PI, GE)
    yh, zh = bug(h, -1)[1:]; k.tube(GE, [(0, yh - .1, zh + .06), (0, yh + .22, zh - .1), (0, yh + .42, zh + .02)], [.06, .045, .02], 5); [(k.box(GE, (q * .3, .98, -2.06), (.09, .13, .09), b=0), k.box(GLOW, (q * .3, 1.0, -2.06), (.1, .07, .1), b=0, m='g'), k.cone(GE, (q * .3, 1.1, -2.06), .07, .09, 5), k.rod(GE, (q * .3, .6, -2.0), (q * .3, .94, -2.06), .016, 4)) for q in (1, -1)]
    mast_(k, lambda k: (segel28(k, .62, 2.45, 2.2, .32, .66, .72), segel28(k, -.72, 2.0, 1.6, .25, .66, .86), pennon(k, (0, 2.42, .62), .6, .17, 'swallow')), .31, .05)
import schiffe as SF
def nefsegel(k, z=0., H=2.1, L=2.3, *a, **kw):
    """Rahsegel einer Nef anstelle des Lateinersegels: Spielerfarbe, goldene Kante, große Lilie vorn und hinten, Mastkorb"""
    gross = z == 0; w = L * .56; y1, y2 = H * .8, H * .8 - L * .42; f = rah(k, z, H * .98, w, w * 1.06, y1, y2, .34, zeichen=False, r=.055, pen=False, edge=GE); lilie_auf(k, f, 2.5, 1.75, L * .2, .06)
    if gross: lat(k, [(.08, H * .86), (.17, H * .92), (.17, H * .97)], [H2, T], 8, (0, 0, z), cap=H1)
def nef(troop):
    bau = fracht('dhau', troop, 0xb07a4a, 0x86552f, lambda i: (T, 't') if i % 4 < 2 else ((KB, 'v') if i % 4 == 2 else (GE, 'v')), 28)
    def g(k):
        alt = SF.lateiner; SF.lateiner = nefsegel
        try: bau(k)
        finally: SF.lateiner = alt
    return g
ALL = {'u_war_v28': lift(u_war_v28)} | {f'u_{t}_v28': lift(nef(t == 'troop')) for t in ('cog', 'troop')}
