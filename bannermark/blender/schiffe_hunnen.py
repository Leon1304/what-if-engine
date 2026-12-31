# Schiffe von Volk 39 Hunnen (Gruppe m39) aus dem Baukasten schiffe.py: breite, flache Flusskähne aus Bohlen, von gotischen Bootsbauern für den Khan gezimmert: Pferdekopf am Bug, Rossschweife am Heck,
# über die Bordwand gespannte Häute, Rahsegel aus Filz mit Widderhörnern. u_war_v39 Flussboot voller Bogenschützen mit Schilden an der Reling · u_cog_v39 Beutekahn mit Ballen, Truhen und Rind ·
# u_troop_v39 Pferdefähre mit Filzzelt. Besatzung des Kriegsschiffs (js/ships.js HULL): Bugstand .41 bei z 1,3, Heckstand .42 bei z −1,4.
from schiffe import *
from schiffe_polen import riemen22
import hunnen as P
import volk_hunnen as VH
BO, BO2, BO3 = 0xa06c3e, 0x7c4e2c, 0x4a2f1e
def pferdesteven(k, h, s=1.):
    """Geschnitzter Pferdekopf mit Mähne auf dem Vordersteven, Goldscheibe an beiden Wangen, Halsband in Spielerfarbe"""
    y, z = bug(h)[1], bug(h)[2]; P.pkopf(k, (0, y - .24 * s, z - .12), .84 * s, -PI / 2, P.HO, .1 * s)
def heckschweif(k, h, s=1.):
    """Achtersteven: Querholz mit drei Rossschweifen und Goldscheibe"""
    y, z = bug(h, -1)[1], bug(h, -1)[2]; k.rod(BO2, (0, y - .1, z + .02), (0, y + .62 * s, z - .08), .035, 5); k.rod(P.HO2, (-.24 * s, y + .5 * s, z - .06), (.24 * s, y + .5 * s, z - .06), .022, 5); [P.schweif(k, (q * .22 * s, y + .5 * s, z - .06), .32 * s, c) for q, c in ((-1, P.ROSS), (1, P.ROSS))]
    P.fibel(k, (0, y + .68 * s, z - .072), .12 * s, 0); P.fibel(k, (0, y + .68 * s, z - .092), .12 * s, PI)
def haeute(k, h, U, y0, y1, w=.15):
    """Häute über der Bordwand, liegen auf den Planken"""
    for s in (1, -1):
        for i, u in enumerate(U):
            O = lambda a, y: h.q(u + a, y, .055, s); c = (P.HA3, P.HA, P.HA2)[i % 3]; V = [O(-w * .8, y1), O(w * .8, y1), O(w, (y0 + y1) / 2), O(w * .55, y0 + .03), O(0, y0 - .03), O(-w * .55, y0 + .03), O(-w, (y0 + y1) / 2), O(0, (y0 + y1) / 2)]; fq(k, [V[0], V[1], V[2], V[7]], (s, 0, 0), c); fq(k, [V[0], V[7], V[6]], (s, 0, 0), c); fq(k, [V[7], V[2], V[3], V[4]], (s, 0, 0), c); fq(k, [V[7], V[4], V[5], V[6]], (s, 0, 0), c)
def hoernersegel(k, f, sx, sy, r=.34, c=P.CR, mx=3., my=1.7):
    """Widderhörner auf der Segelfläche, beidseitig; Punkte folgen der Wölbung"""
    def q(x, y, e): i, j = min(5.99, max(0, mx + x / sx)), min(3.99, max(0, my - y / sy)); i0, j0 = int(i), int(j); u, v = i - i0, j - j0; A = [f(i0, j0), f(i0 + 1, j0), f(i0, j0 + 1), f(i0 + 1, j0 + 1)]; w = ((1 - u) * (1 - v), u * (1 - v), (1 - u) * v, u * v); return tuple(sum(w[n] * A[n][m] for n in range(4)) + (e if m == 2 else 0) for m in range(3))
    W = VH.WH; n = len(W)
    for o in (1, -1):
        L = []
        for i, (x, y) in enumerate(W): a, b = W[max(0, i - 1)], W[min(n - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; g = math.hypot(dx, dy); t = .085; L += [(x - dy / g * t, y + dx / g * t), (x + dy / g * t, y - dx / g * t)]
        L[0], L[1], L[2] = (0, -.75), (.1, -.7), (0, -.05)
        for e in (.026, -.026): k.add([q(o * x * r * 1.3, y * r * 1.3, e) for x, y in L], [F[::(1 if (o > 0) == (e > 0) else -1)] for i in range(n - 1) for F in ((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2),)], c, jit=0)
def filzsegel(H, w1, w2, y1, y2, B, r=.34):
    """Rahsegel aus Filzbahnen: Spielerfarbe, Saum und Seitenbahnen in Ocker, Widderhörner, Goldscheibe und Rossschweif am Topp"""
    def m(k):
        f = rah(k, 0, H, w1, w2, y1, y2, B, None, False, .052, False, None, BO2); g = lambda i, j: f(i * 5 / 6, j); hoernersegel(k, g, w1 / 6, (y1 - y2) / 4, r)
        for o in (0, 5):
            for j in range(4): a, b, c_, d = [Vector(f(*p)) for p in ((o, j), (o, j + 1), (o + (1 if o == 0 else -1), j + 1), (o + (1 if o == 0 else -1), j))]; A, B_ = a.lerp(d, .3), b.lerp(c_, .3); [two(k, [tuple(v + Vector((0, 0, e))) for v in (a, b, B_, A)], [(0, 1, 2, 3)], P.FI2) for e in (.018, -.018)]
        P.fibel(k, (0, H + .1, .014), .12, 0); P.fibel(k, (0, H + .1, -.014), .12, PI); P.schweif(k, (.0, H - .02, -.07), .34, T); k.cone(P.GO, (0, H + .2, 0), .03, .1, 5)
    return m
def filzdach(k, x, y, z, w, d, h, n=6, C=(T, P.FI2)):
    """Tonnendach aus Filz auf gebogenen Ruten, Stirnseiten offen"""
    A = [(math.cos(i / n * PI) * w, y + h * .35 + math.sin(i / n * PI) * h * .65) for i in range(n + 1)]; [k.rod(BO2, (q * w, y, z + e * d), (q * w, y + h * .36, z + e * d), .02, 4) for q in (1, -1) for e in (1, -1)]
    for i in range(n): c = C[i % 2]; two(k, [(A[i][0], A[i][1], z - d), (A[i + 1][0], A[i + 1][1], z - d), (A[i + 1][0], A[i + 1][1], z + d), (A[i][0], A[i][1], z + d)], [(0, 1, 2, 3)], c, mt(c))
    [k.tube(P.HO3, [(a * 1.01, b + .008, z + e * d) for a, b in A], .018, 4) for e in (1, -1)]
def rumpf39(k, L, W, D, top, bow=.42, stern=.34):
    h = rumpf(k, L, W, top, bow, stern, -.25, (.42, .3), lambda j, i: ((T, 't') if i % 4 != 3 else (P.CR, 'v')) if j == 0 else (mix(BO, BO2, (j * .4 + i * .13) % 1), 'v'), deck=D, n=13, e=3.0, rail=P.HO2, ends=(BO3, BO3), full=.82, pb=3); stem(k, h, 1, BO3, .06, .06); stem(k, h, -1, BO3, .055, .06); return h
def u_war_v39(k):
    L = 4.15; h = rumpf39(k, L, .64, .25, .44); decks(k, h, (0xc08e58, 0x9c6e42)); pferdesteven(k, h); heckschweif(k, h); haeute(k, h, (-.52, -.18, .16, .5), -.12, .2, .12); schilde(k, h, (-1.0, -.6, -.2, .2, .6, 1.0), .165, (T, P.FI2), P.GO, 0, .5)
    for s in (1, -1):                                                   # Köcherständer und Pfeilbündel an der Bordwand
        for z in (-.45, .5): k.cyl(P.HA2, (s * .4, .25, z), .055, .2, 6); [k.rod(P.CR, (s * .4 + a, .4, z + b), (s * .4 + a * 1.6, .62, z + b * 1.6), .011, 3) for a, b in ((.02, 0), (-.02, .015), (0, -.022))]
    lat(k, [(.07, 0), (.15, .08), (.17, .17), (.14, .17), (.12, .1)], P.KB2, 8, (0, .25, .72), cap=DARK); k.ball(EMBER, (0, .4, .72), .1, 0, .15, m='g')                        # Glutkessel für Brandpfeile
    ruder(k, -1.62, .52, BO2); riemen22(k, h, L, .3, 6, -.9, .34, .62, -.34); mast_(k, filzsegel(2.45, 1.6, 1.46, 2.12, .84, .32, .3), .25, .1)
def truhe(k, p, s=1., c=BO2): x, y, z = p; k.box(c, (x, y + .09 * s, z), (.28 * s, .18 * s, .19 * s), b=0); k.box(P.GO, (x, y + .19 * s, z), (.24 * s, .05 * s, .15 * s), b=0); [k.box(P.GO, (x + q * .1 * s, y + .09 * s, z), (.03, .186 * s, .2 * s), b=0) for q in (1, -1)]; k.ball(P.GR, (x + .03, y + .23 * s, z), .035 * s, 0); k.ball(P.GO, (x - .06, y + .225 * s, z + .02), .04 * s, 0)
def kahn39(truppe):
    """Breiter Bohlenkahn. Last: Beutetruhen, Ballen, Fässer, ein Rind; Truppe: zwei Pferde, Schilde, Lanzen und ein rundes Filzzelt"""
    def g(k):
        L, W, D = (5.5, .98, .5) if truppe else (3.96, .75, .32); h = rumpf39(k, L, W, D, D + .2, .48, .4); pferdesteven(k, h, 1.25 if truppe else .95); heckschweif(k, h, 1.2 if truppe else .9); haeute(k, h, (-.55, -.2, .15, .5), -D * .3, D - .06, .13)
        zb = -L * .32
        if truppe:
            P.kegel(k, (0, D, zb), .62, .98, 10, 3, (T, P.FI2), 1, 'widder', 1.0, tip='schweif'); schilde(k, h, (-.9, -.45, 0, .45, .9, 1.35), .19, (T, P.FI2), P.GO, 0, D + .22); [P.ross(k, (q * .42, D, .45), 0, c, .82) for q, c in ((1, 0x8a5a34), (-1, 0xc9b89c))]
            [(k.rod(BO2, (-.78, D, -.55 + i * .1), (-.86, D + 1.3, -.58 + i * .1), .013, 4), k.cone(0xdfe6ec, (-.86, D + 1.3, -.58 + i * .1), .028, .14, 4)) for i in range(4)]; P.ballen(k, (.16, D, 1.75), .85, P.FI2); P.ballen(k, (-.18, D, 1.72), .8, P.CR2)
        else:
            filzdach(k, 0, D, zb, h.x(-.78, D + .1) * .86, .36, .72); truhe(k, (.0, D, 1.18), 1.1); truhe(k, (-.5, D, .42), 1.); P.ballen(k, (.5, D, .5), .95, P.FI2); P.ballen(k, (.5, D + .2, .48), .75, P.CR2); cask(k, (.52, D, -.35), .62); cask(k, (.5, D, .05), .55); P.rind(k, (-.45, D, -.25), .1, 0x9a6a48, .55); truhe(k, (0, D, zb), 1.1)
        ruder(k, -L / 2 + .42, .56 if truppe else .46, BO2); riemen22(k, h, L, D + .08, 4 if truppe else 3, .0 if truppe else -.1, .52, .62, -D * .75); q = 1.28 if truppe else 1.; k.box(BO3, (0, D, .1), (.22, .1, .22), b=0); mast_(k, filzsegel(2.3 * q, 1.5 * q, 1.4 * q, 2. * q, (1.0 if truppe else .92) * q, .3, .29 * q), D, .1)
    return g
ALL = {'u_war_v39': lift(u_war_v39), 'u_cog_v39': lift(kahn39(False)), 'u_troop_v39': lift(kahn39(True))}
