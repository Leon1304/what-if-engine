# Schiffe von Volk 49 Terrakotta-Heer (Qin), Gruppe m49, aus dem Baukasten schiffe.py: Tonkrieger-Dschunke (u_war_v49) mit Lattensegeln, bronzenem Drachenkopf, Schießturm und Tonkriegern an der Reling ·
# Quecksilberkahn (u_cog_v49) mit bronzenen Wannen voll Quecksilber für die Flüsse im Kaisergrab · Große Kaiserbarke (u_troop_v49) mit Ziegeldachpavillon, Schirm und Bannern. y = 0 ist die Wasserlinie.
# Besatzung der Dschunke (js/voelker_w2a.js HULL): Bug .41 bei z 1.3, Deck .25 bei x ±.2, z −.3, Heck .62 bei z −1.5; Rumpf 1,12-mal so breit wie üblich.
from schiffe import *
from schiffe_polen import riemen22
import terrakotta as P
HZ, HZ2, SEGEL, QS = 0x6b4632, 0x4b3227, 0xe3d6b4, 0xc9d3da
def kb(k, c, p, d, r=(0, 0, 0)): k.box(c, p, d, r, b=0, m=mt(c))
def planken(top, unten=(HZ, HZ2)): return lambda j, i: top(i) if j == 0 else ((P.ROTS2, 'v') if j == 1 else (mix(*unten, (j * .45 + i * .09) % 1), 'v'))
def drache(k, y, z, s=1.):
    """Bronzener Drachenkopf auf geschwungenem Hals: Schnauze, Hörner, Mähne, Bart"""
    with k.at((0, y, z), 0, s):
        k.tube(P.BRZ, [(0, -.16, -.16), (0, .06, .02), (0, .26, 0), (0, .4, .06), (0, .46, .14)], [.1, .09, .075, .07, .07], 6)
        kb(k, P.BRZ, (0, .42, .18), (.17, .13, .18)); kb(k, P.BRZ, (0, .46, .33), (.12, .07, .18), (.12, 0, 0)); kb(k, P.BRZ2, (0, .4, .3), (.1, .035, .17), (.3, 0, 0)); kb(k, P.ROTS, (0, .435, .33), (.07, .02, .13), (.2, 0, 0)); k.ball(P.BRZ, (0, .53, .4), .035, 0)
        for e in (1, -1): k.ball(0xf4ead2, (e * .075, .52, .24), .032, 0); k.ball(P.SCHW, (e * .09, .525, .262), .017, 0); k.tube(P.BRZ3, [(e * .05, .53, .14), (e * .09, .64, .04), (e * .15, .7, .0)], [.024, .018, .006], 4); k.rod(P.BRZ2, (e * .055, .48, .4), (e * .13, .44, .5), .008, 3); two(k, [(e * .08, .5, .12), (e * .2, .56, .02), (e * .16, .44, .0), (e * .18, .38, -.04), (e * .07, .38, .08)], [(0, 1, 2, 3, 4)], P.GSP)
        [two(k, [(0, .16 + i * .12, -.06 + i * .02), (0, .3 + i * .12, -.17 + i * .02), (0, .28 + i * .12, -.02 + i * .03)], [(0, 1, 2)], T, 't') for i in range(3)]
def krieger_(k, h, L, Z, y, s=.86, art=0):
    """Tonkrieger innen an der Reling, Blick nach außen"""
    for e in (1, -1):
        for i, z in enumerate(Z): P.krieger(k, (e * (h.x(z / L * 2, y + .1) - .15), y, z), e * PI / 2, s, 3, T if i % 2 == 0 else P.TON3, P.TON, False)
def schilde49(k, h, L, Z, y):
    """Tonschilde in Wolkenform außen an der Bordwand"""
    for e in (1, -1):
        for i, z in enumerate(Z):
            with k.at((e * (h.x(z / L * 2, y) + .035), y, z), e * PI / 2, 1, -.12):
                O = [(-.07, -.13), (.07, -.13), (.09, 0), (.05, .07), (.045, .13), (0, .16), (-.045, .13), (-.05, .07), (-.09, 0)]; c = T if i % 2 == 0 else P.TON2; k.add([(a, b, .02) for a, b in O], [tuple(range(9))], c, mt(c)); k.add([(a * 1.16, b * 1.12, 0) for a, b in O], [tuple(range(8, -1, -1))], P.TON4); k.add([(a * 1.16, b * 1.12, 0) for a, b in O] + [(a, b, .02) for a, b in O], [(j, (j + 1) % 9, 9 + (j + 1) % 9, 9 + j) for j in range(9)], P.BRZ); kb(k, P.BRZ, (0, -.1, .03), (.03, .2, .014))
def segel(k, z, H, w, n, y0, r=.05, ry=.5): dschunke(k, z, H, w, n, y0, (T, 't'), (SEGEL, 'v'), ry, .14, r)
def fahnen(k, p, s=1., r=1): P.banner49(k, p, 1.1 * s, .26 * s, .62 * s, PI / 2, r)
def u_war_v49(k):                                                       # Tonkrieger-Dschunke
    L = 4.3; h = rumpf(k, L, .56, .48, .2, .4, -.36, (.3, .24), planken(lambda i: (T, 't') if i % 3 else (P.BRZ, 'v')), deck=.25, n=14, e=2.7, strips=4, rail=P.BRZ3, ends=(P.ROTS, HZ2), full=.46, pb=2.8); dais(k, h, (.42, .62, .84), .41, .25, (CUT, WOOD2), HZ); dais(k, h, (-.97, -.8, -.5), .62, .25, (CUT, WOOD2), HZ); y, z = bug(h)[1:]; drache(k, y - .02, z - .06, .95); kb(k, DARK, (0, -.34, -2.2), (.05, .95, .24))
    # Schießturm mittschiffs: Holzbau mit Ziegeldach
    kb(k, HZ, (0, .24, -.86), (.5, .5, .42)); [k.rod(P.ROTS, (x, .24, zz), (x, .78, zz), .026, 5) for x in (-.27, .27) for zz in (-1.09, -.63)]; [kb(k, P.SCHW, (x, .42, -.645), (.1, .17, .012)) for x in (-.14, .14)]; [kb(k, P.SCHW, (e * .255, .42, -.86), (.012, .17, .2)) for e in (1, -1)]; kb(k, T, (0, .7, -.86), (.57, .06, .5)); P.qdach(k, (0, .76, -.86), .54, .46, .3, .13, gi=None, n=2, fs=.55, stirn=False)
    krieger_(k, h, L, [.12, .46], .25); [P.krieger(k, (e * .15, .62, -1.78), PI, .72, 3, T, P.TON, False) for e in (1, -1)]; schilde49(k, h, L, [-.95, -.6, -.25, .1, .45, .8], .42)
    with k.at((0, .25, .76), 0, .5): k.rod(P.BALK, (0, 0, 0), (0, .28, 0), .06, 5); kb(k, P.ROTS, (0, .28, .05), (.12, .1, .9)); k.tube(P.SCHW, [(-.42, .36, .2), (-.24, .37, .4), (.24, .37, .4), (.42, .36, .2)], .03, 5); [k.rod(ROPE, (e * .42, .36, .2), (0, .39, -.25), .012, 3) for e in (1, -1)]; k.rod(P.DIEL2, (0, .41, -.25), (0, .41, .62), .025, 4); k.cone(P.BRZ, (0, .41, .6), .05, .16, 4, (PI / 2, 0, 0))
    fahnen(k, (0, .62, -1.98), 1.15); riemen22(k, h, L, .34, 7, -1.0, .27, .62, -.4)
    def m(k): segel(k, .28, 2.75, 1.3, 7, .98); segel(k, 1.68, 1.95, .74, 5, .92, .036, .55); k.ball(P.BRZ, (0, 2.78, .28), .05, 0); pennon(k, (0, 2.72, .28), .5, .15, 'swallow')
    mast_(k, m, .31, .28)
def wanne(k, p, r=.24, hh=.24, s=1.):
    """Bronzewanne voll Quecksilber: Grünspanrand, Ringhenkel, spiegelnde Fläche"""
    with k.at(p, 0, s): P.lat(k, [(r * .7, 0), (r * .98, hh * .45), (r * .94, hh * .8), (r * 1.08, hh)], [P.BRZ2, P.BRZ, P.GSP], 9, cap=False); k.add([(math.sin(i / 9 * TAU) * r, hh * .86, math.cos(i / 9 * TAU) * r) for i in range(9)] + [(0, hh * .93, 0)], [(i, (i + 1) % 9, 9) for i in range(9)], QS); k.add([(math.sin(i / 9 * TAU) * r * a, hh * (1.0 if a > .99 else .86), math.cos(i / 9 * TAU) * r * a) for a in (1.08, .99) for i in range(9)], [(i, (i + 1) % 9, 9 + (i + 1) % 9, 9 + i) for i in range(9)], P.BRZ); k.add([(-r * .5, hh * .945, .02), (-r * .1, hh * .955, r * .4), (0, hh * .955, r * .3), (-r * .38, hh * .945, -.04)], [(0, 1, 2, 3)], 0xf6fafc, jit=0); [k.tube(P.BRZ3, [(e * r * 1.02, hh * .8, -.04), (e * r * 1.22, hh * .62, 0), (e * r * 1.02, hh * .8, .04)], .012, 3) for e in (1, -1)]
def u_cog_v49(k):                                                       # Quecksilberkahn: breiter, flacher Flusskahn, Ladung in Bronzewannen und Tonkrügen, Lattensegel
    L, D = 3.96, .32; h = rumpf(k, L, .7, .5, .2, .24, -.3, (.22, .2), planken(lambda i: (T, 't') if i % 4 < 2 else (P.TON2, 'v')), deck=D, n=16, e=3.2, strips=5, rail=P.BRZ3, ends=(HZ2, HZ2), full=.62, pb=2.6); stem(k, h, 1, HZ2, .07, .16); stem(k, h, -1, HZ2, .07, .1)
    kb(k, HZ, (0, D, -1.12), (.72, .42, .66)); [kb(k, P.SCHW, (e * .365, D + .14, -1.12), (.012, .18, .3)) for e in (1, -1)]; [k.rod(P.ROTS, (x, D, zz), (x, D + .4, zz), .024, 5) for x in (-.37, .37) for zz in (-1.46, -.78)]; kb(k, P.SCHW, (0, D, -.785), (.22, .34, .012)); kb(k, T, (0, D + .33, -1.12), (.78, .055, .72)); P.qdach(k, (0, D + .36, -1.12), .74, .68, .34, .13, gi=.5, n=2, fs=.6, stirn=False)
    wanne(k, (.29, D, -.32), .2, .23); wanne(k, (-.29, D, -.32), .2, .23); wanne(k, (0, D, .72), .27, .28); [P.krug49(k, (x, D, zz), .75) for x, zz in ((.42, .28), (-.42, .28), (.4, 1.1), (-.4, 1.1))]; kb(k, HZ2, (0, D, .1), (.22, .1, .22)); P.krieger(k, (0, D, 1.3), 0, .8, 1, T, P.TON, False)
    riemen22(k, h, L, D + .1, 3, -.2, .5, .62, -D * .8); kb(k, HZ2, (0, -.3, -L / 2 - .08), (.05, .9, .22)); fahnen(k, (0, D + .1, -1.72), 1.05)
    def m(k): segel(k, .1, 2.5, 1.45, 7, .86, .05, PI / 2 - .5); pennon(k, (0, 2.46, .1), .5, .15, 'swallow')
    mast_(k, m, D, .1)
def schirm49(k, p, h=.9, r=.38):
    with k.at(p): k.rod(P.BRZ, (0, 0, 0), (0, h, 0), .02, 5); P.lat(k, [(r, h - .09), (r, h - .04), (r * .55, h + .06), (0, h + .1)], [P.KNO, T, T], 10, cap=False); k.add([(math.sin(i / 10 * TAU) * r, h - .09, math.cos(i / 10 * TAU) * r) for i in range(10)], [tuple(range(10))[::-1]], P.ROTS2); k.ball(P.BRZ, (0, h + .12, 0), .035, 0)
def u_troop_v49(k):                                                     # Große Kaiserbarke: langes Truppenschiff, Pavillon am Heck, Schirm und Trommel am Bug, Tonwachen, drei Lattensegel
    L, D = 5.5, .5; h = rumpf(k, L, 1.02, .72, .28, .34, -.34, (.3, .26), planken(lambda i: (T, 't') if i % 4 else (P.BRZ, 'v')), deck=D, n=22, e=2.6, strips=5, rail=P.BRZ3, ends=(P.ROTS, HZ2), full=.62, pb=2.8); y, z = bug(h)[1:]; drache(k, y - .02, z - .08, 1.2)
    with k.at((0, D, -1.74), 0, .88): kb(k, P.LEHM3, (0, 0, 0), (1.04, .56, .7)); [k.rod(P.ROTS, (x, 0, zz), (x, .54, zz), .03, 5) for x in (-.54, -.18, .18, .54) for zz in (-.36, .36)]; kb(k, P.SCHW, (0, 0, .352), (.26, .44, .012)); [(k.box(GLOW, (x, .16, .353), (.2, .24, .012), b=0, m='g'), [kb(k, P.ROTS, (x + a, .16, .362), (.016, .24, .01)) for a in (-.06, 0, .06)]) for x in (-.36, .36)]; [kb(k, P.SCHW, (e * .522, .16, 0), (.012, .24, .34)) for e in (1, -1)]; [kb(k, P.SCHW, (x, .16, -.352), (.2, .22, .012)) for x in (-.36, 0, .36)]; kb(k, T, (0, .49, 0), (1.12, .06, .78)); P.qdach(k, (0, .55, 0), 1.08, .74, .5, .17, gi=.5, n=2, fs=.75)
    schilde49(k, h, L, [-1.3, -.85, -.4, .05, .5, .95, 1.4], .72); [P.krieger(k, (e * .62, D, 1.62), 0, 1., 3, T, P.TON, False) for e in (1, -1)]; [P.krieger(k, (e * .34, D, -1.32), 0, .9, 3, T, P.TON, False) for e in (1, -1)]; schirm49(k, (0, D, 2.0), .95, .36); P.trommel49(k, (0, D, 1.6), .5, 0)
    [kb(k, HZ2, (0, D, zz), (1.35, .035, .1)) for zz in (-1.0, -.5, .5, 1.0)]; kb(k, HZ2, (0, D, .1), (.26, .12, .26)); riemen22(k, h, L, D + .1, 6, -1.1, .4, .7, -.42); kb(k, HZ2, (0, -.35, -L / 2 - .12), (.07, 1.2, .26)); [fahnen(k, (e * .3, D, -2.33), 1.3) for e in (1, -1)]
    def m(k): segel(k, .1, 3.15, 1.8, 8, 1.25, .055, .6); segel(k, 1.35, 2.3, .95, 5, 1.2, .04, .6); segel(k, -1.2, 2.45, .95, 5, 1.3, .04, .55); k.ball(P.BRZ, (0, 3.18, .1), .06, 0); pennon(k, (0, 3.1, .1), .62, .18, 'swallow')
    mast_(k, m, D, .1)
ALL = {'u_war_v49': lift(u_war_v49), 'u_cog_v49': lift(u_cog_v49), 'u_troop_v49': lift(u_troop_v49)}
