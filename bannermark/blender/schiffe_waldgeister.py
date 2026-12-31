# Schiffe von Volk 46 Waldgeister (Gruppe m46): u_war Wurzelschiff (gewachsener Rumpf, Blattsegel, Wurzeln als Ramme), u_cog Blattkahn (eingerolltes Blatt auf zwei schwimmenden Stämmen),
# u_troop Baumschiff (hohler Riesenstamm, aus dem noch ein lebender Mast mit Goldkrone wächst). Teile mast, oarL, oarR.
from volk_waldgeister import *
from schiffe import *                                                   # nach den Trachten: mast_, bug und dais heißen dort anders gemeint
import waldgeister as P
from volk_waldgeister import RI, RI2, RI3, KERN, BIR, MO, MO2, LB, LB2, LB3, FARN, HERBST, KAST, DORN, GLIM, ast, blatt, bluete, geweih, scheibenschild, blattschild, schlauch, stange, rohr, perle
from waldgeister import P2, STA, STA2, GOLDL, SILB, haengelampe, disc_y, krone, lampe, pilze, scheibe, hutdach, knospe, rng, fenster, hecke, zacken
from schiffe_polen import riemen22
def borke_(k0=None, unten=RI2): return lambda j, i: ((T, 't') if j == 0 else (mix(STA, STA2, (.1, .8)[(i + j) % 2]) if j < 3 else mix(unten, STA2, (i * .37) % 1 * .6), 'v'))      # Rinde statt Planken, oben Farbband
def blattsegel(k, y0, H, w, z=.06, B=.28, c=T, rippe=LB3, ry=0.):
    """Segel aus einem Riesenblatt: gelappter Rand, Mittelrippe, Seitenadern auf beiden Seiten"""
    R = [(0, .16), (.1, .62), (.26, 1.0), (.36, .84), (.52, .98), (.64, .72), (.8, .6), (.9, .3), (1, 0)]
    with k.at((0, y0, z), ry):
        f = lambda t, u, o=0.: (u * w, H * t, B * math.sin(PI * min(1, t * .95 + .05)) * (1 - .55 * u * u) + o); W = [[f(t, r * q) for q in (-1, -.5, 0, .5, 1)] for t, r in R]
        two(k, [p for a in W for p in a], [(j * 5 + i, j * 5 + i + 1, j * 5 + i + 6, j * 5 + i + 5) for j in range(len(R) - 1) for i in range(4)], c, mt(c)); L = lambda a, b, d, e: k.add([(a[0] - d, a[1] - d, a[2] + e * .014), (a[0] + d, a[1] + d, a[2] + e * .014), (b[0], b[1], b[2] + e * .014)], [(0, 1, 2), (2, 1, 0)], rippe, jit=0)
        for e in (1, -1):
            k.add([(p[0] + s * .03 * (1 - t), p[1], p[2] + e * .014) for t in (0, .26, .52, .8, 1) for s in (-1, 1) for p in [f(t, 0)]], [q for j in range(4) for q in ((2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2)[::e],)], rippe, jit=0)
            [k.add([(p[0], p[1] + d, p[2] + e * .014) for p, d in ((f(t, 0), -.03), (f(t + .07, s * r * .5), -.018), (f(t + .13, s * r), 0), (f(t + .07, s * r * .5), .018), (f(t, 0), .03))], [(0, 1, 2, 3, 4)[::e * s]], rippe, jit=0) for t, r in ((.13, .78), (.39, .74), (.62, .5)) for s in (1, -1)]
def astmast(k, H, r=.075, x=0., z=0., c=STA2, krone_=0.):
    """Lebender Mast: krummer Stamm mit Blättern an der Spitze, wahlweise Goldkrone"""
    schlauch(k, [c, tint(c, 1.12), c], [(x, 0, z), (x + .04, H * .35, z - .02), (x - .03, H * .7, z), (x, H, z)], [r, r * .85, r * .7, r * .5], 7); krone_ and krone(k, (x, H - .05, z), krone_, (GOLDL, LB3), 5, 1); krone_ or [blatt(k, (LB2, LB3)[i % 2], (x, H - .05, z), P2(a, 1, .7), .3, .09) for i, a in enumerate((.3, 1.6, 2.9, 4.2, 5.4))]
def ranken(k, h, Y, c=RI2, r=.05, n=8, u0=-.86, u1=.84, w=.05, ph=0.):
    """Wurzelstränge, die sich um die Bordwand ziehen"""
    for s in (1, -1): schlauch(k, c, [h.q(u0 + (u1 - u0) * i / n, Y + w * math.sin(i * 1.9 + ph), .012, s) for i in range(n + 1)], [r * (.5 + .5 * math.sin(PI * (i + .6) / (n + 1.2))) for i in range(n + 1)], 5)
def ranken_an(k, h, U, y0, y1, c=LB): [blatt(k, (T, LB2)[i % 2], h.q(u, y0, .03, s), (0, -1, .15), y0 - y1, .07, (s, 0, 0)) for s in (1, -1) for i, u in enumerate(U)]
def u_war_v46(k):                                                       # Wurzelschiff: gewachsener Rumpf, Wurzeln als Ramme, Hirschkopfast am Bug
    L = 4.3; h = rumpf(k, L, .55, .5, .24, .42, -.36, (.3, .24), borke_(), deck=.25, n=14, e=2.7, strips=4, rail=RI2, ends=(RI2, RI2), full=.46, pb=2.8); dais(k, h, (.42, .62, .84), .41, .25, (KERN, RI3), STA2); dais(k, h, (-.97, -.8, -.5), .5, .25, (KERN, RI3), STA2); ranken(k, h, .16); ranken(k, h, .0, STA2, .045, ph=1.5); y, z = bug(h)[1:]
    for s in (1, -1): schlauch(k, [RI2, RI2, RI3], [(s * .2, .28, z - .75), (s * .17, .08, z - .3), (s * .1, -.02, z + .12), (s * .015, .02, z + .52)], [.075, .1, .08, 0], 6)      # Ramme aus drei Wurzeln
    schlauch(k, [RI2, RI, RI3], [(0, .34, z - .5), (0, .18, z - .08), (0, .1, z + .3), (0, .06, z + .74)], [.07, .11, .09, 0], 6); [rohr(k, DORN, (0, .24, z + d), .035, .16, 4, 0, (.5, 0, 0)) for d in (-.02, .2)]
    schlauch(k, [STA2, STA, STA], [(0, y - .25, z - .25), (0, y + .1, z - .03), (0, y + .38, z - .06), (0, y + .52, z + .1)], [.09, .085, .07, .06], 6); k.ball(STA, (0, y + .54, z + .16), (.085, .08, .13), 1, .04); [k.ball(GLIM, (s * .07, y + .57, z + .2), (.02, .024, .02), 0, 0, (0, 0, 0), m='g') for s in (1, -1)]; geweih(k, y + .58, z + .08, .03, 1.15, RI3, LB2, 3, T); zacken(k, T, .075, y + .44, .17, y + .22, .07, 7, 1., 0, None, True) if 0 else [blatt(k, T, (0, y + .4 - i * .12, z - .04 - i * .02), (s * .9, -.5, -.3), .26, .08) for i in range(3) for s in (1, -1)]
    for s in (1, -1):
        for i, zz in enumerate((-.78, -.36, .06, .48)):
            with k.at((s * (h.x(zz / L * 2, .46) + .035), .47, zz), s * PI / 2, 1, -.12): (blattschild if i % 2 else scheibenschild)(k, (0, 0, 0), 0, *((.1, .14) if i % 2 else (.12,)))
    [rohr(k, DORN, tuple(h.q(u, .56, 0., s)), .03, .2, 4, 0, (0, 0, -s * .9)) for s in (1, -1) for u in (-.28, -.07, .12, .3)]
    with k.at((0, .5, -1.98)): [schlauch(k, STA2, [(s * .26, -.05, 0), (s * .3, .45, -.05), (s * .1, .82, -.02)], [.06, .05, .045], 5) for s in (1, -1)]; hutdach(k, .46, .76, .32, T, 11)
    k.ball(GLIM, (0, 1.14, -1.98), .07, 1, m='g'); [(schlauch(k, LB, [(s * .4, .5, -1.0), (s * .46, .95, -1.02), (s * .62, 1.0, -1.0)], [.025, .02, .014], 4), haengelampe(k, (s * .62, .99, -1.0), .8, T)) for s in (1, -1)]; [k.ball(0x8fae3c, (x, .33, zz), .085, 1, .03) for x, zz in ((-.2, -.55), (-.05, -.62), (-.12, -.45))]; pilze(k, (.3, .25, -.6), .8, HERBST); riemen22(k, h, L, .3, 7, -1.05, .27, .62, -.38)
    def m(k):
        astmast(k, 2.75, .08, 0, .25); schlauch(k, STA2, [(-.62, 2.12, .3), (0, 2.02, .29), (.62, 2.12, .3)], [.022, .042, .022], 5); blattsegel(k, .74, 1.62, .98, .36, .3); [blatt(k, LB2, (s * .6, 2.12, .3), (s, .6, 0), .2, .07) for s in (1, -1)]
        astmast(k, 1.75, .05, 0, -.95); blattsegel(k, .62, .98, .52, -.88, .16, GOLDL, LB); [ropeline(k, [(0, 2.6, .25), (q * .42, .12, -.25)], .009, LB) if 0 else stange(k, LB, (0, 2.55, .25), (q * .44, .14, -.3), .01, 3) for q in (1, -1)]
    mast_(k, m, .31, .05)
def u_cog_v46(k):                                                       # Blattkahn: eingerolltes Blatt auf zwei schwimmenden Stämmen
    L, D = 3.96, .32; h = rumpf(k, L, .78, .52, .4, .4, -.2, (.3, .3), lambda j, i: ((T, 't') if j == 0 else (mix(LB, LB2, (.15, .75)[i // 2 % 2]), 'v')), deck=D, n=16, e=2.2, strips=4, rail=LB3, ends=(LB2, LB2), full=.6, pb=2.4)
    for q in (1, -1): y, z = bug(h, q)[1:]; schlauch(k, [LB2, LB2, LB3, LB3], [(0, y - .16, z - q * .12), (0, y + .12, z + q * .1), (0, y + .34, z + q * .02), (0, y + .34, z - q * .18), (0, y + .2, z - q * .2)], [.075, .07, .055, .04, .02], 6, ende=True)
    for s in (1, -1): [k.add([h.q(u, .44, .018, s), h.q(u + .03, .44, .018, s), h.q(u - .07, .0, .018, s)], [(0, 1, 2), (2, 1, 0)], LB3, jit=0) for u in (-.6, -.36, -.12, .14, .38, .62)]
    for s in (1, -1):                                                   # Tragstämme mit Schnittflächen und Moos
        schlauch(k, [STA, STA2, STA], [(s * .74, -.05, -1.92), (s * .88, -.07, -.6), (s * .88, -.07, .6), (s * .72, -.05, 1.95)], [.17, .19, .19, .17], 8, anfang=True, ende=True); [k.blob(MO, (s * .92, .11, zz), (.09, .035, .2), 0, .1) for zz in (-1.0, .75)]; [rohr(k, T, (s * .835, -.065, zz - .05), .21, .1, 8, 1., (PI / 2, 0, 0), m='t') for zz in (-1.15, 1.2)]; [schlauch(k, RI2, [(s * (h.x(zz / L * 2, .3) - .06), .3, zz), (s * .9, .3, zz), (s * .96, .0, zz)], [.035, .045, .05], 5) for zz in (-1.4, -.5, 1.35)]
    with k.at((0, D, -1.12)): [schlauch(k, STA2, [(s * .4, 0, zz), (s * .42, .42, zz), (s * .2, .7, zz)], [.045, .04, .035], 5) for s in (1, -1) for zz in (-.25, .25)]; hutdach(k, .62, .64, .4, T, 12)
    [P.korb46(k, (x, D, z), c, s) for x, z, c, s in ((.42, -.3, HERBST, .95), (.45, .22, 0x7a4a9a, .85), (-.45, -.32, KAST, .95))]; [stange(k, (RI, STA, RI3)[i], (-.5 + i * .09, D + .07, -.1), (-.5 + i * .09, D + .07, .65), .05, 6, anfang=True, ende=True) for i in range(3)]; P.schoessling46(k, (.3, D, .75), .9); P.schoessling46(k, (.0, D, .95), .8); riemen22(k, h, L, D + .12, 3, -.2, .5, .72, -D * .8)
    schlauch(k, LB, [(.0, .55, -1.72), (.0, 1.3, -1.8), (0, 1.38, -1.98)], [.03, .022, .014], 4); haengelampe(k, (0, 1.37, -1.99), .9, GOLDL)
    def m(k): astmast(k, 2.35, .07, 0, .1); schlauch(k, STA2, [(-.6, 1.78, .16), (0, 1.7, .15), (.6, 1.78, .16)], [.02, .038, .02], 5); blattsegel(k, .5, 1.5, .95, .22, .28); [stange(k, LB, (0, 2.2, .1), (q * .66, .16, -.45), .01, 3) for q in (1, -1)]
    mast_(k, m, D, .1)
def u_troop_v46(k):                                                     # Baumschiff: ausgehöhlter Riesenstamm mit lebender Goldkrone
    L, D = 5.5, .5; h = rumpf(k, L, 1.0, .72, .3, .4, -.34, (.3, .26), borke_(), deck=D, n=20, e=2.4, strips=5, rail=KERN, ends=(RI2, RI2), full=.66, pb=2.8); ranken(k, h, .36, RI2, .075); ranken(k, h, .12, STA2, .07, ph=1.7); y, z = bug(h)[1:]
    for s in (1, -1): schlauch(k, [RI2, STA2, STA2], [(s * .3, .5, z - .6), (s * .2, .75, z - .1), (s * .12, 1.15, z + .12), (s * .3, 1.42, z + .0)], [.09, .1, .08, .03], 6)
    bluete(k, (0, 1.0, z + .16), .34, T, GLIM, 7, .4, (0, .35, 1)); [blatt(k, LB2, (0, .92, z + .1), d, .42, .12, (0, .3, 1)) for d in ((-1, -.3, .3), (1, -.3, .3), (0, -1, .3))]
    with k.at((0, D, -1.98)): P.stamm(k, .5, .85, w=0, fuss=1.12); P.tuer(k, .6, .34, .56, RI3, tief=.2); [fenster(k, a, .5, .48, .1) for a in (1.5, -1.5, PI)]; hutdach(k, .86, .82, .55, T, 12)
    [P.scheibe(k, (x, D, zz), .15, .16, 7) for x, zz in ((-.55, -1.0), (.55, -1.0), (-.6, -.45), (.6, -.45), (-.6, .5), (.6, .5), (-.5, 1.05), (.5, 1.05))]; [(schlauch(k, LB, [(s * .7, D, zz), (s * .8, D + .62, zz), (s * 1.0, D + .66, zz)], [.03, .024, .016], 4), haengelampe(k, (s * 1.0, D + .65, zz), .95, (T, GOLDL)[i])) for s in (1, -1) for i, zz in enumerate((-1.35, 1.35))]
    for s in (1, -1):
        for i, zz in enumerate((-.95, -.4, .15, .7)):
            with k.at((s * (h.x(zz / L * 2, .66) + .035), .67, zz), s * PI / 2, 1, -.12): scheibenschild(k, (0, 0, 0), 0, .14) if i % 2 else blattschild(k, (0, 0, 0), 0, .12, .17)
    riemen22(k, h, L, D + .1, 6, -1.1, .4, .7, -.42)
    def m(k): astmast(k, 3.0, .12, 0, .1, STA, .74); [ast(k, [(0, 2.45, .1), (s * .3, 2.68, .1), (s * .46, 2.95, .1)], [.07, .05, .03], STA2, 5) for s in (1, -1)]; schlauch(k, STA2, [(-.8, 2.12, .2), (0, 2.02, .22), (.8, 2.12, .2)], [.025, .05, .025], 5); blattsegel(k, .72, 1.62, 1.22, .3, .36); astmast(k, 1.9, .06, 0, 1.45); blattsegel(k, .82, .98, .58, 1.52, .18, GOLDL, LB); [stange(k, LB, (0, 2.3, .1), (q * .85, .2, -.55), .012, 3) for q in (1, -1)]
    mast_(k, m, D, .1)
ALL = {'u_war_v46': lift(u_war_v46), 'u_cog_v46': lift(u_cog_v46), 'u_troop_v46': lift(u_troop_v46)}
