# Schiffe von Volk 66 Tibeter (Gruppe m66) aus dem Baukasten schiffe.py: Yakhautboot mit Schützen (u_war_v66), fast rechteckige Schale aus vier dunklen Yakhäuten über einem Gestell aus Weidenruten, Holzrahmen mit runden Schilden,
# Mast mit einfarbigen Tüchern; Holzfähre vom Tsangpo (u_cog_v66) und Große Pferdekopffähre (u_troop_v66): flache, kantige Kähne mit geschnitztem Pferdekopf am Bug, mit Yaks, Salz und Teeziegeln.
# Besatzung (js/ships.js HULL): Bug .41 bei z 1.1, Mitte .25, Heck .42 bei z −1.2.
from schiffe import *
from schiffe_polen import riemen22
import tibeter as P
import volk_tibeter as VO
from schlank import schlauch, stange
HA, HA2, HA3, WEI, WEI2 = 0x5a4034, 0x6c4e3e, 0x4a332a, 0xd0ac6c, 0xa9854c       # Yakhaut, Weidenruten
HZ, HZ2, HZD = 0x9c6f48, 0x7d5535, 0x4a2f20
def tuchmast(k, z, H, seile, n=6, segel_=None):
    """Mast mit Fahne in Spielerfarbe, Yakschweif und Leinen mit einfarbigen Tüchern; beim Umlegen dreht alles um den Mastfuß"""
    k.rod(P.HO, (0, 0, z), (0, H, z), .045, 6, .7); lat(k, [(.02, .06), (.055, 0), (.05, -.1), (.03, -.16)], P.YAKD, 6, (0, H - .02, z), cap=False); k.ball(GOLD, (0, H + .05, z), .045, 0)
    for i, (x, y, zz) in enumerate(seile): P.leine(k, (0, H - .08, z), (x, y, zz), n, .1, P.BUNT[i % 5:] + P.BUNT[:i % 5], .13)
    if segel_:
        w, y1, y0 = segel_; yard_(k, w, y1, z + .055); yard_(k, w, y0, z + .055); C = [P.WE3, T, T, T, P.WE3]; X = [-w / 2, -w / 2 + .09, -w / 6, w / 6, w / 2 - .09, w / 2]; Y = [0, .33, .67, 1]; f = lambda x, t: (x, y1 - .02 - (y1 - y0 - .04) * t, z + .07 + .2 * math.sin(PI * t) * (1 - (2 * x / w) ** 2 * .5))
        for i in range(5):
            for j in range(3): two(k, [f(X[i], Y[j]), f(X[i + 1], Y[j]), f(X[i + 1], Y[j + 1]), f(X[i], Y[j + 1])], [(0, 1, 2, 3)], C[i], mt(C[i]))
        s = w * .15
        for e in (1, -1):
            with k.at((0, (y0 + y1) / 2 + .02, z + (.285 if e > 0 else .225)), 0 if e > 0 else PI): P.berg(k, s)
def schild66(k, h, Z, y, r=.17, o=.06):
    for s in (1, -1): [VO.flechtschild(k, (s * (h.x(z / h.L, y - .05) + o), y, z), s * PI / 2, r, ((VO.WEI, T, P.WE3, T), (GOLD, P.WE3, T, P.WE3))[i % 2], 10, None) for i, z in enumerate(Z)]
def u_war_v66(k):
    L = 3.3; h = Hull(L, lambda u: .54 * (1 - .22 * abs(u) ** 5), lambda u: .5 + .07 * abs(u) ** 4, lambda u: -.27 + .16 * abs(u) ** 4, .36, (.22, .22))
    shell(k, h, lambda j, i: ((HA, HA2, HA3, HA2)[min(3, i // 3)], 'v') if j else (T, 't') if i in (1, 4, 7, 10) else (tint((HA, HA2, HA3, HA2)[min(3, i // 3)], 1.12), 'v'), 12, 4, .25, .05, .0, strips=5, rail=WEI, rh=.032, dc=(WEI2, HZ2), ends=(HA, HA2)); dais(k, h, (.42, .68, .93), .41, .25, (HZ, HZ2), HZD); dais(k, h, (-.93, -.72, -.5), .42, .25, (HZ, HZ2), HZD)
    for s in (1, -1):
        for u in (-.5, 0, .5): Q = [h.p(u, t, .012, s) for t in (0, .3, .6, 1.)]; schlauch(k, WEI, Q, [.016] * 4, 4)                                    # Nähte der vier Häute
        for i in range(11): u = -.9 + .18 * i; a = h.top(u); k.rod(WEI2, (s * (h.w(u) + .034), a - .075, h.z(u, a)), (s * (h.w(u) - .05), a + .036, h.z(u, a)), .01, 3)     # Verschnürung am Rand
        for u in (-.72, -.24, .24, .72): k.rod(WEI2, (s * (h.x(u, .3) - .062), .26, h.z(u, .3)), (s * (h.w(u) - .066), .5, h.z(u, .5)), .015, 4)                             # Rippen innen
        Z = (-1.05, -.35, .35, 1.05); w = lambda z: h.w(z / h.L) + .005; [k.rod(HZD, (s * w(z), .5, z), (s * w(z), .8, z), .02, 4) for z in Z]; [k.rod(HZ, (s * w(a), .77, a), (s * w(b), .77, b), .02, 4) for a, b in zip(Z, Z[1:])]
    schild66(k, h, (-.7, 0, .7), .63, .16); riemen22(k, h, L, .47, 2, -.62, 1.24, .62, -.44)
    for q in (1, -1): y = h.top(q); z = h.z(q, y); k.rod(WEI, (-h.w(q) - .02, y + .01, z), (h.w(q) + .02, y + .01, z), .032, 5); [k.rod(WEI2, (x, y - .3, z - q * .05), (x, y + .02, z + q * .025), .014, 4) for x in (-.2, 0, .2)]
    k.box(HZD, (0, .25, 0), (.18, .08, .18), b=0); lat(k, [(.06, .25), (.075, .55)], VO.LED, 7, (.3, 0, .32), cap=0x2a1a14); [k.rod(P.WE3, (.3 + x, .5, .32 + z), (.3 + x * 1.5, .7, .32 + z), .011, 3) for x, z in ((.03, 0), (-.03, .02), (0, -.03))]; P.krug(k, (-.3, .25, -.32), .75)
    mast_(k, lambda k: (tuchmast(k, 0, 1.75, [(.42, .55, 1.2), (-.42, .55, 1.2), (.42, .55, -1.25), (-.42, .55, -1.25)], 6), pennon(k, (0, 1.6, 0), .7, .28, 'swallow')), .25, 0)
def pferdekopf(k, p, s=1.):
    """Geschnitzter Pferdekopf am Bug, bemalte Mähne, Halsband in Spielerfarbe"""
    with k.at(p, 0, s):
        schlauch(k, [HZ2, HZ, HZ], [(0, -.35, -.18), (0, .12, -.02), (0, .5, .12), (0, .72, .26)], [.17, .15, .115, .1], 7); loft(k, HZ, [(0, .74, .16, .085, .1), (0, .73, .32, .085, .095), (0, .64, .5, .062, .068), (0, .59, .62, .055, .055)], 7); [k.cone(HZ2, (e * .055, .8, .2), .035, .13, 4) for e in (1, -1)]; [k.ball(0x201612, (e * .078, .755, .335), (.012, .02, .024), 0, 0) for e in (1, -1)]
        for i in range(5): t = i / 4; k.box((P.ATT, P.WE3)[i % 2], (0, .06 + .66 * t, -.19 + .28 * t), (.055, .15, .09), (.42, 0, 0), b=0)
        lat(k, [(.158, 0), (.15, .09)], T, 7, (0, .16, -.02), rx=.35, cap=False, m='t'); [k.beam(GOLD, (e * .09, .66, .28), (e * .066, .6, .52), .014, .02, 0) for e in (1, -1)]; k.cone(0xc8492f, (0, .5, .22), .04, -.16, 5)
WE_ = 0xf6f1e4
def faehre(k, L, W, D, top):
    h = Hull(L, lambda u: W * (1 - .16 * abs(u) ** 5), lambda u: top + .16 * abs(u) ** 4, lambda u: -.26 + .34 * abs(u) ** 5, .22, (.35, .35)); shell(k, h, lambda j, i: (T, 't') if j == 0 and i % 2 == 0 else (P.WE3, 'v') if j == 0 else (mix(HZ, HZ2, (j * .45 + i * .13) % 1), 'v'), 12, 5, D, .07, .02, strips=5, rail=HZD, rh=.035, dc=(CUT, HZ), ends=(HZ2, HZ2))
    for q in (1, -1): y = h.top(q); k.box(HZD, (0, y - .03, h.z(q, y) + q * .01), (2 * h.w(q) + .1, .08, .1), b=0); [k.box(P.ATT if i % 2 else P.WE3, ((-.75 + .5 * i) * h.w(q), y - .2, h.z(q, y - .13) + q * .03), (h.w(q) * .42, .12, .03), b=0) for i in range(4)]
    for s in (1, -1): [k.box(HZD, (s * (h.x(u, top - .2) + .035), top - .32, h.z(u, top - .2)), (.05, .36, .08), b=0) for u in (-.66, -.22, .22, .66)]
    return h
def steuer(k, h, y): z = h.z(-1, y); k.rod(HZD, (.12, y + .4, z + .5), (.3, -.1, z - .3), .026, 5); k.box(HZ, (.33, -.36, z - .36), (.035, .34, .2), b=0); k.box(T, (.29, -.0, z - .27), (.05, .1, .12), b=0, m='t'); k.rod(HZD, (.2, h.top(-1), z + .0), (.2, h.top(-1) + .16, z), .024, 4)
def tee(k, p, n=3, m=2):
    x, y, z = p; [P.bx(k, (0x4f5a34, 0x6a5a3a)[(i + j) % 2], (x + .17 * i, y + .11 * j, z + .03 * (j % 2)), (.16, .1, .26), ohne=()) for j in range(m) for i in range(n - (j > 1))]
def yakfracht(k, p, ry, s): P.yak(k, p, ry, s=s)
def u_cog_v66(k):
    L, D = 3.6, .3; h = faehre(k, L, .7, D, .5); y = h.top(1); pferdekopf(k, (0, y - .02, h.z(1, y) - .02), .95); steuer(k, h, .62); riemen22(k, h, L, D + .16, 2, -.55, 1.1, .6, -.32); yakfracht(k, (-.22, D, -.95), 2.6, .78); P.sack(k, (.24, D, .55), 4); tee(k, (-.5, D, .7), 2, 3); P.krug(k, (.42, D, -.3), .9); k.box(HZD, (0, D, .15), (.2, .08, .2), b=0)
    mast_(k, lambda k: (tuchmast(k, 0, 1.8, [(.5, .4, 1.5), (-.5, .4, 1.5)], 6, (1.15, 1.42, .72)), pennon(k, (0, 1.66, 0), .5, .17)), D, .15)
def u_troop_v66(k):
    L, D = 5.1, .45; h = faehre(k, L, .98, D, .74); y = h.top(1); pferdekopf(k, (0, y - .02, h.z(1, y) - .02), 1.25); steuer(k, h, .88); riemen22(k, h, L, D + .2, 4, -1.35, .9, .64, -.44); schild66(k, h, (-1.75, -.9, 0, .9, 1.75), .86, .19, .08)
    yakfracht(k, (-.35, D, -.75), .3, .95); yakfracht(k, (.42, D, -1.0), -.3, .9); P.sack(k, (.45, D, .75), 4); P.sack(k, (.35, D, 1.2), 3, 0xf4f0ea); tee(k, (-.75, D, .85), 3, 3); [P.krug(k, (.75, D, z), 1.05) for z in (.1, .36)]; k.box(HZD, (0, D, .3), (.24, .1, .24), b=0)
    x, z, H = .72, -1.82, .82; [k.rod(P.HO, (a * x, D, z + b * .36), (a * x, D + H, z + b * .36), .026, 5) for a in (1, -1) for b in (1, -1)]; P.stumpf(k, T, (0, D + H, z), 1.62, .92, 1.3, .5, .2, m='t', unten=True); P.bx(k, P.WE3, (0, D + H - .06, z), (1.62, .06, .92), ohne=())
    mast_(k, lambda k: (tuchmast(k, 0, 2.5, [(.75, .5, 2.05), (-.75, .5, 2.05), (.75, .55, -1.5), (-.75, .55, -1.5)], 8, (1.7, 1.98, .95)), pennon(k, (0, 2.34, 0), .65, .22)), D, .3)
ALL = {'u_war_v66': lift(u_war_v66), 'u_cog_v66': lift(u_cog_v66), 'u_troop_v66': lift(u_troop_v66)}
