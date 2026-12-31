# Schiffe für Volk 30 Spanier (Gruppe m30): Schatzgaleone (Kriegsschiff) mit hohem Achterkastell und drei Rahmasten, Karavelle mit Lateinersegeln (Handelsschiff), Nao mit Fockkastell (Truppenschiff).
from schiffe import *
from schiffe_polen import stueckpforten, riemen22, laterne22
from spanier import bk, BUR, CREME, KOB
EI30, EI31, EI32, OCK = 0x7a4b2a, 0x5a3520, 0xa06a3c, 0xd9a03e
def mt(c): return 't' if c == T else 'v'
def segel30(k, z, H, w1, w2, y1, y2, B, kreuz=True, r=.042):
    """Helles Rahsegel mit Farbstreifen an beiden Seiten und rotem Astkreuz"""
    f = rah(k, z, H, w1, w2, y1, y2, B, None, False, r, True, GOLD)
    P = lambda u, v, d=.03: (lambda q: (q[0], q[1], q[2] + d))(f(u * 5, v * 4))
    for a, b in ((.18, .82),): V = [P(a + (b - a) * i / 4, .06 + .88 * j / 4, .024) for j in range(5) for i in range(5)]; two(k, V, [(j * 5 + i, j * 5 + i + 1, j * 5 + i + 6, j * 5 + i + 5) for j in range(4) for i in range(4)], CREME)
    if kreuz:
        for s in (1, -1):
            for i in range(4):
                t0, t1 = -1 + i * .5, -.5 + i * .5; g = lambda t, o: P(.5 + s * t * .24 + o * .032, .5 + t * .34 - s * o * .045, .04); two(k, [g(t0, -1), g(t0, 1), g(t1, 1), g(t1, -1)], [(0, 1, 2, 3)], BUR)
            for t in (-.55, .55):
                for o in (1, -1): e = 1 if t > 0 else -1; g = lambda t, o: P(.5 + s * t * .24 + o * .032, .5 + t * .34 - s * o * .045, .042); two(k, [g(t - .1, o), g(t + .1, o), g(t + e * .16, o * 2.7)], [(0, 1, 2)], BUR)
    return f
def kastell(k, y, z, w, l, h, farbe=EI30, fenster=0):
    """Aufbau mit Geländer in Spielerfarbe und Goldleisten"""
    k.box(farbe, (0, y, z), (w, h, l), b=.02); k.box(CUT, (0, y + h, z), (w + .06, .025, l + .06), b=0); [k.box(c, (0, y + h * q, z), (w + .03, .028, l + .03), b=0, m=mt(c)) for q, c in ((.18, GOLD), (.86, GOLD))]
    for q in (1, -1): k.box(T, (q * (w / 2 + .012), y + h + .02, z), (.03, .13, l + .05), b=0, m='t'); k.box(GOLD, (q * (w / 2 + .012), y + h + .15, z), (.045, .02, l + .07), b=0)
    for s in (1, -1): [(k.box(GOLD, (s * (w / 2 + .004), y + h * .36, z - l / 2 + l * (i + .5) / fenster), (.02, .16, .13), b=0), k.box(0xffd98a, (s * (w / 2 + .01), y + h * .36 + .018, z - l / 2 + l * (i + .5) / fenster), (.02, .124, .092), b=0, m='g')) for i in range(fenster)]
def u_war_v30(k):                                                       # Schatzgaleone: zweistufiges Achterkastell mit vergoldetem Spiegel, Fockkastell, Stückpforten, Goldkisten an Deck
    h = rumpf(k, 4.1, .6, .54, .16, .28, -.38, (.3, .12), streif_(EI30, EI31, lambda i: (T, 't') if i % 3 else (OCK, 'v')), rail=GOLD, ends=(EI31, EI31), e=3.2, full=.46); decks(k, h); stem(k, h, 1, EI31, .05, .06); k.box(EI31, (0, -.32, -1.98), (.05, .8, .2), b=0)
    kastell(k, .38, 1.4, .64, .5, .2, EI32); kastell(k, .36, -1.45, .96, .86, .48, EI30, 3)
    k.box(EI32, (0, .86, -1.7), (.8, .24, .42), b=.01); k.box(CUT, (0, 1.1, -1.7), (.85, .024, .46), b=0); [k.box(T, (q * .42, 1.11, -1.7), (.03, .12, .46), b=0, m='t') for q in (1, -1)]; [k.box(GOLD, (q * .42, 1.23, -1.7), (.045, .02, .48), b=0) for q in (1, -1)]                 # zweites Deck
    two(k, [(-.5, .5, -1.905), (.5, .5, -1.905), (.47, 1.1, -1.945), (.3, 1.32, -1.955), (0, 1.42, -1.96), (-.3, 1.32, -1.955), (-.47, 1.1, -1.945)], [(0, 1, 2, 3, 4, 5, 6)], T, 't'); k.tube(GOLD, [(-.5, .5, -1.92), (-.47, 1.1, -1.955), (-.3, 1.32, -1.965), (0, 1.42, -1.97), (.3, 1.32, -1.965), (.47, 1.1, -1.955), (.5, .5, -1.92)], .024, 4)
    [(k.box(GOLD, (x, .57, -1.93), (.17, .2, .03), b=0), k.box(0xffd98a, (x, .59, -1.945), (.13, .16, .025), b=0, m='g')) for x in (-.3, 0, .3)]; k.add([(-.17, .92, -1.985), (.17, .92, -1.985), (.17, 1.22, -1.99), (-.17, 1.22, -1.99)], [(0, 1, 2, 3), (3, 2, 1, 0)], CREME); [k.beam(BUR, (-.13 * s, .95, -1.995), (.13 * s, 1.19, -2.0), .035, .012, 0) for s in (1, -1)]; laterne22(k, (0, 1.46, -1.98))
    stueckpforten(k, h, (-.76, -.34, .1, .54)); k.rod(EI31, (0, .56, 1.62), (0, 1.04, 2.52), .034, 6, .6); k.ball(GOLD, bug(h, 1, .03, .05), .065, 0); two(k, [(-.25, .88, 2.25), (.25, .88, 2.25), (.22, .58, 2.35), (-.22, .58, 2.35)], [(0, 1, 2, 3)], CREME); k.rod(WOOD2, (-.28, .89, 2.25), (.28, .89, 2.25), .016, 4)
    [(k.box(EI31, (x, .25, z), (.24, .13, .17), b=0), k.box(OCK, (x, .25, z), (.04, .135, .178), b=0), k.ball(c, (x, .39, z), (.1, .035, .065), 0, .1)) for x, z, c in ((.3, .8, GOLD), (-.3, .85, 0xe8ecf0), (-.32, -.72, GOLD))]; riemen22(k, h, 4.1, .2, 5, -.72, .36, .55, -.3)
    def m(k):
        segel30(k, 0, 2.5, 1.46, 1.34, 1.56, .6, .32); sheet_(k, .86, 1.1, 2.22, 1.7, .05, .2, 4, 3, CREME, 'v', arch=.06); yard_(k, .86, 2.24, .05); lat(k, [(.07, 0), (.12, .03), (.13, .13)], EI31, 8, (0, 1.58, 0), cap=EI30)
        segel30(k, .98, 2.0, 1.02, .94, 1.46, .8, .24, False); lateiner(k, -1.12, 1.95, 1.3, .2, .8, (CREME, T), 'v', 1.0, None, .034, seg=4)
    mast_(k, m, .31, .05)
def karavelle(truppe):
    """Karavelle mit drei Lateinersegeln; truppe = größere Nao mit Rahsegel, Kastellen, Bänken und Schilden"""
    def g(k):
        L, W, D = (5.6, 1.02, .5) if truppe else (4.0, .76, .32); q = 1.25 if truppe else 1.
        h = rumpf(k, L, W, D + .24, .34, .3, -.32, (.5, .2), lambda j, i: ((T, 't') if i % 3 else (OCK, 'v')) if j == 0 else (mix(EI30, EI32, (j * .45 + i * .13) % 1), 'v'), deck=D, n=14, e=2.8, rail=EI31, ends=(EI31, EI31), full=.7, pb=3); stem(k, h, 1, EI31, .05, .08)
        [k.rod(EI31, (s * (h.x(u, -.05) + .015), -.12, u * L / 2), (s * (h.x(u, D + .18) + .02), D + .18, u * L / 2), .02, 4) for s in (1, -1) for u in (-.55, -.3, -.05, .2, .45)]
        w, l, zb = (1.12, .8, -2.0) if truppe else (.8, .6, -1.4); kastell(k, D, zb, w, l, .42 if truppe else .32, EI32, 2 if truppe else 1); k.box(DARK, (0, D, zb + l / 2 + .008), (.22, .3, .015), b=0); laterne22(k, (0, D + (.5 if truppe else .4), zb - l / 2))
        [k.ball(GOLD, (0, D + .3 * q, L / 2 + .16), .055 * q, 0)]; k.box(EI31, (0, -.24, -L / 2 - .1), (.04, D + .3, .2), b=0)
        if truppe:
            kastell(k, D, 2.02, .74, .5, .2, EI32); [k.box(CUT, (0, D + .1, z), (W * 1.3, .04, .16), b=0) for z in (-.65, -.15, .35, .85)]; schilde(k, h, [-.55 + i * .45 for i in range(5)], .16, (T, CREME), GOLD, 1, D + .16); [k.rod(WOOD2, (.8, D, -.3 + i * .09), (.87, D + .95, -.34 + i * .09), .012, 4) for i in range(3)]
        else:
            for i, (x, y, z) in enumerate(((.5, 0, -.55), (.5, 0, -.2), (-.5, 0, -.5), (-.2, 0, 1.2), (.14, 0, 1.25))): k.blob((0xd2b98a, 0xc4a878, 0xdcc698)[i % 3], (x, D + .1, z), (.12, .1, .13), 0, .07)
            cask(k, (.5, D, .3), .7); cask(k, (-.5, D, .1), .7); cask(k, (-.52, D, .4), .65); k.box(EI31, (-.08, D, .92), (.26, .15, .18), b=0); k.ball(GOLD, (-.08, D + .16, .92), (.1, .04, .07), 0, .1)
        riemen22(k, h, L, D + .1, 4 if truppe else 3, .15 if truppe else -.1, .52, .62, -D * .75); k.box(EI31, (0, D, .1), (.2, .1, .2), b=0)
        def m(k):
            if truppe: segel30(k, 0, 2.6, 1.75, 1.62, 2.15, 1.0, .36); lateiner(k, -1.45, 2.1, 1.7, .22, .8, (CREME, T), 'v', 1.15, None, .038, seg=4)
            else: lateiner(k, .1, 2.0, 2.0, .3, .72, (CREME, T), 'v', .75, None, .042); lateiner(k, -.95, 1.6, 1.25, .2, .75, (T, CREME), 't', .85, None, .034, seg=4)
        mast_(k, m, D, .1)
    return g
ALL = {'u_war_v30': lift(u_war_v30), 'u_cog_v30': lift(karavelle(False)), 'u_troop_v30': lift(karavelle(True))}
