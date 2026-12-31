# Schiffe von Volk 55 Äthiopier (Gruppe m55) aus dem Baukasten schiffe.py: Dau von Adulis (u_war_v55): genähte Planken (Kokosgarn kreuzweise über den Nähten), scharfer hoher Bug, ein großes Schrägsegel, runde Fellschilde an der Reling;
# dazu der Schilfkahn vom Tanasee (u_cog_v55) und die Große Tankwa (u_troop_v55), beide aus gebundenen Papyrusbündeln mit hochgezogenen Enden. Besatzung (js/ships.js HULL): Bug .41 bei z 1.3, Mitte .25, Heck .62 bei z −1.5.
from schiffe import *
from schiffe_polen import riemen22
import aethiopier as P
import volk_aethiopier as VO
TE, TE2, TED, WS, NAHT, RO = 0x9a6038, 0x7c4a2a, 0x46291a, 0xf7f0e0, 0xe0c48a, 0xa8362a
SI, SI2, SI3, BAND = 0xd4b364, 0xb8954c, 0xe6cd8c, 0x6e5230
def naht(k, h, y, us, o=.024):
    """Genähte Planken: Kreuzstiche aus Kokosgarn an der Außenhaut"""
    for s in (1, -1):
        for u in us:
            for a, b in ((-1, 1), (1, -1)): A, B = h.q(u - .013, y + a * .032, o, s), h.q(u + .013, y + b * .032, o, s); k.beam(NAHT, A, B, .012, .012, 0)
def schildreihe(k, h, Z, y, r=.14):
    """Runde Fellschilde außen an der Reling"""
    for s in (1, -1):
        for i, z in enumerate(Z):
            with k.at((s * (h.x(z / h.L, y - .06) + .05), y, z), s * PI / 2, 1, -.08): lat(k, [(r * 1.07, -.02), (r, .008), (r * .55, .05), (0, .085)], [GOLD, (T, WS)[i % 2], VO.FELL if i % 2 == 0 else T], 9, rx=PI / 2, cap=False, m=None); k.ball(GOLD, (0, 0, .08), .024, 0); k.add([(math.sin(j / 9 * TAU) * r * 1.07, math.cos(j / 9 * TAU) * r * 1.07, -.02) for j in range(9)], [tuple(range(9))], TED)
def ruder55(k, h, y): z = h.z(-1, y); k.box(TED, (0, -.32, z + .16), (.045, .62, .24), b=0); k.rod(TED, (0, .22, z + .12), (0, y + .14, z - .03), .03, 5); k.rod(P.HO, (0, y + .15, z - .02), (0, y + .2, z + .42), .02, 4)
def u_war_v55(k):
    L = 4.3; h = Hull(L, lambda u: .55 * (1 - .97 * max(0, u) ** 2.5) * (1 - .42 * max(0, -u) ** 4), lambda u: .44 + .42 * max(0, u) ** 2.6 + .34 * max(0, -u) ** 2.2, lambda u: -.34 + .4 * max(0, u) ** 2.2 + .22 * max(0, -u) ** 3, .5, (.62, .24))
    shell(k, h, lambda j, i: (T, 't') if j == 0 else (WS, 'v') if j == 1 else (mix(TE, TE2, (j * .45 + i * .11) % 1), 'v'), 14, 5, .25, .05, .022, strips=5, rail=TED, rh=.026, ends=(TED, TE2)); stem(k, h, 1, TED, .05, .3, curl=.24); y, z = bug(h)[1:]; k.ball(GOLD, (0, y + .31, z + .45), .055, 0); k.cyl(T, (0, y + .12, z + .17), .055, .12, 6, 1, (.9, 0, 0), m='t')
    dais(k, h, (.42, .62, .84), .41, .25, (CUT, TE)); dais(k, h, (-.98, -.82, -.58), .62, .25, (CUT, TE), TE2, n=4); naht(k, h, .05, [-.74 + i * .115 for i in range(13)]); naht(k, h, .17, [-.68 + i * .115 for i in range(12)])
    schildreihe(k, h, [-1.05, -.7, -.35, 0., .35, .7], .5, .135); ruder55(k, h, .78); riemen22(k, h, L, .3, 6, -.85, .34, .62, -.36)
    z0 = h.z(-.9, .62); w = h.x(-.9, .62) - .05; [k.rod(P.HO2, (q * w, .6, z0 + e * .15), (q * w, 1.0, z0 + e * .15), .018, 4) for q in (1, -1) for e in (1, -1)]; k.rod(P.HO, (-w, .99, z0 - .15), (w, .99, z0 - .15), .02, 4); two(k, [(-w, .98, z0 - .16), (w, .98, z0 - .16), (w, .78, z0 - .16), (-w, .78, z0 - .16)], [(0, 1, 2, 3)], T, 't')
    k.box(TED, (0, .25, 0), (.18, .08, .18), b=0); [P.krug(k, (x, .25, z), .75) for x, z in ((-.25, .32), (.26, -.62))]; k.box(P.HO2, (.24, .25, .34), (.2, .14, .16), b=0)
    def m(k): lateiner(k, .1, 2.95, 3.7, .48, .72, stripe=WS, y0=.62, r=.05, wood=P.HO); pennon(k, (0, 2.92, .1), .7, .2)
    mast_(k, m, .25, 0)
def schilf(k, L, W, D, top, bug_, heck, bb=9):
    """Rumpf aus Papyrusbündeln: gerundete Bündel längs, Bindungen quer, aufgebogene Enden"""
    h = Hull(L, lambda u: W * (1 - .9 * abs(u) ** 3.2), lambda u: top + bug_ * max(0, u) ** 3 + heck * max(0, -u) ** 3, lambda u: -.3 + .42 * abs(u) ** 2.6, .42, (.3, .2)); shell(k, h, lambda j, i: (mix((SI, SI2, SI3)[j % 3], SI2, (i * .31) % .5), 'v'), 14, 5, D, .09, .035, strips=6, rail=SI3, rh=.055, dc=(SI, SI2), ends=(SI2, SI2))
    for s in (1, -1):
        for i in range(bb):                                             # Bindungen
            u = -.78 + 1.56 * i / (bb - 1); a = h.top(u); b = h.keel(u); R = [h.q(u, a + (b - a) * t, .03, s) for t in (.0, .3, .65, .97)]; [k.beam(BAND, R[j], R[j + 1], .035, .035, 0) for j in range(3)]
        O = [h.q(u, h.top(u) - .1, .035, s) for u in (-.86, -.6, -.3, 0, .3, .6, .86)]; k.tube(T, O, [.03, .045, .05, .05, .05, .045, .03], 5, 't')      # Tuchwulst in Spielerfarbe
    for q, H, w in ((1, .5, .3), (-1, .3, .16)):                             # Bug und Heck: zusammengebundene Bündelspitzen
        y, z = bug(h, q)[1:]; [k.tube((SI, SI3, SI2)[i], [(x * 1.5, y - .22, z - q * .32), (x, y + .02, z + q * .02), (x * .8, y + H * .6, z + q * w * .7), (x * .5, y + H, z + q * w * .55)], [.08, .075, .055, .02], 5) for i, x in enumerate((-.06, .0, .06))]; [k.cyl(c, (0, y + H * t, z + q * w * v), .11 - .03 * t, .05, 7, m=mt(c)) for t, v, c in ((.2, .3, T), (.62, .68, RO))]
    return h
def matte(k, z, H, B, Hs, n=5):
    """Hohes Mattensegel aus Schilf mit Bahnen in Spielerfarbe an zwei Rahen"""
    k.rod(P.HO, (0, .1, z), (0, H, z), .05, 6, .75); yard_(k, B, H - .16, z + .06); yard_(k, B, H - .16 - Hs, z + .06)
    for i in range(n): a, b = B * (i / n - .5), B * ((i + 1) / n - .5); c = T if i % 2 == 0 else (SI3 if i == 1 else SI3); f = lambda x, t: (x, H - .18 - Hs * .97 * t, z + .08 + .2 * math.sin(PI * t) * (1 - (2 * x / B) ** 2 * .5)); [two(k, [f(a, t), f(b, t), f(b, t + .25), f(a, t + .25)], [(0, 1, 2, 3)], tint(c, .94) if (j % 2 and c != T) else c, mt(c)) for j, t in enumerate((0, .25, .5, .75))]
    [k.rod(ROPE, (0, H - .05, z), (q * .55, .55, z - .5), .009, 3) for q in (1, -1)]
def huette(k, z, y, b, d, H):
    """Rundes Mattendach auf Bügeln"""
    n = 6; G = lambda i: (math.cos(PI * i / n) * -b, y + H * .45 + math.sin(PI * i / n) * H * .55)
    for i in range(n): (a, p), (c, q) = G(i), G(i + 1); col = T if i in (1, 4) else (SI, SI3)[i % 2]; two(k, [(a, p, z - d), (c, q, z - d), (c, q, z + d), (a, p, z + d)], [(0, 1, 2, 3)], col, mt(col))
    [k.rod(P.HO2, (s * b, y - .02, z + e * d * .97), (s * b, y + H * .47, z + e * d * .97), .022, 4) for s in (1, -1) for e in (1, -1)]; [k.rod(BAND, (G(i)[0], G(i)[1], z + e * d), (G(i + 1)[0], G(i + 1)[1], z + e * d), .018, 4) for i in range(n) for e in (1, -1)]
def u_cog_v55(k):
    L, D = 3.7, .3; h = schilf(k, L, .72, D, .56, .3, .26); riemen22(k, h, L, D + .1, 3, -.1, .5, .6, -.24); huette(k, -1.05, D, .4, .36, .72)
    P.ladung(k, (-.42, D, .68), 4); P.ladung(k, (.2, D, .75), 1); [P.krug(k, (x, D, z), 1.) for x, z in ((.44, .0),)]; P.feldkorb(k, (-.42, D, .15), 1.15);  k.box(BAND, (0, D, .2), (.2, .08, .2), b=0)
    mast_(k, lambda k: (matte(k, .2, 2.0, 1.5, 1.1), pennon(k, (0, 1.98, .2), .5, .17)), D, .2)
def u_troop_v55(k):
    L, D = 5.1, .46; h = schilf(k, L, .98, D, .78, .42, .36, 11); riemen22(k, h, L, D + .16, 4, .05, .52, .62, -.32); huette(k, -1.45, D, .55, .55, .95); schildreihe(k, h, [-.6, -.15, .3, .75, 1.2], .86, .17)
    [k.rod(P.HO, (.66, D, -.55 + i * .1), (.72, D + 1.15, -.6 + i * .1), .012, 4) for i in range(4)]; [k.cone(STEEL, (.72, D + 1.15, -.6 + i * .1), .028, .16, 4) for i in range(4)]; P.ladung(k, (-.5, D, 1.35), 4); P.ladung(k, (.2, D, 1.45), 4); [P.krug(k, (x, D, z), 1.05) for x, z in ((-.62, -.45), (-.62, -.2))]; k.box(BAND, (0, D, .35), (.24, .1, .24), b=0)
    mast_(k, lambda k: (matte(k, .35, 2.75, 2.3, 1.6, 7), pennon(k, (0, 2.73, .35), .65, .22)), D, .35)
ALL = {'u_war_v55': lift(u_war_v55), 'u_cog_v55': lift(u_cog_v55), 'u_troop_v55': lift(u_troop_v55)}
